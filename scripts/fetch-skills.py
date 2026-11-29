"""Refresh selected upstream files and directories from skills.config.json."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path("plugins/skills/skills")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args])


def sources():
    entries = json.loads((ROOT / "skills.config.json").read_text())
    if not isinstance(entries, list):
        raise ValueError("Expected a list of skill sources")
    used = []
    for entry in entries:
        if set(entry) != {"sourceUrl", "targetPath"}:
            raise ValueError("Each entry needs sourceUrl and targetPath")
        target = Path(entry["targetPath"])
        parts = tuple(p.casefold() for p in target.parts)
        if (SKILLS not in target.parents or ".." in parts or ".git" in parts
                or (ROOT / target).resolve() != ROOT / target):
            raise ValueError(f"Invalid skill target: {target}")
        if any(parts[:len(old)] == old or old[:len(parts)] == parts for old in used):
            raise ValueError(f"Overlapping target: {target}")
        used.append(parts)
        yield entry["sourceUrl"], ROOT / target


def materialize(url, dest, cache, repos):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("Expected an HTTPS source URL")
    if parsed.netloc != "github.com":
        with urlopen(url, timeout=60) as response, dest.open("wb") as out:
            shutil.copyfileobj(response, out)
        return
    owner, name, kind, *tail = unquote(parsed.path).strip("/").split("/")
    if kind not in {"tree", "blob"} or not all(
            re.fullmatch(r"[\w.-]+", part) and part not in {".", ".."} for part in (owner, name)):
        raise ValueError(f"Expected a GitHub tree or blob URL: {url}")
    key = (owner, name)
    if key not in repos:
        repo = cache / str(len(repos))
        subprocess.run(["git", "clone", "--quiet", "--mirror", "--filter=blob:none",
                        f"https://github.com/{owner}/{name}.git", repo], check=True)
        repos[key] = repo
    repo = repos[key]
    refs = set(git(repo, "for-each-ref", "--format=%(refname)").decode().splitlines())
    for i in range(len(tail) - 1, 0, -1):
        ref = "/".join(tail[:i])
        candidates = [f"refs/heads/{ref}", f"refs/tags/{ref}"]
        rev = next((r for r in candidates if r in refs), None)
        if rev or re.fullmatch("[a-fA-F0-9]{40}", ref):
            obj = f"{rev or ref}:{'/'.join(tail[i:])}"
            break
    else:
        raise ValueError(f"Unknown Git ref in {url}")
    expected = "tree" if kind == "tree" else "blob"
    if git(repo, "cat-file", "-t", obj).decode().strip() != expected:
        raise ValueError(f"Source type mismatch: {url}")
    if kind == "blob":
        dest.write_bytes(git(repo, "cat-file", "blob", obj))
        return
    dest.mkdir()
    for record in git(repo, "ls-tree", "-rz", obj).split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, _, sha = meta.split()
        file = dest / os.fsdecode(path)
        if mode not in {b"100644", b"100755"} or dest not in file.resolve().parents or ".git" in file.parts:
            raise ValueError(f"Unsupported upstream entry: {file.name}")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(git(repo, "cat-file", "blob", sha))
        file.chmod(int(mode, 8) & 0o777)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--filter", default="", help="Substring of source URL or target path")
    args = parser.parse_args()
    entries = list(sources())
    with TemporaryDirectory() as cache:
        repos = {}
        for url, target in entries:
            if args.filter.casefold() not in f"{url} {target.relative_to(ROOT)}".casefold():
                continue
            # Stage on the same filesystem so each replacement uses renames.
            with TemporaryDirectory(dir=ROOT) as tmp:
                new = Path(tmp) / "new"
                materialize(url, new, Path(cache), repos)
                print(target.relative_to(ROOT), flush=True)
                if target.exists():
                    diff = subprocess.run(["git", "diff", "--no-index", "--stat", target, new])
                    if diff.returncode == 0:
                        continue
                    if diff.returncode != 1:
                        diff.check_returncode()
                else:
                    print("  new import")
                if args.dry_run:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                old = Path(tmp) / "old"
                if target.exists():
                    target.rename(old)
                try:
                    new.rename(target)
                except OSError:
                    if old.exists():
                        old.rename(target)
                    raise


if __name__ == "__main__":
    try:
        main()
    except (OSError, TypeError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
