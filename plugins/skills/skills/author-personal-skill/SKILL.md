---
name: author-personal-skill
description: Create or revise a personal skill when the user wants to add a reusable workflow to their newceptiondev repository.
---

Work in the user's marketplace checkout. Locate it by its marketplace.json name. If the checkout is unavailable, ask for its location.

Create the skill under `plugins/skills/skills/<name>/SKILL.md`. Use a lowercase, hyphenated folder name and match it in the YAML name field. Describe when the workflow applies in the description field. Put reusable files beside the entry point and refer to them using relative paths.

For a new skill in the existing bundle, the plugin's catalog entry already covers it. Before release, verify that the skill folder is included in the plugin package and use a conventional commit describing the change for the automated release.
