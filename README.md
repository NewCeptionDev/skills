# newceptiondev skills marketplace

Install `skills@newceptiondev` in Codex or GitHub Copilot CLI to use the 23 skills bundled here. The collection covers debugging, code review, design, testing, research, and technical writing.

## Install on a device

Run the commands for your client on each device. The marketplace is hosted at `NewCeptionDev/skills`.

**Codex**

```sh
codex plugin marketplace add NewCeptionDev/skills
codex plugin add skills@newceptiondev
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add NewCeptionDev/skills
copilot plugin install skills@newceptiondev
```

For local testing, pass the absolute path to your checkout to the marketplace add command. [OpenAI plugin guide](https://developers.openai.com/plugins/build/plugins) · [GitHub Copilot CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)

## Bundled skills

| Skill | Use it to |
| --- | --- |
| [architect](plugins/skills/skills/architect/SKILL.md) | Sketch types, interfaces, and module boundaries before implementing. |
| [automate-me](plugins/skills/skills/automate-me/SKILL.md) | Turn recurring preferences into a personal workflow skill. Its upstream instructions use Cursor’s built-in `create-skill`. |
| [blast-radius](plugins/skills/skills/blast-radius/SKILL.md) | Trace what a change could affect and verify the riskiest assumption by running code. |
| [code-review](plugins/skills/skills/code-review/SKILL.md) | Review a diff against repository standards and the original requirements. |
| [codebase-design](plugins/skills/skills/codebase-design/SKILL.md) | Design small, testable interfaces around substantial module behavior. |
| [diagnosing-bugs](plugins/skills/skills/diagnosing-bugs/SKILL.md) | Reproduce a bug or performance regression, isolate its cause, and verify the fix. |
| [domain-modeling](plugins/skills/skills/domain-modeling/SKILL.md) | Refine domain terminology and record decisions in a glossary and architecture decision records. |
| [grill-me](plugins/skills/skills/grill-me/SKILL.md) | Invoke `grilling` to challenge a plan or design. |
| [grill-with-docs](plugins/skills/skills/grill-with-docs/SKILL.md) | Combine `grilling` and `domain-modeling` to challenge a design and document the decisions. |
| [grilling](plugins/skills/skills/grilling/SKILL.md) | Work through design questions in dependency order, with recommended answers. |
| [how](plugins/skills/skills/how/SKILL.md) | Walk through how a subsystem works and where a change belongs. |
| [in-your-own-words](plugins/skills/skills/in-your-own-words/SKILL.md) | Restate the user’s goal and the problem to solve. |
| [principle-foundational-thinking](plugins/skills/skills/principle-foundational-thinking/SKILL.md) | Choose data structures and clarify state ownership before writing logic. |
| [principle-guard-the-context-window](plugins/skills/skills/principle-guard-the-context-window/SKILL.md) | Keep large tool outputs out of the main session by using summaries and delegates. |
| [principle-make-operations-idempotent](plugins/skills/skills/principle-make-operations-idempotent/SKILL.md) | Design operations to reach the intended state after retries or interruption. |
| [principle-model-the-domain](plugins/skills/skills/principle-model-the-domain/SKILL.md) | Encode domain rules and valid states in data structures. |
| [research](plugins/skills/skills/research/SKILL.md) | Investigate a question using primary sources and save a cited Markdown note. |
| [tdd](plugins/skills/skills/tdd/SKILL.md) | Develop observable behavior through failing tests, implementation, and refactoring. |
| [teach](plugins/skills/skills/teach/SKILL.md) | Combine `how` and `why` to explain a subsystem and its design decisions. |
| [technical-writing](plugins/skills/skills/technical-writing/SKILL.md) | Write and review READMEs, RFCs, pull requests, and technical instructions. |
| [unslop](plugins/skills/skills/unslop/SKILL.md) | Edit prose for clarity by removing filler and vague claims. |
| [why](plugins/skills/skills/why/SKILL.md) | Trace design rationale through commits, pull requests, and other records. |
| [writing-for-agents](plugins/skills/skills/writing-for-agents/SKILL.md) | Write skills and agent instructions with clear descriptions, scope, and references. |

The skills come from Matt Pocock’s skills repository and Cursor’s pstack collection. Each upstream URL is recorded in the source list. [Source list](skills.config.json) · [Matt Pocock license](plugins/skills/licenses/mattpocock-skills.txt) · [pstack license](plugins/skills/licenses/cursor-pstack.txt)

## Add a skill

Create `plugins/skills/skills/<name>/SKILL.md`. For guidance on writing the description and instructions, see [writing-for-agents](plugins/skills/skills/writing-for-agents/SKILL.md). This plugin automatically includes skills in its skills directory.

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

Run from the checkout with Python 3 and Git.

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
