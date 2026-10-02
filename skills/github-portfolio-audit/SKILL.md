---
name: github-portfolio-audit
description: Produce a read-only inventory of an owner's GitHub repositories with complete pagination, visibility, archive status, license-file evidence, and changes from a prior snapshot. Use for portfolio status and licensing reports.
license: PolyForm-Noncommercial-1.0.0
---

# GitHub Portfolio Audit

Give the user a current repository report with traceable sources. This skill's default workflow is read-only; a report request does not authorize repository changes.

## Establish the inventory

Resolve the intended owner and actual authenticated account. Use a structured GitHub connector or existing CLI when available. Request every owned repository, including private repositories accessible to that account, and follow pagination to its terminal page. Exclude merely collaborated-on repositories from an owner inventory.

Record page completion, unique repository count, and access limits. A public listing cannot prove there are no private repositories. Reconcile duplicate IDs or names instead of silently dropping results.

## Inspect each repository

Read the canonical URL, current visibility, archived flag, default branch, and GitHub-detected license key/SPDX identifier. Inspect the default-branch root for `LICENSE`, `LICENCE`, `COPYING`, or equivalents, including extension and capitalization variants.

Read the actual license file and relevant README licensing claims. Report its title, material permission limits, and any scope qualification. Preserve third-party attribution and distinguish a project license from a dependency's license.

- A recognized SPDX label and matching file can be reported as such.
- `Other` or `NOASSERTION` is a detection limit, not proof that no license exists.
- No detected license plus no root license file is a confirmed root-license absence; check README claims before calling the repository unlicensed in every sense.
- An inaccessible root or failed read remains unverified. Public visibility alone is not a reuse license.
- Standard GPL text may not resolve “only” versus “or later”; compare README and package metadata where that distinction matters.

## Compare prior state

If the user requests an update, identify the previous verified snapshot or actual last assignment. Recheck its material claims, especially empty-versus-populated repositories and published commits.

List additions, visibility changes, and names missing from the current owner inventory. An authenticated 404 at an old URL establishes that the repository is not accessible there; do not infer deletion rather than transfer, rename, or permission changes without further evidence.

## Report

Provide an as-of timestamp and timezone, every repository name/link, visibility, archived status when relevant, detected license, actual root-file result, and mismatches with README claims. Total by visibility and file-based license category. Name inaccessible or unverified cases separately.

Lead with the changes that matter and keep actionable gaps concise. Cite direct repository/file/commit links. If local state was checked, distinguish it from GitHub readback and avoid exposing private paths in public artifacts. No changes, pushes, merges, settings updates, or billing actions are part of this audit.
