# Origins and validation

Prepared October 2, 2026, as a consolidated public collection of custom workflows developed by Rolando Carreon with AI assistance.

| Skill | Source | Changes for this collection |
| --- | --- | --- |
| `task-director` | Current adopted Director operating policy, version `director-v2.1` | Generalized the workflow into a skill; removed private project IDs, paths, device details, account records, historical pauses, and fixed model-routing assumptions. |
| `prompt-drafting` | Existing prompt-drafting workflow and user corrections | Packaged its drafting behavior, scope preservation, destination handling, and evidence requirements into a portable skill. Examples are synthetic. |
| `github-portfolio-audit` | Repository inventory and licensing-report workflow used in GitHub Director | Packaged pagination, root-license checks, evidence links, and unknown-state handling. No account inventory is bundled. |
| `codex-migration-recovery` | [Existing recovery repository](https://github.com/reycarrorg/codex-migration-recovery), commit `fecc7effd2fa6a99715bda621a228cfdfcfda9db` | Carried forward the script, functional tests, runbook, evidence model, templates, license, ownership notice, and historical provenance. Added a short collection README; the audit code is unchanged. |

The first three folders are new public skill adaptations of existing workflows. They were not discovered as previously installed custom skill packages on the publication host. This collection does not claim to contain every skill on another device or cloud account.

`agent-command-center` is superseded by the current task-direction workflow. Its earlier MIT grants remain historical grants; publishing a new collection does not revoke them. The recovery skill retains its existing PolyForm Noncommercial terms. Bundled vendor skills and installed third-party plugins have not been copied or relicensed.

## Version 1.1.0 workflow expansion

Twelve additional skills were authorized and prepared on October 2, 2026. These are original portable adaptations of established workflows, not copies of private task records or vendor skill instructions.

| Skill | Workflow source and retained behavior |
| --- | --- |
| native-app-test-handoff | Native app test and release-evidence workflow. |
| notebooklm-study-preparation | Course archive and source-grounded study workflow. |
| course-archive-reconciliation | Course material inventory and additive reconciliation workflow. |
| tryout-operations | Tryout planning and correspondence reconciliation workflow. |
| marketplace-listing-preparation | Marketplace drafting and item-verification workflow. |
| project-status-reconciliation | Project checkpoint and evidence reconciliation workflow. |
| github-public-release-preparation | Public-release privacy, provenance, and evidence workflow. |
| repository-consolidation-and-archiving | Repository consolidation and recoverable archiving workflow. |
| github-linear-onboarding | GitHub–Linear source-of-truth and onboarding workflow. |
| support-case-escalation | Existing-case support diagnosis and escalation workflow. |
| music-import-metadata-preparation | Tracker-based metadata preparation and library readback workflow. |
| student-opportunities-refresh | Student opportunity research and quality-gated refresh workflow. |

Private applicants, correspondence, account inventories, source identifiers, machine paths, case numbers, and operational schedules are not bundled. Tryout Operations is intentionally sport-agnostic. Runtime models, reasoning levels, available tools, and permissions depend on the host; historical configurations do not prescribe the settings for future use.

The new skills preserve workflow-specific evidence distinctions and approval gates. They do not run the underlying tasks during packaging, install integrations, grant account access, create schedules, or publish application builds. Read their descriptions before enabling them; selecting a skill does not expand user authorization.

## What checks establish

The collection validator checks skill names, required frontmatter, catalog paths, local Markdown references, portability, symlinks, and selected sensitive-data patterns. Functional recovery tests cover manifest round trips, change detection, traversal rejection, sensitive-data reporting, and SQLite checks without sidecars on synthetic inputs.

The expansion also receives a manual instruction review for workflow coverage, permission boundaries, state distinctions, and private-data minimization. Such author review is not an independent live-agent evaluation. The system skill creator's separate YAML validator requires PyYAML, which was unavailable on the authoring host. The collection's dependency-free scalar-format checks were used, and the installed Ruby YAML parser independently checked all 16 entrypoints and UI metadata, invocation names, and identical license/notice contents.

These checks establish packaging and the tested helper behavior. They do not establish autonomous-agent effectiveness, a new live migration, compatibility with every Codex schema, runtime instruction loading on every host, authenticated account workflows, native app runtime or device testing, or a security certification. The recovery package's original `PROVENANCE.json` is retained as historical evidence and does not prescribe a current model.

## Canonical recovery distribution — October 5, 2026

The maintained distribution of Codex Migration Recovery is now `reycarrorg/skills`, folder `skills/codex-migration-recovery`. The standalone repository's README directs installations and future updates here; its original history and prior CI records remain available.

Before this documentation change, comparison with standalone commit `fecc7effd2fa6a99715bda621a228cfdfcfda9db` confirmed that the packaged instructions, audit helper, references, templates, functional tests, security guidance, license, notice, and machine-readable provenance already matched. No recovery code or live migration was changed. Repository-level CI and standalone README-policy tests stay with the legacy repository; the collection has its own package validator and shared CI workflow.

The collection and skill READMEs now document the canonical path, preserved provenance, and current installation methods without the earlier prompt-flow disclaimer. Operational instructions, authorization boundaries, security guidance, licenses, and attribution are unchanged.
