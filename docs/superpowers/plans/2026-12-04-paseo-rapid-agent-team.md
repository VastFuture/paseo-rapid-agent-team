# Paseo Rapid Agent Team Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver an installable global Agent Skill that orchestrates software-development agents through Paseo with explicit risk tiers, task contracts, and verification gates.

**Architecture:** Keep the runtime thin. `SKILL.md` is the human/Agent-facing protocol; `team.config.json` is the machine-readable contract; Python scripts only install, verify, and uninstall managed files. There is no second daemon, database, or API.

**Tech Stack:** Markdown, JSON, Python 3 standard library, `unittest`.

---

### Task 1: Define the machine-readable team contract

**Files:**
- Create: `team.config.json`
- Test: `tests/test_contract.py`

- [ ] **Step 1: Write the failing contract test**

Create tests that load `team.config.json`, assert the five unique roles, the three execution tiers, task-contract fields, safety rules, and absence of absolute local paths or credential-like values.

- [ ] **Step 2: Run the focused test**

Run: `python -m unittest tests.test_contract -v`
Expected: FAIL because `team.config.json` and the test package do not exist yet.

- [ ] **Step 3: Write the minimal configuration**

Define schema version, skill name, install path, tier limits, role permissions, required delegation fields, safety rules, retry budget, and Paseo capabilities. Keep provider/model values as placeholders users can override; never include credentials.

- [ ] **Step 4: Run the focused test**

Run: `python -m unittest tests.test_contract -v`
Expected: PASS for the configuration assertions that now exist.

- [ ] **Step 5: Commit**

```bash
git add team.config.json tests/test_contract.py
git commit -m "feat: define Paseo team contract"
```

### Task 2: Write the executable Agent Skill protocol

**Files:**
- Create: `SKILL.md`
- Modify: `README.md`
- Modify: `docs/ARCHITECTURE.md`
- Modify: `docs/INSTALL.md`

- [ ] **Step 1: Write the Skill contract sections**

Add frontmatter and concise instructions covering: activation scope, first-response tier sync, Fast/Standard/Strict routing, read-only scout phase, non-overlapping ownership, Paseo workspace/agent calls, delegation contract, review policy, failure budget, cleanup, and final report format.

- [ ] **Step 2: Document installation and architecture**

Describe the global install target, managed-file boundary, Paseo prerequisite, runtime flow, and explicitly excluded features. Include a copyable install/verify/uninstall sequence.

- [ ] **Step 3: Run static checks**

Run: `python scripts/verify.py --source .`
Expected: this command is not available until Task 3; use `python -m json.tool team.config.json` and grep checks for required Skill headings until then.

- [ ] **Step 4: Commit**

```bash
git add SKILL.md README.md docs/ARCHITECTURE.md docs/INSTALL.md
git commit -m "feat: add Paseo rapid team skill protocol"
```

### Task 3: Implement safe installation, verification, and uninstall

**Files:**
- Create: `scripts/install.py`
- Create: `scripts/verify.py`
- Create: `scripts/uninstall.py`
- Create: `tests/test_scripts.py`

- [ ] **Step 1: Write failing script tests**

Use temporary directories and subprocesses to verify install copies only managed files into `<target>/paseo-rapid-agent-team`, creates a manifest, refuses missing source files, verifies the installed tree, and uninstall removes only the managed tree.

- [ ] **Step 2: Run focused tests**

Run: `python -m unittest tests.test_scripts -v`
Expected: FAIL because scripts are not implemented.

- [ ] **Step 3: Implement the installer**

Use only Python standard library. Accept `--source`, `--target`, and `--force`; default target to `~/.agents/skills`. Copy the allowlisted files, back up an existing managed tree to a timestamped sibling when `--force` is supplied, and write `.paseo-rapid-agent-team.manifest.json` inside the installed skill directory.

- [ ] **Step 4: Implement verifier and uninstaller**

Verifier checks JSON, required headings, exact managed files, manifest integrity, and no credential markers. Uninstaller requires the manifest and deletes only the installed skill directory; without a manifest it exits with an actionable error.

- [ ] **Step 5: Run focused tests**

Run: `python -m unittest tests.test_scripts -v`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add scripts tests/test_scripts.py
git commit -m "feat: add safe skill lifecycle scripts"
```

### Task 4: Complete repository verification and publish

**Files:**
- Modify: `tests/test_contract.py`
- Modify: `README.md`

- [ ] **Step 1: Add end-to-end repository checks**

Check the source tree through the verifier, run the complete unittest suite, and assert the documented commands match the actual script flags.

- [ ] **Step 2: Run all verification**

```bash
python -m unittest discover -v
auto_result=0
python scripts/verify.py --source . || auto_result=$?
test "$auto_result" -eq 0
```

Expected: all tests pass and verifier exits 0.

- [ ] **Step 3: Inspect for placeholders and secrets**

```bash
grep -RInE 'TBD|test\.skip|ghp_|sk-[A-Za-z0-9]' SKILL.md README.md docs/ARCHITECTURE.md docs/INSTALL.md team.config.json
```

Expected: no implementation placeholders or credential material. Documentation may mention `.env` only in the security rule.

- [ ] **Step 4: Commit and push**

```bash
git add .
git commit -m "feat: ship Paseo rapid agent team skill"
git push origin HEAD:main
```

- [ ] **Step 5: Verify the public repository**

Use `gh repo view VastFuture/paseo-rapid-agent-team` and inspect the remote tree. Report the commit, verification commands, and any runtime limitation that requires an actual Paseo-hosted Agent run.
