# Paseo Rapid Agent Team

A Paseo-based multi-agent software development team skill.

> Status: first implementation.

This project uses Paseo as the execution layer and keeps the team protocol in an installable Agent Skill. It supports adaptive Fast, Standard, and Strict development workflows without introducing a second daemon or task database.

See [the design document](docs/superpowers/specs/2026-12-04-paseo-rapid-agent-team-design.md), [the architecture](docs/ARCHITECTURE.md), and [the installation guide](docs/INSTALL.md).

## Quick start

```bash
python scripts/install.py --source .
python scripts/verify.py --target ~/.agents/skills
```
