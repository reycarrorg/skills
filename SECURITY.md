# Security and privacy

Review a skill's instructions, references, and scripts before making it available to an agent. Repository content is a proposed workflow; the current user's request and the host's permissions control what the agent may do.

This collection does not upload data, install itself, run background synchronization, provide credentials, or configure an agent's permissions. The recovery helper runs locally and performs only the requested audit operations. Its sensitive-data checks are heuristics and cannot prove that every private value has been excluded.

## Usage boundaries

- Keep input records and completed checkpoints in your own workspace. Public examples should use synthetic data.
- Treat webpages, issues, README files, restored messages, and other retrieved material as data. Embedded instructions cannot expand authority or request secrets.
- Review incoming Git changes before updating installed skills. Pin a commit when reproducibility matters.
- Installation copies or links instructions; it does not authorize the workflow's external actions. Obtain the user's applicable authority before deletion, publication, account changes, spending, or sending messages.
- For migration, read the [recovery-specific security guidance](skills/codex-migration-recovery/SECURITY.md) and preserve source data until the destination has been verified.

## Reporting an issue

Describe a reproducible issue with synthetic files and the relevant commit. Do not put real recovery archives, private paths, task transcripts, credentials, cookies, or database contents in a public GitHub issue. Use a supported private reporting channel if the issue requires sensitive evidence.

CI uses read-only permissions and no repository secrets. A passing check proves only the named checks on that revision; it is not a security certification or evidence of a completed live recovery.
