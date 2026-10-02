# Codex Migration Recovery

The existing recovery skill is included here as a portable folder. Read [SKILL.md](SKILL.md), the [runbook](references/runbook.md), and [security guidance](SECURITY.md) before using it for an authorized migration.

The Python audit helper uses only the standard library. Its functions cover sensitive-data heuristics, portable hash manifests, manifest verification, and immutable SQLite checks. It does not import live Codex state or upload recovery data.

From this folder, run the functional tests:

```sh
python3 -m unittest discover -s tests -v
```

The [collection installation guide](https://github.com/reycarrorg/skills/blob/main/docs/INSTALL.md) explains how to install this folder. The original [provenance record](PROVENANCE.json) is historical evidence. It does not establish a new live migration or compatibility with future database schemas.

The [license](LICENSE.md) and [required ownership notice](NOTICE) retain PolyForm Noncommercial 1.0.0 terms.
