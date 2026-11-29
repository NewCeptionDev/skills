# Personal skills for Codex and GitHub Copilot

Keep one folder per personal skill under `skills/`. For third-party skills, keep the upstream repository under `upstream/` as a Git submodule and link only the skills you use into `skills/`. Git records the exact upstream commit.

## Set up a device

Requires Git, Bash and directory symlinks (macOS, Linux or WSL). After pushing this repository to your own Git remote, run these commands on each device, substituting your repository URL.

```bash
git clone <your-repository-url> personal-skills
cd personal-skills
./install.sh
```

The installer initializes pinned submodules and links each selected folder into `~/.agents/skills/`. Existing skills with conflicting names cause it to stop. Keep the checkout at a stable path. Start a fresh agent session after installing. Local personal skill locations are documented by [OpenAI](https://developers.openai.com/codex/skills/) and [GitHub](https://docs.github.com/en/copilot/concepts/customizations/agent-skills).

## Create a personal skill

For example, create `skills/release-notes/SKILL.md` with the following contents. Match the folder name to the lowercase, hyphenated skill name. Put any scripts or reference files beside the entry point.

```markdown
---
name: release-notes
description: Draft user-facing release notes from changes between two Git refs.
---

Group changes by user-visible feature or fix. Include the migration step for each breaking change.
```

Run `./install.sh` to expose the new skill. Edits to its files are visible through the installed link.

## Select an upstream skill

Replace OWNER, REPO and SKILL with the upstream owner, repository and skill folder name. Adjust the path inside the checkout to the folder containing its SKILL.md.

```bash
git submodule add https://github.com/OWNER/REPO.git upstream/REPO
ln -s ../upstream/REPO/skills/SKILL skills/SKILL
./install.sh
git add .gitmodules upstream/REPO skills/SKILL
```

Reuse the same submodule for additional skills from that repository. Commit your selection on a working branch and push it to your remote.

## Update and sync

To adopt a new upstream revision, run the following on one device. Review the changes before committing the updated pin.

```bash
git submodule update --remote upstream/REPO
git diff --submodule=log
git add upstream/REPO
```

After committing and pushing your changes, run `git pull --ff-only && ./install.sh` on other devices tracking that branch. If you remove a selection, manually unlink its entry in `~/.agents/skills/` on each device.
