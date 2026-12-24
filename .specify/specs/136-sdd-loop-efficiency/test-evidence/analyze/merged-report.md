# Analyze Merged Report — 136-sdd-loop-efficiency (R1 → repair-r1 → R2)

**Readers**: SDD 驱动编排者、implement 阶段执行者、review 评审者、框架维护者
**Reading scenario**: 接入 analyze 阶段产物、确认 Analyze Gate 判定、核对验证波与开放 M/L 残留并按需转入 implement 时通读。

- **Line / Run**: `136-sdd-loop-efficiency` / `r20261222T154500Z-136a`
- **Generated**: 2026-12-22T17:07Z
- **Stage scope**: `analyze` 全链 — R1 全量检测（3 并发只读 worker `analyze-a1`/`analyze-a2`/`analyze-a3`）→ 3 条 HIGH 独立验证波（fresh-context Verifier，逐 finding）→ repair-r1 上游制品修复 → R2 全量复跑（3 并发只读 worker `r2-a1`/`r2-a2`/`r2-a3`）→ 本确定性归并报告与 E3 记录。本阶段不触碰任何可执行源码或测试实现面。
- **Merge rule (deterministic)**: 轮次时间序 R1 → R2；轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得并保留指向被抑制副本的指针。两轮均无跨包重复 id（各 finding id 以包前缀 `a1-`/`a2-`/`a3-` 区分），故无需抑制指针。
- **Inputs (read-only)**: `test-evidence/analyze/{a1,a2,a3}-findings.md`、`test-evidence/analyze/r2-{a1,a2,a3}-findings.md`、3 个 `.verdict.json`、`test-evidence/repair-r1*.{md,txt}`、`test-evidence/coverage-accounting-analyze.txt`、`coverage-baseline.txt`、既有 `test-evidence/analyze.jsonl`（3 行 `verifier-dispatch` 原样保留）。

## 1. 收敛轨迹表 (Convergence Trajectory)

### 1.1 Round 1 — 全量检测（3 并发只读 worker）

| Package | C | H | M | L | Total | 核对依据 |
|---|---:|---:|---:|---:|---:|---|
| `analyze-a1` (requirements / checklists / registry) | 0 | 2 | 2 | 3 | 7 | `a1-findings.md` `COUNTS: C=0 H=2 M=2 L=3 TOTAL=7` |
| `analyze-a2` (plan / design bundle) | 0 | 0 | 2 | 5 | 7 | `a2-findings.md` `COUNTS: C=0 H=0 M=2 L=5 TOTAL=7` |
| `analyze-a3` (contracts / tasks / handoff / constitution) | 0 | 1 | 9 | 2 | 12 | `a3-findings.md` `COUNTS: C=0 H=1 M=9 L=2 TOTAL=12` |
| **R1 total** | **0** | **3** | **13** | **10** | **26** | 各域分项加总与总数一致（7+7+12=26；H 2+0+1=3；M 2+2+9=13；L 3+5+2=10） |

### 1.2 验证波 — 3 条 HIGH 独立验证

| Metric | Reading |
|---|---|
| sent | 3 |
| confirm | 3（`a1-F001` HIGH、`a1-F002` HIGH、`a3-F001` HIGH） |
| downgrade | 0 |
| reject | 0 |
| downgrade rate | 0/3 (0%) |
| reject rate | 0/3 (0%) |

Verdict 文件指针：
- `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/136-sdd-loop-efficiency/wp/136-sdd-loop-efficiency-analyze-verify-a1-f001.verdict.json`
- `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/136-sdd-loop-efficiency/wp/136-sdd-loop-efficiency-analyze-verify-a1-f002.verdict.json`
- `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/136-sdd-loop-efficiency/wp/136-sdd-loop-efficiency-analyze-verify-a3-f001.verdict.json`

### 1.3 repair-r1 — 关闭 3/3 经确认 HIGH

- **修复提交**: `1e7768891`；**close-out 提交**: `baa6af431`；PLAN CONSTRAINT active（plan_commit `5095ee81f85667c6919dcadee59f035bbf6b5a76`），plan-owned 触碰均为行级一致性（11 条 `PLAN-EDIT:`，分类 minor，见 `test-evidence/repair-r1-plan-edits.txt`）。
- **修复内容摘要**（证据 `test-evidence/repair-r1.md`、`repair-r1-gates.txt`）：
  - `a1-F001` (HIGH): `requirements.md` FR-004 / FR-021 / SC-001 / Edge Cases 补全两处 stage-prompts SHA-256 宿主（`tests/integration/test_skill_delegation_postprocessing.py` + `tests/contract/test_skill_delegation_owner_contract.py`），并同步 feature detail `:36`。
  - `a1-F002` (HIGH): `requirements.md` SC-008 allowed-delta 改为机械可推的封闭五类（含 094 handoff 治理类与「阶段 wrap-up 记录类」的封闭路径前缀枚举）；`plan.md` EAS 回填 3 个 `handoff-governance` 成员（`.specify/anchoring/136-sdd-loop-efficiency/anchor.md`、`.specify/teams/136-sdd-loop-efficiency/team.md`、`.specify/specs/136-sdd-loop-efficiency/handoff.md`），**EAS 47 → 50**（同步 `plan.md:50,92`、`feature-ref.md:101`、`tasks.md:9,52,107`、feature detail `:47,68,72`）。
  - `a3-F001` (HIGH): `handoff.md` Task Reference 拆分 — crew 仅接手 `T001–T043`，spec-side `T044–T047`（verification.md / protected-surface check / 两载体翻转）与全部 `tasks.md` 行闭合 `[ ]→[X]` 归 spec side；Writeback 同步声明。
- **门读数**（`repair-r1-gates.txt`）：`validate-requirements.py` status ok 0 error / 0 warning；`pre-analyze-check.py` requirements/plan/tasks 均 decision=pass（errors=0，advisories 617/621/621，waived=0，fr=23 / sc=8 / tasks=47 / clauses=46 / files=13）；`decomposition-check.py --mode tasks` decision=proceed（fr_count=23，task_count=47）；仍无 shipped 源文件/脚本/测试实现改动。

### 1.4 Round 2 — 全量复跑（3 并发只读 worker）

**全量重跑原因**: repair-r1 触碰 3/3 读域并跨越 requirements / plan / tasks 三类制品契约面，触发 `analyze-artifacts` § Rounds 强制全量重检；无 untouched-domain 复用。

| Package | C | H | M | L | Total | Carried Dispositions（逐条核对） | New R2 |
|---|---:|---:|---:|---:|---:|---|---|
| `r2-a1` | 0 | 0 | 3 | 3 | 6 | fixed=2（`a1-F001`,`a1-F002`） deferred=5（`a1-F003`,`a1-F004`,`a1-F005`,`a1-F006`,`a1-F007`） rejected=0 | `a1-R2-F001` M |
| `r2-a2` | 0 | 0 | 2 | 4 | 6 | fixed=2（`a2-F003`,`a2-F004`） deferred=5（`a2-F001`,`a2-F002`,`a2-F005`,`a2-F006`,`a2-F007`） rejected=0 | `a2-R2-F001` L |
| `r2-a3` | 0 | 0 | 10 | 2 | 12 | fixed=1（`a3-F001`） deferred=11（`a3-F002`…`a3-F012`） rejected=0 | `a3-R2-F001` M |
| **R2 total** | **0** | **0** | **15** | **9** | **24** | **fixed=5（3 HIGH + 2 LOW） deferred=21 rejected=0** | **new=3（M=2, L=1）** |

- **R2 新增 CRITICAL/HIGH = 0**；R2 新增 M/L 恰 3 条：`a1-R2-F001` (M)、`a3-R2-F001` (M)、`a2-R2-F001` (L)。
- R2 逐条计数与各文件 `COUNTS`/`CARRIED` 行一致：`r2-a1` `C=0 H=0 M=3 L=3` / `fixed=2 deferred=5 rejected=0`；`r2-a2` `C=0 H=0 M=2 L=4` / `fixed=2 deferred=5 rejected=0`；`r2-a3` `C=0 H=0 M=10 L=2` / `fixed=1 deferred=11 rejected=0`。
- `r2-a2` fixed 明细以 Carried Dispositions 表逐条统计为 `a2-F003`（R-01…R-13 计数 12→13）与 `a2-F004`（sdd-loop-driver 源 6→7），均在 repair-r1 修复。`r2-a3` fixed 仅 `a3-F001`（handoff 任务范围拆分），residual `.specify/.tmp/` 缺口作为新 finding `a3-R2-F001` 报出。

## 2. 最终门判据读数 (Final Gate Reading)

- **R2 未解决 CRITICAL = 0**、**R2 未解决 HIGH = 0**（R1 经确认的 3 条 HIGH `a1-F001` / `a1-F002` / `a3-F001` 在 R2 全部逐条判定 `fixed` 关闭，unresolved/partial = 0）→ **Analyze Gate = PASS**。
- **Checklist 门条款 H**: 对 `.specify/specs/136-sdd-loop-efficiency/requirements.md` 与 `checklists/*.md` 执行 `grep -rno '\[Gap\]'` 实测 **0 命中** → **unchecked [Gap] = 0**（unraised + undispositioned = 0，无需逐条 disposition）。

## 3. 验证附注 (Verification Note)

- 验证波：**sent 3 / confirm 3 / downgrade 0 / reject 0**；downgrade rate 0/3 (0%)，reject rate 0/3 (0%)。
- Verdict 文件：见 §1.2 三条绝对路径（`a1-F001`, `a1-F002`, `a3-F001`，均 `verdict=confirm`、`severity_after=HIGH`）。
- `analyze.jsonl` 中 3 行 `row_type=verifier-dispatch`（driver 写入，原样保留）：

| verifier_id | finding_id | requested_wall_clock_s | elapsed_s | result | fallback_line | 判死 |
|---|---|---:|---:|---|---|---|
| `verify-a1-f001` | `a1-F001` | 720 | 22 | verdict | na | 未判死 |
| `verify-a1-f002` | `a1-F002` | 720 | 28 | verdict | na | 未判死 |
| `verify-a3-f001` | `a3-F001` | 720 | 23 | verdict | na | 未判死 |

- 119 判死读数：`requested_wall_clock_s=720`，实际 `elapsed_s` 22 / 28 / 23（均 <35s，远低于 720s 门限），三条均未判死，`fallback_line=na` → **fallback=0**。

## 4. 开放 M/L 残留清单 (Open M/L Residue → implement 关注)

R2 全部 M/L = 24 条（M=15, L=9；= carried deferred 21 + R2 新增 3）。**每条 disposition = `deferred`** — 理由：analyze 门只阻挡 CRITICAL/HIGH；以下 M/L 将在 implement 相关任务或 review 阶段关注，并按 G5 豁免纪律裁决。计数与 R2 各文件 M/L 数逐一吻合（r2-a1 6 / r2-a2 6 / r2-a3 12）。

### 4.1 `r2-a1`（M=3, L=3）

| id | sev | 主题 | 所属文件 | disposition |
|---|---|---|---|---|
| `a1-F003` | M | FR-008 把 7 键（含 `spine_next_action`）误称「完整必填键」，与 6 必填键 + 未知键保留规则冲突 | `requirements.md` | deferred |
| `a1-F004` | M | `owned_paths`「归一化后」缺归一化规则（overlap 半边已在 Edge Cases 补上） | `requirements.md` | deferred |
| `a1-R2-F001` | M | EAS 成员数 50 vs 47 在两个 registry 载体与 feature detail 内不一致 | `.specify/features/136-sdd-loop-efficiency.md`、`.specify/features.md` | deferred |
| `a1-F005` | L | requirements 阶段 checklist 称 20 条 Given/When/Then 场景，实际 18 条 | `checklists/requirements.md` | deferred |
| `a1-F006` | L | `pre-analyze-check --stage requirements` 两处读数不一致（0/0 vs advisories=21） | `checklists/requirements.md`、feature detail | deferred |
| `a1-F007` | L | `features.md` 头部 Last Updated 缺 136 checklist 落账条目 | `.specify/features.md` | deferred |

### 4.2 `r2-a2`（M=2, L=4）

| id | sev | 主题 | 所属文件 | disposition |
|---|---|---|---|---|
| `a2-F001` | M | PA12 `stage_base` 写成 feature base（与 `research.md:5` Stage base 不一致） | `plan.md` | deferred |
| `a2-F002` | M | WG-19 闭合集事实读取路径仅写 `<repo>/shared/...`，未钉住 `.specify/shared/...` 运行时镜像查找顺序 | `research.md`、`plan.md`、`data-model.md` | deferred |
| `a2-F005` | L | F-22 把 line 715 同时列为 affected 与 coincidental `overlap=True` | `plan.md` | deferred |
| `a2-F006` | L | FR-010 / FR-014 验证面列 `package_merge` 守卫，与 E-8 覆盖映射不符 | `feature-ref.md`、`data-model.md` | deferred |
| `a2-F007` | L | E-8 guard 覆盖表缺 PA-01…PA-04 与 PA-11/PA-12 的具名守卫面 | `data-model.md` | deferred |
| `a2-R2-F001` | L | `research.md:209` 仍写 `C-NN` md-bold-closed 示例，与 domain-prefix `md-none` 取舍不一致（advisory，REC-080-03） | `research.md` | deferred |

### 4.3 `r2-a3`（M=10, L=2）

| id | sev | 主题 | 所属文件 | disposition |
|---|---|---|---|---|
| `a3-F002` | M | handoff Writeback 要求每任务 `writeback/<T-NNN>.yaml`，tasks.md 无任何拥有任务 | `handoff.md`、`tasks.md` | deferred |
| `a3-F003` | M | T004 写入未定义的 `STATE_SPINE_PATH`，handoff 禁 `.specify/state/**` | `tasks.md`、`handoff.md` | deferred |
| `a3-F004` | M | forbidden `contracts/**` 未限定作用域，与 070 `wp-gate.md` 显式 write 例外歧义 | `handoff.md` | deferred |
| `a3-F005` | M | US5 依赖叙述指明依赖 T008，但 T030–T036 `blockedBy` 未含 T008 | `tasks.md` | deferred |
| `a3-F006` | M | T038 镜像同步 `blockedBy` 遗漏四个变异演练（T011/T017/T025/T036）与 T034/T035 | `tasks.md` | deferred |
| `a3-F007` | M | PA-03/05/06 `write_isolation` 粒度（plan 级 vs 包级）及混合值判定未定义 | `contracts/parallel-admission-and-merge.contract.md`、`tasks.md` | deferred |
| `a3-F008` | M | PA-08 候选合并超界时缺确定性分组/配对算法 | `contracts/parallel-admission-and-merge.contract.md`、`tasks.md` | deferred |
| `a3-F009` | M | Clause Coverage 把 PD-09/CB-14 owning task 记为 T039，但 T039 不跑证明测试且无 23 码断言 | `tasks.md`、`contracts/context-budget.contract.md` | deferred |
| `a3-F010` | M | PD-06 要求既有钉住（含 `test_c18_mirror_pair_no_drift`）常绿，改源到 T038 镜像间存在已知红窗口 | `contracts/prompt-discipline.contract.md`、`tasks.md` | deferred |
| `a3-R2-F001` | M | handoff 断言全部写路径在 Territory 内，但 T001/T042 scratch 指向 `.specify/.tmp/` 未列入 Territory | `handoff.md`、`tasks.md` | deferred |
| `a3-F011` | L | Dependencies 叙述的 T008→T009 / T014→T015 / T032→T033 顺序未编码为 `blockedBy` | `tasks.md` | deferred |
| `a3-F012` | L | CB-02 括号「本文与 owner 文档不复写数字」自相矛盾 | `contracts/context-budget.contract.md` | deferred |

### 4.4 implement 执行层注意项（driver 已知并处理）

- **`a3-F005`（US5 ← T008 blockedBy）**: driver implement 调度按依赖就绪调度，并确保 PKG-E 在 PKG-A 之后启动（T008 属 PKG-A 前置投影），不依赖任务行显式 `blockedBy` 补边。
- **`a3-F006`（T038 镜像同步顺序）**: driver 会把 PKG-F（含 T038 镜像同步）排在所有 PKG-A…PKG-E 完成及合并后串行执行，避免镜像捕获变异演练中的临时改动。
- **`a3-F004`（handoff `contracts/**` forbidden 范围）**: driver 在 implement 简报中明确 070 契约文件（`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`）允许写、136 本线 `contracts/` 目录只读，按此口径执行 T023。
- **`a3-F003`（T004 状态脊写路径）**: driver 明确 `SPINE_WRITE_MODE=transport`，E2 baseline 写 `test-evidence/implement.jsonl` 传输行，由 driver 合并进状态脊，crew 不直接写 `.specify/state/**`。
- 其余 deferred M/L：implement 相关任务及 review 阶段按 G5 豁免纪律逐条裁决；不改变本阶段 Analyze Gate = PASS。

## 5. Coverage / Feature Linkage / Constitution / Metrics

### 5.1 Coverage（实测，无 `--freeze`）

实测命令：`python3 .specify/scripts/python/account-clause-coverage.py --spec-dir /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/136-sdd-loop-efficiency/.specify/specs/136-sdd-loop-efficiency`（不带 `--freeze`）。

实跑尾部 summary 摘要（rc=1，`status: uncovered`，23 error(s) / 1 warning(s)）：

```text
UNCOVERED-FR: FR-023
FR uncovered: 23

companion (must be non-empty on a green run): claimed clauses 0, scanned files 454, clause universe 3589, FR universe 23
  [clause-uncovered] pass (785) — 785 uncovered, 0 beyond the frozen baseline
  [fr-uncovered] fail (23) — 0 of 23 FRs cited from citation groups
  [clause-unparsable] fail (107) — 107 files yield no clause id under the owner's forms; 1 of them declare a positive form, which is parse doubt and is never read as zero-and-covered
  [coverage-baseline-delta] pass (0) — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block
23 error(s), 1 warning(s)
status: uncovered
```

如实解释：`PD/CB/PA/TI` 域前缀条款在 `clause_extract.py` 下判为 `md-none`（0 extractable），这是 `plan.md` R-13 / PA13 已披露的权衡（owner: `.specify/register.md` 的 `REC-080-03` open 项；`pre-analyze-check.py` 对此只发 `clause-form` advisory 而非阻塞）。因此 `fr-uncovered` lane 报 23 条 FR 未被 `C-` 引用组认领——该已知读缝不修改共享检查器，也不改 `requirements.md` 的外部 `C-xxx` 引用。本特性 46 条契约条款的手工映射由 `tasks.md` 的 `## Clause Coverage` 表给出：已核对表中 46 行齐全且引用 `PD-01…PD-09`（9）/ `CB-01…CB-14`（14）/ `PA-01…PA-13`（13）/ `TI-01…TI-10`（10）与 `contracts/` 四文件 46 条条款一一对应（14+13+9+10=46，每条恰映射一个 owning task）。`pre-analyze-check.py` 实测 `clauses=46`、`fr=23`、`sc=8`（requirements/plan/tasks 三次读数均 fr=23 / sc=8 / clauses=46 / tasks=47 / files=13）。`coverage-baseline.txt` 存在，uncovered 相对基线 delta = 0（785 items baseline-internal，不阻塞）。

### 5.2 Feature Linkage

- Feature **136（SDD Loop Efficiency / SDD 循环效率）**，两载体当前均为 **`Planned`**：`.specify/features.md` 136 行 `Status=Planned`，`.specify/features/136-sdd-loop-efficiency.md` `**Status**: Planned`。
- `.specify/features.md`：`**Total Features**: 128` 与 128 条实际数据行一致；**无 135 行**（`has_135=False`）。

### 5.3 Constitution Alignment

- 26 条原则检查（plan `Constitution Check` 26 行 I–XXVI，每行均带指向域内制品的证据，无自相矛盾行）：**0 CRITICAL 冲突**。
- repair-r1 对 plan-owned 制品/载体的改动均为 **minor**（行级计数一致性：`6→7`、`12→13`、EAS `47→50` 及 3 个 `handoff-governance` 成员行、feature detail 计数/宿主同步；见 `repair-r1-plan-edits.txt` 11 条 `PLAN-EDIT:`，全部 `分类=minor`）。

### 5.4 Metrics 与 Rerun delta

| Metric | Value |
|---|---|
| Resolved Since R1（fixed） | **5** — 3 HIGH：`a1-F001`, `a1-F002`, `a3-F001`（repair-r1 关闭，R2 复核 fixed）+ 2 LOW：`a2-F003`, `a2-F004`（repair-r1 一并 fixed，R2 复核 fixed） |
| New Since R1 | **3**（M=2：`a1-R2-F001`, `a3-R2-F001`；L=1：`a2-R2-F001`） |
| Carried over（R2 deferred） | **21**（M=13，L=8；rejected=0） |
| R2 total M/L | M=15（13 carried deferred + 2 new），L=9（8 carried deferred + 1 new），共 24，全部 disposition=deferred |
| Downgrade rate | 0/3 (0%) |
| Reject rate | 0/3 (0%) |
| Analyze Gate | **PASS**（R2 unresolved CRITICAL=0，unresolved HIGH=0） |
