# Analyze A2 Findings — 135-path-time-positioning

- line: `135-path-time-positioning` · run: `r20261222T101738Z-135a` · package: `analyze-a2` · round: 1
- date: 2026-12-22 · mode: strictly read-only analysis (no existing file modified)
- read domain: `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`
- calibration (format/severity only): `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit

## Findings — 8 total (C=0 / H=0 / M=4 / L=4)

### a2-F001 — Execution Premises 的 Evidence 锚点与 research.md 实测记录不一致（EP-002 核心读数无源）

- id: a2-F001
- severity: MEDIUM
- category: inconsistency（证据溯源漂移）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `plan.md:446`（EP-002）、`plan.md:447`（EP-003）、`plan.md:450`（EP-006）；`research.md:16`（M-05）、`research.md:19`（M-08）、`research.md:20`（M-09）、`research.md:21`（M-10）、`research.md:26`（M-15）
- statement: EP-002 以 `verified` 记录环境前提，但所引 `research M-05/M-15` 在 `research.md` 中不含任何被引读数；EP-003 所引 M-09 与所述声明层读数无关；EP-006 把 `pin-audit.py 841 行` 归到 M-08/M-10，该读数实际只在 M-05。audit 所记的 EP-002 上游注记在 plan 的 EP-002 行（Evidence/Decision 列）不可见。
- evidence:
  - `plan.md:446`（EP-002 Evidence）：`research M-05/M-15：pyproject.toml requires-python = ">=3.8"；python3 --version Python 3.11.11；既有 declaration_reader.py / script_interface_cli.py / validate-requirements.py 在本环境只读运行成功`。
  - `research.md:16`（M-05）只记录声明层/脚本 helper 行数（52 facts、contract 121、reader 496、script_interface_cli 642、pin-audit 841、…）；`research.md:26`（M-15）只记录主仓 HEAD 与 `.specify/trigger/index.json` 脏文件基线。复算：`grep -nE '3\.11|CPython|pyproject|requires-python' .specify/specs/135-path-time-positioning/research.md` → 0 命中（仅 `plan.md:446` 出现）。
  - `plan.md:447`（EP-003 Evidence）引 `research M-05/M-09`；`research.md:20`（M-09）为 `framework-map` 结构读数，声明层读数只在 M-05（`research.md:16`）。
  - `plan.md:450`（EP-006 Evidence）引 `research M-08/M-10` 并含 `pin-audit.py 841 行`；复算：`grep -n '841' research.md` → 仅 `research.md:16`（M-05）；M-08（`research.md:19`）与 M-10（`research.md:21`）无此读数。
  - `plan.md:446` EP-002 的 Decision 列为 `—`，无上游注记文字；`test-evidence/plan-audit.md` 不在读域（cross-domain，非判定引用）。
- recommendation: 将 `python3 --version`（3.11.11）、`pyproject.toml requires-python >=3.8`、既有脚本只读运行成功补记为 research M-01…M-16 的一条（或改锚到 `test-evidence/plan-measurements.txt` 具体行）；修正 EP-003（去掉 M-09 或改锚 M-05）与 EP-006（pin-audit 841 行改锚 M-05）；在 EP-002 行补齐 audit 的上游注记或回退其 `verified` 状态。

### a2-F002 — R-08 / plan 的「代理模板实测排除」所引 M-11 不含该实测，C-54 依据无实测记录

- id: a2-F002
- severity: MEDIUM
- category: inconsistency（证据溯源漂移）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `research.md:45`（R-08 代理指令面 bullet）、`research.md:22`（M-11）；`plan.md:18`、`plan.md:503`
- statement: R-08 以「（M-11 实测结论）」支撑「`agents/*.agent.md` 无直接写入时间冻结文件内容主张的指令」与「4 份 rendered host copies 与 manifest 漂移」判断，但 M-11 只记录 16 个接线源文件的章节锚点，未记录任何 agents 扫描或 rendered copies/manifest 读数；plan 摘要与 Deliberate deviations 亦以「实测」「C-54 实测依据」引用同一无源结论。
- evidence:
  - `research.md:45`：「代理指令面（0）：实测 `agents/*.agent.md` 无直接写入时间冻结文件内容主张的指令；…避免 4 份 rendered host copies 与 manifest 漂移（M-11 实测结论）」。
  - `research.md:22`（M-11 标题「接线锚点（16 个源文件）」）仅列 workflow/command/skill 锚点与 `_pinning_bullet` 契约，无 agents 内容。
  - 复算：`grep -niE 'agent|rendered|manifest' .specify/specs/135-path-time-positioning/research.md` → 仅 `research.md:13`（M-02 的 agents 20 文件镜像基线）与 `research.md:45`（R-08 自身）；无代理写入主张扫描读数。
  - `plan.md:18`「代理模板实测无直接写入时间冻结内容主张者…故不编辑」；`plan.md:503`「(4) agent 模板不作接线编辑（C-54 实测依据）」均无 M-xx 锚点。
- recommendation: 新增一条 M-row 记录 `agents/*.agent.md` 写入主张扫描命令/命中（及 rendered host copies/manifest 计数），或改锚到已有证据文件；否则将 R-08/plan 的「实测」措辞降为设计判断，避免 C-54 排除建立在不可复算的断言上。

### a2-F003 — Scale/Scope 仍声明已退役的 `templates → .specify/templates` 投影，且计数漏一项 scripts 镜像

- id: a2-F003
- severity: MEDIUM
- category: inconsistency（同一性/范围漂移）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `plan.md:42`（Scale/Scope）；对照 `plan.md:184`、`plan.md:310`、`feature-ref.md:56`、`plan.md:215-290`（EAS）、`plan.md:517`
- statement: Scale/Scope 把 `templates → .specify/templates` 列入本 spec 的镜像投影路径，但本 spec 触达的 3 个 `templates/commands/*.md` 明确没有 `.specify/templates/commands/` 镜像（retired），Mirror Obligations 与 EAS 中也不存在任何 `.specify/templates/` 成员；实现者按 Scale/Scope 可能误建/误检镜像。同句的交付计数（3+18+12+10+7）合计 50，较 EAS `feature-delivery` 51 少 1 个未具名项（`.specify/scripts/python/path-time-positioning.py` 镜像）。
- evidence:
  - `plan.md:42`：「镜像与命令副本投影（`shared → .specify/shared`、`scripts → .specify/scripts`、`templates → .specify/templates` + per-tool 命令副本、`skills/{external,internal} → .specify/skills`）」。
  - `plan.md:184`「no .specify/templates/commands/ mirror — retired」；`plan.md:310`「NO `.specify/templates/commands/` mirror — retired」；`feature-ref.md:56` 同句。
  - 复算：EAS 表（`plan.md:215-290`）内 `grep -c '\.specify/templates'` → 0；awk 计数得 `feature-delivery 51`（`plan.md:517` 亦记 51）。
  - 3（新根）+18（既有源）+12（per-tool 副本）+10（技能镜像）+7（shared 镜像）= 50；补 `.specify/scripts/python/path-time-positioning.py` 镜像 1 才等于 51。
- recommendation: 将 `plan.md:42` 的投影括号限定为 `templates → per-tool copies only（.specify/templates mirror retired）`；并把 `.specify/scripts/python/path-time-positioning.py` 镜像（1）写入计数（或注明 mirror 总数 30 = shared 7 + scripts 1 + skills 10 + copies 12）。

### a2-F004 — data-model E-12 变异演练下限「至少一次」与 plan/R-10/SC-008 的「两项」不一致

- id: a2-F004
- severity: MEDIUM
- category: inconsistency（数量强度漂移）
- propagation_surface: 计划 → 任务 / 实现
- artifact: `data-model.md:72`（E-12 约束）；对照 `plan.md:19`、`plan.md:68`、`research.md:49`（R-10）、`feature-ref.md:100`（SC-008）
- statement: data-model 把变异演练记为「至少一次」，而 plan、Constitution IV 依据、R-10 与 SC-008 证据均要求「两项」（owner 文档关键行删除 + 事实成员篡改/失配）；若任务/守卫按 data-model 较弱口径落地，SC-008 的两项演练记录可能只做一项。
- evidence:
  - `data-model.md:72`：「每类检查有红/绿 fixture；至少一次变异演练使具名守卫转红并可复原」。
  - `plan.md:19`「两项变异演练」；`plan.md:68`「C-58 列 6 个新守卫模块与两项变异演练」；`research.md:49`「至少两项变异演练（owner 文档删除关键行…；事实成员被篡改/失配…）」；`feature-ref.md:100` SC-008 证据「两项变异演练记录」。
  - 复算：`grep -rnE '变异演练' .specify/specs/135-path-time-positioning/{plan,research,data-model,feature-ref}.md`。
- recommendation: 将 `data-model.md:72` 改为「至少两项变异演练（owner 文档变异 + 事实成员篡改/失配，具名守卫转红并可复原）」，与 C-58 / SC-008 对齐。

### a2-F005 — Expected Artifact Set 未列入本 spec 创建/修改的 `test-evidence/` 制品，却声明「Omitted standard members: none」

- id: a2-F005
- severity: LOW
- category: coverage gap
- propagation_surface: 计划 → 任务 / 实现
- artifact: `plan.md:211`（EAS 定义句）、`plan.md:294`（Omitted）、`plan.md:217-290`（EAS 表）、`plan.md:516`（Phase 1 证据行）；`data-model.md:71`（E-12 stage_evidence）、`quickstart.md:7`、`feature-ref.md:102`
- statement: EAS 称枚举「every artifact this spec creates or modifies」且「Omitted standard members: none」，但表内无任何 `test-evidence/` 成员；同一 plan 的 Phase 1 表、data-model E-12 与 quickstart/SC-010 明列 8 个 `test-evidence/` 文件为 plan 阶段证据产物（含已执行命令输出文件与 `overlap-plan.json`），规格子树证据产物因此落在 EAS 变更集账本之外。
- evidence:
  - `plan.md:211`「*Finalized at the plan checkpoint… enumerate every artifact this spec creates or modifies.*」；`plan.md:294`「**Omitted standard members**: none.」。
  - 复算：`awk '/^### Expected Artifact Set/{f=1} /^### Mirror Obligations/{f=0} f' plan.md | grep -c 'test-evidence'` → 0。
  - `plan.md:516` 列 8 文件：`plan-gates.txt` / `plan-measurements.txt` / `plan-audit.md` / `plan.jsonl` / `fact-impact-sweep.txt` / `overlap-plan.json` / `eas-snapshot-<sha>.txt` / `dirty-file-baseline.txt`；`data-model.md:71` 同列 8 项；`quickstart.md:7,182-207` 与 `feature-ref.md:102`（SC-010）依赖之。
- recommendation: 在 EAS 增加 `test-evidence/` 成员行（或一条 collective 行并列出 8 文件），或将其作为显式 omitted class（spec-subtree evidence class）记录理由，而不是「none」。

### a2-F006 — Fact Impact Sweep 的 token 覆盖不完整：F-3 漏 2/7 statement 键，F-4 漏 2/11 结果类别

- id: a2-F006
- severity: LOW
- category: coverage gap
- propagation_surface: 计划 → 任务 / 实现
- artifact: `plan.md:315`（FIS 义务句）、`plan.md:337-343`（F-3）、`plan.md:345-351`（F-4）；`data-model.md:47-53`（E-08 键与值域）
- statement: FIS 声称对每个变更事实执行一次搜索，但 F-3 只覆盖 7 个新 statement 键中的 5 个（未搜 `actions`、`exit_codes`），F-4 只覆盖 11 个结果类别中 9 个连字符标签（未搜 `resolved`、`unreadable`），且未记录排除理由；若既有测试钉住这些字面量（尤其单字 `unreadable`），本 sweep 的零命中/coincidental 读数不完整。
- evidence:
  - `plan.md:315`「The plan author executes one search per changed fact against the test tree…」。
  - `data-model.md:47-53`：7 个 statement 键（`actions`,`anchor_kinds`,`time_input_categories`,`result_categories`,`workspace_observations`,`canonical_form_tokens`,`exit_codes`）与 11 个 `result_categories` 值。
  - `plan.md:337` F-3 pattern = `anchor_kinds|time_input_categories|workspace_observations|canonical_form_tokens|result_categories`（缺 `actions`、`exit_codes`）。
  - `plan.md:345` F-4 pattern = `invalid-locator|unsafe-path|revision-unresolvable|path-absent|not-a-file|content-mismatch|object-missing|not-a-git-repo|anchor-unresolvable`（缺 `resolved`、`unreadable`）。
- recommendation: 补记 `unreadable`（及必要的 `actions`/`exit_codes`/`resolved`）搜索读数，或逐项写明按噪声下限排除的理由（例如通用词仅按带连字符标签检索），使「每事实一搜索」声明闭合。

### a2-F007 — 大写/混合大小写十六进制时间 token 在 V-01…V-28 中无结果类别归属（仅 format 路径被 R-04 钉住）

- id: a2-F007
- severity: LOW
- category: underspecification
- propagation_surface: 计划 → 任务 / 实现
- artifact: `data-model.md:19`（E-03 约束）、`data-model.md:94-125`（V 表，尤其 V-06 `:103`、V-07 `:104`）；`research.md:34`（R-04）
- statement: E-03 声明「大写/混合大小写十六进制不属提交 ID 类」，R-04 只把 `format` 对该输入的拒绝钉为 `invalid-locator`（exit 1）；V-01…V-28 没有任何一行规定 `parse`/`resolve`/`check` 遇到大写/混合大小写 40/64 位十六进制时间 token 时归入哪一封闭结果类别（`invalid-locator` 还是 `revision-unresolvable`）。契约 C-19/C-20 不在读域，未核对。
- evidence:
  - `data-model.md:19`：「…大写/混合大小写十六进制不属提交 ID 类；区间/相对表达式/reflog 等 `invalid-locator`（FR-006、FR-010）」。
  - `research.md:34`（R-04）：`format` 拒绝「缩写/可变 ref/大写或混合大小写十六进制（`invalid-locator` exit 1）」。
  - V 表：V-06（`data-model.md:103`）枚举 `..`、`~`、`^`、`@{`、括号/通配/空白/控制字符；V-07（`:104`）只述 40/64 位 ID 与仓库对象格式长度不符 → `revision-unresolvable`；均未覆盖大小写 hex。
- recommendation: 在 V 表新增一行或扩展 V-06/V-07，明确 `parse`/`resolve`/`check` 对非小写十六进制时间 token 的类别与退出码（按 R-04 语义应为 `invalid-locator` exit 1），并同步检查契约 C-19/C-20。

### a2-F008 — 5 个设计制品均无显式 Readers / Reading scenario 声明

- id: a2-F008
- severity: LOW
- category: underspecification（文档写作纪律）
- propagation_surface: none
- artifact: `plan.md:29,79`、`research.md:1-56`、`data-model.md:1-125`、`quickstart.md:1-213`、`feature-ref.md:1-123`
- statement: 5 个域内制品均未提供显式 Readers / Reading scenario 声明块；最接近的只有 `plan.md:29` 的「受众与受益类」fidelity 段落与 `plan.md:79`「owner 文档对基准读者写作」，不是可定位的读者声明。其余写作纪律项通过：单一真实 H1、无残留 placeholder、无第一人称 deliberation、`plan.md:4` 有 Requirement → Feature stamp（其余 4 文件为 `**Feature**` 行）。
- evidence:
  - 复算：`grep -niE 'reading scenario|readers|读者声明' .specify/specs/135-path-time-positioning/{plan,research,data-model,quickstart,feature-ref}.md` → 无声明块（仅 `plan.md:29,79` 的「读者」字样与 `declaration_reader` 类标识符）。
  - 写作纪律正向复算：`grep -nE 'TODO|TKTK|FIXME|XXX|\?\?\?|待补|待定|TBD'` → 5 文件 0 命中；每文件 H1=1（`plan.md:184` 的 `#` 行位于 fenced code block 内，非标题）；第一人称检索仅命中罗马数字/`I-xx` 等标识符。
  - stamp：`plan.md:4`「**Requirement → Feature**: `135-path-time-positioning` → Feature 135 Path-Time Positioning…」；`research.md:3`、`data-model.md:3`、`quickstart.md:3`、`feature-ref.md:3-4` 仅 `**Feature**` 行。
  - 纪律 owner 不在读域（cross-domain），仅按派发域重点核查存在性。
- recommendation: 在各设计制品首部增加一行紧凑的 `Readers` / `Reading scenario` 声明（或指向统一写作模板的锚），并统一 `Requirement → Feature` stamp 形态（若纪律要求全 bundle 一致）。

## Coverage Summary

- Constitution Check: 26 行（I–XXVI）= 25 Pass + 1 Partial（XIV，`plan.md:78`）↔ Complexity Tracking 唯一行（`plan.md:495`）↔ Decision Tension T-002（`plan.md:111-120`）三处互指一致；`Gates Status`（`plan.md:92`）与 Re-check（`plan.md:94`）读数一致。
- Decision Tensions: 章节位置正确（Constitution Check 之后、Project Structure 之前，`plan.md:96`）；T-001…T-004 的 7 字段齐全（decision / antithesis / binding_constraints(pole_a+pole_b) / discriminating_evidence / expected_sacrifice / revision_trigger），ID 唯一递增；expected_sacrifice 的 `SC-00X Source ↑/↓` 解析与 `validate-decision-tensions.py` 判定属 cross-domain（requirements.md / test-evidence/plan-gates.txt 未读）。
- Expected Artifact Set: 实测 74 成员 = 11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target（`plan.md:517` 一致）；`Declaration form: standard`；`Omitted standard members: none`；lifecycle target present（`plan.md:292`）；16 接线源文件 + contract/framework-map + 30 镜像/副本、6 新守卫 + 4 重钉均覆盖。缺口见 F3、F5。
- Mirror Obligations: 10 行（`plan.md:300-311`），21 源 ↔ 7 shared + 1 scripts + 10 skills + 12 per-tool copies=30 映射完整；含编辑前基线读数（M-02/M-03）与「无 NEW drift」判据（`plan.md:298`、`feature-ref.md:46`），未写死绝对绿。
- Fact Impact Sweep: F-1…F-11 均含 pattern/scope/command/hits/affected|coincidental 分类；`affected: 4` 节点（F-6 三个测试文件 + F-7 `test_stage_class_wiring.py`）与 EAS `pinned-test` modify 行（`plan.md:285-288`）及 `feature-ref.md:107` 一致。token 覆盖缺口见 F6。
- Execution Premises: EP-001…EP-006 五列齐全；EP-005 `unverified` 与 docs-only E3（`plan.md:37`、`research.md:49`）一致；EP-001/004/005 锚点有据；EP-002/003/006 锚点漂移见 F1。
- Inherited Blockers: 11 个依赖产物声明（`plan.md:458-468`）；15 条抽取源行 + 1 条零行读数 = 16 行，均 `not-applicable`/`this-slice`，与 `research.md:23`（M-12）15 条一致。
- Phase 1 Design Artifacts Summary: `data-model.md` 实测 12 E / 17 I / 28 V；`quickstart.md` 实测 9 场景 S-1…S-9（S-2…S-7 均具前提/预期结果/route (b)/Teardown；S-1/S-8 前提与 Teardown；S-9 teardown 边界）；4 契约 62 条款属 cross-domain（`contracts/` 未读），内部复算 14+19+15+14=62，`feature-ref.md` §4 覆盖全部 C-01…C-62，FR 23 行与 SC 10 行唯一连续，且 SC 条款列表（`plan.md:525-534`）与 `feature-ref.md:93-102` 逐行一致。
- Q-01 / Q-02: 事实 7 statement 键及键序在 plan/research/data-model/feature-ref 一致；退出码 0/1/2 与 `2>1>0`、CLI 旗标（R-03 ↔ PA2 ↔ quickstart 命令）一致；16 源文件 + framework-map 3 行 + 镜像/副本一致；agents 排除（C-54）在 plan/feature-ref 口径一致但实测锚点缺口见 F2；不改 instructions 节（`plan.md:41,73`）、不新增命令/技能/存储/运行时/依赖一致；投影漂移见 F3。
- Feature linkage / lifecycle: `plan.md:4` Requirement → Feature stamp 在位；plan/research/feature-ref 一致记录两载体 `Draft → Planned`、状态上限 `Planned`（不得 `Implemented`）；实际两载体文件（`.specify/features.md`、`.specify/features/135-path-time-positioning.md`）属 cross-domain 未读。
- Same-author audit closure: `test-evidence/plan-audit.md` 属 cross-domain 未读；plan 内引用位于 `plan.md:55,80,86,94,516`；域内可见残余为 EP-002 证据锚点未闭合（并入 F1）。
- Writing discipline: 每文件单一真实 H1；0 残留 placeholder；无第一人称 deliberation；Readers/Reading scenario 缺失见 F8。

## Systemic Observations

- Cluster A（measurement provenance，F1+F2）：research M-01…M-16 缺少被引用的环境/代理实测读数，锚点漂移到相邻 M 行；仅作簇级观察，不提升任一单行严重级。
- Cluster B（scope/count drift，F3+F4+F5+F6+F7）：叙述性摘要/次要表与权威表（Mirror Obligations、EAS、SC-008、E-08/V 表）存在局部漂移；均为 MEDIUM/LOW，未达 CRITICAL/HIGH。

## Cross-domain non-judgmental references

`requirements.md`、`contracts/*.contract.md`、`test-evidence/{plan-audit.md,plan-gates.txt,plan-measurements.txt,overlap-plan.json}`、`.specify/features.md`、`.specify/features/135-path-time-positioning.md`、`tests/**`、feature/template owners — 均不在本包读域，未读取作判定依据。

## Validation & Overflow

- Validation wave: 0 CRITICAL / 0 HIGH → MEDIUM/LOW skip validation（按 calibration）。
- Overflow: none（8 findings ≤ 10 域预算、≤ 50 报告上限）。
- Fast-fail: ANOMALY: 未发现异常
