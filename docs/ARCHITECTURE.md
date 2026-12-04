# Architecture

This repository is a protocol package, not a replacement for Paseo.

```text
User request -> Agent Skill -> Paseo daemon/tools -> Scout/Builder/Reviewer agents
```

The Skill owns decisions and contracts. Paseo owns execution and lifecycle. The project under development owns its code and tests.

| Tier | Typical use | Agents | Isolation | Review |
| --- | --- | --- | --- | --- |
| Fast | Small, low-risk, single-domain change | Lead or one builder | Optional | Targeted verification |
| Standard | Independent write surfaces | Up to two builders | Worktree by default | Lead integration verification |
| Strict | Security, data, infrastructure, large refactor | Scout, builders, heterogeneous reviewer | Required | Staged gates and independent review |

Risk determines the tier. File count does not. Every task has `outcome`, `owns`, `context`, `do_not`, `verify`, and `return`. Parallel tasks are valid only when their `owns` sets are disjoint. The lead integrates results and owns final executable verification.

The first version does not provide a daemon, HTTP API, database, web console, automatic push, automatic merge, or general non-development workflow engine.
