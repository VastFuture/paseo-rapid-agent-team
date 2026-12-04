#!/usr/bin/env python3
"""Remove an installed Paseo Rapid Agent Team skill."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

MANIFEST_NAME = ".paseo-rapid-agent-team.manifest.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path("~/.agents/skills").expanduser())
    args = parser.parse_args()
    skill_dir = args.target.expanduser().resolve() / "paseo-rapid-agent-team"
    manifest_path = skill_dir / MANIFEST_NAME
    if not skill_dir.exists():
        print(f"not installed: {skill_dir}")
        return 0
    if not manifest_path.is_file():
        print(f"refusing to remove unowned directory: {skill_dir}", file=sys.stderr)
        return 2
    try:
        manifest = json.loads(manifest_path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid manifest: {exc}", file=sys.stderr)
        return 2
    if manifest.get("skill") != "paseo-rapid-agent-team":
        print("refusing to remove a directory with a different owner", file=sys.stderr)
        return 2
    shutil.rmtree(skill_dir)
    print(f"uninstalled: {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
