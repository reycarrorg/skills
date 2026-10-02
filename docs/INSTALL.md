# Install and update selected skills

Review the repository and record the commit before installation. A skill is instructions plus supporting files. Installation does not create missing connectors, account access, subagents, or schedules.

## Codex skill installer

If your environment includes `$skill-installer`, ask it to install an individual directory:

```text
Use $skill-installer to install skills/prompt-drafting from
reycarrorg/skills after reviewing the folder and its supporting files.
Preserve any existing installation and report the installed commit.
```

The bundled helper can also install a selected folder:

```sh
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo reycarrorg/skills \
  --path skills/prompt-drafting
```

The helper's location and destination depend on your installed Codex version. Use `--help` and `--dest` if needed. It refuses to overwrite an existing destination. Current local discovery locations are documented by [OpenAI](https://learn.chatgpt.com/docs/build-skills); existing installations may also use the legacy `.codex/skills` directory.

## Manual installation

Clone into a neutral review directory, inspect the selected folder, and copy that complete folder into your agent's documented skill location. Preserve the folder name and all relative paths. Do not overwrite an existing skill with local changes; compare versions and retain a recoverable copy first.

For a current Codex user installation, this example installs one reviewed skill using a local link. Run it from the reviewed clone:

```sh
mkdir -p ~/.agents/skills
test ! -e ~/.agents/skills/prompt-drafting && \
  test ! -L ~/.agents/skills/prompt-drafting && \
  ln -s "$PWD/skills/prompt-drafting" ~/.agents/skills/prompt-drafting
```

A link points to the clone's actual location. If the clone moves, update the link. Use a copy instead if the target agent does not support symlinks. The repository itself contains no symlinks.

## Review incoming updates

Git can keep the review clone current. From that clone:

```sh
git status --short
git fetch origin
git diff HEAD..origin/main -- skills/ scripts/ docs/ LICENSE.md NOTICE SECURITY.md
```

Inspect all relevant changes, including new scripts. When the working tree is clean and the changes are acceptable:

```sh
git merge --ff-only origin/main
python3 scripts/validate_collection.py
python3 -m unittest discover -s skills/codex-migration-recovery/tests -v
git rev-parse HEAD
```

Linked installations now read the updated clone; copied installations need a deliberate copy/update after comparison. Use a pinned checkout when you want a fixed revision. This workflow does not schedule updates or execute the skills. Product-specific discovery and reload behavior may vary.

## Other agent environments

The four `SKILL.md` entrypoints use the open folder-based skill format. Use your product's documented import location and invocation syntax. Codex metadata is optional for other hosts. Workflows requiring repository APIs, browser access, or local files remain limited by the host's actual tools and the user's authorization.
