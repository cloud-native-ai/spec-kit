# W3 Follow-up Anchor Batch Report — D1-F014 Option A + 093 anchor H1 + 088 test pins

- Batch: `w3-fu-anchor` (lane: `/speckit.anchor` + tests, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave `W3` round 3B)
- Findings: **D1-F014** (Option A adjudication 2026-12-15), plus follow-ups: 093 anchor H1 normalization, `test_temp_goal_contract.py` pins after D4-F001
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: anchor criterion + anchor heading follow-up executor (subagent, depth 1, single bounded unit); this seat dispatched nothing.
- Harness: `/storage/project/cloud-native-ai/spec-kit/AGENTS.md`
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`

## Status: completed

## Per-finding resolution

### 1. D1-F014 — `skill-layer-install-separation` criterion 2 rewritten rule-based (Option A)

- Before: criterion 2 ended with the stale numeric snapshot `门控扫描 total ≤ 23` (anchor `.specify/anchoring/skill-layer-install-separation/anchor.md:20`).
- Action (engine `criteria` action, full two-criterion set, criterion 1 byte-identical; History recorded by the engine):
  - `python3 .specify/scripts/python/goal-utils.py criteria skill-layer-install-separation --criterion '<criterion 1 unchanged>' --criterion '<new criterion 2>' --json` → exit **0**, payload echoed the two criteria, `cleared: false`.
- New criterion 2 (verbatim):
  - `分流行为可验证:平铺发现面只注册 external 技能、internal 技能经 .specify/skills/internal/ 显式路径可解析(两条守卫测试为证);全量测试同口径 A/B 零新增失败,门控扫描遵守确认门控回流约束——可逆门控不以阻塞形态存在,scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json 退出 0`
- Change evidence: `git diff -- .specify/anchoring/skill-layer-install-separation/anchor.md` shows `updated: 2026-10-12 → 2026-12-15`, criterion 1 untouched, criterion 2 replaced, and the engine-appended History line `- 2026-12-15 — criteria changed; prior value: … 门控扫描 total ≤ 23` (the file now carries three 2026-12-15 criteria-changed entries: W3-anchor's transient edit + revert, followed by this rule-based rewrite).
- Verification:
  - `python3 .specify/scripts/python/goal-utils.py validate skill-layer-install-separation --json` → exit **0**, `{"valid": true, "problems": []}`.
  - `python3 .specify/scripts/python/goal-utils.py binding goal skill-layer-install-separation --json` → exit **0**, `{owner: human, owner_id: human, origin: null, lifecycle: achieved}`.
- Routed residual (named, NOT fixed — gate file untouched per adjudication):
  - Live gate drift: `python3 .specify/scripts/python/scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json --summary` → exit **2**, total 30 (`destructive: 22 / governance_kept: 7 / reversible: 1`), `violations (reversible gates still blocking): 1`.
  - Offending gate: `gate-012` at `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200` (`action_class: reversible`, `verdict: auto_execute`, `evidence: 两级判据:可逆动作自动执行`).
  - Owning lane: **SDD feature**. Reopening condition: the gate drift is repaired in its owning feature (the reversible gate no longer in blocking form, total within the contracted state), then `scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json` exits 0 and `tests/contract/test_confirmation_gates_sweep.py` (currently 2 baseline failures) is re-run to green. No gate file was edited by this batch.

### 2. `093-concurrency-by-default` anchor H1 normalized through the engine's canonical renderer

- Before: `.specify/anchoring/093-concurrency-by-default/anchor.md:11` read `# Goal: 093-concurrency-by-default` (legacy Goal H1 carried over by W2 `migrate-archive`); `tests/contract/test_live_semantic_residue.py::test_live_tree_has_no_old_semantic_residue` → 1 failed, 10 passed (C5 hit on that single line).
- What changed: rendered the definition in-process through the engine's own canonical renderer — `goal-utils.py parse_goal` → `_render(...)` → `_atomic_write_text` — so the heading is `# Anchor: 093-concurrency-by-default`. A dry-run diff assertion confirmed exactly one line changed (line 11); every other byte preserved (frontmatter/status/created/updated/binding block, objective, 4 criteria, boundaries, history).
- Why the render helper instead of a CLI action: every engine write action (`status` / `objective` / `criteria` / `targets`) appends a semantic History entry and bumps `updated`; no action performs heading-only normalization on this anchor (`cleanup --apply` normalization is scoped to the 101 classification, which does not list 093). Per the assignment, the engine's own render helper was used (not hand-written YAML).
- Verification:
  - `python3 .specify/scripts/python/goal-utils.py validate 093-concurrency-by-default --json` → exit **0**, `{"valid": true, "problems": []}`.
  - `python3 .specify/scripts/python/goal-utils.py binding goal 093-concurrency-by-default --json` → exit **0**, `{owner: human, owner_id: human, origin: 093-concurrency-by-default, archive_layer: goal, lifecycle: active}`.
  - `grep -rn "^# Goal:" .specify/anchoring .specify/teams .specify/goals` → only the three `.specify/goals/*/goal.md` H1s remain (permitted by the C5 Goal-store scope).
- Recorded migrate-archive heading gap: `goal-utils.py migrate_archive` writes the migrated target via `_definition_with_origin` → `_insert_binding_block`, copying the source body verbatim; unlike the cleanup path's `_apply_anchor` / `_map_anchor_body` (which rewrites `# Goal:` → `# Anchor:` under C-38 A-N-1), it never normalizes a legacy H1 (or Goal-shape sections) to the canonical Anchor form. Any spec-local legacy goal source carrying `# Goal:` therefore lands as an Anchor with a Goal H1, and the C5 residue guard flags it. Reopening condition: the engine owner updates `migrate-archive` to normalize/render migrated anchors through the canonical anchor mapping or `_render`.
- Note: `.specify/anchoring/093-concurrency-by-default/` is untracked in the working tree (created by W2 `migrate-archive`; no commit per batch rules).

### 3. `tests/contract/test_temp_goal_contract.py` pins aligned to the recorded 088 lifecycle (D4-F001 → `achieved`)

- Before: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_temp_goal_contract.py -q` → **2 failed, 6 passed**; both failures asserted the live `088-speckit-visualization` goal is `active` while D4-F001 transitioned its recorded lifecycle to `achieved`.
- Changes (minimal; each test's contract intent preserved):
  - `test_goal_is_active_with_authored_completion_conditions` → renamed `test_goal_is_achieved_with_authored_completion_conditions`; pin `data["status"] == "active"` → `"achieved"`; the authored-guidance / completion-conditions / no-`SC-`-copy assertions are unchanged.
  - `test_goal_engine_validates_the_archive_definition` (name kept — cited by dated 098/101 evidence records): `payload["status"] == "active"` → `"achieved"`; slug check unchanged.
  - Module docstring line `stays active with authored completion conditions` → `records its lifecycle state with authored completion conditions`.
- Verification: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_temp_goal_contract.py -q` → **8 passed, 0 failed**.

## Verification commands and exits

| command | exit | reading |
|---------|------|---------|
| `python3 .specify/scripts/python/goal-utils.py criteria skill-layer-install-separation --criterion … --criterion … --json` | 0 | whole criteria set replaced; History recorded prior set |
| `python3 .specify/scripts/python/goal-utils.py validate skill-layer-install-separation --json` | 0 | `valid: true`, `problems: []` |
| `python3 .specify/scripts/python/goal-utils.py binding goal skill-layer-install-separation --json` | 0 | owner human / owner_id human / origin null / lifecycle achieved |
| in-process engine `_render` + `_atomic_write_text` on 093 anchor | 0 | single-line diff: `# Goal:` → `# Anchor:` |
| `python3 .specify/scripts/python/goal-utils.py validate 093-concurrency-by-default --json` | 0 | `valid: true`, `problems: []` |
| `python3 .specify/scripts/python/goal-utils.py binding goal 093-concurrency-by-default --json` | 0 | owner human / origin 093-concurrency-by-default / lifecycle active |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` (before) | 1 | 1 failed, 10 passed — C5 `# Goal:` on 093 anchor |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py tests/contract/test_temp_goal_contract.py -q` (after) | 0 | **19 passed** (11 residue + 8 temp goal) |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_temp_goal_contract.py -q` (before) | 1 | 2 failed, 6 passed — both `status == "active"` pins |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_confirmation_gates_sweep.py -q` (before and after) | 1 | 2 failed, 44 passed — both listed pre-existing baseline failures (`test_residual_total_within_sc002_target`, `test_no_reversible_gates_remain_blocking`), unchanged by this batch |
| `python3 .specify/scripts/python/scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json --summary` | 2 | total 30 / destructive 22 / governance_kept 7 / reversible 1; `violations: 1` (routed residual) |
| `python3 .specify/scripts/python/team-view.py` | 0 | overview rendered, 25 teams — unaffected |

## Changed paths

- `.specify/anchoring/skill-layer-install-separation/anchor.md` — criterion 2 rewritten via engine `criteria` action; `updated` bumped; History appended (D1-F014 Option A)
- `.specify/anchoring/093-concurrency-by-default/anchor.md` — H1 normalized to `# Anchor: 093-concurrency-by-default` via engine's canonical renderer (single-line change)
- `tests/contract/test_temp_goal_contract.py` — two lifecycle pins aligned to recorded `achieved` state + docstring line
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-anchor.md` — this report

No mirror source was edited; no sync run was needed.

## Residual / blockers

- **Routed residual — live gate drift (D1-F014 follow-up, owning lane: SDD feature)**: `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200` (`gate-012`, reversible / `auto_execute`) remains in blocking form, total 30; `scan-confirmation-gates.py --baseline …` exits 2 and `tests/contract/test_confirmation_gates_sweep.py` has 2 failures (both in the known baseline list). Gate file not edited per adjudication. Reopening condition: owning SDD feature removes the blocking reversible gate / repairs the tree, baseline scan exits 0, then re-run the sweep.
- **Recorded engine gap — migrate-archive heading**: `migrate-archive` copies legacy body verbatim and does not normalize `# Goal:` H1 to `# Anchor:` (unlike cleanup's anchor normalization). Reopening condition: engine owner adds canonical anchor normalization/render to the migration path.
- No blocker for this batch; all acceptance measures pass.

## Anomaly lines

ANOMALY: 未发现异常

ALIGNMENT-REMEDIATION-DONE
