# Implementation Plan: 129-docs-evidence-gate — Docs Evidence Gate（文档证据门禁）

**Branch**: `129-docs-evidence-gate` | **Date**: 2026-12-16 | **Spec**: `.specify/specs/129-docs-evidence-gate/requirements.md`
**Requirement → Feature**: `129-docs-evidence-gate` → Feature 129 Docs Evidence Gate（文档证据门禁）
**Input**: Specification from `.specify/specs/129-docs-evidence-gate/requirements.md`（20 FR / 10 SC / 16 assumptions / 8 RS / 6 EP；Clarifications 7 行已回写），`.specify/constitution.md` v1.23.0，本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → 门禁 → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把两条 feedback backlog 原文（`requirements.md` `**Input**` 逐字承载）收敛为可判定、可复算的文档证据门禁修正：

- **evidence 面三处修正（`scripts/python/doc-consistency-check.py`，C-01…C-05）**：(1) 注解行判定改在剥离行内代码后的**散文视图**（等长掩码，保留偏移；围栏代码块既有跳过不变；合法 `source:` 内行内代码仍被解析）；(2) untracked/无提交历史文件以确定性 git 派生基线（`HEAD` 提交日期 `git log -1 --format=%cs HEAD`）判定，禁用 mtime；过期仍报 `as-of-stale`；非 git / unborn `HEAD` 保持显式 `not-evaluated` 降级；(3) pointer-only commit（相对首父只改指针 token 与封闭框架词/标点、其余 token 序列相等且指针 token 有变化）不重置 as-of 基线，基线取最近一次非 pointer-only 内容提交；首提交/混合/空白或标点改动保守按内容提交。
- **validate 豁免/基线（`skills/external/create-docs/scripts/docs-utils.py` + `references/engine-invocations.md` § Validate，C-09…C-16）**：存储 `docs/.speckit/validate-baseline.json`（`entries[]`，条目 `kind`/`path`/`detail`/`note`；前三非空字符串）；身份键 `(kind, path, detail)` 精确多重集一对一；`--baseline <FILE>` 只读读取（缺省不自动加载，缺省 validate 行为不变）；带基线输出保留 `violations` 并增量 `baseline {path, known, new, stale, counts}`，`new` 空 → 0 / 非空 → 1，缺失/畸形 → stderr + 退出 2；显式入口 `--action update-baseline` 输出 `added`/`removed`/`retained` 并保留留存 `note`；validate 只读、陈旧/豁免条目可见。
- **owner 接线与 gate-then-commit（`shared/workflow/expression-gates.md`，C-17…C-22）**：四条规则句（标记判定、untracked 基线、pointer-only 定义与基线、gate-then-commit 顺序/读数）唯一定义点；`G-plan-structure` / `G-implement-structure` 行接线到 `docs-utils.py --action validate --root . --baseline docs/.speckit/validate-baseline.json`（零新增违规：`new` 为空）；结构面 2026-10-24 快照保留为 dated record 并与机制句一致；`expression-gates.md` 只按路径指针引用 validate 基线形态。
- **双身份与守卫（C-23…C-28）**：全部修正先落框架源，`.specify/` 镜像经 `sync-mirrors.py --write` 生成（不手改）；`tests/contract/test_docs_evidence_gate.py` 覆盖八类红/绿用例与端到端场景，经唯一入口 `scripts/bash/run-tests.sh` 运行；既有边界与值域（封闭三值、注记语法、六面封闭集、算子 id、确认门控判据、`structure-baseline.txt`、七态证据）不变；零新命令/服务/登记系统；不批量重盖既有证据标注。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `requirements.md` `**Input**` 原文出现序）：

- `source_span`: `Input backlog 374「doc-consistency evidence face: 任意行含标记字面量即当注解行(未剥离行内代码)」（逐字原文见 requirements **Input**）」` · `kind`: `carried` · `target_span`: `Summary evidence 面修正 (1) / C-01, C-02`
- `source_span`: `Input backlog 374「untracked 文件 not-evaluated」` · `kind`: `carried` · `target_span`: `Summary evidence 面修正 (2) / C-04`
- `source_span`: `Input backlog 374/391「pointer-only commit 重置 as-of 基线」` · `kind`: `carried` · `target_span`: `Summary evidence 面修正 (3) / C-03, C-05, C-18`
- `source_span`: `Input backlog 391「docs-utils validate 无 exemption list/baseline(上游快照 violations 每次重复)」` · `kind`: `carried` · `target_span`: `Summary validate 豁免/基线 / C-09…C-16`
- `source_span`: `Input backlog 374/391 挂载面路径（\`scripts/python/doc-consistency-check.py\`、\`skills/external/create-docs/scripts/docs-utils.py\`、\`shared/workflow/expression-gates.md\`）` · `kind`: `carried` · `target_span`: `Summary 四个编辑面与 Mirror Obligations 表（路径原样保留）`

## Technical Context

**Language/Version**: Markdown（owner 规则与参考文档） + Python `>=3.8` 标准库 only（两个引擎与 pytest 守卫；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）。
**Primary Dependencies**: 零新增——复用 Git CLI（实测 2.43.5：`git log` / `git show` / `git rev-list` / `git rev-parse`）、`scripts/python/sync-mirrors.py`（镜像生成与核对）、`scripts/bash/run-tests.sh`（唯一测试入口）与既有 pytest。
**Storage**: 消费项目内单一 JSON 声明文件 `docs/.speckit/validate-baseline.json`（schema 归 docs-utils 侧；本仓不伪造该数据文件，默认 validate 不加载它）；无新框架存储、无新运行时目录、无新登记系统。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（默认 xdist 形态 `-n <effective> --dist load`，测试路径与参数原样转交）。本阶段为文档型阶段：`targeted-set-v1` 在 stage_base=`68bea8a33` 上无执行面变更，E3 行记 `status=not-run-docs-only`（六项缩减字段，`test-evidence/plan.jsonl`）；只跑确定性门与只读测量（`test-evidence/research-measurements.txt`）。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像）+ 下游项目经既有镜像/init 分发；`tests/` 与规格子树为本仓测试/设计面（不随框架分发）。
**Project Type**: prompt/document framework + CLI 分发包（Markdown 规则正文 + 只读 Python 确定性引擎 + pytest 契约守卫；无 UI、无网络、无常驻服务）。
**Performance Goals**: 无运行时 SLA；evidence 基线解析按受检文件的提交序列逐提交读取 blob（复杂度受该文件历史长度约束）；validate 线性扫描文档空间。
**Constraints**: 变更集 MUST ⊆ `plan.md` § Expected Artifact Set ∪ 规格子树证据类（`requirements.md` SC-010 五要件：基线参照物 = feature base `3152eaa21`；比较单元 = plan 声明的产物类；允许差异集 = Expected Artifact Set 具名成员 ∪ 本特性规格子树证据类；允许集之外与基线逐字节一致；允许集之内通过结构不变量；未定义聚合词清零）；既有值域与边界不变（FR-015）；零新机制/服务/数据文件（FR-019）；镜像由生成器产出；既有守卫零削弱（FR-017）；新/改规范正文满足双语、User-Facing Comprehension 与 Closed-Set Claims（FR-020）。
**Scale/Scope**: 4 个框架源编辑面 + 4 个 `.specify/` 镜像；1 个新守卫测试模块（无既有测试重钉）；plan 设计 bundle：4 份契约（28 条条款）+ data-model + quickstart + feature-ref + research；生命周期载体 2 个（feature detail + 索引行 129）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 设计边界以 Clarifications 为准**：untracked 基线 = `HEAD` 提交日期（Q1）；pointer-only 判据 = token 归一（Q2）；validate 基线文件/旗标/身份/生命周期（Q3）；gate-then-commit 读数三元组（Q4）；四条规则句 owner 切分（Q5）；旧测试钉值边界（Q7）。plan 只细化实现落点，不改变 FR-002…FR-013 语义。
- **PA2 — 散文视图 = 等长掩码**：`prose_view(raw)` 以空格替换闭合行内代码 span 保持偏移，标记偏移在掩码视图上取、字段在原始行上解析（`contracts/evidence-face.contract.md` C-01/C-02）。
- **PA3 — pointer-only 封闭词汇成文**：框架词封闭集（ASCII 不分大小写 `owner` / `pointer` / `see` / `reference` / `ref` / `path`；CJK 精确 `指针` / `路径` / `路径引用` / `见` / `链接`）与封闭标点（反引号、`:`、`：`、`→`、`->`）在 owner 规则句与契约中一致成文；日期形态纯数字段不计路径 token。
- **PA4 — 基线 schema 闭合**：`entries` 顶层唯一键；条目恰含 `kind`/`path`/`detail`/`note`；类型或键集不符即输入错误（退出 2），不静默当作空基线。
- **PA5 — 无既有测试重钉**：Fact Impact Sweep 实测既有断言未钉住缺陷行为（`no commit history` / `update-baseline` / `validate-baseline` 零命中）；新守卫单模块落地，既有断言零削弱。
- **PA6 — 文档型阶段测试预算**：plan 不跑 pytest；`test-evidence/plan.jsonl` 记 `not-run-docs-only`；守卫与场景测试证据留待 implement。
- **PA7 — 消费项目数据文件不入本仓**：`docs/.speckit/validate-baseline.json` 是消费项目声明文件（Q3），本仓不创建；既有 `docs/.speckit/` 机器区（`audit/`、`plans/`、`runs/`、`target-structure.md`）不动。
- **PA8 — 镜像由生成器产出**：四个触达源经 `sync-mirrors.py --write` 投影，基线 `--check` rc 0（M-02）；镜像非 projected 文件，必须 byte-identical。
- **PA9 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象由本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发两个不相交作用域的 fresh-context 只读审计，回传显式异常行；结果落 `test-evidence/plan-audit.md`。
- **PA10 — 事实以实测为准**：本 plan 引用的计数/行号/路径均为 2026-12-16 本 worktree 实测（`research.md` Q1–Q9；`test-evidence/research-measurements.txt` M-01…M-08）；未测项不宣称。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（20 FR / 10 SC）派生；4 份契约 28 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 129 在本阶段 `Draft → Planned`（registry 行 + 详情文件 + `## Planned Delivery` 指针）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托原文（requirements `**Input**`）→ 20 FR → 契约条款；clarify 7 裁决与 PA1…PA10 显式披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 设计给出 `tests/contract/test_docs_evidence_gate.py` 八类红/绿用例（C-25）与契约 C-01…C-28；implement 先红后绿落地，无模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 门禁读数以确定性程序给出（pre-analyze / validate-decision-tensions / decomposition-check / 守卫）；机制侧修复（owner 规则句 + 引擎 + 守卫），非症状抑制 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 绑定 Feature 129（clarify 复扫维持）；状态上限 `Planned`；plan 集由已验证规格派生；`feature-ref.md` 映射可追溯 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与执行（M-01…M-08）；evidence 面行为事实 owner 是脚本代码，规则语义 owner 是 `expression-gates.md`，validate 形态 owner 是 docs-utils 侧 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新 Daemon/linter 服务/登记系统/第二分类数据文件/新命令；复用既有引擎动作、镜像与测试入口；只补最小规则句与一个基线声明文件路径 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新守卫/契约使用小写 kebab-case；基线落既有 `docs/.speckit/` 机器区；无保留文件名占用；规格布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：修正落框架源（scripts / skills / shared），`.specify/` 镜像经 `sync-mirrors.py --write` 投影（不手改）；`expression-gates.md` 修正同时惠及本仓与下游 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `sync-mirrors.py`、`run-tests.sh`、既有 git CLI 与两个既有引擎；零新生成器/构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 直接改善 Task Understanding / Change Validation / Reliable Delivery（门禁可在提交前判定；已知违规可基线化且可见）；claim 以实测读数支撑 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 四条规则句定义点 = 1（`expression-gates.md`）；validate 形态/旗标定义点 = 1（docs-utils + 引用文档 + `--help`）；`expression-gates.md` 只按路径引用基线形态；他处仅指针；镜像为机械副本且可校验 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 新增错误消息（输入错误、降级 reason）指明对象与原因；文档按声明读者面写作，核心概念双语；不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 畸形基线/缺 HEAD/非 git 显式失败或降级而非静默通过；plan 阶段两席同作者审计（A/B）发现均按纠正裁量就地修复并在 `test-evidence/plan-audit.md` 披露 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；临时测量在受制裁根 `.specify/.tmp/` 并清理；`docs/.speckit/` 既有机器区已注册；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 命名取委托原词（`pointer-only commit`、`validate-baseline.json`、`update-baseline`、`--baseline`、`--note`）；路径即语义 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径与旗标名即语义（`validate-baseline.json` / `--baseline` / `update-baseline`）；基线输出分类字段（known/new/stale）直接可读 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小 fixture 测试，经唯一 runner 默认并行档运行；不改 runner 参数；未新增慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 两个引擎保持 `-h`/`--help`/`--version`/未声明选项拒绝；docs-utils 新旗标/动作同趟进入 `_SIG_DECLARED` 与 `_SIG_HELP`；`--help` 零副作用；显式 `--json-out`/`update-baseline` 写点 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在进入与收尾重读规则与目标；方向判定（on-track 等）按驱动协议记录于 `checkpoints/03-plan.md` § Direction audit，审计发现记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；两个引擎为内部机械面（非 human-facing 命令）；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-009）；本 plan 的 Summary 携带 owner 形态 fidelity ledger（封闭字段 `source_span` / `kind` / `target_span`，按原文序） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch 载入：临时探针在 `.specify/.tmp/`（已忽略）并清理；变更集只含预期交付物（Expected Artifact Set）与规格子树证据类 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-16 — 设计产物（`research.md`、`data-model.md`、4 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 28 条契约条款与 FR-001…FR-020 全覆盖（`feature-ref.md` 映射表）；② 契约 C-01…C-28 与 data-model E-1…E-11 / I-01…I-10 / V-01…V-14 一致（身份键、基线日期、读数三元组、生命周期输出字段）；③ 算子行命令格式与 `docs-utils.py --help` 将新增的 `--baseline`/`--action update-baseline` 一致（C-20/C-15）；④ Fact Impact Sweep affected 0（无既有测试重钉）且新守卫进入 Expected Artifact Set；⑤ 变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类，无未定义聚合词。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — pointer-only 判定走逐提交首父 blob 对 + token 归一，而非提交信息关键词启发式

- **decision**: evidence 基线对每个触及文件的提交，取相对首父的旧/新全文做 token 归一比较来判定 pointer-only；首个内容提交日期即基线。
- **antithesis**: 解析提交信息关键词（commit-message keyword heuristic）标记指针提交并在遍历时跳过它们；当仓库历史极深、要求几乎零子进程开销时它更优——只需一次 `git log` 且不逐提交 `git show`。
- **binding_constraints**:
  - pole_a: FR-006/FR-007 要求 pointer-only 定义可机械判定、不读提交信息措辞，且不误放混合改动与内容改动。
  - pole_b: 每次 evidence 判定只做 O(1) 次 git 子进程查询，不逐提交读取历史 blob。
- **discriminating_evidence**: 在 fixture 仓库构造「内容提交 → pointer-only 提交 → 内容变更提交」序列并运行 evidence 面：若第二个提交被严格按首父旧/新全文的 token 归一判为 pointer-only 且第三次报 `as-of-stale`，则 token 归一方案可行（是/否）。
- **expected_sacrifice**: SC-003 Source ↑ 每个受检文件的历史提交逐次触发 `git show` / `git rev-list` 子进程读取，耗时随该文件历史长度线性增长（pole_b 被牺牲）。
- **revision_trigger**: 同一仓库中 evidence 面单次运行因子进程开销超过既有调用预算两倍或连续两个特性出现同文件历史遍历超时 ≥2 次 → 重开，评估在既有 git 面上增加批量 blob 读取优化而不改判据。

### T-002 — validate 基线身份采用 `(kind, path, detail)` 精确多重集匹配，而非 `detail` 归一化匹配

- **decision**: validate 与基线条目按 `(kind, path, detail)` 三元组精确多重集一对一吸收；身份变化即视为新增。
- **antithesis**: 对 `detail` 做归一化（剥离行号/目标文本）后用 `(kind, path, normalized_detail)` 匹配；当上游快照中行号频繁漂移、又希望少维护基线时它更省更新次数——基线刷新频率更低。
- **binding_constraints**:
  - pole_a: FR-009 要求精确身份匹配、无归一化/模糊/前缀匹配；身份变化的违规视为新增，不被旧条目吞掉。
  - pole_b: 基线刷新负担低——`detail` 的纯文本漂移（行号/目标文本变化）不要求维护者刷新基线。
- **discriminating_evidence**: 在 fixture 中把一条既有违规的 `detail`（如行号/目标文本）改掉后带同一基线运行 validate：若该违规落入 `baseline.new`（而非 `known`）且旧条目落入 `stale`，则精确身份匹配成立（是/否）。
- **expected_sacrifice**: SC-004 Source ↑ 任何 `detail` 漂移（行号/目标文本变化）都需经 `update-baseline` 显式刷新基线，`added`/`removed` 读数随之可见（pole_b 的刷新负担被接受）。
- **revision_trigger**: 若连续两个迭代出现同一批违规因纯行号漂移导致基线刷新 ≥2 次且每次刷新后 `new` 归零困难 → 重开，评估在 `detail` 字段内引入机器可判的稳定子键而不放宽身份匹配。

### T-003 — 行内代码剥离采用等长掩码保留偏移，而非删除代码 span 后再解析清洗文本

- **decision**: 以等长空格掩码闭合行内代码 span 生成散文视图，在掩码视图上定位标记偏移、在原始行上从该偏移解析 grade/as-of/source。
- **antithesis**: 直接删除所有反引号 span 后对清洗文本调用既有 `parse_annotation(raw)` 做标记检测与字段解析；当受检行不会在标注字段内使用行内代码（只有标记判定的纯说明文本）时它更简单——一次正则替换即可，无需偏移映射。
- **binding_constraints**:
  - pole_a: FR-002/FR-003 要求标记判定只看散文，但合法标注字段中的行内代码（如 `` source: `pytest -q` exit 0 ``）必须原样保留并可解析。
  - pole_b: 解析路径零新增逐行扫描与偏移映射 plumbing——沿用「清洗即替换文本」的单次正则替换，不改标记定位方式。
- **discriminating_evidence**: 构造同一行先出现行内代码 `` `证据：` ``、后出现散文 `证据：实测…source: \`pytest -q\` exit 0` 的 fixture 运行 evidence 面：若标记取自散文且 source 仍含 `` `pytest -q` `` 并被解析为非空，则等长掩码方案成立（是/否）。
- **expected_sacrifice**: SC-001 Source ↑ 每行在标记判定前增加一次反引号串扫描（O(行长)）并引入散文视图偏移到原始行的映射（pole_b 被牺牲）。
- **revision_trigger**: 若掩码实现导致多反引号 span 误掩码/漏掩码的守卫红例累计 ≥2 次 → 重开，改为显式 span 区间表（start,end）驱动的双游标解析。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/129-docs-evidence-gate/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (Q1–Q9 + M-01…M-08)
├── data-model.md        # Phase 1 output (E-1…E-11 / I-01…I-10 / V-01…V-14)
├── quickstart.md        # Phase 1 output (S-1…S-4)
├── contracts/           # Phase 1 output (4 files, C-01…C-28)
│   ├── evidence-face.contract.md
│   ├── validate-baseline.contract.md
│   ├── expression-gates-wiring.contract.md
│   └── dual-identity-and-guards.contract.md
├── feature-ref.md       # Phase 1 output (FR/SC 映射与镜像映射)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
scripts/python/doc-consistency-check.py        # evidence 面三处修正（框架源）
skills/external/create-docs/scripts/docs-utils.py   # validate 基线分类 + update-baseline（框架源）
shared/workflow/expression-gates.md            # 四条规则句 owner + 算子行接线 + 结构面机制句
skills/external/create-docs/references/engine-invocations.md  # § Validate 基线形态与调用说明
.specify/scripts/python/doc-consistency-check.py       # 镜像（sync-mirrors.py 生成）
.specify/skills/create-docs/scripts/docs-utils.py      # 镜像（sync-mirrors.py 生成）
.specify/shared/workflow/expression-gates.md           # 镜像（sync-mirrors.py 生成）
.specify/skills/create-docs/references/engine-invocations.md  # 镜像（sync-mirrors.py 生成）
tests/contract/test_docs_evidence_gate.py      # 新守卫（C-25 八类用例）
.specify/features/129-docs-evidence-gate.md    # Feature 详情（生命周期载体）
.specify/features.md                           # Feature 索引 129 行（生命周期载体）
```

**Structure Decision**: 在既有 prompt/document framework + Python 确定性引擎结构内落点：修正三个既有框架源 `scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`、`shared/workflow/expression-gates.md` 与一个技能引用文档 `skills/external/create-docs/references/engine-invocations.md`，经既有 `sync-mirrors.py` 生成四个 `.specify/` 镜像；新增单一守卫模块 `tests/contract/test_docs_evidence_gate.py`；不新增顶层目录、服务或登记系统。消费项目的 `docs/.speckit/validate-baseline.json` 是运行时声明数据，非本仓交付物。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/129-docs-evidence-gate/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/129-docs-evidence-gate/research.md` | standard-spec-stage | create | Phase 0 实测与设计输入 |
| `.specify/specs/129-docs-evidence-gate/data-model.md` | standard-spec-stage | create | 逻辑模型 E/I/V |
| `.specify/specs/129-docs-evidence-gate/quickstart.md` | standard-spec-stage | create | S-1…S-4 |
| `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md` | standard-spec-stage | create | C-01…C-08 |
| `.specify/specs/129-docs-evidence-gate/contracts/validate-baseline.contract.md` | standard-spec-stage | create | C-09…C-16 |
| `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md` | standard-spec-stage | create | C-17…C-22 |
| `.specify/specs/129-docs-evidence-gate/contracts/dual-identity-and-guards.contract.md` | standard-spec-stage | create | C-23…C-28 |
| `.specify/specs/129-docs-evidence-gate/feature-ref.md` | standard-spec-stage | create | 交付根与 FR/SC 映射 |
| `.specify/specs/129-docs-evidence-gate/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/129-docs-evidence-gate/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `scripts/python/doc-consistency-check.py` | feature-delivery | modify | evidence 面：散文视图 + untracked 基线 + pointer-only 基线 |
| `.specify/scripts/python/doc-consistency-check.py` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `skills/external/create-docs/scripts/docs-utils.py` | feature-delivery | modify | validate `--baseline` + `update-baseline` + 旗标词表 |
| `.specify/skills/create-docs/scripts/docs-utils.py` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/expression-gates.md` | feature-delivery | modify | 四条规则句 owner + 算子行接线 + 结构面机制句 |
| `.specify/shared/workflow/expression-gates.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/create-docs/references/engine-invocations.md` | feature-delivery | modify | § Validate 基线形态与调用说明 |
| `.specify/skills/create-docs/references/engine-invocations.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_docs_evidence_gate.py` | pinned-test | create | 新守卫（C-25 八类用例；SC-001…SC-008、SC-010） |
| `.specify/features/129-docs-evidence-gate.md` | lifecycle-target | modify | `Draft → Planned` + `## Planned Delivery` 指针 + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 129 行状态 `Draft → Planned` 与 Last Updated |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-16，`research.md` M-02）：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；六对全部 byte-identical（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 140 / shared 140）+ 六条 projection ok。判据为**本 spec 触及的镜像对无 NEW drift**；不写绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `scripts/python/doc-consistency-check.py` | `.specify/scripts/python/doc-consistency-check.py`（pair `scripts → .specify/scripts`，strict） | `python3 .specify/scripts/python/sync-mirrors.py --check` 与编辑前基线比较无新增漂移；`cmp` 逐字节一致 |
| `skills/external/create-docs/scripts/docs-utils.py` | `.specify/skills/create-docs/scripts/docs-utils.py`（pair `skills/external → .specify/skills`，扁平） | 同上 |
| `shared/workflow/expression-gates.md` | `.specify/shared/workflow/expression-gates.md`（pair `shared → .specify/shared`） | 同上 |
| `skills/external/create-docs/references/engine-invocations.md` | `.specify/skills/create-docs/references/engine-invocations.md`（扁平） | 同上 |
| `tests/contract/test_docs_evidence_gate.py`、规格子树、注册表、`docs/.speckit/validate-baseline.json`（消费项目声明，不入本仓） | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include=*.py`）——既有钉住断言的宿主树。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 0`（无既有断言须重钉）；其余全部命中为 `coincidental`。

### F-1 — token: `no commit history`（无历史降级 reason）

- **pattern**: `'no commit history'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'no commit history' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；复核 A-15）。

### F-2 — token: owner 既有 as-of 句 `早于该文件最后一次提交日期`

- **pattern**: `'早于该文件最后一次提交日期'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn '早于该文件最后一次提交日期' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-2b — wording: `last commit`（既有断言/注释措辞）

- **pattern**: `'last commit'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'last commit' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_doc_consistency_checker.py:12` — reason: 模块 docstring 描述既有基线规则，非断言字面量；行为对单内容提交 fixture 不变。
  - coincidental `tests/contract/test_doc_consistency_checker.py:372` — reason: 注释；fixture 为单次内容提交，基线语义不变。
  - coincidental `tests/contract/test_doc_consistency_checker.py:375` — reason: 失败消息文本；断言条件对该 fixture 不变。
  - coincidental `tests/contract/test_doc_consistency_checker.py:393` — reason: 注释；`as-of == 内容提交日期` 仍为新鲜。
  - coincidental `tests/contract/test_doc_consistency_checker.py:397` — reason: 失败消息文本；断言条件不变。
  - coincidental `tests/contract/test_neutrality_budget.py:43` — reason: 无关特性的注释（窗口关闭点）。
  - coincidental `tests/integration/test_expression_line_pilot.py:152` — reason: 注释；该 pilot 的 fixture 以提交日盖章，基线仍取同一日期。

### F-3 — token: `pointer-only`

- **pattern**: `'pointer-only'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'pointer-only' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_expected_artifact_set_contract.py:7` — reason: 另一特性的「pointer-only relation」措辞，与本线 as-of 基线无关。
  - coincidental `tests/contract/test_decision_governance_contracts.py:14` — reason: 同上（pointer-only duty）。
  - coincidental `tests/contract/test_decision_governance_contracts.py:142` — reason: 断言 `pointer-only duty` 字面量（决策治理 owner），与本线无关。
  - coincidental `tests/contract/test_prompt_adherence_owner.py:294` — reason: 无关 owner 的 `pointer-only consumers` 措辞。
  - coincidental `tests/contract/test_dispatch_recipes_tdd_segment.py:9` — reason: 无关特性的 pointer-only TDD order 注释。
  - coincidental `tests/contract/test_dispatch_recipes_tdd_segment.py:82` — reason: 同上。

### F-4 — token: `update-baseline`

- **pattern**: `'update-baseline'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'update-baseline' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-5 — token: `validate-baseline`

- **pattern**: `'validate-baseline'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'validate-baseline' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-6 — token: `--baseline`（新旗标与既有其他工具同名旗标）

- **pattern**: `'--baseline'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include='*.py' -- '--baseline' tests/`
- **hits**:
  - coincidental `tests/contract/test_scan_confirmation_gates.py:119` — reason: `scan-confirmation-gates.py --baseline`，另一工具。
  - coincidental `tests/contract/test_scan_confirmation_gates.py:133` — reason: 同上。
  - coincidental `tests/contract/test_clause_coverage.py:713` — reason: clause coverage 基线的 `--baseline`，与 docs-utils 无关。
  - coincidental `tests/contract/test_clause_coverage.py:883` — reason: 同上（docstring）。
  - coincidental `tests/contract/test_clause_coverage.py:931` — reason: 同上。
  - coincidental `tests/contract/test_clause_coverage.py:1058` — reason: 同上（注释）。
  - coincidental `tests/contract/test_evidence_utils_cli.py:163` — reason: `evidence-utils.py --baseline`，另一引擎。
  - coincidental `tests/contract/test_declared_branch_check.py:129` — reason: `declared-branch-check.py --baseline`，另一脚本。
  - coincidental `tests/contract/test_declared_branch_check.py:167` — reason: 同上。
  - coincidental `tests/contract/test_merge_provenance_gate.py:138` — reason: merge provenance 工具自己的 `--baseline`（docstring）。
  - coincidental `tests/contract/test_merge_provenance_gate.py:212` — reason: 同上（探针调用）。
  - coincidental `tests/contract/test_merge_provenance_gate.py:216` — reason: 同上。
  - coincidental `tests/contract/test_merge_provenance_gate.py:228` — reason: 同上。
  - coincidental `tests/contract/test_merge_provenance_gate.py:243` — reason: 同上。
  - coincidental `tests/fixtures/sdd_loop_efficiency/driver-stall-fixture.py:37` — reason: 测试夹具脚本自己的 `--baseline JSON` 选项（非 pytest 用例）。
  - coincidental `tests/fixtures/sdd_loop_efficiency/driver-stall-fixture.py:531` — reason: 同上（argparse）。
  - coincidental `tests/fixtures/sdd_loop_efficiency/driver-stall-fixture.py:558` — reason: 同上（error message）。

### F-7 — token: 算子 id `G-plan-structure` / `G-implement-structure`

- **pattern**: `'G-plan-structure|G-implement-structure'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'G-plan-structure\|G-implement-structure' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_docs_gate_driver.py:17` — reason: 模块 docstring 描述 077 的 implement 算子；id 不变，`test_the_driver_names_the_implement_operator_and_copies_no_other` 只读 driver 文件，不改。
  - coincidental `tests/contract/test_docs_gate_driver.py:83` — reason: 常量 `IMPLEMENT_OPERATOR = "G-implement-structure"`；本线不改 id。

### F-8 — token/count: 结构面既有基线钉值 `violations = 3`

- **pattern**: `'violations\s*=\s*3'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'violations\s*=\s*3' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_expression_gates_doc.py:420` — reason: 钉住 owner 结构面 dated 快照字面量；C-21 要求保留该快照为 dated record，文本不删。
  - coincidental `tests/contract/test_expression_gates_doc.py:421` — reason: 同上（失败消息）。

### F-9 — token: `证据：`（注记标记，既有 fixture 与 docstring）

- **pattern**: `'证据：'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn '证据：' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_doc_consistency_checker.py:26` — reason: 模块 docstring 语法说明；非受检文档。
  - coincidental `tests/contract/test_doc_consistency_checker.py:64` — reason: `CLEAN_DOC` fixture 完整标注（散文标记）；既有语义不变。
  - coincidental `tests/contract/test_doc_consistency_checker.py:323` — reason: `_evidence_doc` fixture 模板（散文标记）。
  - coincidental `tests/contract/test_expression_gate_wiring.py:448` — reason: 该测试自己的 fixture 文档完整标注。
  - coincidental `tests/contract/test_document_structure_gate.py:109` — reason: 该测试 fixture 的标注行。
  - coincidental `tests/contract/test_document_structure_gate.py:399` — reason: 该测试 fixture 的缺 source 标注行。
  - coincidental `tests/unit/test_doc_consistency_rules.py:231` — reason: 畸形 as-of fixture 的散文标记。
  - coincidental `tests/unit/test_doc_consistency_rules.py:243` — reason: 非 git 降级 fixture 的散文标记。

### F-10 — wording: `docs-utils.py --action validate`（既有调用形态引用）

- **pattern**: `'docs-utils.py --action validate'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'docs-utils.py --action validate' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_docs_gate_driver.py:351` — reason: 断言 `efficiency-model.md` 含该调用形态；该文件不改。
  - coincidental `tests/contract/test_docs_pattern_discipline.py:10` — reason: 模块 docstring 说明引擎复用面。
  - coincidental `tests/integration/test_expression_line_pilot.py:96` — reason: pilot 调用串（不带 `--baseline`）；缺省行为不变。

### F-11 — token: `_SIG_DECLARED`（script-interface 声明块字面量）

- **pattern**: `'_SIG_DECLARED'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn '_SIG_DECLARED' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/unit/test_document_utils_pdf_interface.py:147` — reason: 断言另一脚本（document-utils pdf 接口）的 `_SIG_DECLARED = ()`；与 docs-utils 无关。

## Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `expression-gates.md` 与两个引擎可被修正，且既有结构/算子/CLI 守卫允许同趟更新与新增断言 | M-01/M-08：三文件在位（1756 / 1008 / 190 行）；既有守卫 `test_c05`/`test_c06`/`test_c15`（动态读 `--help`）取证；`requirements.md` § 现状锚点 | verified | — |
| EP-002 | Git CLI 可提供提交历史、blob 与首父关系，从而可确定性计算 untracked 与 pointer-only 基线 | M-04/M-05：`git --version` 2.43.5；`git log --format=... -- <path>` 未跟踪 rc 0 空输出、`git log -1 --format=%cs HEAD` 有效、unborn 与非 git rc 128；`git show`/`rev-list` 既有子命令 | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫并产出名称级失败基线 | 入口与 `--names-out`/`--collect-only` 既有能力本阶段未重跑（测试预算 not-run-docs-only）；implement 阶段自测收集；列为 `unverified` | unverified | — |
| EP-004 | `sync-mirrors.py` 的镜像对子覆盖四个触达文件的源与镜像投影，并可 `--check`/`--write` | M-02/M-03：`--check` rc 0；`MIRROR_PAIRS` 含 `scripts → .specify/scripts`（strict）、`skills/external → .specify/skills`（flat）、`shared → .specify/shared`；四文件均非 `PROJECTED_FILES`（须 byte-identical） | verified | — |
| EP-005 | 既有相关守卫模块在位，且既有断言不被新行为破坏（无须重钉缺陷钉值） | M-01：六模块 28/11/14/21/16/12 个 `def test_`；Fact Impact Sweep F-1…F-11 零 `affected`；`test_expression_gates_doc.py` c15 动态校验算子行旗标 | verified | — |
| EP-006 | pytest `tmp_path` + `git init` 可稳定构造 untracked / pointer-only / 提交日期 fixture，且 `docs/.speckit/` 声明文件路径可写于 fixture root | M-04：git 行为探针在受制裁临时根实测后清理；既有 `test_doc_consistency_checker.py` 的 `_git_repo`/`_git_commit_all` 夹具先例；M-06：`docs/.speckit/` 存在且未被 git 忽略 | verified | — |

## Inherited Blockers

*Owner: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `037`: `.specify/features/037-docs-command.md`, `.specify/specs/037-goal-registry/verification.md`
- `069`: `.specify/features/069-execution-expression-sdd.md`, `.specify/specs/069-execution-expression-sdd/verification.md`
- `077`: `.specify/features/077-doc-sdd-integration.md`, `.specify/specs/077-doc-sdd-integration/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`
- `125`: `.specify/features/125-gitignore-discipline.md`, `.specify/specs/125-gitignore-discipline/verification.md`

三源抽取读数（M-07，2026-12-16 实测）：五份详情均无 `## Deferred` 节；verification 的 `blocked|deferred|partial` 状态行
共 11 行（`069:SC-001_status`…`069:SC-006_status`、`077:SC-002_status`、`077:SC-005_status`、`077:SC-008_status`、
`124:SC-008_status`、`125:SC-009_status`）；`deferred_tasks=` 均为空（0 行）；`037` verification 无状态行。合计 11 行待处置，全部 `not-applicable`。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `069:SC-001_status` | not-applicable | — | this-slice | 069 自身支持路径验收状态（partial），本线不消费其测量；语义边界：分类轴/文档型同构 vs 证据面判定修正 |
| 2 | `069:SC-002_status` | not-applicable | — | this-slice | 同上（partial）；不构成本特性前提 |
| 3 | `069:SC-003_status` | not-applicable | — | this-slice | 同上（deferred）；归档切片既有读法，本线不改 |
| 4 | `069:SC-004_status` | not-applicable | — | this-slice | 同上（deferred） |
| 5 | `069:SC-005_status` | not-applicable | — | this-slice | 同上（deferred） |
| 6 | `069:SC-006_status` | not-applicable | — | this-slice | 同上（deferred） |
| 7 | `077:SC-002_status` | not-applicable | — | this-slice | 077 自身阶段门禁验收状态（partial），本线只增量接线不继承其测量 |
| 8 | `077:SC-005_status` | not-applicable | — | this-slice | 同上（partial） |
| 9 | `077:SC-008_status` | not-applicable | — | this-slice | 同上（partial） |
| 10 | `124:SC-008_status` | not-applicable | — | this-slice | 124 文档模式/索引验收状态（partial）；本线不改 docs 内容/索引纪律 |
| 11 | `125:SC-009_status` | not-applicable | — | this-slice | 125 自身验收状态（partial）；正交特性，本线不改其载体 |
| 12 | — | not-applicable | — | — | 零行读数：`037` verification 无 blocked/deferred/partial 状态行；五份详情均无 `## Deferred`；全部 `deferred_tasks=` 为空。本行处置抽取为空的读数，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-16):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 11 entities（E-1…E-11）+ 10 invariants（I-01…I-10）+ 14 validation rules（V-01…V-14） |
| Contracts | `contracts/` | 4 files, 28 clauses（C-01…C-28）：`evidence-face`（C-01…C-08）、`validate-baseline`（C-09…C-16）、`expression-gates-wiring`（C-17…C-22）、`dual-identity-and-guards`（C-23…C-28） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 流程推演无命令；S-2 本阶段已执行只读基线；S-3 gate-then-commit 逐例声明；S-4 validate 基线生命周期逐例声明） |
| Feature reference | `feature-ref.md` | 5 shared delivery roots + 5 mirror mapping rows（4 source→mirror + 1 no-mirror）+ FR→clause 20 rows + SC→evidence 10 rows + cross-feature boundaries 5 rows + registry/lifecycle |
| Research | `research.md` | Q1–Q9 + M-01…M-08（`test-evidence/research-measurements.txt`） |
| Evidence (evidence-sink class，证据落点类) | `test-evidence/`（本特性规格子树证据类） | research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl |

契约形态读数（2026-12-16，`clause_extract.py` 按条款解析器语义逐文件复算）：四份契约的条款定义行
（`- **C-NN** ...`）均可提取且形态 `md-bold-closed`，clause id 连续 C-01…C-28；`pre-analyze-check --stage plan`
的门读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。
