---
name: paseo-rapid-agent-team
description: Orchestrate software-development tasks through Paseo using adaptive Fast, Standard, and Strict multi-agent workflows.
---

# Paseo Rapid Agent Team

Use this skill when a software-development task benefits from structured reconnaissance, isolated workspaces, parallel implementation, independent review, or explicit verification.

Paseo is the execution layer. Do not build a second daemon, task database, or agent manager. Use the Paseo tools or CLI already available in the host environment.

## First response

Before doing work, report the tier (`Fast`, `Standard`, or `Strict`), planned roles and agent count, worktree isolation, verification strength, and any irreversible operation or business decision needing the user's choice. Do not pause for approval unless such a choice or missing permission is required.

## Routing

### Fast

Use for low-risk, single-domain changes such as a small bug fix, style change, link, button, or one-file logic change. Use the lead or one matching builder, do not force a team, and run one targeted verification. File count alone does not justify escalation.

### Standard

Use when the change has two genuinely independent write surfaces and parallel work saves time. Use at most two builders, run a read-only scout when boundaries are unclear, give each builder disjoint ownership, use a worktree by default, and have the lead perform final integration verification.

### Strict

Use for authentication, payments, security, data migrations, infrastructure, large refactors, or irreversible changes. Run read-only reconnaissance first, use isolated worktrees, perform staged verification, add `rapid-reviewer` from a different model family, require runnable tests, and do not commit, merge, push, or make irreversible changes without explicit authorization.

Risk outranks file count.

## Roles

- `rapid-lead`: user-facing coordinator, integrator, and final verifier.
- `rapid-scout`: read-only codebase, dependency, risk, and test-entry reconnaissance.
- `rapid-builder`: implementation of one explicitly owned software slice.
- `rapid-ui-builder`: implementation of one explicitly owned Web/UI slice.
- `rapid-reviewer`: read-only independent review of the diff and evidence.

Workers may not create child agents. Reviewers may not modify code. Parallel write ownership must never overlap.

## Delegation contract

Every delegated task must include all six fields:

```text
outcome: the exact result to produce
owns: files, directories, or module boundaries this agent may modify
context: relevant requirements, existing behavior, and dependencies
do_not: forbidden changes and actions
verify: the smallest meaningful check or command
return: changed files, verification evidence, and remaining risks
```

Do not dispatch a parallel task without explicit `owns` and `verify` values.

## Paseo execution

Use Paseo to create isolated workspaces, create agents with precise prompts, send follow-ups to the responsible agent, inspect status/activity for evidence, and archive agents/workspaces after cleanup. When using a remote host, keep `serverId` paired with every `workspaceId` and `agentId`; never mix identifiers from different hosts.

Do not use schedules or heartbeats for a one-time development task. Use them only for explicitly requested recurring checks or timed work.

## Verification gates

Builders run the smallest checks required by their contracts. The lead owns executable final/integrated verification. The reviewer independently checks the diff, contract completion, and evidence. On failure, return it to the responsible slice and rerun only invalidated checks; do not restart the whole team.

Do not claim completion until every task has a state, final integration verification has run, review is complete or its omission is recorded, failures/skips/unverified items are listed, temporary resources are cleaned up, and no unauthorized irreversible action occurred.

## Failure budget

Do not retry missing credentials, `401/403`, permission errors, deterministic configuration errors, or unsupported protocols. Retry transient network/provider failures at most once. The same root cause has a total recovery budget of two attempts across CLI, Paseo, worker, and provider layers.

## Safety and compatibility

- Never read or copy API keys, provider credentials, `.env` files, user configuration, or unredacted logs.
- Workers must not run `git reset`, `git clean`, force push, or delete unowned data.
- Do not commit, merge, push, or change a user's default agent without authorization.
- Preserve existing user-visible behavior outside the requested scope.
- Prefer deletion and upstream fixes over defensive fallback branches.

## Final report

Return the tier and roles used, workspaces and changed files, verification commands and outcomes, reviewer result, failures or skipped checks, cleanup status, and remaining risks or required user decisions.
