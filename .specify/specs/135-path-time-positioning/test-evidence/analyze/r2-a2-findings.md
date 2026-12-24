# Analyze R2 A2 Findings — 135-path-time-positioning

- line: `135-path-time-positioning` · run: `r20261222T101738Z-135a` · package: `analyze-r2-a2` · round: 2（full re-run）
- date: 2026-12-22 · mode: strictly read-only analysis (no existing file modified)
- read domain: `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`; `test-evidence/analyze/a2-findings.md`（仅 carried disposition/residue）
- calibration (format/severity only): `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
- repair-r1 observed on domain: commit `ffc1b5f42` touched `data-model.md` (E-03 / E-04 / E-06 / V-08 / V-17), `plan.md:51` (PA6), `research.md:34` (R-04); `quickstart.md` and `feature-ref.md` untouched.
- new counts: **C=0 / H=1 / M=1 / L=1**（total new = 3）
- carried dispositions: **fixed=0 / deferred=8 / rejected=0**
- residue: **8**（M=4 / L=4；全部 prior MEDIUM/LOW 仍开放，不重新计为新 finding）

## Carried Dispositions（a2-F001…a2-F008；非新 finding）

| finding_id | prior_severity | disposition | 依据（当前文件位置/行号） |
|---|---|---|---|
| a2-F001 | MEDIUM | deferred | 未修复：`plan.md:446`（EP-002）仍引 `research M-05/M-15`，但 `3.11.11`/`pyproject.toml`/`requires-python` 仅见 `plan.md:446`（grep 复算 0 命中于 research.md）；`plan.md:447`（EP-003）仍引 `M-05/M-09`（`research.md:20` M-09 为 framework-map 结构）；`plan.md:450`（EP-006）仍把 `pin-audit.py 841 行` 归 `M-08/M-10`（841 仅见 `research.md:16` M-05）；EP-002 Decision 列仍为 `—` |
| a2-F002 | MEDIUM | deferred | 未修复：`research.md:45`（R-08）仍写「（M-11 实测结论）」；`research.md:22`（M-11）仅列 16 源文件接线锚点，无 `agents/*.agent.md` 扫描或 rendered copies/manifest 读数；`plan.md:18`、`plan.md:503` 仍以「实测 / C-54 实测依据」引用 |
| a2-F003 | MEDIUM | deferred | 未修复：`plan.md:42`（Scale/Scope）仍含退役投影 `templates → .specify/templates`（对照 `plan.md:184`、`plan.md:310`、`feature-ref.md:56` no mirror — retired）；同句计数 3+18+12+10+7=50 仍漏 `.specify/scripts/python/path-time-positioning.py` 镜像（EAS `plan.md:235` 有该成员；EAS 实测仍 74=11+51+10+2） |
| a2-F004 | MEDIUM | deferred | 未修复：`data-model.md:72` 仍写「至少一次变异演练」；对照 `plan.md:19`、`plan.md:68`、`research.md:49`（两项变异演练）、`feature-ref.md:100`（两项变异演练记录） |
| a2-F005 | LOW | deferred | 未修复：EAS 表（`plan.md:215-290`）`test-evidence` 命中仍为 0；`plan.md:294` 仍为「**Omitted standard members**: none.」；`plan.md:516` / `data-model.md:71` / `quickstart.md:7` 仍列 8 个 test-evidence 产物 |
| a2-F006 | LOW | deferred | 未修复：`plan.md:337`/`plan.md:339`（F-3）pattern 仍只含 5/7 statement 键（缺 `actions`、`exit_codes`）；`plan.md:345`/`plan.md:347`（F-4）仍只含 9/11 结果类别标签（缺 `resolved`、`unreadable`），无排除理由 |
| a2-F007 | LOW | deferred | 部分修复：`data-model.md:19`（E-03）与 `research.md:34`（R-04）现已把这 类输入归 `mutable-ref` 候选、无同名 ref → `revision-unresolvable`（`format` 拒绝为 `invalid-locator`）；但 V-01…V-28 仍未新增/扩展非小写 hex 行（V-06 `:103`、V-07 `:104` 未变），且新词法分段与显式归类自相冲突（另记 a2-R2-F001） |
| a2-F008 | LOW | deferred | 未修复：5 文件 Readers/Reading scenario 声明仍 0 命中（`grep -ciE 'reading scenario\|readers\|读者声明'` → 全 0）；写作纪律正向复算仍通过（code-fence-aware H1 每文件 1；placeholder 0 命中；无第一人称） |

## Residue（仍开放的 prior MEDIUM/LOW；deferred）

- M×4：a2-F001（EP 证据锚点漂移）、a2-F002（C-54 实测锚点无源）、a2-F003（Scale/Scope 投影/计数漂移）、a2-F004（data-model 变异演练下限）
- L×4：a2-F005（EAS 漏 test-evidence）、a2-F006（FIS token 覆盖缺口）、a2-F007（大写/混合 hex V 表缺行，部分修复）、a2-F008（Readers 声明缺失）
- residue counts: 8（M=4 / L=4）；fixed=0 / rejected=0。

## Findings（New Since Last Run；3 total）

### a2-R2-F001 — input_category 词法分段重叠：≥4 位非 40/64 小写 hex 落入 `abbreviated-commit`，与 `mutable-ref` 显式归类及 quickstart S-4 冲突（repair-r1 新引入）

- id: a2-R2-F001
- severity: HIGH
- category: inconsistency（封闭集分类冲突）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `data-model.md:19`（E-03）；`research.md:34`（R-04）；`plan.md:51`（PA6）；对照 `quickstart.md:106-110`（S-4）
- statement: repair-r1 新写入的 `parse` 词法规则把「≥4 位且非 40/64 位小写 hex」归 `abbreviated-commit`，该谓词字面覆盖所有 ≥4 字符的非 40/64 小写 token——包括 4 字符 `HEAD`、branch/tag 名与大写/混合大小写 40/64 位 hex；同句第三分支把「其余可接受输入含大写/混合大小写 hex」归 `mutable-ref`，E-03 尾句亦定「大写/混合大小写十六进制…按 `mutable-ref` 候选」，而 quickstart S-4 期望 `HEAD` 的 `input_category: "mutable-ref"`。同一谓词被两条子句分入两个封闭成员，且把所有 ≥4 字符可变 ref 误归 `abbreviated-commit`。
- evidence:
  - `data-model.md:19`：「（`full-commit` = 恰 40/64 位小写 hex；`abbreviated-commit` = ≥4 位且非 40/64 位小写 hex；`mutable-ref` = 其余可接受输入，含大写/混合大小写 hex）」，同段「大写/混合大小写十六进制不属提交 ID 类（按 `mutable-ref` 候选，无同名 ref → `revision-unresolvable`）」。
  - `research.md:34`（R-04）：「（40/64 位小写 hex → `full-commit`；≥4 位且非 40/64 位小写 hex → `abbreviated-commit`；其余可接受输入含大写/混合大小写 hex → `mutable-ref`）」。
  - `quickstart.md:106-110`（S-4）：`--repo <fixture-clean> --locator "HEAD:src/app.py"` 预期 `input_category: "mutable-ref"`；字面长度 `HEAD`=4 且非 40/64 位小写 hex → 按字面规则应为 `abbreviated-commit`。
  - `plan.md:51`（PA6）仅列闭集名称 `full-commit`/`abbreviated-commit`/`mutable-ref`，未给消歧规则，无法覆盖上述重叠。
- recommendation: 将 abbreviated-commit 谓词收紧为十六进制形状：如「≥4 位小写 hex 且非 40/64 位完整 ID 形状」（或按对象格式「≥4 位且长度 < 完整 ID 长度」且仅小写 hex），明确大写/混合大小写 hex 单属 `mutable-ref`；同步修正 E-03/R-04 并回核契约 C-19/C-20（cross-domain，未读）。

### a2-R2-F002 — V-12/V-14 未限定动作范围：`format` 非法 line/symbol 锚点同时落入 `anchor-unresolvable` 与 `invalid-locator`

- id: a2-R2-F002
- severity: MEDIUM
- category: inconsistency（repair-r1 修复后的作用域冲突残留）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `data-model.md:109`（V-12）、`data-model.md:111`（V-14）；对照 `data-model.md:23`（E-04）、`data-model.md:114`（V-17）、`research.md:34`（R-04）
- statement: E-04/V-17/R-04 把 `format` 的非法锚点（含 `line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符）钉为 `invalid-locator` exit 1 并显式「不使用 `anchor-unresolvable`」；V-12/V-14 未限定动作，仍无条件把这两类输入判为 `anchor-unresolvable` exit 1。对 `format` 输入非法 `line`/`symbol` 锚点的同一对象，两条校验规则给出互斥类别。
- evidence:
  - `data-model.md:23`（E-04）：「`format` 不访问仓库：非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符）按语法/种类/形状违规记 `invalid-locator`，不使用 `anchor-unresolvable`」。
  - `data-model.md:114`（V-17）：「format 非规范时间或非法锚点 → `invalid-locator`（exit 1）；format 非法路径 → `unsafe-path`（exit 1）」。
  - `data-model.md:109`（V-12）：「`line` 值非 `[1-9][0-9]*`、越界、空 blob（行数 0）、含前导零/正号非法 | `anchor-unresolvable`（exit 1）」；`data-model.md:111`（V-14）：「`symbol` 非 ASCII 标识符或全文整词命中 0 次或多次 | `anchor-unresolvable`（exit 1）」；两行均无 action 限定。
- recommendation: 为 V-12/V-14 加动作范围限定（如「非 `format`」）或注「`format` 见 V-17 / E-04」；同表 V-13（heading 语义命中）一并核对动作边界，使 V 表与 E-04/V-17 的作用域一致。

### a2-R2-F003 — quickstart S-3 route (b) 条款括号漏列 C-19 与 C-46（本场景示例自引）

- id: a2-R2-F003
- severity: LOW
- category: inconsistency（追溯链漂移）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `quickstart.md:67`（S-3 Route (b)）；`quickstart.md:89`、`quickstart.md:96`（示例预期）；对照 `feature-ref.md:96`（SC-004）
- statement: S-3 的 route (b) 声明守卫钉住「（C-28、C-30、C-31、C-33）」，但同一场景示例预期分别写「由 C-19/C-30 钉住」与「由 C-33/C-46 钉住」；C-19、C-46 未列入 route (b) 条款括号，route 声明与示例自引不一致。`feature-ref.md:96` SC-004 含 C-19、C-46，故为 S-3 声明行遗漏。
- evidence:
  - `quickstart.md:67`：「Route (b)：`tests/contract/test_path_time_positioning_engine.py`（C-28、C-30、C-31、C-33）」。
  - `quickstart.md:89`：「实现后预期（由 C-19/C-30 钉住）：rc 1；`result: "invalid-locator"`…」；`quickstart.md:96`：「实现后预期（由 C-33/C-46 钉住）：rc 2；`result: "not-a-git-repo"`…」。
  - `feature-ref.md:96` SC-004 条款含 C-19、C-46；`quickstart.md:38,102,130,151,164` 其余场景 route (b) 括号覆盖各自示例引用。
- recommendation: 将 `quickstart.md:67` 括号改为「C-19、C-28、C-30、C-31、C-33、C-46」，与两处示例预期及 SC-004 对齐。

## Coverage Summary

- Constitution Check: 26 行（I–XXVI）= 25 Pass + 1 Partial（XIV，`plan.md:78`）↔ `Gates Status`（`plan.md:92`）↔ Re-check（`plan.md:94`）一致；Partial XIV 唯一行 Complexity Tracking（`plan.md:495`）↔ T-002（`plan.md:111-120`）互指一致；复算 Pass 计数 25。
- Decision Tensions: 章节位于 Constitution Check 之后、Project Structure 之前（`plan.md:96`），直接相邻；T-001…T-004（`plan.md:100,111,122,133`）ID 唯一递增，7 字段（decision/antithesis/binding_constraints pole_a+pole_b/discriminating_evidence/expected_sacrifice/revision_trigger）齐全；expected_sacrifice 的 SC Source 映射属 cross-domain（requirements.md / validate-decision-tensions 未读）。
- Expected Artifact Set: 实测 74 成员 = 11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target（`plan.md:517` 一致）；无重复成员；`Declaration form: standard`（`plan.md:213`）；`Omitted standard members: none`（`plan.md:294`）；Lifecycle target present（`plan.md:292`，两载体行 `:289-290`）；缺口见 residue a2-F005。
- Mirror Obligations: 10 行（`plan.md:302-311`：9 源行 + no-mirror 行）；映射 7 shared + 1 scripts + 10 skills + 12 per-tool copies = 30；与 `feature-ref.md:50-59` 同表；编辑前基线与 `research.md:13-14`、`quickstart.md:14,20` 一致；无 NEW drift 判据在位；Scale/Scope 漂移见 residue a2-F003。
- Fact Impact Sweep: F-1…F-11 连续，均含 pattern/scope/command/hits；`affected: 4`（`plan.md:319`）与 EAS `pinned-test` modify 4 行（`plan.md:285-288`）及 `feature-ref.md:107` 一致；token 覆盖缺口见 residue a2-F006。
- Execution Premises / Inherited Blockers: EP-001…EP-006 五列齐全（`plan.md:445-450`），EP-005 `unverified` 与 docs-only E3（`plan.md:37`、`research.md:49`）一致；EP-002/003/006 锚点漂移见 residue a2-F001。Inherited Blockers：11 个依赖产物声明（`plan.md:458-468`），表 16 行（15 条抽取行 + 1 零行读数，`plan.md:474-489`）与 `research.md:23`（M-12）15 条一致。
- Phase 1 Design Artifacts: `data-model.md` 实测 12 E / 17 I / 28 V（编号唯一全覆盖）；`quickstart.md` 9 场景 S-1…S-9，S-1…S-8 均具前提与 teardown（S-8 内联），S-2…S-7 均有 route (b)，S-3 括号缺口见 a2-R2-F003；`feature-ref.md` §4 FR 23 行（FR-001…FR-023 唯一连续）+ §5 SC 10 行（SC-001…SC-010 唯一连续）；SC 条款列表与 `plan.md:525-534` 逐行一致（0 mismatch）；条款引用 C-01…C-62（无越界 C-63+）。
- FR→条款 / SC→证据: FR→条款 23 行各条款落在所列契约文件区间（C-01…C-14 / C-15…C-33 / C-34…C-48 / C-49…C-62）内一致；SC→证据 10 行与 plan §SC Acceptance Coverage 条款集合一致；4 契约文件本体属 cross-domain 未读。
- Same-author audit closure: plan 内 `plan-audit.md` 引用位于 `plan.md:55,80,86,94,516` 与 `research.md:51`；审计文件本体 cross-domain 未读；域内可见残余为 EP-002 锚点未闭合（并入 residue a2-F001）。
- Writing discipline / readers: 每文件单一真实 H1（code-fence-aware 复算 1）；placeholder 0 命中；无第一人称；Readers/Reading scenario 缺失见 residue a2-F008。
- Feature linkage / lifecycle: `plan.md:4` Requirement → Feature stamp 在位；plan/research/feature-ref 一致记录两载体 `Draft → Planned`、状态上限 `Planned`（不得 `Implemented`）（`feature-ref.md:11,121-122`、`plan.md:66,289-290`、`research.md:25`）；两载体文件本体（`.specify/features.md`、`.specify/features/135-path-time-positioning.md`）属 cross-domain 未读。
- Q-01 / Q-02: 事实 7 statement 键及键序（`data-model.md:47-53`）在 plan/research/data-model/feature-ref 一致；退出码 0/1/2 与 `2>1>0`、11 结果类别、6 canonical_form_tokens、3 exit_codes 一致；CLI 旗标（R-03 ↔ PA2 ↔ quickstart）一致；16 源文件 + framework-map 3 行 + 30 镜像/副本一致；不改 instructions 节、不新增命令/技能/存储/运行时/依赖一致。

## Systemic Observations

- Cluster A（measurement provenance，residue a2-F001+a2-F002）：research M-01…M-16 仍缺被引用的环境/代理实测读数，锚点漂移到相邻 M 行；簇级观察，不提升单行严重级。
- Cluster B（scope/count drift，residue a2-F003…F007）：叙述性摘要/次要表与权威表（Mirror Obligations、EAS、SC-008、E-08/V 表）存在局部漂移。
- Cluster C（repair-r1 introduced，a2-R2-F001+F002）：repair-r1 对 data-model/R-04/PA6 的词法分类与 format 锚点归类的修复面内部产生分类谓词重叠（跨 quickstart S-4）与 V 表未限定动作的规则冲突；属新引入，与 carried 集合分开计。

## Cross-domain non-judgmental references

`requirements.md`、`contracts/*.contract.md`、`test-evidence/{plan-audit.md,plan-gates.txt,plan-measurements.txt,overlap-plan.json}`、`.specify/features.md`、`.specify/features/135-path-time-positioning.md`、`tests/**`、feature/template owners — 均不在本包读域，未读取作判定依据；需回核处已标 cross-domain。

## Validation & Overflow

- Validation wave: 本包为单单元只读分析包（assignment 禁止派发）；1 HIGH + 1 MEDIUM + 1 LOW 记为检测结果，HIGH/MEDIUM 的独立验证待编排侧验证波次执行（未在本包确认）。
- Overflow: none（3 new findings ≤ 10 域预算、≤ 50 报告上限；报告 ≤ 300 行）。
- ANOMALY: 未发现异常
