# Quickstart — Implement Declared-Branch Traceability（8 implementation-time scenarios + 2 plan-time sanity checks）

**Status legend**: **[now]** = executed at plan time (output pasted below) · **[impl]** = executable only
after the implement stage lands the checker/skill/template edits; each such example lists its premises and
MUST be executed (or its contract test run) during implementation — the plan stage does not vouch for it.

## Now-runnable sanity checks **[now]** (executed 2026-11-30, plan stage)

```bash
$ git rev-parse HEAD
bce68ea1d71fe201b083fc51778ed41e3b7bdc8c        # plan-stage worktree head
$ python3 scripts/python/sync-mirrors.py --check ; echo EXIT=$?
# filtered excerpt — the live run also prints the per-tool-copy OK line, the skills/external,
# agents and six projected[...] lines, and the shared/ line below; full capture in test-evidence/
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    scripts/ == .specify/scripts/ (137 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)
EXIT=0
```

Full capture: `test-evidence/plan-baseline-pairs.txt`, `test-evidence/plan-mirror-baseline.txt`.

## Scenarios

1. **无锚分支 → 门读数点名并转红** **[impl]**
   A seeded fixture tree (base commit) gains one behavioral branch with no anchor; the run records its
   classification (`new`, anchors `[]`), then `derive` exits `1`, `untraceable = 1`, and the reading names
   `DB-…@path:line (reason)`. Premises: checker exists at `scripts/python/declared-branch-check.py` with
   actions `collect`/`derive`; the fixture base commit is recorded as `baseline_commit` in its
   `verification.md`; ledger schema `declared-branch-classifications/1`.
2. **补锚 → 读数转绿** **[impl]**
   The same fixture gains a resolvable anchor (`FR-…` / `C-…` / `DM-…` in its own artifacts); `derive`
   exits `0`, `untraceable = 0`, counts `declared=1 traced=1 untraceable=0`. Premises: same as (1);
   anchor definition lines follow the grammars in `data-model.md` § Anchor resolution sources.
3. **悬空/跨特性锚 → 按无锚处理** **[impl]**
   A branch citing an FR id that this feature does not define (the fixture intentionally omits the
   definition), or an anchor form outside the three grammars, is classified `new`; `derive` reports the
   cited-but-unresolvable anchor beside the row and counts it untraceable. Premises: the fixture
   contains no definition line for the cited id.
4. **分类完整性 → 未分类候选退出 2** **[impl]**
   Omitting one candidate from the ledger, or adding an unknown `candidate_id`, makes `derive` exit `2`
   naming the candidate — candidates are never silently dropped. Premises: ledger coverage rule C-107.
5. **确定性：同树重放** **[impl]**
   Two `derive` runs on the same tree produce an identical comparable inventory (all fields except
   `generated_at`) and identical counts. Premises: sorted-key JSON output (C-110).
6. **镜像去重：按源计一次** **[impl]**
   A branch present in `skills/…` and its `.specify/skills/…` mirror yields one row (source side);
   the mirror path is excluded via `MIRROR_PAIRS`. Premises: both sides changed in the same diff.
7. **入口基线缺失/不洁净 → first-capture failure** **[impl]**
   With `baseline_tree_clean=dirty` (or the row missing), `derive` exits `2` with a named
   first-capture failure; the reading slot records `declared_branch_counts=not-evaluated (<cause>)` —
   never zero branches (the same not-evaluated state covers every `derive` exit-2 cause, C-205).
   Premises: C-112 / A-04 / C-205.
8. **实现期收尾三步（自应用 + 守卫 + 零回归）** **[impl]**
   (a) Self-application: after implementing Feature 118, its own `derive` yields
   `declared = traced + untraceable` and `untraceable = 0` (SC-002);
   (b) guard drill: temporarily delete the reading marker from the owner skill → the guard test turns
   red, restore → green, and the drill + teardown are recorded (SC-005);
   (c) name-level regression: `bash scripts/bash/run-tests.sh --names-out <baseline-file>` before the
   edits and again after; `comm -13` is empty (SC-006). Premises: the implement entry baseline commit is
   captured at Step 0 before the first task; the runner entry and its `--names-out` flag are unchanged
   (measured 2026-11-30, `scripts/bash/run-tests.sh:52–57,65`).