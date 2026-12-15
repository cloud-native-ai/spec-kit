# Feature Detail: 决策反题与反指标契约（Decision Tension Record）

**Feature ID**: 076
**Name**: 决策反题与反指标契约（Decision Tension Record）
**Description**: 为计划阶段的承重决策引入可判定的反题契约——强制记录最强反题、双方不可让渡约束、判别性证据、预期反指标与重开条件；并把自我改进流程的证伪尝试升级为机器可读的执行结果（含反空真自检）。
**Status**: Ready for Review
**Created**: 2026-10-29
**Last Updated**: 2026-10-29（plan 阶段：`.specify/specs/076-decision-tension-contract/` 下 plan.md / research.md / data-model.md / quickstart.md / feature-ref.md + 8 份契约（34 条款）落盘。设计结论：owner `shared/guidelines/decision-tension.md`（新建）持有六字段形态与判据；模板章节锚定在 `## Constitution Check` 的**直接后继**（标题序断言，实测「Constitution Check 之后、Complexity Tracking 之前」有两个满足位故不可判定）；analyze 新通道取字母 **I**（checklist 通道已占 H），随通道改动两条计数行；`expected_sacrifice` 解析为 `<SC-NNN> Source <↓|↑>` 单值；两个校验器只读、标准库、退出码 0/1/2；ADR 断链复用校验器的记录索引函数（一条实现两处消费）；两个封闭面按「只增不改」处理，计数行是唯一被改写的行。plan 自身是 DTR 首个实例（`T-001` 判定者＝脚本 vs 接收方 agent、`T-002` 封闭文法 vs 自由文本，六字段齐备）。验证：pre-analyze-check `--stage plan` decision=pass（errors=0）；FR 车道 26/26、uncovered 0；镜像六对 ok；术语别名 0 命中；定向契约测试 70 passed；Constitution Check 18 项全 Pass。偏离：`create-new-plan.sh` 因 `CWS_LIB_BASH_HOME` 未设置退出 1（脚本本身不含分支切换逻辑，被抑制的是模板复制）→ 按模板就地填写；模板尚未含该章节，属实现阶段改动。)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 076（决策反题与反指标契约（Decision Tension Record））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 076（决策反题与反指标契约（Decision Tension Record））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

**Last Updated (tasks)**: 2026-10-29（tasks 阶段：`.specify/specs/076-decision-tension-contract/tasks.md` 落盘，27 个任务行按 5 个用户故事分组（US1–US3 P1 / US4–US5 P2），Setup 1 行、Polish 7 行；34 条契约条款由 15 行 `[green:]` 认领且同文件内条款序随行序递增；`coverage-baseline.txt` 在 claims 落盘后冻结（495 名，base `412b4245`），account-clause-coverage 报 `status: ok`、claimed 34、beyond-baseline 0、FR 26/26；`validate-tasks.py` PASS（0 error / 0 warning）；`decomposition-check --mode tasks` proceed（task_count 27 ≤ 40）；`pre-analyze-check --stage tasks` decision=pass（errors=0）。状态保持 `Planned`。）

**Last Updated (checklist)**: 2026-10-29（checklist 阶段：`checklists/readiness-2026-10-29.md`（就绪清单）与 `test-evidence/checklist-stage-checks.md`（阶段检查留档）落盘，commit `cde66c0b`。阶段检查复跑 `validate-requirements.py`（`status: ok`，287 行 / 34 定义行 / 4 shared strings，即 26 FR + 8 SC）与 `sync-mirrors.py --check` / `regen-command-copies.py --check`（均退出 0，作为改动前基线）；本阶段未新建或删除 FR / SC / 契约条款 / 任务行，因此 `coverage-baseline.txt` 不重冻结。状态保持 `Planned`。）

**Last Updated (implement, part 4/4 — closing segment)**: 2026-10-29（`/speckit.implement` 收尾段 T021–T027 全部闭合，27/27 行 `[X]`、零 `[~]`、零 `[ ]`；状态按 `shared/workflow/feature-integration.md` 状态机与 Pre-Status-Flip Gate 由 `Planned` 推进为 **`Implemented`**。设计落点见 § 实现期留痕。`verification.md` 的 SC-001…SC-008 八行全 `pass` 并各带 sha256 绑定证据行。三条偏差/披露如实记录于同节：① `tasks.md` T027 与 DoD-8 的「状态保持 `Planned`」与该文件第 6 行「`Implemented` 属 `/speckit.implement`」及状态机 owner 自相矛盾，按 owner 推进并在 `tasks.md` 内联更正；② Feature 051 C-11(b) 的余集裁决（补指令面指针而非改契约）；③ 指令面指针不进 live `.specify/instructions.md`（段级非破坏合并的实测行为）。）

**Last Updated (review #2)**: 2026-10-29（`/speckit.review` 复核轮，基准 `1298aef7`）：两段重跑并**重写**两份记录（非追加）。逐条复核 review #1 的 F1–F6 与代码段两条 important，全部确认关闭；F9 更正、F10 撤回、F7/F8/F11/F12 未动。本轮新发现 F13（P1）/F14（P2），两者都由修复自身引入或暴露。状态门三条件全满足 → `Implemented → Ready for Review`；代码段 1 条 `important` 待作者答复（不阻断），段裁决 `not-evaluated`（127 个跳过路径不计覆盖信用）按 owner 规则 8 两处披露。判据面：12 条独立探针 + 76 条特性契约测试 + 两个框架只读自检。）

## Overview

spec-kit 的改进侧已有「批评和自我批评」纪律：SI-3C 要求每个改进提案在派发前携带一条可执行的证伪尝试（`shared/guidelines/critique-and-self-critique.md`）。但**决策侧没有对应装置**——`templates/plan-template.md` 不含反题、取舍或预期代价章节；ADR 的 `Alternatives` 事后撰写且不参与任何门禁；`/speckit.analyze` 只检测不一致，不回答「哪个冲突是主要的」。结果是：选了一个方向，却没有留下任何可判定记录说明「没选另一条会付出什么」。

本特性补两件事：

1. **决策反题与反指标契约（DTR）**：每个承重决策（不可逆 / 跨团队 / 高爆炸半径 / 与宪法原则相关）记录一条六字段张力记录；结构由确定性校验判定，语义由两位复核者按同一判据复现。
2. **证伪执行化**：把 SI-3C 的证伪尝试产物从「一句话 + verdict」升级为四元组（attempt / exit_code / observation / would_go_red_if），使「跑过」与「声称跑过」在工件上可区分。

本特性同时补齐 `docs/concepts/prompt-to-graph.md` §6 自陈的缺口一「指标没有强制成对（无 counter-metric）」在计划层的落点。

**术语裁决（2026-10-29 用户确认）**：对外一律使用工程词——DTR、唯一承重张力（`decision`）、`binding_constraints` 的双极、双方约束能否同时满足、`revision_trigger`；内部理解用别名不进本文件正文，只保留在文末 § 附的映射表，遵循 `shared/guidelines/user-facing-comprehension.md`。

## Latest Review

**Review #2 — 2026-10-29 @ `1298aef7`（通过，`Implemented → Ready for Review`）.** 两段重跑并各重写记录：过程段 `.specify/specs/076-decision-tension-contract/review.md`、代码段同目录 `code-review.md`（上一轮记录轮转为 `code-review-20261029T125405Z.md`）。复核结论：review #1 的 6 条阻断/重要项（F1 P0 + F2…F6 P1，含代码段 1 blocking 与 2 important）**全部关闭**，且 F1 以可执行探针复核（owner 自带示例逐字喂校验器 → exit 0）而非采信修复轮声称；F9 就地更正、F10 撤回（评审方算术错误）、F7/F8/F11/F12 保持 roadmap/deferred。本轮新发现 2 条：F13（P1，`N/A` 逐条判据在程序里多出两条声明面未写的形状规则——余部 ≥8 字符、单行只许出现一个触发名——导致按模板写出的合规 `N/A` 被误拒且诊断错误；同一内容加粗通过、不加粗被拒，说明下限量的是标记而非内容）、F14（P2，通道的严重度在文档表与程序常量两处定义，消费契约仍只列 per-label counts，SC 实际读的 `channel.high` 未提及）。代码段：changed 138 / judged 11 / skipped 127 / gap 0，`gate=allow`、`blocking_entries=0`；段裁决 `not-evaluated`（跳过的 127 个路径不计覆盖信用），按状态机 owner 规则 8 不阻断并两处披露。状态门三条件全满足，故推进为 `Ready for Review`；代码段 1 条 `important` 待作者逐条答复（同意/不同意 + 理由），不阻断。证据：引用，as-of 2026-12-15，source: `test-evidence/review2-probes.txt`（12 条独立探针）、三份特性契约套件实跑 76 passed、`sync-mirrors.py --check` 六对 ok、`regen-command-copies.py --check` rc=0。

**Review #1 — 2026-10-29 @ `7d3ebb58`（拒绝）.** 过程段 P0×1（F1 owner 未声明行文法）/ P1×5（F2 `N/A` 失败开放、F3 两标签无类、F4 SC-002/003 由测试自写证据、F5 checklist 缺口无闭环、F6 指针按作者目录解析）/ P2×6；代码段 blocking×1 + important×5。状态门第三条件不成立 → 保持 `Implemented`，判决文字 `blocking-unresolved`。

## Key Changes

1. **规范 owner** `shared/guidelines/decision-tension.md`：六字段 DTR 的输出形态、可采纳判据、拒绝形态、触发门槛与相邻 owner 边界，只在此定义；其他落点以路径引用，不复述。
2. **模板落点** `templates/plan-template.md` 增 `## Decision Tensions`：当计划含 ≥1 承重决策时必填，每条张力对应一个 `T-NNN`。
3. **分析检测** `/speckit.analyze` 增结构通道：承重决策缺 DTR、六字段不全、`expected_sacrifice` 无法映射到已声明的测量来源 → HIGH。
4. **证伪四元组** `shared/guidelines/critique-and-self-critique.md` 与 `shared/workflow/self-improvement-workflow.md` SI-3C：attempt / exit_code / observation / would_go_red_if；缺失或无法反空真即拒收。
5. **ADR 引用** `docs/decisions/template.md` 的 `Alternatives` 段引用 `tension_id`，不复制内容。
6. **复杂度门控**：DTR 只对承重决策强制，按 `shared/guidelines/task-complexity-rubric.md` 分级，trivial 任务不触发。
7. **确定性校验**：结构校验走既有 `scripts/python/`，不新增运行时（宪法 IX）。

## Implementation Notes

- 不新增存储：DTR 搭在 plan 工件上；证伪四元组搭在提案已有载体上（SI-4 派发载荷、SI-7 intervention 记录）。
- 不新增 `/speckit.*` 命令：DTR 由 `/speckit.plan` 填、`/speckit.analyze` 查、`/speckit.review` 复核。
- 与 requirements/clarify 的分工：需求阶段的分歧走 `clarify` 与 interview 账本（已有 `conflicts` 与翻供传播）；DTR 只承接「方向已定之后的技术取舍」。
- 与 `derivation-definitions.md` C5 的关系：C5 管「两个来源冲突时不得取平均」，DTR 管「一个决策的反面是什么、代价是什么」；两者共享「判别性问题」形态但对象不同，各自 owner 不复述。
- `expected_sacrifice` 必须可测量且能映射到 requirements 的 Measurement Sources；无法测量时该决策不满足承重门槛，降级为普通取舍。
- 术语对外用工程词；内部别名的唯一落点是本文 § 附 的映射表，不得进入正文或任何分发面。

### 规划落点（2026-10-29 plan 阶段）

- **analyze 通道取字母 `I`**：`SKILL.md` 的 checklist 通道已占用 `H`，新通道不可复用该字母。`detection-and-severity.md` 侧改动的行只有计数标题（`## The seven passes` → `## The eight passes`），它与新增通道小节同属 FR-014 声明的允许差异集；`SKILL.md` 的通道枚举句另行同步（这是指针更新，该文件不在 FR-026 指定的两个闭合面内）。
- **ADR 断链复用校验器的记录索引函数**：不为 ADR 另写第二个记录解析器；`dtr-tension-id` 与 ADR 断链契约测试共用一条实现。
- **`expected_sacrifice` 单值**：值中出现第二个 `SC-NNN` 即判解析失败，否则「代价」失去单值语义、SC-001 的一次记录一条来源无法计数。
- **plan 自身即首个夹具**：`T-001`（判定者＝确定性脚本 vs 接收方 agent）与 `T-002`（封闭文法 vs 自由文本）用未来校验器要解析的同一文法书写，实现期直接复用为夹具。
- **两处偏离已披露**：`create-new-plan.sh` 因 `CWS_LIB_BASH_HOME` 未设置退出 1（脚本本身不含分支动作，被抑制的是模板复制）→ 按模板就地填写；模板尚未含 `## Decision Tensions`，属实现阶段改动。

### 任务分解（2026-10-29 tasks 阶段）

- **增量顺序**：US1（owner + 模板锚点 + 张力校验器）是 MVP；US3（四元组）与 US1 无耦合、可交换顺序；US2 / US4 / US5 均消费 US1 的校验器或 owner 判据，以 `[blockedBy:]` 固定先后；Polish 承担术语与闭合面守卫、镜像收尾、零新增机制判定与 quickstart 实跑。
- **无 `[P]` 行是测量结论**：所有测试行向同一 `notes/red-first-evidence.md` 追加记录，实现行或改同一文件、或需要前一行已落盘才能让断言通过（模板的指针必须解析到已存在的 owner）。
- **守卫切片的定位**：术语与闭合面两个切片对已完成树做前后差异断言，属迁移/回归例外，排在全部源改动之后，不作红先行声称；新行为组（两个校验器、模板锚点、分析通道、四元组 owner）全部红先行。
- **条款分区**：owner 拆两行（C-1…C-4 / C-5…C-8），validator 拆两行（C-1…C-3 / C-4），analyze 通道拆两行（C-1…C-4 / C-5），quartet 三行（C-1…C-2 / C-3…C-4 / C-5），mirrors 四行（C-1…C-4 各一行）——每条款恰好一行。

### 实现期留痕（2026-10-29 implement 阶段，四段收口）

- **设计落点（全部按 plan 原文落地，零改道）**：唯一 owner 是 `shared/guidelines/decision-tension.md`（US1 段建，六字段 + 四条可采纳判据 + 封闭拒绝清单与判定者分工 + 承重四类触发 + 相邻 owner 边界 + 消费者指针形）；落点是 `templates/plan-template.md` 的 `## Decision Tensions`，位置由标题序断言钉死为 `## Constitution Check` 的直接后继；分析通道是 `skills/internal/analyze-artifacts/references/detection-and-severity.md` 的 `### I.` 小节（计数行 `## The seven passes` → `## The eight passes`，`SKILL.md` 第 5 步枚举同步）；证伪四元组是 `shared/guidelines/critique-and-self-critique.md` 的 `### 产出形态:四元组(封闭四字段)` 小节（既有「每个提案一条证伪尝试」段逐字保留，SI-3C 仍为指针形、未复述字段）；ADR 槽位落在 `docs/decisions/template.md` § `## Alternatives` 的 `tension_id` 引用位。
- **确定性交付面**：两个只用标准库、只读、退出码 0/1/2 的校验器 —— `scripts/python/validate-decision-tensions.py`（六标签封闭集、三条跨标签优先级、`<SC-NNN> Source <↓|↑>` 单值解析、`index_records` 供 ADR 断链复用）与 `scripts/python/validate-falsification-quartet.py`（四字面键、`raw:` 前缀、首次 `red:` 切分、封闭六拒收原因）。校验器只输出 verdict，不提议改写。
- **测试面**：三个契约文件 34 + 16 + 16 = **66 passed**（`test_decision_tension_contract.py` 新增场景 F / G 两个实现后守卫切片）；两个守卫均做过变异反向验证——向 owner 注入别名使 F 变红、改写 `detection-and-severity.md` 基线行使 G 变红，revert 后 git status 为空（`test-evidence/t021-scenario-fg-guards.txt`）。定向守卫套件在 P3 的 131 passed 之后未出现新增失败。
- **SC 裁决**：SC-001…SC-008 八条全 `pass`，见 `verification.md`（每条带 `sample_id` / `evidence_path` / `evidence_sha256` / `verdict=pass` 四字段证据行）。**SC-002 / SC-003 的披露**：analyze 通道是「检测通道」而非程序，其报告由程序 verdict 在该通道自己的 HIGH-or-0 映射下渲染成快照（`notes/analyze-sc003/S3-*.md` 四份 + `D-1/D-2/D-3` 三份）；`/speckit.analyze` 的叙述层未在本段做整链实跑，且无任何 SC 依赖该叙述层——通道没有语义打分面。
- **零新增机制**：命令清单（`templates/commands` 与四个工具副本目录的并集，按命令名归一）27 = 27、added/removed 皆空；`pyproject.toml` 与基线 `ac63fe8c` 逐字节相同；进程 / 服务 / 调度器 / 评分器载体两侧均 0；两个校验器非标准库导入为空（`test-evidence/zero-new-mechanism.txt`）。
- **镜像与闭合面**：`sync-mirrors.py --write` 后 `--check` 六对 `ok`，FR-025 表七对（九个文件，含 `templates/instructions-template.md`）逐一 `cmp` 字节相同；`regen-command-copies.py --check` 仍 OK 且命令副本零增删（`test-evidence/sync-mirrors-check-after.txt`）。两个闭合面相对 `ac63fe8c`：集合外删除/改写行 **0**；条目计数 拒绝形态 4→4、边界声明 6→6、消费者清单 4→4、通道 A–G→A–G+I、DO-NOT-FLAG 6→6、严重度四值域 4→4（`test-evidence/closed-set-delta.txt`）。
- **quickstart 实跑**：S1–S5 全绿（S1 用本特性自己的 `plan.md`，`scanned: 275 lines, 2 record(s)`；S2 12/12；S3 4/4；S4 11/11 + 双 `red:` 定点夹具；S5 镜像与术语），证据 `test-evidence/quickstart-s1-s5.txt` 与 `notes/quickstart-run.md`。

#### C-11(b) 裁决（Feature 051 契约余集，2026-10-29 implement P1）

新建 `shared/guidelines/decision-tension.md` 会让 Feature 051 的 C-11(b) 余集断言红（新 guideline 没有指令面指针 → `test_user_facing_comprehension_section.py::test_c11_no_dangling_guideline_pointer_on_either_instruction_surface` 报 `['decision-tension.md']`，证据 `test-evidence/anomaly-c11b-guideline-pointer.txt`）。**裁决：补指针，不改契约。** 依据是 C-11(b) 自身明文——它禁止第 4 个名字、并预期「补上指针只会让余集变小、不误报」。实现方式是在 `templates/instructions-template.md` § `Task Complexity Rubric` 补一行指向 owner 的指针（plan.md § Analyzer Remediation 第 18 行，分类 `substantive` 的 `PLAN-EDIT`，已先行声明）。补后该守卫套件 **11 passed**。

#### 指令面指针披露（同一 C-11(b) 裁决的交付窗口）

`generate-instructions.sh` 是**段级非破坏合并**：既有段落作为 refresh base 永不改写，只注入 live 文件缺失的模板段落。T024 在 `CWS_LIB_BASH_HOME` 下实跑该脚本，live `.specify/instructions.md` 的 sha256 前后均为 `41fd81a0…`（未变化），脚本自报「live instructions already carry all template sections」，段表里 `Task Complexity Rubric` 行 live 894 B / template 1208 B（delta −314）即实测证据。因此**本仓 live `.specify/instructions.md` 暂不含该行**，它会在该节下次整段收敛（或新项目 `specify init` 整篇渲染）时带入；这不是遗漏，是机制行为。

#### 与 tasks.md 的两处内联更正（同时披露）

- `tasks.md` § DoD 的 DoD-8 与 T027 行原文要求「Feature 076 状态保持 `Planned`」，与该文件第 6 行「`Implemented` 属 `/speckit.implement`」以及 `shared/workflow/feature-integration.md` 的状态机（`/speckit.implement` owns `Planned → Implemented`）自相矛盾。按 owner 推进为 `Implemented`，两处原文已就地加注更正，不静默改写历史措辞。
- `tasks.md` T022 指名证据槽 `test-evidence/scope-set-difference.txt`，本段调用方指名 `zero-new-mechanism.txt`：完整采集与结论落后者，前者留一行指针（不复制内容）。

## Future Evolution Suggestions

- **张力排序算子**：多条 DTR 并存时选出唯一承重张力（因果 / 根源 / 阶段三检验）；须在 DTR 落地并有回放证据后启动。
- **对抗角色异质性契约**：proposer ≠ synthesizer、critic 异源、先独立后交换；属 teams 定义层，不引入调度器。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/076-decision-tension-contract.md
- 任务清单: .specify/specs/076-decision-tension-contract/tasks.md
- 条款覆盖基线: .specify/specs/076-decision-tension-contract/coverage-baseline.txt
- 设计调研：08_工具开发 `artifacts/designs/speckit-decision-dialectic/research-report.md`
- Cross-referenced Feature: .specify/features/107-decision-governance.md — 一般决策项/记录/传递契约（Decision Governance）；它以交叉引用消费本文的 `T-NNN` 六字段，不重定义（107 FR-017），归属不发生转移

## 附：内部别名映射（仅供理解，不进用户界面）

| 矛盾论概念 | DTR 字段 |
|---|---|
| 主要矛盾 | `decision`（一次只允许一条承重张力） |
| 矛盾的主要方面 | `binding_constraints.pole_a` |
| 对抗性 / 非对抗性 | 双方约束能否同时满足（能＝非对抗，须找双赢解；不能＝对抗，须写入 `expected_sacrifice`） |
| 矛盾转化条件 | `revision_trigger` |
