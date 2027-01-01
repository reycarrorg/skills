<div align="center">
  <img src="https://raw.githubusercontent.com/reycarrorg/skills/234106082f95ce32659b6c4aa529db2ac20b32bf/docs/branding/concepts/a.png" width="112" height="112" alt="Reusable Agent Skills · Follow through">
  <h1>Reusable Agent Skills</h1>
  <p><strong>Choose a workflow, inspect its instructions and try it on a small example.</strong></p>
  <p>16 workflows · Markdown instructions · Optional local installation</p>
  <p><a href="#quick-start">Quick start</a> · <a href="#skills">Skills</a> · <a href="#choose-and-verify-a-workflow">Choose and verify a workflow</a> · <a href="#download-install-and-sync">Download, install, and sync</a> · <a href="#privacy-and-permissions">Privacy and permissions</a> · <a href="#license">License</a></p>
</div>

## Quick start

| If you want to… | Read first | Try it without changing anything |
| --- | --- | --- |
| Plan a project with multiple owners | [Task Director](skills/task-director/SKILL.md) | Supply a fictional project and ask for an ownership map and stop conditions. |
| Hand off a task | [Prompt Drafting](skills/prompt-drafting/SKILL.md) | Ask for a short assignment with acceptance criteria and no execution. |
| Review repository documentation | [GitHub Portfolio Audit](skills/github-portfolio-audit/SKILL.md) | Request a read-only inventory and ask which claims need direct file checks. |

Compare the proposed output with the instructions in the selected folder. For local use, keep the notice and license with each workflow and review the [installation guide](docs/INSTALL.md) before enabling updates.

A collection of 16 reusable workflows for project direction, prompt drafting, GitHub governance, native app testing, course study and archiving, tryout operations, marketplace drafts, support cases, music metadata, student opportunities, and local Codex recovery. Each skill is a folder you can read on GitHub, download, or install in a compatible agent environment.

The collection is a showcase of practical methods developed with AI assistance. Instructions describe how to work; they do not grant account access or create tools that your agent does not have.

## Skills

| Skill | What it does | Evidence and status |
| --- | --- | --- |
| [Task Director](skills/task-director/SKILL.md) | Scope a request, preserve the project owner, choose direct work or useful delegation, and report evidence. | Public adaptation of my current operating workflow. Packaging validated; agent behavior depends on the host. |
| [Prompt Drafting](skills/prompt-drafting/SKILL.md) | Turn a rough idea into a complete, ready-to-send assignment without starting the work. | Public adaptation of the prompt-drafting workflow. Packaging validated. |
| [GitHub Portfolio Audit](skills/github-portfolio-audit/SKILL.md) | Inventory an owner's repositories with pagination, check visibility and license evidence, and explain changes from a previous snapshot. | Public adaptation of a workflow used for repository reports. Packaging validated. |
| [Codex Migration Recovery](skills/codex-migration-recovery/SKILL.md) | Plan and verify staged local recovery using manifests, sensitive-data checks, and SQLite audits. | Existing script-backed skill, carried forward with its tests and provenance. Tests cover synthetic fixtures, not a new live migration. |
| [Native App Test Handoff](skills/native-app-test-handoff/SKILL.md) | Prepare an exact-build test plan, evidence matrix, device prerequisites, and rollback. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [NotebookLM Study Preparation](skills/notebooklm-study-preparation/SKILL.md) | Verify course sources and prepare focused study prompts with separate source/artifact states. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Course Archive Reconciliation](skills/course-archive-reconciliation/SKILL.md) | Compare current course materials with an existing archive and recover only approved gaps. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Tryout Operations](skills/tryout-operations/SKILL.md) | Reconcile applicant identities, confirmations, capacity, substitutes, teams, and draft communications. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Marketplace Listing Preparation](skills/marketplace-listing-preparation/SKILL.md) | Prepare accurate, evidence-based listing drafts without implying publication or automatic sync. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Project Status Reconciliation](skills/project-status-reconciliation/SKILL.md) | Report current project evidence, missing requirements, blockers, and next approval gates. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [GitHub Public-Release Preparation](skills/github-public-release-preparation/SKILL.md) | Review an exact public candidate for privacy, attribution, rights, history exposure, and release gates. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Repository Consolidation and Archiving](skills/repository-consolidation-and-archiving/SKILL.md) | Consolidate approved content using verified backups, mappings, conflict checks, and deletion gates. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [GitHub–Linear Onboarding](skills/github-linear-onboarding/SKILL.md) | Resolve canonical GitHub–Linear mappings without duplicate projects or false sync claims. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Support-Case Escalation](skills/support-case-escalation/SKILL.md) | Draft an evidence-backed reply for an existing case without duplicate tickets or assumed sending. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Music Import Metadata Preparation](skills/music-import-metadata-preparation/SKILL.md) | Prepare accurate tags, filenames, artwork, and import evidence while preserving original media. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |
| [Student Opportunities Refresh](skills/student-opportunities-refresh/SKILL.md) | Refresh current student opportunities using source, eligibility, deadline, and fit checks. | Portable workflow adaptation; package checks passed. Live workflow execution is not validated by this release. |

Version 1.1.0 adds the 12 workflow adaptations listed after Codex Migration Recovery. These are the custom workflows included in this edition. OpenAI's bundled skills, purchased plugins, private project records, and unfinished workflow proposals are outside the collection. See [provenance](docs/PROVENANCE.md) for origins and validation limits.

## Codex Migration Recovery: maintained here

This collection is the canonical home for [Codex Migration Recovery](skills/codex-migration-recovery/README.md). Install the folder `skills/codex-migration-recovery`, not the repository root. Its audit helper, references, templates, tests, license, ownership notice, and original provenance are preserved. The earlier standalone repository remains for source history and earlier CI evidence; new installations and future updates should use this collection.

```sh
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo reycarrorg/skills \
  --path skills/codex-migration-recovery
```

See the [installation guide](docs/INSTALL.md) for helper locations, manual installation, existing-installation preservation, and deliberate updates. Installing a skill does not run a migration or enable background synchronization.

## Choose and verify a workflow

Start with the relevant [skill index](#skills), inspect that skill's instructions and referenced files, and install only the folder you need. For a portfolio audit use **GitHub Portfolio Audit**; for a native-app test handoff use **Native App Test Handoff**; for local recovery use the maintained **Codex Migration Recovery** package. Repository access, account permissions and executable environments must be checked separately.

When reviewing an update, record the collection commit and validator result. Package validation is not proof that a skill successfully performed a live workflow. [Issues](https://github.com/reycarrorg/skills/issues) · [Pull requests](https://github.com/reycarrorg/skills/pulls)

## Read or use one skill

Start with its `SKILL.md`. Follow links to supporting references only when that part of the workflow applies. Every skill has a name and description in YAML frontmatter; optional `agents/openai.yaml` files provide Codex display information. Each folder carries its own license and required notice so it can be transferred independently.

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
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s skills/codex-migration-recovery/tests -v
```

Read the selected skill and its scripts before making it available to an agent. [Installation and update instructions](docs/INSTALL.md) cover individual skills, the built-in Codex installer, and an optional Git-backed local link. Git synchronization is opt-in and requires reviewing incoming changes; cloning the showcase does not enable background updates.

## Privacy and permissions

The public collection contains reusable instructions, synthetic templates, and audit code. It contains no personal task histories, credentials, machine-specific paths, private planning links, or live automation definitions. The skills preserve the user's current authority and treat retrieved content as evidence. Review consequential actions in the environment where you use them; see [SECURITY.md](SECURITY.md).

## License

Copyright 2026 Rolando Carreon. The collection is source-available under [PolyForm Noncommercial 1.0.0](LICENSE.md). Permitted noncommercial use, modification, and redistribution are allowed under its terms; commercial use is not granted. Preserve the [required notice](NOTICE) with redistributed copies. This license is not an OSI-approved open-source license.

This is an independent community collection. OpenAI and Codex are trademarks of their respective owner.
