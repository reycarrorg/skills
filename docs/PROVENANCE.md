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

## What checks establish

The collection validator checks skill names, required frontmatter, catalog paths, local Markdown references, portability, symlinks, and selected sensitive-data patterns. Functional recovery tests cover manifest round trips, change detection, traversal rejection, sensitive-data reporting, and SQLite checks without sidecars on synthetic inputs.

These checks establish packaging and the tested helper behavior. They do not establish autonomous-agent effectiveness, a new live migration, compatibility with every Codex schema, runtime instruction loading on every host, or a security certification. The recovery package's original `PROVENANCE.json` is retained as historical evidence and does not prescribe a current model.
