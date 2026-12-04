# Installation

## Requirements

- Python 3.9 or newer;
- an Agent host that loads skills from `~/.agents/skills`;
- Paseo available when the Skill is used.

The repository does not contain provider credentials or user-specific configuration.

## Global install

```bash
python scripts/install.py --source .
python scripts/verify.py --target ~/.agents/skills
```

The default destination is `~/.agents/skills/paseo-rapid-agent-team`.

## Custom destination

```bash
python scripts/install.py --source . --target /path/to/skills
python scripts/verify.py --target /path/to/skills
```

The target is the skills root, not the final skill directory.

## Upgrade and uninstall

Use `--force` to replace an existing installation. The installer backs up the existing managed directory before copying the new files.

```bash
python scripts/install.py --source . --force
python scripts/verify.py --target ~/.agents/skills
python scripts/uninstall.py --target ~/.agents/skills
```

Restart the Agent host if it loads skills only at startup.

## Development checks

```bash
python -m unittest discover -v
python scripts/verify.py --source .
```
