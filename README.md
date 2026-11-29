# Personal skills marketplace

Install `personal-skills` on each device to get the skills in this repository. The bundle starts with `author-personal-skill`, which helps add workflows to this catalog.

## Install on a device

Publish this checkout to your GitHub repository first. Replace `OWNER/REPO` with its name. The marketplace files must be on the repository's default branch for these commands.

**Codex**

```sh
codex plugin marketplace add OWNER/REPO
codex plugin add personal-skills@personal-marketplace
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add OWNER/REPO
copilot plugin install personal-skills@personal-marketplace
```

For local testing, use the absolute path to this checkout in place of `OWNER/REPO`. Both clients support the catalog in `.claude-plugin/marketplace.json`. [OpenAI plugin guide](https://developers.openai.com/plugins/build/plugins) · [GitHub Copilot CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)

## Add a skill

Create `plugins/personal-skills/skills/<name>/SKILL.md`. Use the bundled [authoring skill](plugins/personal-skills/skills/author-personal-skill/SKILL.md) as an example of the required name, description and instructions. This plugin automatically includes skills in its skills directory.

For a separately installable collection, add another folder under `plugins/` with its own `.claude-plugin/plugin.json` and `skills/`. Add an entry to the marketplace catalog pointing to that folder.

## Bundle a skill maintained elsewhere

Pin the upstream repository as a submodule. Copy the selected skill into the plugin as ordinary tracked files so clients receive the complete bundle when they install it. The following example uses Git and rsync. Substitute the upstream repository and skill paths, and retain any required license and attribution files.

```sh
git submodule add https://github.com/OWNER/REPO.git upstream/REPO
rsync -a upstream/REPO/skills/SKILL/ plugins/personal-skills/skills/SKILL/
git add .gitmodules upstream/REPO plugins/personal-skills
```

To update, run the following from a clean working tree. Use a dedicated destination directory for each imported skill. The preview shows any files removed upstream.

```sh
git submodule update --init upstream/REPO
git submodule update --remote upstream/REPO
git diff --submodule=log
rsync -ani --delete upstream/REPO/skills/SKILL/ plugins/personal-skills/skills/SKILL/
```

After reviewing the preview, repeat the rsync command with `-ai` in place of `-ani` to apply it. Review license changes too. Commit the updated submodule pin and bundled files together.

## Release and update

Bump the version in the changed plugin's manifest, then commit and publish the release to the marketplace branch. On each device, refresh the catalog and update the installed bundle.

```sh
codex plugin marketplace upgrade personal-marketplace
codex plugin add personal-skills@personal-marketplace
```

```sh
copilot plugin marketplace update personal-marketplace
copilot plugin update personal-skills@personal-marketplace
```

For live editing on macOS, Linux or WSL, `./install.sh` remains an optional shortcut that links personal skills from this checkout into `~/.agents/skills/`. Use one installation method per skill to avoid duplicate discovery.
