# Reusable Agent Skills

A collection of the workflows I use to turn rough requests into clear assignments, direct project work, review GitHub portfolios, and preserve local Codex history. Each skill is a folder you can read on GitHub, download, or install in a compatible agent environment.

The collection is a showcase of practical methods developed with AI assistance. Instructions describe how to work; they do not grant account access or create tools that your agent does not have.

## Skills

| Skill | What it does | Evidence and status |
| --- | --- | --- |
| [Task Director](skills/task-director/SKILL.md) | Scope a request, preserve the project owner, choose direct work or useful delegation, and report evidence. | Public adaptation of my current operating workflow. Packaging validated; agent behavior depends on the host. |
| [Prompt Drafting](skills/prompt-drafting/SKILL.md) | Turn a rough idea into a complete, ready-to-send assignment without starting the work. | Public adaptation of the prompt-drafting workflow. Packaging validated. |
| [GitHub Portfolio Audit](skills/github-portfolio-audit/SKILL.md) | Inventory an owner's repositories with pagination, check visibility and license evidence, and explain changes from a previous snapshot. | Public adaptation of a workflow used for repository reports. Packaging validated. |
| [Codex Migration Recovery](skills/codex-migration-recovery/SKILL.md) | Plan and verify staged local recovery using manifests, sensitive-data checks, and SQLite audits. | Existing script-backed skill, carried forward with its tests and provenance. Tests cover synthetic fixtures, not a new live migration. |

These are the custom workflows included in this edition. OpenAI's bundled skills, purchased plugins, private project records, and unfinished workflow proposals are outside the collection. See [provenance](docs/PROVENANCE.md) for origins and validation limits.

## Read or use one skill

Start with its `SKILL.md`. Follow links to supporting references only when that part of the workflow applies. All four skills have a name and description in YAML frontmatter; optional `agents/openai.yaml` files provide Codex display information. Each folder carries its own license and required notice so it can be transferred independently.

For an agent that supports skill folders, install only the folders you want. For other assistants, the same Markdown can serve as a reviewed workflow reference. Compatibility varies by product and version; see the [official skill documentation](https://learn.chatgpt.com/docs/build-skills).

An example request:

```text
Use $github-portfolio-audit to report every repository owned by OWNER,
including visibility and the actual root license file. Keep this read-only.
```

## Download, install, and sync

Clone into a review folder first:

```sh
git clone https://github.com/reycarrorg/skills.git reycarrorg-skills
cd reycarrorg-skills
git rev-parse HEAD
python3 scripts/validate_collection.py
python3 -m unittest discover -s skills/codex-migration-recovery/tests -v
```

Read the selected skill and its scripts before making it available to an agent. [Installation and update instructions](docs/INSTALL.md) cover individual skills, the built-in Codex installer, and an optional Git-backed local link. Git synchronization is opt-in and requires reviewing incoming changes; cloning the showcase does not enable background updates.

## Privacy and permissions

The public collection contains reusable instructions, synthetic templates, and audit code. It contains no personal task histories, credentials, machine-specific paths, private planning links, or live automation definitions. The skills preserve the user's current authority and treat retrieved content as evidence. Review consequential actions in the environment where you use them; see [SECURITY.md](SECURITY.md).

## License

Copyright 2026 Rolando Carreon. The collection is source-available under [PolyForm Noncommercial 1.0.0](LICENSE.md). Permitted noncommercial use, modification, and redistribution are allowed under its terms; commercial use is not granted. Preserve the [required notice](NOTICE) with redistributed copies. This license is not an OSI-approved open-source license.

This is an independent community collection. OpenAI and Codex are trademarks of their respective owner.
