# Analyze Repair Record — `133-loop-state-recovery` · repair-r1

- **Line**: `133-loop-state-recovery` · **Stage**: analyze gate loop → `repair-r1` · **Date**: 2026-12-18
- **Inputs read**: `test-evidence/analyze/a1-findings.md`, `a2-findings.md`, `a3-findings.md`；10 份 validator verdict（`wp/133-loop-state-recovery-*-*.verdict.json`，全 `confirm`）；findings 清单 10 条（a1-F001…F004、a2-F001、a3-F001…F005）。
- **Write surface**: `.specify/specs/133-loop-state-recovery/{requirements.md, checklists/requirements.md, data-model.md, research.md, contracts/interruption-forms.contract.md, contracts/recovery-program.contract.md, contracts/compatibility-and-tests.contract.md, tasks.md}` + 本证据文件与 `repair-r1-gates.txt`。未写 `journal.md`、状态脊、他线 worktree；未 push；未切分支/建删 worktree。
- **Harness**: `harness=.specify/instructions.md`（`AGENTS.md` → `.specify/instructions.md`）
- **Anomalies**: 未发现异常

## 1. Findings closure (10/10)

| Finding | Sev | Closure (what changed / where) |
|---------|-----|--------------------------------|
| `a1-F001` | HIGH | 定义 `**Input**` 载荷 = 以 `**Input**` 起始的两条 `**Input**` 字段行（`**Input**` 与 `**Input (follow-up, same commission, verbatim)**`）的原文（含标签前缀与引号）：`requirements.md` FR-001 写明定义与可复算判据，US6-3 与 SC-010 引用同一定义；`checklists/requirements.md` L42 同步该定义措辞。L10/L11 两条委托原文与标签逐字未动。 |
| `a1-F002` | HIGH | `requirements.md` SC-010 按 `.specify/shared/guidelines/closed-set-claims.md` 五要件重写：基线参照物 = feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = `git diff --name-only <base>..HEAD` ∪ `git ls-files --others --exclude-standard` 的仓库根相对路径集，逐路径归类；允许差异集 = `plan.md` § Expected Artifact Set 具名成员 ∪ 本规格子树证据类（显式列举）；补集断言（允许集之外变更路径数 MUST 为 0）+ 结构不变量（无第二套机制/无 daemon/无外部依赖/无自动破坏性动作/`schema_version=1` 仅追加）；推翻/失败条件与可复算命令；原意（变更集限于框架源 + 运行时镜像 + owner 文档/引用 + 测试 + 规格产物）不变。SC-010 Source（L359）补入同一 hash 与命令。`checklists/requirements.md` L18 同步五要件陈述。 |
| `a1-F003` | HIGH | 统一单一读法：「裁决动作」= 含 `--salvage --evidence <locatable>` 旗标重分类后的动作：无末行哨兵场景下显式 salvage 索赔把 pre-flag `retry` 升级重分类为 `resume` 流程（`spine_salvage: accepted` 先写脊后提交），未升级为 `resume` 的其它动作带 `--salvage` 仍 exit 2。`requirements.md` FR-007 / FR-008 / FR-009 / US3-3 / Edge Cases「salvage 门边界」/ A-09 / SC-004 同步对齐；`Clarifications` 既有 Q 行原文未改写，仅在末尾追加一条 dated addendum 固定该读法。 |
| `a1-F004` | HIGH | `requirements.md` Edge Cases「salvage 声称一致性」改为与 FR-002 同一读法：未声称（`spine_salvage` 缺席或 `none`）时 `spine_salvage_evidence` 与 `spine_salvage_at` 两个键 MUST 缺席（不得为 `none`，不得有残留证据字段）。 |
| `a2-F001` | HIGH | `resume` 仅当 attempt 已知成立；attempt 未知且其余 resume 前提成立 ⇒ 动作降级 `retry`，reason 取 C-48 封闭词表新增具名 `attempt-unknown`。`data-model.md` E-05 阶梯 ⑨ 已并入该降级并删除段末不可达的「resume 无 attempt 降级 retry」；E-06 `spine_recovery_attempt` 改为数值字符串约定（缺失不产生 resume 提交；retry 按 0；不写空串/`unknown`）；E-12 提交模板保持 `attempt=<n>` 数值并注明降级不提交。`research.md` R-12 删除「attempt 未知写字面量 `unknown`」并改为降级说明。`contracts/recovery-program.contract.md` C-27 提交模板同样改为数值 attempt（原「attempt 缺失写字面量 unknown」已删）、C-28 补降级说明、C-37 `spine_recovery_attempt` 补数值字符串约束、C-48 补 `attempt-unknown`。`tasks.md` T018/T019/T022 补 `retry(attempt-unknown)` 降级断言。 |
| `a3-F001` | CRITICAL | 宪法 XXVI 两检查点落入流程与契约：`contracts/compatibility-and-tests.contract.md` C-70（既有条款内，无新条款编号）补入 Gitignore Discipline（owner 指针 `.specify/shared/guidelines/gitignore-discipline.md`）两检查点与 `gitignore-gate.py check-ignore` / `classify`（经 `.specify/shared/workflow/artifact-commit-step.md`）。`tasks.md`：Format 段新增「Gitignore Discipline 两检查点」全局义务；T001 建 `notes/` 前加 `check-ignore` 读数；9 个 `notes/` 写入行（T004/T006/T010/T011/T018/T019/T027/T033/T050）加首次写入前 `check-ignore` 读数；T022 加 staging/commit 前 `classify --intended` 候选路径门控；T045 备份改为 git 恢复或已忽略受制裁根副本（附 `check-ignore`）；T049 范围审计记录 `gitignore-gate.py` 读数；新增 `GATE-6` 记录两检查点读数，T052 改引 `GATE-1…GATE-6`，Checkpoint 改「六项复验」。 |
| `a3-F002` | CRITICAL | 宪法 VII deferred 内联标记落地：`tasks.md` DoD-1 要求任何 `[~]` 任务行 MUST 带行内 `<!-- deferred: reason -->`（`reason` 非空）且 `deferred_tasks=` 并行记账，并给可复算 grep 等式；GATE-3 增补 `[~]` 行标记门控检查形态（`grep -cE '^- \[~\]'` 等于 `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->'`）；T052 收口复验同步要求行内标记。 |
| `a3-F003` | HIGH | 按 065 SP/SN 语义收敛 watchbeat：`contracts/interruption-forms.contract.md` C-51 的存活证据仅 `pid` 存活 / 心跳新鲜（`pid_alive`、`heartbeat_fresh`）；`watchbeat_fresh is not True` 保留为 065 SN-34 的驱动者存在条件、明确「不列入存活证据、不参与存活判定」，并注明 C-53(c)/C-54 原文保留。`tasks.md` T006、T008、T033、T034 同步措辞（watchbeat 只证驱动者存在、非 liveness evidence）；`research.md` R-07 同步该判据措辞。 |
| `a3-F004` | HIGH | `contracts/recovery-program.contract.md` C-48 封闭词表新增具名 reason：`path-out-of-stage`（越界/绝对/`..`/越出 spec）、`unmerged-entries`（未合并条目/冲突）、`attempt-unknown`；`missing-context` 定义扩展为 `state_dir`/`stage`/`repo`/`spec_dir` 未解析。C-28 逐条点名对应 reason 与整次 refused/exit 1/无部分提交；C-23 `refused` 分类列出各具名 reason；保持「MUST NOT 使用词表外 reason」。`data-model.md` E-12/V-14、`research.md` R-12、`tasks.md` T019/T022/T027 同步断言与测试行。 |
| `a3-F005` | HIGH | 按 C-21/C-23/C-20 收敛：`contracts/recovery-program.contract.md` C-26 改为窗口阈值未知时 dry-run 与 `--apply` 均 `result=refused` / `reason=window-unknown` / exit 1 / 零写（不为 `--apply` 写 watchbeat；dry-run `steps` 说明拒绝原因），其余 dry-run 只报告计划。`data-model.md` §2.2 watch 行与公共拒绝行、V-18；`research.md` R-10/R-16b；`tasks.md` T018/T021 同步措辞。 |

## 2. PLAN-EDIT declarations (plan-owned touches — consistency/completeness only)

- `PLAN-EDIT: contracts/interruption-forms.contract.md — C-51 (minor; a3-F003 watchbeat liveness wording convergence; C-53(c)/C-54 untouched)` 
- `PLAN-EDIT: contracts/recovery-program.contract.md — C-23, C-26, C-27, C-28, C-30, C-37, C-48 (minor; a1-F003/a2-F001/a3-F004/a3-F005 consistency fixes + named reason codes; no clause numbering change)`
- `PLAN-EDIT: contracts/compatibility-and-tests.contract.md — C-70 (minor; a3-F001 Gitignore Discipline two checkpoints + pointers inside existing clause)`
- `PLAN-EDIT: data-model.md — E-05 (§1), E-06 (§1), E-12 (§1), §2.2 watch/公共拒绝 rows, V-14, V-18 (minor; a2-F001/a3-F004/a3-F005 consistency alignment)`
- `PLAN-EDIT: research.md — R-07, R-10, R-12, R-16a, R-16b (minor; a2-F001/a3-F003/a3-F004/a3-F005 consistency alignment)`
- No change to `plan.md` / `quickstart.md` / `feature-ref.md`; no FR/SC scope or architecture direction change; contracts remain C-01…C-70, 70 clauses contiguous, `md-bold-closed` intact.

## 3. requirements.md FR/SC definition set and semantic diff

- **Definition set**: FR-001…FR-020 (20) and SC-001…SC-010 (10) unchanged in count, ids and order (30 definition rows; 8 shared strings unchanged). No FR/SC added or removed; Path markers unchanged (final 7 / supporting 3).
- **Semantic changes (contradiction/acceptance-boundary clarification only, no scope expansion)**:
  - FR-001 / US6-3 / SC-010: `**Input**` payload now defined as the two labeled `**Input**` field lines; verbatim comparison boundary is decidable. L10/L11 unchanged byte-for-byte.
  - SC-010: rewritten per the five closed-set-claim elements (baseline hash, comparison unit, allowed-delta set owner, complement + structural invariants, falsification condition + recomputable command); the allowed scope classes are unchanged in substance.
  - FR-007 / FR-008 / FR-009 / US3-3 / Edge Cases / A-09 / SC-004: single reading for `--salvage` legal condition = post-reclassification action is `resume` (explicit salvage claim upgrades pre-flag `retry` in the no-sentinel scenario); other actions still exit 2. Clarifications Q lines untouched; dated addendum appended after them.
  - Edge Cases L187: unclaimed salvage requires both `spine_salvage_evidence` and `spine_salvage_at` absent (no `none` values), aligned with FR-002.
- No new requirement IDs or acceptance scope were introduced.

## 4. Deterministic gates (full transcript: `test-evidence/repair-r1-gates.txt`)

| Gate | Reading |
|------|---------|
| `validate-requirements.py` | `status: ok`; all 7 checks pass; 405 lines / 30 definition rows / 8 shared strings; 0 error / 0 warning; rc 0 |
| `validate-tasks.py` | `PASS`; 0 error / 0 warning; rc 0 |
| `pre-analyze-check --stage requirements` | `decision=pass errors=0 advisories=124 waived=0 fr=20 sc=10 tasks=52 clauses=70 files=13` rc 0 |
| `pre-analyze-check --stage plan` | `decision=pass errors=0 advisories=124 waived=0 fr=20 sc=10 tasks=52 clauses=70 files=13` rc 0 |
| `pre-analyze-check --stage tasks` | `decision=pass errors=0 advisories=124 waived=0 fr=20 sc=10 tasks=52 clauses=70 files=13` rc 0 |
| `decomposition-check.py --mode tasks` | `decision=proceed` (fr_count=20, task_count=52, ceilings 120/160) rc 0 |
| `validate-decision-tensions.py --spec ...` | `status: ok`; 6 checks pass; 0 error / 0 warning; rc 0 |
| `account-clause-coverage.py --spec-dir ...` | claimed clauses 70; FR 20/20; uncovered beyond baseline 0; baseline 785 names; `status: ok` rc 0 |
| `doc-consistency-check.py --faces reader --path checklists/requirements-quality-2026-12-18.md` | `faces: reader=pass`; findings 0; rc 0 |
| `validate-checklist.py checklists/requirements-quality-2026-12-18.md --requirements requirements.md --json` | `status=ok`; errors 0 / warnings 0; 40/40 traceable; all 5 checks pass; rc 0 |

## 5. Hard-constraint re-verification

- requirements `**Input**` L10/L11 byte-identical to HEAD (`True`/`True`); two brief §1.1 originals remain verbatim substrings of the two-line `**Input**` payload.
- `**Flow Class**: execution` / `**Flow Type**: -` unchanged.
- Contract clauses: `check-spine` C-01…C-16 (16), `recovery-program` C-17…C-48 (32), `interruption-forms` C-49…C-57 (9), `compatibility-and-tests` C-58…C-70 (13) — 70 total, contiguous, no clause numbers added/removed.
- `Clarifications` existing Q lines untouched; dated addendum appended at the end of the file.
- `gitignore-gate.py --help` read before use;引擎接口为 `check-ignore` / `classify`；`notes/` 与 `test-evidence/` 经 `check-ignore` 实测均为 `not-ignored`（意图交付物/dated record，按类目放行）。
