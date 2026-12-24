# Verification — 138-agent-support-rebalance

**Feature**: 138-agent-support-rebalance → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**Stage**: implement · T061 scope-closure record (2026-12-24; SC blocks / smoke / Completion Gate readings are completed by T065–T067)

## Scope Closure (FR-020 / SC-011 / C-46)

### 1. Containment declaration

1. **Baseline reference**: feature base commit `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`.
2. **Comparison unit**: repository-root-relative changed paths = `git diff --name-only 9c5b6398f784ecbb6fd8066d29ea4b632d539d79` ∪ `git ls-files --others --exclude-standard` (each path classified once).
3. **Allowed delta set (mechanically derived)**:
   - EAS snapshot `test-evidence/eas-snapshot-2839deb8e.txt` (`member_count: 403`, `list_sha256: a366a9b9e711df2712af68f8560f342307ea54a2f407873bf3ab60834caf31a3`; snapshot members == plan.md § Expected Artifact Set rows, verified equal);
   - spec-subtree evidence class under `.specify/specs/138-agent-support-rebalance/`: `requirements.md`, `checklists/`, `test-evidence/` (including `closure-*`), `notes/`, `checkpoints/`, `journal/`, `analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`, `verification.md`, `coverage-baseline.txt`, `baseline-failed.txt`, `final-failed*.txt`, `review.md`, `code-review.md`;
   - lifecycle target class: `.specify/features.md` (138 row + Total Features count), `.specify/features/138-agent-support-rebalance.md`;
   - stage wrap-up record class: `.specify/session/`, `.specify/feedback/`, `.specify/exec-quant/records/`, `.specify/retention/closeout/` (files newly created by this line);
   - plan EAS declared existing-file update/delete/add class (all members are represented in the EAS snapshot).
4. **Structural invariants** (all checked in T061 scan; details in `test-evidence/closure-containment.txt`):
   - six-key support set has one owner (`AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS` definitions each 1; no second support table);
   - no `.dsh/commands` and no `.dshignore` (tracked files = 0; repo paths absent);
   - shared `.qoder/agents` (39 files) has no `maxTurns` or `color:` lines; manifest 39 entries tool `qodercli`;
   - mirrors not hand-edited: `sync-mirrors.py --check` rc 0 and `regen-command-copies.py --check` rc 0;
   - historical archives unchanged (`.specify/specs/<old>`, `.specify/archive`, `.specify/history`, `.specify/knowledge`, `docs/reference/history` diff vs base excluding this spec subtree = 0);
   - main repo / other worktrees / state spine untouched by pkg5; no push, no branch switch, no worktree create/delete;
   - `requirements.md` `**Input**` payload verbatim: 310 chars / 440 UTF-8 bytes / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`.
5. **Overturn / failure conditions and recompute commands**:
   - failure if the snapshot `member_count`/`list_sha256` verification fails, plan EAS rows != snapshot members, the Input window extraction fails or its length/hash/byte comparison fails, any changed path falls outside the allowed delta set (`outside > 0`), or any structural invariant scan hits a forbidden item (removed key in an official support table, `maxTurns`/`color` in shared `.qoder/agents`, `.dsh/commands`/`.dshignore` present, mirror drift, historical change, main-repo/other-worktree/state-spine write, push);
   - recompute commands:
     ```bash
     awk '/^members:$/{f=1;next} f' .specify/specs/138-agent-support-rebalance/test-evidence/eas-snapshot-2839deb8e.txt | sha256sum
     git diff --name-only 9c5b6398f784ecbb6fd8066d29ea4b632d539d79 | sort > .specify/.tmp/qs-138-changed
     git ls-files --others --exclude-standard | sort >> .specify/.tmp/qs-138-changed
     # full classification + structural scan script: quickstart.md § S-9 route (a)/(b)
     python3 -c 'import hashlib,re,sys; line=next(l for l in open(".specify/specs/138-agent-support-rebalance/requirements.md",encoding="utf-8") if l.startswith("**Input**:")); p=re.search(r"User description: \"(.*)\"\\s*$",line).group(1); raw=p.encode("utf-8"); print(len(p),len(raw),hashlib.sha256(raw).hexdigest()); assert len(p)==310 and len(raw)==440 and hashlib.sha256(raw).hexdigest()=="e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a"'
     git diff --name-only 9c5b6398f784ecbb6fd8066d29ea4b632d539d79 -- .specify/specs ':!.specify/specs/138-agent-support-rebalance' .specify/archive .specify/history .specify/knowledge docs/reference/history
     test "$(grep -c '^AGENT_CONFIG = ' src/specify_cli/__init__.py)" = 1
     test "$(grep -c '^_OFFICIAL_ASSISTANT_KEYS = ' src/specify_cli/__init__.py)" = 1
     ! grep -nE 'maxTurns|^color:' .qoder/agents/*.agent.md
     test ! -e .dsh/commands && test ! -e .dshignore
     python3 .specify/scripts/python/sync-mirrors.py --check
     python3 scripts/python/regen-command-copies.py --check
     SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_registry_completeness.py --serial
     ```
     (`test_registry_completeness.py::test_c3_features_header_count_matches_rows` confirms `**Total Features**: 132` == 132 data rows.)

### 2. Current readings (T061, 2026-12-24)

- EAS snapshot: `member_count=403`, recomputed `list_sha256=a366a9b9e711df2712af68f8560f342307ea54a2f407873bf3ab60834caf31a3` (matches declared), `plan_declared=403` equals snapshot members.
- Scope classification (full readings in `test-evidence/closure-containment.txt`): seed run before verification.md existed 555 paths (`eas-member=402`, `spec-subtree-evidence=129`, `wrapup-record=24`, `outside=0`); final recompute including `verification.md`, all pkg5 evidence, T062 close-out receipt and checkbox updates: `changed_total=563` (`eas-member=403`, `spec-subtree-evidence=135`, `wrapup-record=25`, `outside=0`).
- Count-consistency check (pkg4 minor PLAN-EDIT EAS `398→403`, snapshot recomputed): tasks.md Plan-Derived Coverage synced as a minor bookkeeping edit — 5 rows appended (489–493) for the pkg4 EAS additions, totals `493 = 403 expected-artifact + 90 affected-pinned-test`, uncovered 0 / orphan 0; Basis / coverage intro / Sources / Notes counts updated to 403/301; historical tasks-generation readings (398 at tasks commit) preserved as dated measurements; `feature-ref.md` has no stale numeric EAS count statements (its `398`/`397` substrings are the base SHA `9c5b6398…`). `PLAN-EDIT: minor` (bookkeeping only; no design/FR/SC/contract change).
- Structural invariants: all pass (see § 1.4; raw scan output in `test-evidence/closure-containment.txt`); mirrors checks rc 0; historical diff 0; Input payload 310/440/e7a4aa7e… passes; `validate-tasks.py` PASS 0/0 after the count sync.
- Result: `outside=0`; no failure condition triggered; scope closure PASS.

### 3. Open anomaly carried by this package (not a scope-closure failure)

- T054 targeted run (85 current test files: 4 new guards + 81 updated tests) recorded 2 NEW failures
  vs the T001 baseline: `tests/contract/test_path_time_positioning_wiring.py::test_carrier_family_coverage_and_pointer_only_boundary`
  and `::test_writing_discipline_and_client_neutrality`. Both stem from 137's `INSTRUCTIONS_HASHES` pin
  for `.specify/instructions.md` / `templates/instructions-template.md` remaining at the 137-base hash
  after T052 refreshed both files. Test edits are outside pkg5's write face; reported as a fast-fail
  ANOMALY in the pkg5 return (`test-evidence/pkg5-new-failures.txt` / `pkg5-targeted-summary.txt`).
  All other 24 failures in that run are present in `baseline-failed.txt`.
