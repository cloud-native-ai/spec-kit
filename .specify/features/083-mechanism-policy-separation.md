# Feature Detail: 元技能治理：机制/策略分离与技能引用归一化（Meta-Skill Governance: Mechanism–Policy Separation & Skill Reference Grammar）

**Feature ID**: 083
**Name**: 元技能治理：机制/策略分离与技能引用归一化（Meta-Skill Governance: Mechanism–Policy Separation & Skill Reference Grammar）
**Description**: 把「机制/能力」与「策略/职责」的归档边界立为一等原则，并让它经由**元技能与元命令的作者与改进流程**生效（**能力一：机制/策略分离**）；机制侧（判定规则、算法、步骤顺序、可复用方法）归档到技能资产，策略侧（配置、输入、输出、路径与落点）归档到具体运行环境；一个命令或技能必须同时具备两层信息才能执行，策略缺失或含糊时以统一形态向用户索取、并在任何副作用之前停下。**能力二：技能引用文法与归一化**（2026-11-05 scope update）——框架条目「怎么命名一个技能」收成一份唯一 owner 文档 `shared/definitions/skill-reference-definitions.md`：封闭的接受形式集合、确定性归一化顺序、消歧规则与四类失败语义归它所有；五个元技能只声明自己的参数并以路径引用；归一化结果恰为**命令面／技能标识／失败**三值之一的封闭判定，由一份固定 fixture 逐项复算。两个能力共享同一元技能范围判据（C1 谓词），各有独立 owner，互不复制。
**Status**: Ready for Review
**Created**: 2026-11-05
**Last Updated**: 2026-11-05（scope update：并入第二能力「技能引用文法与归一化」，名称随之改为覆盖两个能力的完整名；Feature ID 仍为 083；2026-11-05 implement：T001–T052 全部关闭，`verification.md` 记录 SC-001…SC-009，状态 `Planned → Implemented`；2026-11-05 review：四段 + ARC 完成，`review.md` / `code-review.md` 落盘，两项 P1 代码/测试缺陷就地修复于 `875be2c7`，状态 `Implemented → Ready for Review`）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 083（元技能治理：机制/策略分离与技能引用归一化（Meta-Skill Governance: Mechanism–Policy Separation & Skill Reference Grammar））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 083（元技能治理：机制/策略分离与技能引用归一化（Meta-Skill Governance: Mechanism–Policy Separation & Skill Reference Grammar））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

技能与命令今天解决的是**技能内部**的归档问题：`create-skills` 已有存储位置选项、`${SKILL_HOME}` / `${SKILL_WORKDIR}` 路径约定与「不放进正文的内容」清单，`improve-skills` 已有「`SKILL.md` 是一份契约」「把确定性逻辑落成脚本」两条相邻规则——它们判的是「该放 `SKILL.md` 还是 `references/`／`scripts/`」。没有任何一条规则判**技能与运行环境之间**的边界，于是两类内容可以互相住进对方的地盘：可复用的判定逻辑散落在某个用户目录的运行说明里，或者某个运行环境的绝对路径被固化进技能正文、下次换环境就静默出错。本特性补的就是这条外部边界，并把「缺了策略就停下问」立成执行期义务。

交付面是**元层**，不是存量技能。用户原话开头是「优化所有的命令和技能」，末句又明确「针对元技能和命令……而不是针对当前项目中加载的这些技能」；规格按末句执行（§ Assumptions A7）：原则落进 `create-skills`、`improve-skills`、`merge-skills` 这些用来**操作其他技能**的流程，对成员表之外的既有技能正文零回溯改造。不回溯的做法之所以可行，是因为 `improve-skills` 是存量技能进入本条原则的唯一通道——它是「对账通道」，而不是一次性改写。

**第二能力（2026-11-05 scope update）**：把同一个技能交给元技能处理时，使用者手里的写法五花八门——`improve-skills`、`/improve-skills`、`@improve-skills`、`skill:improve-skills`、规范 `SKILL.md` 路径、技能目录。今天这五种写法由每个元技能各自解释，「`/` 是不是要我直接调用它」「`/speckit.skills` 是命令还是技能」「dev 层与安装层同名算一个还是两个」的答案取决于读到的是哪一份正文。本能力把「怎么命名一个技能」收成一份 owner 文档，五个元技能只声明自己的参数，并让归一化结果成为**命令面／技能标识／失败**的封闭判定。它与能力一同属元技能治理：前者决定「内容归哪一侧」，后者决定「操作对象是谁」——后者不成立时，前者判定的对象都可能选错。

五条用户故事（细节与 SC 归规格制品，此处只记索引）：

- **US1（P1）** 新建技能时强制区分两层，误置当场被拦下：`create-skills` 的收尾校验新增一条可定位的判定（点名文件与位置），两类误置各自给出改正方向，正确分层的技能不误报。
- **US2（P1）** 改进技能时先与运行环境对账：`improve-skills` 把被引用的运行环境文件与技能正文看成同一份契约，「策略来源不明」作为**候选**改进项提出，而不是把现存硬编码当成默认策略继承。
- **US3（P2）** 消费侧：策略缺失时以统一形态提示而不是猜：在任何副作用之前停下，点名缺的是哪一项、为何此刻需要、用户可以怎么提供；区分「策略缺失」与「环境错误」。
- **US4（P2）** 元层成员裁定是封闭、可复算的：一条谓词（「产出改变另一命令或技能的定义/行为」）+ 封闭成员表 + 排除理由，第三方按同一谓词独立判定得到同一结论。
- **US5（P1，第二能力）** 元技能用一份确定的文法识别「这次操作的是哪个技能」：六种写法归一为同一个技能标识、`/speckit.*` 报告为命令面、四类失败各自关闭，且五个元技能对同一输入给出同一个归一化结果。

关键裁决（详见规格 § Assumptions A1–A11、§ Constraints C1–C11 与 § Clarifications § Session 2026-11-05）：

- **Flow Class = `execution`**（行为判据 oracle）：验收对象是 owner 文档的可判定性、元流程的拦截行为与守护测试的红绿，都可机器判；原则正文虽以 Markdown 呈现，但介质不参与判定。`flow-class-check.py --action lookup --unit-id "spec:083-mechanism-policy-separation"` → `execution` / `source: declaration` / exit 0。
- **新建 Feature 083**：复核 013／023／032／036／040／047／050／051／052／053／069／077／078／079／081 无归属，且无「反复吸收同类工作」的兄弟规格前例（绑定前例判定为 create）。
- **C1 谓词逐字保留、全表复算无翻转**：`create-skills`／`improve-skills`／`merge-skills` 纳入；`coaching-skills` 的产出是观察与计划、不改写受训技能，按逐字谓词排除并写理由；`run-skills` 同按排除处置；`/speckit.skills` 只作命令面接线位。
- **原则的名字沿用既有 canonical 词根**：`机制修复 (Mechanism Fix)` / `问题修复 (Problem Fix)` 已把「机制」锚在流程载体上；`Mechanism–Policy Separation` 与二者同族，不新造第三套名字（[[STR-003]]）。本特性拥有的是一条**相反方向的归档边界**，与 Dogfooding owner 的「机制 vs 问题」不是同一事实（C2）。
- **不新增机器**：不新增 `/speckit.*` 命令、不新增校验器、不新增环境变量、不新增目录根、不新增第二套门禁；消费侧提示形态只在 owner 的一个章节定义一次，作者侧判定挂在元技能既有校验步骤。

## Latest Review

- **2026-11-05 review（四段 + Acceptance Reality Check）**：`review.md` 与 `code-review.md` 落盘。过程段 pass（4 P1 / 6 P2；F1 自证式 SC-006 矩阵、F6 029 installed-absolute vs 083 source-canonical 为 decision、F2/F3/F4/F5/F7/F8/F9/F10 逐条处置）；产物段 11/11 覆盖、pass；实现段 smoke `102 passed` / exit 0 / `test-evidence/review-smoke-and-targeted.txt`、pass；代码段 `not-evaluated`（246 changed / 29 judged / 217 skipped with legal reasons / 0 gaps，0 `blocking`，2 `important` 已在 review.md 回答），合入门禁 `allow`。两项 P1 代码/测试缺陷就地修复于 `875be2c7`：① 归一化投影把「源 + 镜像」误判为 `dual-layer`，违反 FR-023(c) / V-33（修复后 SC-006 30/30、SC-009 10 passed，见 `test-evidence/review-sc-006-sc-009.txt`）；② T032 把 078 契约参数 `trainee-name` 改成 `trainee-reference`，两项 078 C1 契约测试转红（恢复后 `test-evidence/review-078-coaching-regression.txt` 18 passed）。另补 SW-05 的零字面承载测试、改正 GM-03 的过时条数与测试名。ARC：`pass 8 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 8`，verdict `agree`。SC-005（supporting）保持 `partial` 13/14，不阻断；SC-002 的 before/after 不可分离按 evidence §7 记 residual risk。`PLAN-EDIT:` data-model GM-03 条数句（非实质）。状态 `Implemented → Ready for Review`。

- **2026-11-05 implement（Part 7 最终段，T049–T052 + 集成）**：T001–T052 全部 `[x]`（开放行 0）。`verification.md` 记录 SC-001…SC-009：八条 `final` 路径全部 `pass`；SC-005（`supporting`）记 `partial`——一位未参与读者答对 13/14，Q-06 与 owner 答案 `待澄清` 不一致，如实记载、不以重跑读者凑满分。闭合门禁逐条落在 `test-evidence/final-gates.txt`：GATE-1 100 passed；GATE-2 失败名集合为空、与实现起点 24 条基线差集为空；GATE-3 六对镜像 `ok`、命令副本零变化；GATE-4 083 归因集与 GM-03 注册允许集同为 10 条（双向差集为空，另披露 raw diff 中 24 条非 083 并发工作线路径，及 GM-03 已由 rows 1–8 扩为 10 条 = rows 1–8 + 19–20）；GATE-5 收尾计数 0；GATE-6/GATE-7 排除成员零机制/策略字面、五消费方各恰一条源路径引用；pre-analyze `decision=pass`、validate-tasks 0 error / 0 warning。运行判定四项量：token 消耗与满意度 `not-evaluated`（无传感面、不编造），耗时 0:16:56（下限），制品正确性 evaluated。无 PLAN-EDIT。
- **2026-11-05 clarify（scope update，Mode A，无人值守，零提问）**：本 Feature 的名称/描述在本轮改名落地（Feature ID 仍 083，绑定不变、邻居 Feature 行未改）。三处待裁项全部落定：① **owner 文档归一化顺序** revised——先剥 `[[STR-005]]` 标签与一个 `@`／`/` 前缀、再判路径或名字，名字通道不再断言字符类，输出恰为「命令面／技能标识／失败」三值（现 owner 文本的顺序使斜杠引用走不到剥前缀、`@/name` 无规则、失败类不可达，已由确定性 fixture 探针钉住；修正归 plan／implement，本轮未改任何未提交的 `skills/` 或 `shared/` 文件）；② **消费方引用路径** 定为源路径 `shared/definitions/skill-reference-definitions.md`，`.specify/` 镜像只作生成物（standalone 以相对框架根解析、不改写拼写）；③ **切片重判**——拆解上限升至 60 后 30 FR 落入单包区间，当初切成 `083a` / `083b` 的唯一前提（零余量）已消失；切片撤销属任务拆分决定，交 plan 更新阶段，`plan.md` / `feature-ref.md` 的早改本轮未提交、未修改。分类覆盖另发现两处缺口（`@name` 在 CLI 形态下的可达性 → 新增 § Constraints C11；命令名的路径形态与名字形态落两类判定 → 新增 Edge Case），一处（`run-skills` 的「名字可省扩展名」与名字通道不剥 `.md`）如实记为未闭合、交 plan 与再一轮 clarify。门禁：`validate-requirements.py` `status: ok`（0 error / 0 warning）、`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0 / advisories=53）；`overlap-check.py` 报 `decision=overlap`（12 行全部为 029／044／051／059／062／063 的既有交付面，083 自身交付 0 个共享根文件，已作为异常行上送）。逐字输出见 `.specify/specs/083-mechanism-policy-separation/test-evidence/clarify-scope-update-gates.txt`。
- **2026-11-05 clarify（Mode A，无人值守，零提问）**：逐条裁决 A1–A10，全部 **ratified**；A8 由绑定动作本身 **superseded**（`Related Feature` 由 `Need clarification` 落为 `083`）。逐个复核 C1–C8：C1 谓词保留、成员表复算无翻转（含 `coaching-skills` / `run-skills` 的排除理由与 `/speckit.skills` 的命令面定位）；C7 的 Feature 候选复核完成并落到 § Clarifications。本阶段未改动任何判据取值、FR／SC／STR 计数与 `Consumed by` 单元格。门禁：`validate-requirements.py` `status: ok`、`overlap-check.py` `decision=clear`、`pre-analyze-check.py --stage requirements` `decision=pass`；逐字输出见 `.specify/specs/083-mechanism-policy-separation/test-evidence/clarify-gates.txt`。

## Key Changes

1. **一等原则 + 唯一 owner**：新增 `shared/definitions/mechanism-policy-definitions.md`，承载双向边界测试（换掉运行环境这段文字要不要改）、两类误置症状（机制误置／策略误置）、归档规则，以及与 `directory-governance` / `dogfooding-definitions` 的引用关系（不复述其内容）。
2. **执行期双输入与统一提示**：两层信息必须同时具备才可执行；策略缺失或含糊时以一条统一形态索取，三要件（缺哪一项／为何此刻需要／用户可照做的提供方式），且必须在任何副作用之前停下。
3. **元层封闭集**：一条谓词 + 封闭成员表 + 排除理由，可被第三方按同一谓词复算。
4. **作者侧落点**：`create-skills` 既有收尾校验与 `improve-skills` 既有调研/候选清单各新增一条同源判定，按「一行判定 + 指向 owner 的路径」形态落地。
5. **零回溯与不新增机器**：成员表之外的既有技能正文逐字节不变（基线 `3ffeb26e`），不新增命令、校验器、环境变量、目录根或第二套门禁。
6. **技能引用文法与归一化（2026-11-05 scope update，第二能力）**：新增唯一 owner `shared/definitions/skill-reference-definitions.md`，拥有封闭的接受形式集合（bare name、`/name`、`@name`、`skill:name`、规范 `SKILL.md` 路径、技能目录路径）、确定性归一化顺序、消歧规则（前导 `/` 只标记命令面而非调用指令；归一化后命中 `/speckit.*` 报为命令面并指向该命令、不得解析成技能；同层镜像命中算一处、两层不同命中才失败；元技能工作项不得被重分类）与四类失败语义；五个消费方（`run-skills` / `create-skills` / `improve-skills` / `merge-skills` / `coaching-skills`）只声明自己的参数并以路径引用 owner、MUST NOT 复制文法；`create-skills` 只「命名」不「解析」的特例在接线处写明。归一化结果是**命令面／技能标识／失败**三值之一的封闭判定（FR-030），由 ≥ 12 行 fixture 逐项复算（SC-006…SC-009）。`.specify/` 下的 owner 与技能镜像都是生成物，由 `sync-mirrors.py` 再生成、不手改、不作为源提交。

## Implementation Notes

- **Two Hats**：本特性改的是框架源（`shared/definitions/`、`skills/external/{create-skills,improve-skills,merge-skills}`、`templates/`）；`.specify/` 下的同名文件是生成镜像，修复方式是重生成（`sync-mirrors.py` / `regen-command-copies.py` 的 `--check` 必须 exit 0），不是手改。
- **本阶段（clarify）只写规格与注册表**：owner 文档、元技能正文与命令模板的落地属 plan／implement 义务（§ Assumptions A9）。
- **不新增第三个路径占位符**：运行环境侧落点由既有 `${SKILL_HOME}` / `${SKILL_WORKDIR}` 约定承载（A3、C3）；`references/` 随技能分发，属机制侧。
- **字节边界**：消费侧提示与作者侧判定都以指针形态接入，复制 owner 的判据表或词表即违反 FR-015。
- **单一所有者状态**：`glossary.md` 与 `features.md` 是单一所有者注册表，本阶段只按本特性需要写 `features.md`；词汇表登记在 plan 阶段声明（见 § Clarifications）。
- **第二能力的实现起点**：工作树中已有一份**未提交**的并发实现（owner 文档 + 五处接线 + `.specify/` 镜像），按 § Assumptions A11 / FR-027 它是**起点而非废弃品**——implement 阶段逐份核验并补齐缺口，MUST NOT 推倒重写；缺口与逐条证据见 `.specify/specs/083-mechanism-policy-separation/test-evidence/requirements-scope-update-concurrent-impl-readout.txt`。
- **本阶段（clarify）不改源**：owner 文档的归一化顺序修正、五处接线的引用路径改写、`.specify/` 镜像再生成都属 plan／implement 义务（Two Hats）；本轮新增的 § Constraints C11 与两条 Edge Case 只写在本特性规格里，由 plan 决定落点。

## Future Evolution Suggestions

- 若 plan 阶段证明「换掉运行环境这段文字要不要改」可机械化，再评估是否把 `create-skills` § 6 的书面判定抽成确定性检查——当前按 A6 不预设脚本。
- 存量技能的迁移保持「不追溯」立场；若日后要让存量技能受本原则约束，正确路径是让 `improve-skills` 的对账通道在实际取证时把候选逐条提出，而不是一次性改写正文。
- 引用文法的**新增宿主提及语法**（例如某种 `%name` 形式）是一次对 owner 的修改，而不是一次对元技能正文的改动；消费方 MUST NOT 各自扩一种「我这还支持」的形式。
- 成员谓词若在 plan 阶段被修订，必须重算全表并在 plan 中记录（C1 的强制条款），不得只改一行。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/083-mechanism-policy-separation.md
- Requirements: .specify/specs/083-mechanism-policy-separation/requirements.md
- Quality Checklist: .specify/specs/083-mechanism-policy-separation/checklists/requirements.md
- Test Evidence: .specify/specs/083-mechanism-policy-separation/test-evidence/

## Related Specifications/Requirements

- `.specify/specs/083-mechanism-policy-separation/requirements.md`（本 Feature 唯一规格，覆盖两个能力：FR-001…FR-018 / SC-001…SC-005 属机制/策略分离，FR-019…FR-030 / SC-006…SC-009 属技能引用文法与归一化）
- `.specify/specs/083-mechanism-policy-separation/test-evidence/clarify-scope-update-gates.txt`（2026-11-05 clarify 三道的逐字输出）、`…-fixture.json` 与 `…-fixture-probe.txt`（归一化顺序的确定性复算载体）
- 相邻 Feature（只引用不改写）：078 Coaching Skills（`create-skills` / `improve-skills` / `merge-skills` / `coaching-skills` / `run-skills` 的 modify 族边界，本特性在边界**外侧**新增作者/改进流程义务）、057 命令技能化分解补全（同一 modify 族的分解先例）、013 Skills Command（`/speckit.skills` 的路由面与历史绑定先例）、036 Dogfooding Practice（「机制 vs 问题」——与本特性的「机制 vs 策略」共享词根、事实不同，见 C2）。
- 第二能力的 owner 与相邻约定（只引用不复述）：`shared/definitions/skill-reference-definitions.md`（接受形式／归一化顺序／消歧／失败语义的唯一 owner）、`skills/internal/run-skills/SKILL.md` § 1（「按名字解析时哪个位置优先」的唯一 owner——引用文法只把写法收成标识，不拥有目录优先级）、`scripts/python/sync-mirrors.py`（`.specify/` 镜像的再生成入口）。
- 被引用的 owner（只引用不复述）：`shared/guidelines/directory-governance.md`（目录能否存在）、`shared/definitions/dogfooding-definitions.md` §1（机制/问题的修复方向）、`shared/definitions/flow-class-definitions.md`（类别判据与声明面）、`shared/guidelines/closed-set-claims.md`（SC-003 的包含性声明形态）、`skills/external/create-skills/SKILL.md` § 2／§ 3（`${SKILL_HOME}` / `${SKILL_WORKDIR}` 约定）。

## Status Tracking

- **Draft**: requirements 落盘并绑定本 Feature（2026-11-05，clarify Mode A）；`validate-requirements.py` `status: ok`、`pre-analyze-check.py --stage requirements` `decision=pass`、`overlap-check.py` `decision=clear`。
- **2026-11-05 clarify（scope update）**：名称/描述扩为两个能力，绑定不变（Feature ID 仍 083）；三处待裁项落定（见 § Latest Review）。状态**保持 `Draft`**——改名与澄清不构成 `Planned` 迁移事件，`Planned` 由 `/speckit.tasks` 阶段登录。
- **2026-11-05 tasks**：`/speckit.tasks` U4 通过（52 任务、单包、30 FR / 60 上限、52 / 80 上限），状态 `Draft → Planned`。
- **2026-11-05 implement**：52/52 任务行关闭（开放行 0），`verification.md` 记录 SC-001…SC-009（八条 `final` 全部 `pass`；SC-005 `supporting` 记 `partial` 13/14）；`final-gates.txt` 逐条记录 GATE-1…GATE-7、pre-analyze 与 validate-tasks。`Planned → Implemented` 的四条件（零开放任务 / 每条 SC 有状态行 / 每条 `final` 为 `pass` / smoke 记录 `pass`）全部满足。
- **2026-11-05 review**：四段（过程 / 产物 / 实现 / 代码）+ ARC 全部完成。四条件（deferred 任务 0 / review evidence 落盘 / `code-review.md` 无 `blocking` / 无 `final` 路径落在 blocked-deferred-fail 且无豁免需求）全部满足；ARC `accept`，`pass` 桶 8/8。状态 `Implemented → Ready for Review`。代码段 `not-evaluated` 是「跳过非代码/生成物/并发线文件」的非结论，按 gate 规则不阻断，已在 `review.md` § 2.1 与本节披露。
- **Planned / Implemented / Blocked / Ready for Review / Completed**: 状态迁移的权威定义归 `.specify/templates/feature-details-template.md` § Canonical Status State Machine；本文件不复述迁移表，只声明当前位置——**当前 `Ready for Review`**。
