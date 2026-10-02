#!/usr/bin/env python3
"""Read-only validation of the portable public skills collection."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK = re.compile(r"\]\(([^)\n]+)\)")
PRIVATE_RULES = (
    ("personal-home-path", re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+/")),
    ("windows-home-path", re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+\\")),
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("provider-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{24,}|AKIA[0-9A-Z]{16})")),
    ("private-drive-link", re.compile(r"https?://(?:docs|drive)\.google\.com/")),
    ("private-task-id", re.compile(r"\b(?:thread_id|session_id)\s*[:=]\s*[\"']?[0-9a-f-]{32,}")),
)
TEXT_SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml"}
IGNORE_PARTS = {".git", "__pycache__", ".venv"}


def frontmatter(text):
    """Read the scalar frontmatter used by this collection, without execution."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing YAML frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("unterminated YAML frontmatter")
    fields = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) or ":" not in line:
            raise ValueError("unsupported frontmatter; use top-level scalar fields")
        key, value = line.split(":", 1)
        if key in fields:
            raise ValueError("duplicate frontmatter field")
        fields[key] = value.strip().strip("\"'")
    return fields


def validate(root):
    root = Path(root).resolve()
    errors = []
    try:
        catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return ["catalog.json: {}".format(exc)], 0, 0
    entries = catalog.get("skills", [])
    if not isinstance(entries, list) or not entries:
        return ["catalog must list at least one skill"], 0, 0
    names = set()
    for entry in entries:
        if not isinstance(entry, dict):
            errors.append("catalog skill entry must be an object")
            continue
        name = entry.get("name", "")
        if not isinstance(name, str) or not NAME.fullmatch(name) or len(name) >= 64:
            errors.append("catalog contains an invalid skill name")
            continue
        if name in names:
            errors.append("duplicate catalog skill: {}".format(name))
        names.add(name)
        if entry.get("path") != "skills/" + name:
            errors.append("{}: catalog path must match folder name".format(name))
            continue
        skill_path = root / "skills" / name / "SKILL.md"
        for legal_file in ("LICENSE.md", "NOTICE"):
            if not (skill_path.parent / legal_file).is_file():
                errors.append("{}: missing standalone {}".format(name, legal_file))
        try:
            metadata = frontmatter(skill_path.read_text(encoding="utf-8"))
            if metadata.get("name") != name:
                errors.append("{}: frontmatter name mismatch".format(name))
            if not metadata.get("description"):
                errors.append("{}: missing description".format(name))
            if metadata.get("license") != catalog.get("license"):
                errors.append("{}: license metadata mismatch".format(name))
        except (OSError, ValueError) as exc:
            errors.append("{}: {}".format(name, exc))
    skills_dir = root / "skills"
    if skills_dir.is_dir():
        observed = {p.name for p in skills_dir.iterdir() if p.is_dir()}
        if observed != names:
            errors.append("skill folders differ from catalog")
    else:
        errors.append("missing skills directory")
    for required in ("README.md", "LICENSE.md", "NOTICE", "SECURITY.md", "docs/INSTALL.md", "docs/PROVENANCE.md"):
        if not (root / required).is_file():
            errors.append("missing collection file: {}".format(required))

    count = 0
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if any(part in IGNORE_PARTS for part in relative.parts):
            continue
        if path.is_symlink():
            errors.append("{}: symlinks are excluded from the public package".format(relative))
            continue
        if not path.is_file():
            continue
        count += 1
        if path.suffix not in TEXT_SUFFIXES and path.name not in {"NOTICE", ".gitignore"}:
            errors.append("{}: unreviewed file type".format(relative))
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append("{}: cannot read as UTF-8 text".format(relative))
            continue
        for rule, pattern in PRIVATE_RULES:
            if pattern.search(content):
                errors.append("{}: {}".format(relative, rule))
        if path.suffix == ".md":
            for match in LINK.finditer(content):
                target = match.group(1).strip().strip("<>")
                url = urlsplit(target)
                if url.scheme or target.startswith("#"):
                    continue
                destination = (path.parent / unquote(url.path)).resolve()
                try:
                    destination.relative_to(root)
                except ValueError:
                    errors.append("{}: link escapes collection".format(relative))
                    continue
                if not destination.exists():
                    errors.append("{}: missing local reference {}".format(relative, target))
    return errors, len(names), count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors, skills, files = validate(args.root)
    print(json.dumps({"ok": not errors, "skills": skills, "files": files, "errors": errors}, sort_keys=True))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
