# Contract: 确定性守卫、范围边界与写作合规（guard-and-boundary）

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**FR 覆盖**: FR-001, FR-020, FR-022, FR-023
**载体**: `tests/contract/test_analyze_report_persistence.py`（新增守卫）；plan 范围的边界与写作声明

本契约固定确定性守卫的最小用例集、测试执行入口、segmented-run 边界裁定、写作合规与范围闭合声明。

## 条款

- **C-28** (deterministic guard module): MUST 新增确定性、无网络、经唯一测试入口 `scripts/bash/run-tests.sh` 运行的 pytest 守卫模块 `tests/contract/test_analyze_report_persistence.py`，至少覆盖红/绿用例：(a) 报告与 JSONL ledger 真实落盘且最小必填字段可解析（含零 finding 四件文件）；(b) 两轮 fixture 中 carried finding 沿用同一 ID、不重复列旧 ID、新 finding 获新 ID，C/H-only 轮补齐残留行，上一轮已关闭行（`fixed`/`rejected`）按 C-11 保留且已 resolved ID 不被重计为 Carried over、无权威轮的上一轮 `fixed` 行计 Carried over 且补交 valid+`match` 条目成为首个权威轮、re-anchor 新 valid+`match` 条目取代旧权威轮、New/Resolved/Carried over 三桶互斥（新 `fixed`+`match` 归 New）；(c) digest locus `path:line` 与 after-text 匹配通过、结构无效条目判 `invalid`、行漂移/文本变化判 `stale`、缺 digest 判 `missing-digest` 不算 fixed、保留 `fixed` 行携带条目须与权威轮条目一致（不一致且非 re-anchor 判 `invalid`；无权威轮分支按 C-11/C-18 判定）；(d) coverage 命令参数形态被引擎接受（非 exit 2 参数错误）且陈旧 `--spec <spec-dir>` 形态在 7 个 analyze 面计数 = 0；(e) owner 单一定义点计数 = 1（按 FR-014 机械计数谓词与排除清单）且指针可解析（及镜像/分发 parity 或生成器检查）；既有守卫断言 MUST NOT 被削弱；守卫 MUST NOT 依赖模型判断或网络。(FR-020)
- **C-29** (segmented-run scope boundary): segmented-run 每阶段边界全量基线回归在本特性**明确不采纳**——全量测试槽位的时点与顺序由既有两槽位测试预算 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1 拥有（baseline = implement 起点；closure = review 后；implement 内禁止第二次全量；中间阶段用 `targeted-set-v1`）；本特性 MUST NOT 修改该 owner 或新增全量套件运行；若需采纳，须作为修改该 owner 的独立变更走另一条需求/特性；评审记录与文档显式记此边界（SC-009）。(FR-022)
- **C-30** (documentation expression and claims compliance): 新增规范正文的核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现；面向人的消息遵守 User-Facing Comprehension；包含性/稳定性声明（如范围闭合）MUST 满足 Closed-Set Claims 五要件（基线参照物、比较单元、可派生允许差异集、补集断言 + 结构不变量、无未定义聚合词）；计数、路径与行号 MUST 以实测为准并标注日期（不虚构）；requirements 与 plan 为文档型阶段，测试预算记 `not-run-docs-only`。(FR-023)
- **C-31** (test entry, baseline comparison and single-run evidence): 一切测试执行 MUST 经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`；缺省并行档 `-n <effective> --dist load`）；MUST NOT 直接调用解释器级测试命令；守卫与定向/全量运行证据按 `efficiency-model.md` §2.3 记命令、退出码、失败名基线与名称级比较；阶段证据落 `test-evidence/`；执行时全量捕获命令、退出码、stdout/stderr 与时长（Single-Run Evidence Discipline）。(FR-020, FR-023)
- **C-32** (commission fidelity and verbatim input): requirements.md 的 `**Input**` 与 `## 特性切片（逐字自派发简报 §2）` 逐字块 MUST 保持原样（不翻译、不增删改、不概括）；本 plan 的任何委托重述遵守 Commission Fidelity（owner `shared/definitions/commission-fidelity-definitions.md`）；plan 阶段对 requirements 只读，不改写 FR/SC 语义。(FR-001)
- **C-33** (change-set containment claim): 相对 feature base `3152eaa21` 的变更集 MUST 闭合于允许差异集且满足 Closed-Set Claims 五要件：**基线参照物** = feature base `3152eaa21`；**比较单元** = 该基线以来的已修改/新增路径（`git diff --name-only 3152eaa21..HEAD` ∪ 未忽略工作树变更，即 `git status --porcelain` 不含 ignored 路径）；**允许差异集** = 四类并集：① `plan.md` § Expected Artifact Set 的具名成员（36 行手写清单；守卫 `tests/contract/test_analyze_report_persistence.py` 的漂移守卫内嵌一份独立的字面 expected EAS 具名成员清单，解析该表行集合并断言解析表 == 该字面钉——EAS 增删行即红，断言不引用允许差异集定义自身、非循环）；② 路径族「126 spec 产物/证据类」（`.specify/specs/126-analyze-report-persistence/` 下全部文件，含 `tasks.md`、`checklists/**`、`checkpoints/**`、`test-evidence/**`、`notes/**` 与 `coverage-baseline.txt`）；③ Wrap-up 记账记录族（`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/`、`.specify/session/` 下由 Run Determination / Exec Quant / Feedback Record 及 close-out receipt 写入器（`shared/workflow/artifact-commit-step.md` § The receipt）产生的记录，与 FR-004 获准写面「既有 Wrap-up 记账」一致）；④ 本线 observer 实例路径（`.qoder/agents/sdd-observer-126-*` 与 `.specify/agents/instances/sdd-observer-126-*`）；**补集断言与结构不变量** = 允许差异集之外与基线逐字节一致，允许差异集之内通过结构不变量（契约条款可解析、JSONL/JSON 可解析、既有节序列/守卫钉值不变、指针可解析）；**未定义聚合词清零**（不以「其余」「未受影响」等未定义词承载比较）；测试预算 owner（`efficiency-model.md` §2.1 两槽位规则）与既有 spec 目录零改动；不新增守护进程/服务或 `.specify/` 顶层 store。(FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-28 | FR-020 | 守卫模块红/绿用例 (a)–(e) 经唯一入口运行 |
| C-29 | FR-022 | 变更集不含预算规则改动 + 文档显式边界声明 |
| C-30 | FR-023 | 双语/指针/Closed-Set Claims 评审抽查 + 证据文件 |
| C-31 | FR-020, FR-023 | 唯一入口命令记录、失败名比较、E3 行 |
| C-32 | FR-001 | requirements 逐字块比对证据 + plan 不改写 |
| C-33 | FR-023 | 变更集逐路径归类清单（允许差异集四类）+ EAS 漂移守卫字面钉 + 允许集之外为空 |
