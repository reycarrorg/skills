# Codex Migration Recovery

The maintained home of this skill is [reycarrorg/skills](https://github.com/reycarrorg/skills), in `skills/codex-migration-recovery`. Install this folder—not the collection's repository root.

A reusable workflow for capturing, transferring, restoring, and verifying local Codex tasks, project files, sidebar organization, and recovery records across computers. The package contains reusable instructions, audit code, synthetic templates, tests, license terms, and historical provenance—not personal recovery data.

## What it covers

- Immutable baselines and separately dated additive deltas
- Credential and sensitive-data exclusions
- Provider placeholders, Git worktrees, and source provenance
- Portable SHA-256 manifests and sidecar-free SQLite verification
- Destination-first staging, rollback, offline cutover, and post-reopen readback
- Paused automation restoration and explicit source/destination/writer-status gates

It is not a ChatGPT account export, credential-transfer utility, universal database importer, downloader, or automatic cloud-sync service. Installing it does not start a migration or resume restored work.

Read [SKILL.md](SKILL.md), the [runbook](references/runbook.md), and the [evidence model](references/evidence-model.md) for the workflow.

## Install with Codex's built-in skill installer

If your installation includes the bundled installer:

```sh
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo reycarrorg/skills \
  --path skills/codex-migration-recovery \
  --name codex-migration-recovery
```

The helper's location and destination depend on your Codex version and configuration. Use its `--help` or the [collection installation guide](https://github.com/reycarrorg/skills/blob/main/docs/INSTALL.md) for your environment. Do not overwrite an existing destination; compare versions and preserve local changes first.

## Install manually with Git

Keep the collection clone outside your agent's skill-discovery folder:

```sh
git clone https://github.com/reycarrorg/skills.git reycarrorg-skills
cd reycarrorg-skills
git rev-parse HEAD
python3 scripts/validate_collection.py
python3 -m unittest discover -s skills/codex-migration-recovery/tests -v
```

Copy the complete `skills/codex-migration-recovery` folder into your agent's documented skills directory. Preserve its folder name, relative paths, license, and notice. The [installation guide](https://github.com/reycarrorg/skills/blob/main/docs/INSTALL.md) also describes an optional Git-backed link and deliberate fast-forward-only updates; no background synchronization is enabled.

## Prompt an agent to install it

```text
Install the codex-migration-recovery skill from reycarrorg/skills,
using the folder skills/codex-migration-recovery—not the repository root.
Inspect its files, license, and current commit; run the collection validator
and recovery-helper tests. Preserve any existing installation and local changes.
Report the installed path, source commit, checks, and anything not verified.
Installation must not run a migration, restore live state, or resume automations.
```

## Use and test

For a read-only starting point:

```text
$codex-migration-recovery audit this authorized migration package and report
verified, blocked, excluded, and unknown results. Do not restore or modify live state.
```

From this skill folder:

```sh
python3 scripts/recovery_audit.py --help
python3 -m unittest discover -s tests -v
```

The audit helper uses only Python's standard library. It scans likely sensitive paths, creates and verifies portable hash manifests, and checks immutable SQLite copies. It does not upload recovery data or import live Codex state. Manifests must be written outside the tree being sealed.

The collection's [validation workflow](https://github.com/reycarrorg/skills/blob/main/.github/workflows/validate.yml) checks all skill packages and runs this helper's synthetic-fixture tests. Passing tests establish those behaviors, not a new live migration or compatibility with every future client schema.

## Design and test provenance

The original package was designed and tested on September 11, 2026. Recorded authoring context:

| Field | Historical value |
| --- | --- |
| Application | Codex Desktop `26.908.40401`, build `8837` |
| CLI observations | Session start `0.154.0-alpha.6.1`; final bundled readback `0.154.0-alpha.6.2` |
| Model request | `gpt-5.6-sol` |
| Reasoning request | `xhigh` |
| Local validation | Unit/policy tests, sensitive-material scan, hash-manifest round trip, and license comparison |
| Environment | macOS 27.0 build `26A428`, Apple silicon; Python 3.9.6 and bundled Python 3.12.14 |

These are historical request and test records, not current model requirements or independent backend attestation. The machine-readable [PROVENANCE.json](PROVENANCE.json) is retained unchanged. Collection packaging and later validation are documented in [collection provenance](https://github.com/reycarrorg/skills/blob/main/docs/PROVENANCE.md).

## Earlier standalone repository

[reycarrorg/codex-migration-recovery](https://github.com/reycarrorg/codex-migration-recovery) retains the original history and earlier CI evidence. Its README points here; use the collection for installation and future updates.

## License

Copyright 2026 Rolando Carreon. Source-available under [PolyForm Noncommercial 1.0.0](LICENSE.md), with the [required ownership notice](NOTICE) preserved. Permitted noncommercial use, modification, and redistribution are allowed under its terms; commercial use is not granted. This is not an OSI-approved open-source license.
