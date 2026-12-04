#!/usr/bin/env python3
"""Install the Paseo Rapid Agent Team skill."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

MANAGED_FILES = (
    "SKILL.md",
    "team.config.json",
    "README.md",
    "docs/ARCHITECTURE.md",
    "docs/INSTALL.md",
)
MANIFEST_NAME = ".paseo-rapid-agent-team.manifest.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path.cwd())
    parser.add_argument("--target", type=Path, default=Path("~/.agents/skills").expanduser())
    parser.add_argument("--force", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = args.source.resolve()
    skill_dir = args.target.expanduser().resolve() / "paseo-rapid-agent-team"
    missing = [name for name in MANAGED_FILES if not (source / name).is_file()]
    if missing:
        print(f"source is missing managed files: {', '.join(missing)}", file=sys.stderr)
        return 2
    if skill_dir.exists():
        if not args.force:
            print(f"installation exists; use --force to replace: {skill_dir}", file=sys.stderr)
            return 2
        backup = skill_dir.with_name(
            f"{skill_dir.name}.backup-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}"
        )
        shutil.move(str(skill_dir), str(backup))
        print(f"backup: {backup}")
    skill_dir.mkdir(parents=True)
    for name in MANAGED_FILES:
        destination = skill_dir / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / name, destination)
    manifest = {
        "schema_version": 1,
        "skill": "paseo-rapid-agent-team",
        "files": {name: digest(skill_dir / name) for name in MANAGED_FILES},
    }
    (skill_dir / MANIFEST_NAME).write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"installed: {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
