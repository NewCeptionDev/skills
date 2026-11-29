# newceptiondev skills marketplace

Install `skills` on each device to get the skills in this repository. The bundle starts with `author-personal-skill`, which helps add workflows to this catalog.

## Install on a device

Publish this checkout to your GitHub repository first. Replace `OWNER/REPO` with its name. The marketplace files must be on the repository's default branch for these commands.

**Codex**

```sh
codex plugin marketplace add OWNER/REPO
codex plugin add skills@newceptiondev
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add OWNER/REPO
copilot plugin install skills@newceptiondev
```

For local testing, use the absolute path to this checkout in place of `OWNER/REPO`. Both clients support the catalog in `.claude-plugin/marketplace.json`. [OpenAI plugin guide](https://developers.openai.com/plugins/build/plugins) · [GitHub Copilot CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)

## Add a skill

Create `plugins/skills/skills/<name>/SKILL.md`. Use the bundled [authoring skill](plugins/skills/skills/author-personal-skill/SKILL.md) as an example of the required name, description and instructions. This plugin automatically includes skills in its skills directory.

For a separately installable collection, add another folder under `plugins/` with its own `.claude-plugin/plugin.json` and `skills/`. Add an entry to the marketplace catalog pointing to that folder.

## Bundle a skill maintained elsewhere

Add a mapping to `skills.config.json`. For example, to track a skill directory:

```json
[
  {
    "sourceUrl": "https://github.com/OWNER/REPO/tree/main/skills/SKILL",
    "targetPath": "plugins/skills/skills/SKILL"
  }
]
```

Use a GitHub tree URL for a directory, a blob URL for a file, or a direct HTTPS file URL. A GitHub branch follows upstream changes on refresh. A full commit SHA pins an import. Give each source its own target. A directory refresh replaces its contents, including removal of files deleted upstream. Keep local additions outside that target and retain any required licenses.

Run from the checkout with Python 3 and Git. The source list starts empty.

```sh
python3 scripts/fetch-skills.py --dry-run
python3 scripts/fetch-skills.py
git status --short
```

Add `--filter SKILL` to preview or update a subset. Review and commit the config and imported files together. Devices install the committed copies from the marketplace.

## Release and update

Enable GitHub Actions and **Allow GitHub Actions to create and approve pull requests** in the GitHub repository settings. Use Conventional Commits on the default branch (or in PR titles when using squash merge). For example, `feat: add release-notes skill` requests a minor release, `fix: correct skill instructions` a patch, and `feat!: rename a skill` a major release.

Release Please opens or updates a release PR containing the plugin version bump and changelog. Merge that PR when ready to publish. The next workflow run creates the version tag and GitHub release. The workflow can also be rerun manually on the default branch. [Release Please Action](https://github.com/googleapis/release-please-action)

On each device, refresh the catalog and update the installed bundle.

```sh
codex plugin marketplace upgrade newceptiondev
codex plugin add skills@newceptiondev
```

```sh
copilot plugin marketplace update newceptiondev
copilot plugin update skills@newceptiondev
```
