# 确认门扫描零新增命中读数（T040）

**Date (UTC)**: 2026-12-09
**Task**: T040（US5；FR-026、FR-028；C-070）
**判据**: 五个被触及声明文件的逐文件命中数相对 T001 落盘基线**逐项不增**（本特性 MUST NOT 被写成「总数等于某值」——后者在本 commit 不可通过，见 §3 的既有漂移）。

## 1. 逐文件命中数（`--root . --json` 的 `gates[].file` 聚合）

```
$ /usr/bin/python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json > gates.json   # rc=0
```

| 文件 | T001 基线（`notes/pre-change-measurements.md` §(c)） | 本次读数 | 不增 |
|---|---|---|---|
| `shared/definitions/superagent-definitions.md` | 0 | **0** | 是 |
| `shared/definitions/subagent-definitions.md` | 0 | **0** | 是 |
| `skills/internal/run-agent/SKILL.md` | 0 | **0** | 是 |
| `skills/internal/run-agent/references/dispatch-preflight.md` | 0 | **0** | 是 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | 2 | **2** | 是 |

- 全仓 total = **30**（与 T001 读数相同；不是本特性的判据，仅作参照）。

## 2. 既有事实（不得读作本特性的判据）

```
$ /usr/bin/python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
```

```
$ grep -n "^GATE_TOTAL" tests/contract/test_clause_coverage.py
87:GATE_TOTAL = 27  # stale-pin update (067 T025, 2026-10-22): owner fact = scan-confirmation-gates.py
```

**记录在案的既有漂移**：实测阻断门总数 30 ≠ `GATE_TOTAL` 的固定值 27——该不一致在 T001（任何框架源编辑之前）已经存在，对应的 `tests/contract/test_clause_coverage.py::test_c5_gate_budget_is_unchanged_by_the_owner_document` 在本 commit **已经红**，与本特性无关（其失败名已在 T001 冻结名单中）。因此本特性的判据严格取「命中数不增」，MUST NOT 写成「总数等于 27」（该写法不可通过）。

## 3. 机械复证

- 契约测试 `tests/contract/test_channel_engineering.py::test_confirmation_gate_scan_adds_no_hits` 以同一命令与同一基线（从 `notes/pre-change-measurements.md` 解析）断言五个文件逐项 `current <= baseline`，并带「基线值 +1 的种子读数」非盲校验；经唯一入口全绿（见 T046 读数）。
- 扫描器本体与判据 owner（`shared/guidelines/confirmation-gates.md`、`scripts/python/scan-confirmation-gates.py`）在本变更集内零改动（见 T041 成员 ⑦ 读数）。
