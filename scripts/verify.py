#!/usr/bin/env python3
"""Verify a source tree or installed Paseo Rapid Agent Team skill."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MANAGED_FILES = (
    "SKILL.md",
    "team.config.json",
    "README.md",
    "docs/ARCHITECTURE.md",
    "docs/INSTALL.md",
)
MANIFEST_NAME = ".paseo-rapid-agent-team.manifest.json"
REQUIRED_HEADINGS = ("# Paseo Rapid Agent Team", "## Routing", "## Delegation contract", "## Verification gates")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def skill_dir(args: argparse.Namespace) -> Path:
    if args.source is not None:
        return args.source.resolve()
    return args.target.expanduser().resolve() / "paseo-rapid-agent-team"


def fail(message: str) -> int:
    print(f"verify: {message}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source", type=Path)
    group.add_argument("--target", type=Path)
    args = parser.parse_args()
    root = skill_dir(args)
    missing = [name for name in MANAGED_FILES if not (root / name).is_file()]
    if missing:
        return fail(f"missing files: {', '.join(missing)}")
    try:
        config = json.loads((root / "team.config.json").read_text())
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"invalid team.config.json: {exc}")
    if config.get("skill") != "paseo-rapid-agent-team":
        return fail("team.config.json has the wrong skill name")
    skill_text = (root / "SKILL.md").read_text()
    if any(heading not in skill_text for heading in REQUIRED_HEADINGS):
        return fail("SKILL.md is missing a required section")
    combined = "\n".join((root / name).read_text() for name in MANAGED_FILES)
    if re.search(r"(?:ghp_|sk-[A-Za-z0-9]{10,})", combined):
        return fail("credential-like material found")
    if args.target is not None:
        manifest_path = root / MANIFEST_NAME
        if not manifest_path.is_file():
            return fail("installed skill has no manifest")
        try:
            manifest = json.loads(manifest_path.read_text())
        except (OSError, json.JSONDecodeError) as exc:
            return fail(f"invalid manifest: {exc}")
        if manifest.get("files") != {name: digest(root / name) for name in MANAGED_FILES}:
            return fail("manifest hashes do not match installed files")
    print(f"verified: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
