# Requirements Specification: Plan Fact Impact Sweep & Expected Artifact Set — 计划期事实影响清扫与预期制品集

**Requirement Branch**: `117-plan-fact-impact`  
**Created**: 2026-11-30  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "plan/tasks 事实影响清扫与预期制品集：plan 阶段对特性变更的事实（token/计数/措辞）在测试树中强制 grep，逐条列出受影响的 pinned 测试与预期 re-pin 行（100 REC-T1）；同时在 plan 检查点定稿 expected artifact set（090/099 REC-T1），避免 implement 中补任务行。owner：templates/plan-template、tasks-template、feature-details-template、create-plan skill。来源：Feature 114 自省 coverage 第 37/38 行。稳定优先：模板加法；不改既有 plan 门判据。"

## Related Feature *(mandatory)*

**Feature ID**: 117  
**Feature Name**: Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）

## Overview

本特性把两条被具名延期的模板层建议落成可验收义务（来源：Feature 114 自省 coverage 第 37/38 行，证据根 `/storage/project/cloud-native-ai/ai-harness`，仅作证据源、非运行时依赖）：

| 证据 | 事实 | 对应义务 |
|------|------|----------|
| ai-harness `.ah/specs/100-migrate-skill-prefix/review.md` § 5.1 REC-T1（F1、F6） | 32 行 tasks 漏掉 3 个 pinned 测试；implement 期间补 2 行 re-pin，并 re-pin 了无制品点名的测试；守卫把旧成员名写成活字面量又打红 closure 守卫，代价是一轮全量套件 | FR-001…FR-004（事实影响清扫） |
| ai-harness `.ah/specs/090-loop-state-recovery/review.md` § 5.1 REC-T1（F10–F12、F14） | plan 无 Project Structure 声明；review 分母回退到标准集，`contracts/`、`data-model.md`、`quickstart.md` 缺席成为 review 期意外 | FR-005、FR-006（预期制品集） |
| ai-harness `.ah/specs/099-pre-action-structure-review/review.md` § 5.1 REC-T1（F1） | 声明的 implement 目标集漏掉每个特性都必须编辑的 closure registry（242 条注册行），迫使 DoD-7 void | FR-007（标准生命周期目标） |
| 本仓 review 载荷 `[ARTIFACT_EXPECTED_SET]` 与 `shared/workflow/acceptance-hardening.md` § Review Composition | 预期制品集目前只在 review 期派生（stage 规则 ∪ `plan.md` § Project Structure） | FR-005/FR-006：把定稿前移到 plan 检查点，派生规则 owner 不变 |

两个失效形态同根：**plan 期没有把「本特性会动到的既有事实」与「本特性要交付的制品」变成封闭声明**，于是 review 与 implement 各自重新发现一次。本特性只加宽 plan/tasks/feature-detail 的撰写面与 create-plan 的工作流；既有判据、校验器、门禁语义与任务行格式不变（稳定优先）。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 稳定优先面**：受约束的**生产面**限于四处 owner（`templates/plan-template.md`、`templates/tasks-template.md`、`templates/feature-details-template.md`、`skills/internal/create-plan/SKILL.md`）及其运行时镜像——生产面内零脚本改动、零新门禁、零新存储或注册表；SC-003/SC-004 要求的契约测试模块（`tests/contract/`）与 fixture 树（`tests/fixtures/plan-fact-impact/`）是新增的验证载体，不在该生产面限制之内。
- **A-02 义务形态**：制品类义务由模板段落承载并由契约测试钉住；行为类义务（plan 作者执行清扫）由 create-plan 技能的强制步骤承载，并以 fixture 痕迹取证。不新增自动 grep 引擎——清扫命令与结果随计划落盘，遵守单一运行证据纪律。
- **A-03 预期制品集的单一派生规则**：`stage 规则 ∪ plan.md § Project Structure` 的 owner 仍是 `shared/workflow/acceptance-hardening.md` § Review Composition；本特性只把声明写在**该规则读取的位置**（§ Project Structure 内），不复制枚举、不建第二派生规则。
- **A-04 清扫范围**：当前仓库的测试树（`tests/`），不是本次测试预算的选中子集；pattern 与命令随计划落盘，使清扫可复跑、可复核。
- **A-05 标准生命周期目标**：099 REC-T1 的泛化——仓库若声明了「每个特性都必须创建/更新」的表面（如 closure registry 的一行一文件注册规则），它进入预期制品集；ai-harness 的 `test_skill_prefix_baseline.py` 只是证据形态。**本仓存在此类声明**（clarify 2026-11-30 核实并修正原「无此类声明」读数）：`.specify/features.md` 特性注册表（每特性一行、`Total Features` 与行同改；注册规则 owner 为 `shared/workflow/feature-integration.md` § Feature Binding Rules）加绑定特性详情文件，并由契约测试钉住（`tests/contract/test_spec_feature_binding_integrity.py` 的特性绑定完整性条款、`tests/contract/test_registry_completeness.py` 的注册完整性条款 c3）；本特性的 plan MUST 以标准成员点名它。对未声明此类目标的仓库，模板行为保留显式 `none` 分支（SC-004 的一支）。
- **A-06 非追溯**：既有 plan/tasks/feature detail 不被改写；义务只约束本特性落地后产出的制品。
- **A-07 命名**：四个段名作为跨制品字符串登记在 § Shared Strings，取自建议原文与既有 `[ARTIFACT_EXPECTED_SET]` 术语，不另造同义词。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 事实影响在 plan 一次点名，tasks 一次排入，implement 不再补行 (Priority: P1)

当一个特性会改变测试钉住的事实（token 字面量、计数、措辞）时，plan 阶段对测试树执行一次强制清扫，逐条列出每个受影响的 pinned 测试及其预期 re-pin 行；tasks 阶段把每个条目排成任务行。implement 阶段不再为这些条目补行，也不再靠全量套件才发现它们。

**Why this priority**: 100 F1 的教训——32 行 tasks 漏掉 3 个 pinned 测试，implement 补了 2 行并 re-pin 了无制品点名的测试；此后每个 token/计数/措辞变更都重付同一发现成本。这是本特性最贵、最可测的失效。

**Independent Test**: 在 seeded fixture（改动 1 个 token、1 个计数、1 处措辞，三者各被至少 1 个 pinned 测试钉住）上生成 plan 与 tasks；核对清扫枚举、re-pin 行与 implement 运行记录。

**Acceptance Scenarios**:

1. **Given** 一个会改变被测试钉住的事实的特性，**When** plan 定稿，**Then** plan 记录每类事实的搜索 pattern、实际执行的命令与完整命中结果。
2. **Given** 清扫命中被分类为 affected 的条目，**When** tasks 生成，**Then** 每个 affected 条目至少有一个执行其 re-pin 的任务行，且行内点名当前断言与预期 re-pin 行。
3. **Given** 同一 fixture，**When** implement 运行结束，**Then** 未为 plan 已声明的条目新增任何任务行，未发生计划外 re-pin。
4. **Given** 一条事实执行后零命中，**When** plan 定稿，**Then** 该事实仍记录 pattern 与命令，并给出显式零命中读数——空搜索或未记录不得读作「无影响」。

---

### User Story 2 - 预期制品集在 plan 检查点定稿，review 与 implement 不再各猜一次 (Priority: P1)

plan 在完成前定稿本特性的完整预期制品集：标准 spec 阶段成员加特性专属交付（源码、测试、镜像、文档），并覆盖事实影响清扫命中的 pinned 测试文件与仓库声明的标准生命周期目标；刻意不产出的标准成员以缩减集声明并逐项给理由。tasks 把每个成员映射到 owning 任务行；review 的 artifact 段分母由既有派生规则给出（stage 规则 ∪ plan 声明），plan 的声明只是该并集的一个输入，不单独充当分母。

**Why this priority**: 090 F10–F12/F14 的 review 期意外与 099 F1 的 DoD void 都源于 plan 没有封闭声明；这两类失效直接耗掉 review 或 implement 的一整轮。

**Independent Test**: 三个 fixture——标准集 plan、带理由的缩减集 plan、缺声明 plan；前两者被接受且 tasks 覆盖齐全，第三方被契约测试判红；标准生命周期目标 fixture 的注册行存在。

**Acceptance Scenarios**:

1. **Given** 一个采用标准集的特性，**When** plan 到达检查点，**Then** 声明列出每个成员（路径、类别、创建或修改），无遗漏。
2. **Given** 一个刻意缩减标准成员的特性，**When** plan 到达检查点，**Then** 每个被省略的标准成员都有理由，且 tasks 不为它生成行。
3. **Given** 仓库声明了标准生命周期目标（closure registry 形态），**When** plan 到达检查点，**Then** 该目标以标准成员身份出现，带注册规则，且 tasks 含注册行；仓库无此声明时，plan 明写 `none`。
4. **Given** 已定稿的预期制品集，**When** tasks 生成，**Then** 每个成员映射到至少一个 owning 任务行，存在未覆盖成员时 tasks 不得判完成。
5. **Given** review 的 artifact 段派生分母，**When** 它读取 plan，**Then** plan 的声明是输入的一部分（位于 § Project Structure 内），不产生集合外成员。

---

### User Story 3 - 特性详情给出计划交付投影 (Priority: P2)

特性详情在 plan 之后携带一个投影段：预期制品集与事实影响清扫各一行指针，读特性记录的人无需打开 plan 就能知道「要交付什么、哪些 pin 会移动」，且投影不复制成员清单、测试文本或计数。

**Why this priority**: 特性级记录是长期视图；没有投影，特性详情只能靠重读 plan 重建（090/099 的 review 期重建形态）。它低于 P1 的两项义务，因为 plan/tasks 已闭合主失效。

**Independent Test**: 用更新后的模板实例化一个 fixture 特性详情：投影段存在、两行指针指向 plan；段内无成员清单/测试文本/计数的复述；零命中 fixture 明写 `no hits`。

**Acceptance Scenarios**:

1. **Given** 一个已定稿 plan 的特性，**When** 特性详情实例化，**Then** 投影段以两行指针给出预期制品集与清扫结果，路径指向 plan 的对应段。
2. **Given** 同一特性详情，**When** 检查投影段内容，**Then** 不存在成员名、测试断言文本或计数的复述（机械 grep 为零）。
3. **Given** 一个事实影响为零的特性，**When** 生成投影，**Then** 清扫行明写 `no hits`，不静默留空。

---

### Edge Cases

- **子串巧合命中**：token 出现在无关测试里 → 分类为 `coincidental` 并具名理由；不得静默丢弃，也不得要求无意义的 re-pin。
- **标准成员对该特性不适用**：缩减集声明 + 逐项理由；tasks 无对应行。review 侧分母仍由 `shared/workflow/acceptance-hardening.md` § Review Composition 的既有规则派生（stage 规则 ∪ plan 声明）；本特性不改写该规则，也不另行提供豁免机制。
- **仓库无标准生命周期目标**：plan 明写 `none`；沉默不得被读作 `none`。
- **特性不改任何可钉事实**：清扫仍列出候选事实类别与零命中读数，不得留空段。
- **同一事实被源与镜像两处钉住**：命中逐处列出，re-pin 覆盖两侧（镜像义务）。
- **命中的测试不在本次测试预算的选择子集内**：仍须列入清扫；否则只在全量套件暴露。
- **plan 在 tasks 之后修订**：重新清扫并更新 tasks 映射；旧映射不得保留为有效覆盖。
- **存量制品**：本特性落地前的 plan/tasks/feature detail 不追溯（A-06）。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: plan 模板 MUST 携带强制的「事实影响清扫」段（段名 [[STR-001]]）；plan 作者 MUST 枚举本特性会改变、且测试可能钉住的每类事实——至少覆盖 token/字面量字符串、计数/数字、措辞/短语——并为每条事实记录搜索 pattern 与测试树范围。
- **FR-002**: 每条事实的搜索 MUST 已对测试树实际执行，plan MUST 记录确切命令与完整命中结果；零命中 MUST 以已执行的 pattern 与显式零命中读数呈现。未执行、未记录或不可复跑的搜索 MUST NOT 计为清扫。
- **FR-003**: 每个命中 MUST 被逐条枚举并分类：`affected`（其断言 MUST 被 re-pin）或 `coincidental`（具名理由说明无需改动）。每个 affected 条目 MUST 携带 repo 相对测试路径（可被运行器选择时含 node id）、当前 pinned 文本与预期 re-pin 行（改动后的文本）。任何命中 MUST NOT 被静默丢弃。
- **FR-004**: tasks 模板 MUST 携带强制的 plan 派生覆盖段（段名 [[STR-003]]），把每个 affected pinned 测试映射到至少一个执行其 re-pin 的任务行；存在未认领的 affected 条目时，tasks 生成 MUST NOT 判完成。
- **FR-005**: plan 模板 MUST 携带强制的「预期制品集」声明（段名 [[STR-002]]，位于 § Project Structure 内），并在 plan 检查点前定稿：枚举本 spec 将创建或修改的每个制品——标准 spec 阶段成员、特性专属交付（源码/测试/镜像/文档）、清扫分类为 `affected` 的每个 pinned 测试文件（其断言钉住被改动事实；`coincidental` 命中不是成员）、仓库声明的标准生命周期目标——或显式声明缩减集并逐项给出省略理由。该声明 MUST NOT 推迟到 review 或 implement。
- **FR-006**: 预期制品集的 review 侧派生规则 MUST 继续由 `shared/workflow/acceptance-hardening.md` § Review Composition 拥有；plan 的声明 MUST 落在该规则读取的位置并成为其输入。本特性 MUST NOT 引入第二派生规则、重复枚举或新校验器。
- **FR-007**: 当仓库声明了「每个特性都必须创建或更新」的标准生命周期目标（例如 closure registry 的一行一文件注册规则）时，预期制品集 MUST 以标准成员身份点名它及其注册规则，tasks MUST 含其注册行；仓库无此声明时，plan MUST 记录显式 `none` 读数。
- **FR-008**: tasks 模板 MUST 要求从每个预期制品集成员到至少一个 owning 任务行的覆盖映射（段名 [[STR-003]]；映射动作 = 生产、更新或执行其 re-pin）；存在未覆盖成员时，tasks 生成 MUST NOT 判完成。
- **FR-009**: feature-details 模板 MUST 携带强制的「计划交付」投影段（段名 [[STR-004]]），以指针形态投影 plan 的预期制品集与事实影响清扫：指针路径加声明形态（标准集/缩减集）与清扫结果（已有 affected 条目/`no hits`）；该段 MUST NOT 复述成员清单、命中清单、测试断言文本或计数。
- **FR-010**: create-plan 技能 MUST 把两项义务作为强制工作流步骤：清扫在 plan 定稿前执行，预期制品集在 plan 检查点定稿；plan 阶段的完成报告 MUST 给出这两项读数。既有 plan 阶段门禁的判据与 verdict MUST 保持不变。
- **FR-011**: 稳定边界：本特性 MUST NOT 修改既有 plan 阶段门禁判据或 verdict（`pre-analyze-check.py --stage plan`、Constitution Check）、确认门禁扫描器的模式或其 total、runner/watcher 语义、任务行格式规则。生产面的全部改动 MUST 是模板/技能文本的加法及其镜像；SC-003/SC-004 要求的契约测试模块与 fixture 树是位于该生产面之外的验证载体。
- **FR-012**: 四处 owner 及其镜像的新增文本 MUST 以零新增阻塞命中设计：`scan-confirmation-gates.py` 的实测 total MUST 与改动前基线相等，扫描器模式与豁免集 MUST NOT 被修改。

### Key Entities

- **Fact-impact sweep record（事实影响清扫记录）**：每条被改动事实及其 pattern、测试树范围、执行命令、完整命中；落在 plan 的清扫段内。
- **Affected pinned test entry（受影响 pinned 测试条目）**：测试路径/node id、当前 pinned 文本、预期 re-pin 行、`affected`/`coincidental` 分类；tasks 映射的输入。
- **Expected artifact set declaration（预期制品集声明）**：成员（路径、类别、创建或修改）、缩减集理由、标准生命周期目标、owning 任务行；位于 plan § Project Structure。
- **Standard lifecycle target（标准生命周期目标）**：仓库声明、每个特性都必须注册或更新的表面及其注册规则；无声明时以显式 `none` 记录。
- **Planned delivery projection（计划交付投影）**：feature detail 中指向 plan 两段的指针行，不携带副本事实。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` + pytest（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | 上游工具链（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增依赖 | `scripts/bash/run-tests.sh` | 新增契约测试经该入口运行，失败名零新增 | FR-001…FR-009 | 模板类特性，无运行时库 |
| RS-002 | `scan-confirmation-gates.py` | signed-contract | `.specify/scripts/python/scan-confirmation-gates.py` | 既有模式与 total | `.specify/scripts/python/scan-confirmation-gates.py` | 改动前后 total 相等（基线读数留证） | FR-011, FR-012 | 门禁预算零余量 |
| RS-003 | review 预期集派生规则 | in-scope | `shared/workflow/acceptance-hardening.md` § Review Composition | 不适用（引用，不复制） | `shared/workflow/acceptance-hardening.md` | plan 声明被该规则读取，无第二派生 | FR-005, FR-006 | 指针形态 |
| RS-004 | 模板/技能源与运行时镜像 | signed-contract | `scripts/python/sync-mirrors.py` 的既有对 | 不适用 | `scripts/python/sync-mirrors.py` | 每对镜像字节一致，无新增漂移 | FR-011 | 双帽镜像纪律 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 在 seeded fixture（改动 1 个 token、1 个计数、1 处措辞，三者各被至少 1 个 pinned 测试钉住）上，plan 的事实影响清扫枚举 fixture 植入的全部命中（漏报 0），每个 affected 条目附当前断言与预期 re-pin 行，且记录的命令重跑得到同一命中集。 — **Path**: final
- **SC-002**: 同一 fixture 上，tasks 制品为每个 affected pinned 测试提供至少一个 re-pin 行、为每个 expected artifact 成员提供 owning 行；implement 运行结束后，为 plan 已声明成员新增的任务行为 0，计划外 re-pin 为 0。 — **Path**: final
- **SC-003**: 模板与技能契约测试：plan 模板携带 [[STR-001]] 与 [[STR-002]] 两段，tasks 模板携带 [[STR-003]] 段，feature-details 模板携带 [[STR-004]] 段，create-plan 技能携带两项强制步骤；段或步骤缺失即红（红/绿两相取证）。 — **Path**: supporting
- **SC-004**: 标准生命周期目标 fixture（closure registry 形态、一行一文件注册规则）出现在 plan 的预期制品集且 tasks 含其注册行；无此类声明的仓库在 plan 内被显式记录为 `none`；缩减集 fixture 的每项省略理由存在且 tasks 无对应行。 — **Path**: supporting
- **SC-005**: 稳定性包含性（基线 = 本特性首个实现提交之前的树，随记 SHA）：允许差异集 = 本特性 plan § Project Structure › Expected Artifact Set 声明的全部成员，加本 spec 目录、特性注册表与绑定特性详情文件（按完整文件计）；该声明的成员集在基线上冻结（实现前记录其指纹，序列化 owner：data-model.md I-13），实现期扩张须附记录的 waiver（形态、记录位置与授权 owner：data-model.md E-11）；由 `git diff --name-status <baseline>..HEAD` 导出的实际差异路径集 MUST 是允许差异集的子集（集合外路径为 0）；集合之外（基线树与当前树皆存在的路径）逐字节一致；集合之内无删除或改写既有 plan 门判据、扫描器模式、任务行格式规则，`scan-confirmation-gates.py` 的 total 与基线相等，既有 plan 阶段 gate 在同一 fixture 输入上的 verdict 不变。 — **Path**: supporting
- **SC-006**: 特性详情投影：模板实例产出 [[STR-004]] 两行指针（预期制品集 + 清扫结果），该段内复述的成员名、测试断言文本或计数为 0；零命中 fixture 明写 `no hits`。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: fixture plan 的清扫段、其记录命令的重跑输出、fixture 植入命中清单（plan 阶段落在 `test-evidence/`）。
- **SC-002 Source**: fixture tasks.md、implement 运行记录、经 `scripts/bash/run-tests.sh` 的名称级失败集比较（计划外 re-pin 的身份证据）。
- **SC-003 Source**: `tests/contract/` 下的模板/技能契约测试经唯一入口运行；模板编辑前红、后绿两相记录。
- **SC-004 Source**: closure-registry fixture 文件与其 tasks 注册行 fixture（`tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md`）+ plan/tasks 行；缩减集 fixture 的 plan 行与 tasks 无行读数（`tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md`）。
- **SC-005 Source**: `git diff --name-status <baseline>..HEAD`（允许差异集 = plan § Expected Artifact Set 在基线上冻结的声明成员，加本 spec 目录、特性注册表与绑定特性详情文件；实际差异 MUST 为其子集；扩张须附 data-model E-11 形态的记录 waiver）、被修改段的段级 diff、`scan-confirmation-gates.py` 改动前后 total、`pre-analyze-check.py --stage plan` 在同一 fixture 输入上的前后 verdict。
- **SC-006 Source**: 实例化的 feature-detail fixture 与对该段的机械 grep（成员名、测试文本、计数均为零）。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `## Fact Impact Sweep` | FR-001, plan 模板契约测试 |
| `STR-002` | `### Expected Artifact Set` | FR-005, tasks 展开与 review 派生输入 |
| `STR-003` | `## Plan-Derived Coverage` | FR-004, FR-008, tasks 模板契约测试 |
| `STR-004` | `## Planned Delivery` | FR-009, feature-details 模板契约测试 |

**Citation convention**: 下游 FR/契约/任务引用这些字符串时写 `[[STR-NNN]]`，不复制字面量。

## Clarifications

### Session 2026-11-30（requirements；自裁决，无提问）

- Q: 清扫覆盖哪些事实？ → A: token/字面量、计数/数字、措辞/短语至少三类；plan 作者可识别同类可钉事实，每条记录 pattern 与命令（QA-1）。
- Q: 命中如何处置？ → A: 二分类 `affected` / `coincidental`；coincidental 必带理由，affected 必附预期 re-pin 行（QA-2）。
- Q: 预期制品集的 owner 是谁？ → A: 派生规则仍归 `shared/workflow/acceptance-hardening.md` § Review Composition；声明落在 plan.md § Project Structure 内供其读取，不复制枚举（QA-3）。
- Q: 标准生命周期目标如何落地？ → A: 仓库有声明则列为标准成员并带注册规则与任务行；无声明则显式 `none`（QA-4）。
- Q: 两项义务在哪个时点定稿？ → A: plan 检查点（plan 完成前）；create-plan 技能为强制步骤，tasks 消费其结果（QA-5）。
- Q: feature detail 落什么？ → A: 指针投影段（预期制品集 + 清扫结果两行），零复制成员/命中/计数（QA-6）。
- Q: 稳定边界如何裁定？ → A: 模板/技能加法 + 镜像；不改既有 plan 门判据、扫描器模式与 total、任务行格式；新文本零新增门禁命中（QA-7）。

### Session 2026-11-30（clarify；自裁决，无提问）

- Q: 特性绑定——新建独立 Feature 还是绑定既有 Feature？ → A: 新建独立 Feature 117（Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集））。候选证据：114 是 driver 稳定性面且已 Ready for Review，其自省 coverage 第 37/38 行明记「follow-up feature」；009 Plan Command 为 legacy Completed 且无同类兄弟规格先例；115/116/118/119 为并发线路编号，本仓特性号与 spec 号一一对应，故取 117（QA-8）。
- Q: 本仓是否声明了 FR-007 的「标准生命周期目标」？ → A: 存在——`.specify/features.md` 特性注册表 + 绑定特性详情文件（契约测试钉住：特性绑定完整性 / 注册完整性 c3）；A-05 的事实前提据此修正为「有声明」分支，本特性的 plan 以标准成员点名它；「无声明 → none」分支保留给其他仓库与 SC-004 fixture（QA-9）。

### Session 2026-11-30（plan；自裁决，无提问）

- Q: SC-005 原允许差异集（四处 owner + 镜像 + spec 目录 + 注册表/详情）未含 SC-003/SC-004 必然新增的契约测试与 fixture，闭集声明与同规格其余部分矛盾 → A: 允许差异集改为引用本特性 plan § Project Structure › Expected Artifact Set 的成员声明（以本特性自己的新机制表达稳定性包含性），「集合之外逐字节一致」限定为基线树与当前树皆存在的路径（新增文件不构成既有路径的差异）；其余稳定性断言不变。这是纠正而非新决策：SC-003 Source 已把契约测试落点钉在 `tests/contract/`，FR-005 已要求把清扫命中的 pinned 测试文件列入预期制品集（QA-10）。

## Out of Scope

- 自动 grep 引擎、CI 强制器或新门禁：清扫由 plan 作者执行，模板与契约测试约束其形态与留痕。
- 改写存量 spec/plan/tasks/feature detail（A-06）。
- 修改 review 派生规则、阶段门判据、确认门禁扫描器模式或任务行格式。
- 修复 ai-harness 的业务缺陷；只吸收其流程教训。