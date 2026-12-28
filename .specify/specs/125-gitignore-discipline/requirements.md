# Requirements Specification: Gitignore Discipline（忽略纪律）

**Requirement Branch**: `125-gitignore-discipline`
**Created**: 2026-12-14
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "需要在constitution和instruction中增加一个完整的流程, 需要让speckit框架充分尊重项目中的.gitignore以及其中的pattern, 我经常遇到的一个情况是agent经常会生成一些不符合规范的临时文件,这些文件不被@.gitignore 包含经常会不小心被提交到git中,我希望能够彻底解决这个问题,在一开始的规则中就杜绝这些现象."

## Related Feature *(mandatory)*

**Feature ID**: 125
**Feature Name**: Gitignore Discipline（忽略纪律）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-10）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `046` Confirmation Gate Governance | Implemented | 确认门控两级判据与清单（`confirmation-gates.md`） | 本线只按指针接入其判据，不改其正文；正交 | 不改绑 |
| `083` Meta-Skill Governance | Ready for Review | 机制/策略归档边界 | 与本线的规则落位（owner 页）同向但范围不同：`083` 管技能资产的机制/策略切分，本线管 `.gitignore` 尊重流程与门控 | 不改绑 |
| `091` Automatic git Close-out | Completed | 收口序列、记录提交与推送边界 | 相邻消费方：收口提交同受暂存门控约束；`091` 不拥有 `.gitignore` 纪律 | 不改绑 |
| `111` General Best Practices | Ready for Review | 随 `shared/` 分发的通用最佳实践内容模块 | 与本线无重叠：本线交付规则正文、流程与守卫 | 不改绑 |
| `124` Documentation Pattern Discipline | Ready for Review | 文档空间 R1/R2 内容与索引纪律 | 正交：`124` 管 `docs/` 内容形态与导航，本线管版本控制忽略纪律与流程 | 不改绑 |

裁定理由：无候选 Feature 以「尊重项目 `.gitignore` 及其 pattern / agent 生成未忽略文件防误提交」为范围（`shared/guidelines/temp-directory-discipline.md` 与 `shared/guidelines/directory-governance.md` 由宪法 XVII 直接锚定，不在特性索引中独占一行）。本特性需要新建规则正文 owner 页、增补宪法原则与 instructions 完整流程、新增可机械判定的守卫与门控方向，并同步双落地与分发投影；注册义务：`.specify/features.md` 的 `125` 行与 `.specify/features/125-gitignore-discipline.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

**clarify 复扫（2026-12-14，reuse-first 门）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 复扫 `.specify/features.md` 候选行（`046` Implemented / `083` Ready for Review / `091` Completed / `111` Ready for Review / `124` Ready for Review / `125` Draft）与近期 `115–124` 行，并以 `gitignore|忽略纪律|check-ignore` 检索 `.specify/features.md` 与 `.specify/features/*.md`（仅 `109` 行历史备注与若干详情文件为顺带提及，无特性以「尊重项目 `.gitignore` 与防误提交」为范围）；裁定**保留绑定 125、不改绑**（读数见 `test-evidence/clarify-facts.txt` 与 § Clarifications）。

## Overview

用户委托：在 constitution 与 instructions 中增加一个完整流程，让 Spec Kit 框架充分尊重项目的 `.gitignore` 及其 pattern，从规则源头杜绝 agent 生成「不被 `.gitignore` 包含的临时文件」并被误提交到 git。

今天框架已有相邻机制，但它们是局部的、分散的，且不构成一条从规则到执行的闭环：

- **临时目录纪律**（`.specify/shared/guidelines/temp-directory-discipline.md`）只管临时目录：受制裁根 + 首次写入前 `.gitignore` 覆盖 + 清理 + 例外；它不覆盖「任何 agent 创建文件」的一般情形，也没有暂存/提交前门控。
- **目录治理**（`.specify/shared/guidelines/directory-governance.md`）管目录命名/登记/运行期根，其中临时目录规则转引临时目录纪律。
- **提交纪律**（`.specify/shared/workflow/artifact-commit-step.md`）禁止 `git add -A`、要求按显式路径暂存与 deletion-surface 审计，但没有对「显式路径或树中新文件是否被 `.gitignore` 覆盖 / 是否属于意图交付物」做判定。
- **宪法与 instructions** 仅在 XVII Directory Governance 与 `## Temporary Directory Discipline` 中间接提到临时目录必须被 `.gitignore` 匹配，未把「项目 `.gitignore` 及其 pattern 是项目意志的权威载体、框架与 agent MUST 尊重」立为一般原则，也没有完整流程章节。

本特性把这条缺口闭合为可判定约束：(1) 宪法承载一条原则 + 指针；(2) instructions 增加一个完整流程章节（创建前分类 → 落盘前忽略校验 → 暂存/提交前门控 → 清理与例外），并以指针接入既有 owner 页；(3) 规则正文落唯一 owner 页（OSOT），不与既有 owner 冲突；(4) 用确定性守卫把「未被 `.gitignore` 覆盖且非意图交付物的文件不得被暂存/提交」「落盘前检查」「模板/投影分发」变成可判定的机械断言；(5) 明确封闭例外集与边界；(6) 经框架源（模板/共享页/init 投影/镜像）分发给所有下游项目，并在本仓 self-hosting 两侧保持一致。

明确不做：不新增守护进程、linter 服务、登记系统或第二套分类数据文件（宪法 IX）；不重写既有 owner 页正文与既有流程；不收敛仓内既有未忽略脏文件；不改写既有 spec 目录。

## 现状锚点（2026-12-14 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **宪法**：`.specify/constitution.md` v1.22.0；live 原则数 25（`^### [IVXL]*\. ` 25 行；`^### ` 共 30 行，其余 5 行为 workflow 子节）；`templates/constitution-template.md` 原则数 24；XVII Directory Governance 已含「临时目录 MUST 使用受制裁根并在首次写入前被 `.gitignore` 匹配」的指针句。
- **双落地守卫钉值**（`tests/contract/test_constitution_double_landing.py` 实测）：`TEMPLATE_COUNT = 24`（line 77）、`LIVE_COUNT = 25`（line 86）、`COMMAND_COUNT = 17`（line 94）、`DOUBLE_LANDING_WATCHLIST` 11 条（lines 52–62）。
- **instructions**：`.specify/instructions.md` 有 43 个 `^## ` 顶级节；`templates/instructions-template.md` 42 个；`## Temporary Directory Discipline` 位于 live line 114、template line 102（两处均只承载摘要 + 指针）。
- **owner 页体量**：`.specify/shared/guidelines/temp-directory-discipline.md` 59 行；`directory-governance.md` 98 行；`confirmation-gates.md` 149 行；`.specify/shared/workflow/artifact-commit-step.md` 162 行；`.specify/scripts/python/scan-temp-usage.py` 207 行；`scan-confirmation-gates.py` 205 行；`scripts/bash/generate-instructions.sh` 479 行（`.specify/scripts/bash/generate-instructions.sh` 为镜像）。
- **忽略文件**：根 `.gitignore` 75 行；`.specify/.gitignore` 34 行与 `templates/gitignore-specify-template` 34 行 `cmp` 一致（byte-identical）；模板含 `.tmp/`、`state/`、`history/.work/`、`teams/.work/`、`.specify/agents/execution/logs/`、`tools/*.json`、`instructions.md-*`、`sanitize/`、`trigger/telemetry.jsonl`。
- **git 忽略查询实测**（`git version 2.43.5`）：`git check-ignore -q .specify/.tmp/probe.txt` → rc 0（matched by `.specify/.gitignore:30:.tmp/`）；`git check-ignore -q unignored-probe-xyz.txt` → rc 1（未被任何规则匹配）。
- **`.specify/.gitignore` 安装路径**：`specify init` 把 `templates/gitignore-specify-template` 复制为 `.specify/.gitignore`（`src/specify_cli/__init__.py` lines 2687–2700 附近）；`scripts/bash/generate-instructions.sh` 会向根 `.gitignore` 追加 `.specify/tools/*.json`（line 143）与 `.specify/instructions.md-*`（line 294），其镜像 `.specify/scripts/bash/generate-instructions.sh` 对应 lines 206、357。
- **既有 `git check-ignore` 使用点**：`.specify/shared/guidelines/temp-directory-discipline.md` line 29、`skills/internal/implement-feature/SKILL.md` line 108、`skills/external/sdd-loop-driver/SKILL.md` line 123、`scripts/python/script-interface-check.py`（lines 214–224、1713）。
- **既有守卫**（`tests/contract/`、`tests/integration/` 实测）：`test_temp_directory_discipline.py` 209 行 / 11 个测试函数；`test_directory_governance.py` 310 行 / 18 个；`test_root_gitignore_anchoring.py` 110 行 / 4 个；`test_specify_gitignore_template.py` 71 行 / 4 个；`tests/integration/test_specify_gitignore_install.py` 106 行 / 3 个（合计 40 个测试函数）。
- **注册表现状**：`.specify/features.md` `**Total Features**: 119`、数据行 119 条（`^| NNN |`）；最新特性 124；`.specify/specs/` 下数字规格目录 107 个，最新 124-docs-pattern-discipline；`125-gitignore-discipline` 尚无目录。
- **生成器在位**：`scripts/python/sync-mirrors.py`、`scripts/python/regen-command-copies.py`、`scripts/bash/generate-instructions.sh`、`scripts/bash/run-tests.sh` 均存在（实测）。

## 既有约束（按指针引用）

- **宪法**：XVII Directory Governance、XIV One Source of Truth、IX Framework Scope Discipline (No Over-Engineering)、VI Continuous Quality & Observability、XXV Commission Fidelity、XXI Script Interface Contract（新增脚本时）——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 纪律**：`.specify/shared/guidelines/one-source-of-truth.md`（owner 选择次序、三类合法重复、分歧处理）。
- **临时目录与目录治理**：`.specify/shared/guidelines/temp-directory-discipline.md`（落点、写入前检查、清理、例外）；`.specify/shared/guidelines/directory-governance.md`（命名、登记、运行期根）。
- **提交与门控**：`.specify/shared/workflow/artifact-commit-step.md`（显式路径暂存、deletion-surface 审计、never `git add -A`）；`.specify/shared/guidelines/confirmation-gates.md`（两级判据、破坏性/治理保留清单、存疑从严）。
- **封闭清单声明**：`.specify/shared/guidelines/closed-set-claims.md`（包含性声明的五要件；本文件 SC-009 遵守）。
- **双语表述 / 用户可理解性 / 钉住**：`.specify/shared/guidelines/bilingual-expression.md`、`.specify/shared/guidelines/user-facing-comprehension.md`、`.specify/shared/definitions/pinning-definitions.md`。
- **自托管双帽子**：宪法 XI Dogfooding（framework source vs client runtime）与 `.specify/shared/definitions/dogfooding-definitions.md` § 2.1。
- **双落地契约**：宪法修订须遵循既有 `TEMPLATE_COUNT` / `LIVE_COUNT` / `COMMAND_COUNT` / watchlist 守卫约定（`tests/contract/test_constitution_double_landing.py`、`tests/contract/test_fast_fail_discipline.py`）。
- **指令模板纪律**：`templates/instructions-template.md` 是 instructions 的源；`.specify/instructions.md` 由既有生成/刷新流程维护（`generate-instructions.sh` 与 `/speckit.instructions`）。
- **既有守卫不回退**：§ 现状锚点 列出的 guard 测试模块与新特性守卫并存；本线 MUST NOT 削弱其断言。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 宪法原则：项目 `.gitignore` 是版本控制排除的权威载体 (Priority: P1)

项目所有者与 agent 在宪法中读到一条原则：项目 `.gitignore` 及其 pattern 是项目意志关于「什么不得进入版本控制」的权威载体，框架流程与 agent MUST 尊重它；除封闭例外与外，不得创建、遗留、暂存或提交未被忽略覆盖且非意图交付物的文件。宪法只承载原则与指向 owner 页的指针。

**Why this priority**: 用户委托明确要求「在 constitution 和 instruction 中增加一个完整的流程」「在一开始的规则中就杜绝」；没有宪法层的硬约束，下游流程只停留在建议层面。

**Independent Test**: 读取 live 宪法与模板，断言两侧都含该原则（权威载体 + 硬禁止 + 两个校验点 + owner 页指针），且原则文本不含 owner 页的细则表；运行双落地守卫。

**Acceptance Scenarios**:

1. **Given** live `.specify/constitution.md` 与 `templates/constitution-template.md`，**When** 读取原则表，**Then** 两侧都出现 `.gitignore` 尊重原则（权威载体 + 硬约束 + 两个校验点）并携带指向唯一 owner 页的路径指针（承载：FR-002、FR-003、FR-004、FR-010）。
2. **Given** 新原则与既有 XVII Directory Governance 及 `temp-directory-discipline.md`，**When** 对照作用域，**Then** 不引入冲突规则，边界以指针衔接且不重复既有正文（承载：FR-011）。
3. **Given** `tests/contract/test_constitution_double_landing.py`，**When** 宪法修订落盘，**Then** template/live/command 计数与 watchlist 钉值同趟更新且守卫保持绿（承载：FR-020）。

---

### User Story 2 - instructions 完整流程：创建前 → 落盘前 → 暂存/提交前 → 清理与例外 (Priority: P1)

任何进入项目的 agent 在 instructions 中读到一个完整流程章节：创建/生成前先分类目标路径（意图交付物或临时物）；落盘前用 `git check-ignore` 校验忽略覆盖；暂存/提交前对候选路径做三态门控；工作项结束清理 scratch，并明确封闭例外。章节以指针接入既有流程入口。

**Why this priority**: 用户委托的核心正是一个「完整的流程」；仅有一条原则没有可执行步骤，agent 仍会在落盘与提交环节重犯。

**Independent Test**: 在 live instructions 与模板中定位该章节，检查四阶段齐备、指针可解析且不复述其他 owner 的规则表；按流程步骤对样例路径推演分类与校验。

**Acceptance Scenarios**:

1. **Given** agent 准备在仓库内创建 scratch 文件，**When** 按流程分类，**Then** 先归类为临时物 → 必须在创建前被 `.gitignore` 覆盖 → 否则不创建，仅可改选受制裁已忽略根 / 先落忽略规则 / 依 FR-015 修订 owner 页增补例外（无第四创建出口）（承载：FR-006、FR-007、FR-015）。
2. **Given** agent 准备落盘到仓库内临时路径，**When** 执行落盘前校验，**Then** 使用 [[STR-001]] 查询忽略状态；未覆盖时先按 owner 落规则（框架自有 `.specify/.gitignore` 同步模板与安装副本；项目路径进项目 `.gitignore`）或切换受制裁根（承载：FR-007）。
3. **Given** agent 准备暂存/提交产物，**When** 执行暂存前门控，**Then** 每个候选路径必须是意图交付物或有记录的强制添加例外（[[STR-002]]）；被忽略路径无授权不得入暂存；未忽略且未声明意图的路径被标记且不得提交（承载：FR-008）。
4. **Given** 工作项结束，**When** 执行清理，**Then** scratch 被清理或保留证据被明示；可逆清理自动执行，破坏性或治理保留动作仍按 `confirmation-gates` 治理（承载：FR-009）。
5. **Given** live instructions 与 `templates/instructions-template.md`，**When** 检查章节形态，**Then** 两侧均存在该章节、覆盖四阶段并以指针接入 `artifact-commit-step.md` / `confirmation-gates.md` / `temp-directory-discipline.md` / `directory-governance.md` / owner 页 / 阶段命令，且不复述其规则正文（承载：FR-005、FR-011）。

---

### User Story 3 - 可机械判定的守卫：未忽略、非意图文件不得被暂存或提交 (Priority: P1)

维护者拥有确定性守卫：对候选路径集合做三态判定（意图交付物 / 被忽略 / 未声明且未忽略），红反例被拒绝、绿例被放行；写入前的忽略查询可复算。守卫经既有唯一测试入口运行，判决由程序给出。

**Why this priority**: 没有可判定的守卫，「彻底解决」只是一条无法复算的承诺；用户明确要求从规则层面杜绝，需要可测试的约束。

**Independent Test**: 在 fixture 仓库中构造红/绿路径集合，运行守卫断言；检查 guard 不依赖网络与模型判断。

**Acceptance Scenarios**:

1. **Given** fixture 仓库中一个未被 `.gitignore` 覆盖且未声明为意图交付物的新路径被暂存，**When** 运行判定，**Then** 判红/拒绝（承载：FR-013、FR-014）。
2. **Given** fixture 仓库中一个被 `.gitignore` 覆盖的路径被暂存且无记录强制添加授权，**When** 运行判定，**Then** 判红/拒绝（承载：FR-008、FR-013、FR-014）。
3. **Given** 一个声明为意图交付物的未忽略新文件（如本特性守卫自身）被暂存，**When** 运行判定，**Then** 放行（承载：FR-013、FR-014）。
4. **Given** 一个已忽略的 scratch 文件存在但未入暂存，**When** 运行判定，**Then** 它不构成提交候选且不产生违规（承载：FR-013）。
5. **Given** 写入前忽略校验，**When** 对被 `.gitignore` 覆盖的受制裁路径与未覆盖路径分别查询，**Then** 前者返回已忽略、后者返回未忽略（承载：FR-007、FR-013）。

---

### User Story 4 - 单一 owner 页与既有 owner 的 OSOT 边界 (Priority: P2)

完整规则正文只落一个 owner 页；宪法与 instructions 只引用；既有 owner 页（临时目录纪律、目录治理、提交步骤、门控、扫描器）各自保留原有作用域。

**Why this priority**: OSOT 与 pointer-not-copy 是本仓的既有硬纪律；两处写规则正文必然漂移，并会与既有 owner 冲突。

**Independent Test**: 全仓检索规则正文定义点，断言计数 = 1；检查既有 owner 页边界未被改写、交叉指针可解析。

**Acceptance Scenarios**:

1. **Given** 完整规则正文（分类步骤/校验原语/门控判定/例外/违反处置），**When** 检索全仓，**Then** 定义点恰为 owner 页一处；宪法与 instructions 只含摘要与指针（承载：FR-010、FR-011）。
2. **Given** 既有 owner 页，**When** 对比变更，**Then** 未复制新规则正文、既有 scope 仍归其 owner，仅允许指针加法（承载：FR-011、FR-012）。
3. **Given** 新增运行期目录场景，**When** 检查忽略规则落位，**Then** 既有规则（同趟落 `templates/gitignore-specify-template` 与已安装副本）保持，流程章节只指向该 owner 而不复述（承载：FR-007、FR-012）。

---

### User Story 5 - 例外封闭集与边界：合法临时形态不被误伤 (Priority: P2)

维护者与 agent 需要一份封闭、可判定的例外集：原子写临时文件、库/OS 管理的临时目录、带日期记录、显式 `git add -f` 授权、仓外路径；已跟踪文件不被静默移除；非 git 上下文显式降级。

**Why this priority**: 规则若没有边界会与原子写、OS 临时目录和既有记录机制冲突；例外不封闭则规则无法判定。

**Independent Test**: 对每个例外与违规条件构造 fixture，断言允许/拒绝；断言已跟踪文件不被静默删除；断言非 git 上下文降级被显式记录。

**Acceptance Scenarios**:

1. **Given** 与目标同目录、点号前缀或临时后缀的原子写临时文件在同一操作内 rename 或删除，**When** 校验，**Then** 允许；若残留，**Then** 判为违规（承载：FR-015）。
2. **Given** `tempfile.TemporaryDirectory()` 等库/OS 管理临时目录或仓外路径（如 `~/tmp/<project>/<purpose>/`），**When** 校验，**Then** 允许且 `.gitignore` 不适用（承载：FR-015）。
3. **Given** evidence / verification / review / history 等带日期记录，**When** 校验，**Then** 它们是有意跟踪的记录而非 scratch，MUST NOT 被忽略规则隐藏（承载：FR-015）。
4. **Given** 带记录授权的 `git add -f`，**When** 校验，**Then** 按例外放行；无记录的强制添加，**Then** 拒绝（承载：FR-008、FR-015）。
5. **Given** 一个已跟踪文件被某忽略 pattern 匹配，**When** 校验，**Then** 流程报告 finding 且不静默 `git rm --cached` / 删除；移除动作按门控治理（承载：FR-016）。
6. **Given** 非 git 上下文，**When** 忽略查询不可用，**Then** 流程显式降级、不伪造已通过检查（承载：FR-017）。

---

### User Story 6 - 分发、双落地与自托管闭环 (Priority: P2)

规则必须进入框架源并经模板、镜像、init 与 instructions 生成路径抵达下游项目与本仓 live 副本；宪法修订遵守双落地契约与守卫计数约定，既有守卫不回退，范围闭合。

**Why this priority**: 本仓是 self-hosting 双身份项目；只改本仓 `.specify/` 副本不会到达任何下游项目，而只改模板不会让本仓 live 生效。

**Independent Test**: fresh init fixture 断言收到规则与忽略模板；`sync-mirrors.py --check` 与双落地守卫绿；既有守卫相对基线零新增失败；变更集闭合于允许差异集。

**Acceptance Scenarios**:

1. **Given** 框架源修改，**When** 对 fresh fixture 项目运行 `specify init`，**Then** 项目收到原则（经模板）、流程章节、owner 页与 `.specify/.gitignore`（承载：FR-019）。
2. **Given** 镜像与副本，**When** 运行既有生成器检查，**Then** `.specify/` 镜像与源 byte-identical、无新增漂移（承载：FR-012、FR-019）。
3. **Given** 既有相关守卫，**When** 经 `scripts/bash/run-tests.sh` 运行，**Then** 失败名相对冻结基线零新增且断言未被削弱（承载：FR-020、FR-023）。
4. **Given** 变更集，**When** 与基线 `aaccec31d` 及声明的允许差异集比较，**Then** 包含性声明五要件成立（承载：FR-021、FR-022）。

---

### Edge Cases

- **多 ignore 层与否定模式**：项目根 `.gitignore`、嵌套 `.gitignore`、`.specify/.gitignore`、`.git/info/exclude`、全局 excludes 及 `!` 否定、目录限定 pattern 一律以 git 自身匹配语义为准，经 [[STR-001]] 查询；不得自造第二套匹配器。
- **未忽略文件并非都会被拒**：只有「将被暂存/提交的候选路径」受门控阻断；工作树里既有的未忽略未跟踪文件报告为 finding，不阻断无关合法提交（避免既有脏树阻塞）。
- **缺少 `.gitignore` 或新项目**：项目可能没有根 `.gitignore`；写入前校验发现未覆盖路径时，须先按 owner 落规则或改用受制裁根，不得静默写入。
- **非 git 项目 / `specify init --no-git`**：`git check-ignore` 不可用；按 FR-017 显式降级并记录，不产生假绿。
- **已跟踪文件匹配忽略 pattern**：`.gitignore` 不解除跟踪；不得静默 `git rm --cached` 或删除，须报告并由显式处置决定（FR-016）。
- **合法记录落入宽 pattern**：带日期记录（evidence / verification / review / history）若被宽泛忽略规则匹配，须修正规则或走 FR-015(4) 的具名授权记录（显式 `git add -f`），不得让重要记录被隐藏。
- **原子写临时文件崩溃残留**：未在同一操作内清理的残留按 scratch 处理，入暂存前须被门控拦截或清理。
- **构建产物与缓存目录**：生成物/依赖缓存按 `directory-governance.md` § 3 豁免登记，但 MUST 被 `.gitignore` 覆盖。
- **仓外路径**：`~/tmp/<project>/<purpose>/` 等仓外临时数据不在 git 仓库内，`.gitignore` 不适用。
- **既有文档中的宽暂存引用**：`git-utils` 保存命令等非流程驱动文本不在本线重写范围（FR-018）；流程驱动提交遵守显式路径与门控。
- **路径含空格/非 ASCII 字符**：忽略查询与门控判定须正确引用路径（经 stdin 或等价安全形式），不得因分词误判。
- **worktree / submodule（`.git` 为文件）**：忽略查询仍由 git 回答；fixture 须覆盖 worktree 形态。
- **仓内既有未忽略脏文件**：本线不追溯清理；门控只在路径被纳入暂存候选时拦截并报告。
- **强制添加（[[STR-002]]）滥用**：无记录授权的强制添加被拒；授权记录字段不全或 authority 为 agent 自我判定同样按无授权拒绝（记录形态见 FR-015 的 clarify 裁决）；有授权也只在记录中留痕，不改变默认禁止。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与规则层（US1）

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的用户委托原文（含 `@.gitignore` 原样，不增删改、不翻译、不概括）；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：`**Input**` 引文与简报 §1 逐字符相等（SC-008）。
- **FR-002**: 宪法 MUST 新增或实质扩展一条原则（新增独立原则为默认，见 A-03），明确：**项目的 `.gitignore` 及其 pattern 是项目意志关于「什么不得进入版本控制」的权威载体**；框架的所有流程与 agent MUST 充分尊重它（覆盖项目根、嵌套 `.gitignore`、`.specify/.gitignore` 等 git 适用的全部 ignore 层，按 git 自身匹配语义解释，不另造匹配器）；该原则 MUST 同时落在 live `.specify/constitution.md` 与 `templates/constitution-template.md`（双落地），且 MUST 只承载原则与指向单独一页 owner 的指针（OSOT：规则正文归 owner 页，不复述）。**可复算判据**：live 与模板两侧都出现该原则，且携带指向 owner 页的路径引用；双落地守卫计数同趟更新（SC-001、SC-004、SC-005）。**clarify 裁决（2026-12-14）**：新增独立原则、不改 XVII Directory Governance；落两表表尾——live `.specify/constitution.md` 编 `XXVI.`、`templates/constitution-template.md` 编 `XXV.`（两侧编号各自独立、标题逐字一致；双落地守卫按标题集合匹配、numeral-agnostic）；双语标题逐字 `Gitignore Discipline (忽略纪律)`（半角括号；全角括号紧贴形态会被 `bilingual-expression-check.py` 判 `full-width-parens` 红；同一标题形态用于 instructions 新顶层章节 `## Gitignore Discipline (忽略纪律)`）。原则块按既有 house 结构（冒号结尾 claim + 3–6 条含 MUST 的要点 + `Rationale:` 1–4 句、行宽 <100 字符），只承载权威载体、硬禁止、两个校验点、`confirmation-gates` 指针、owner 页路径指针（`.specify/shared/guidelines/gitignore-discipline.md`）与零新机制句，不枚举例外五项（枚举归 owner 页）。双落地计数与钉值同趟更新：`tests/contract/test_constitution_double_landing.py` 的 `TEMPLATE_COUNT` 24→25、`LIVE_COUNT` 25→26、`COMMAND_COUNT` 17→18、`DOUBLE_LANDING_WATCHLIST` 11→12（追加该标题）；`skills/internal/manage-constitution/SKILL.md` MUST-include 清单 17→18 条；`tests/contract/test_fast_fail_discipline.py` 的 live 版本钉值 1.22.0→1.23.0（MINOR）与 watchlist 长度断言 11→12（`test_x13` 自派生计数无需改）；live 宪法 `**Version**: 1.23.0` 并 prepend Sync Impact Report（`Version change: 1.22.0 → 1.23.0`、Added principles 点名 `Gitignore Discipline`、templates requiring updates）。
- **FR-003**: 宪法 MUST 声明硬约束：除封闭例外集（FR-015）外，agent 与框架流程 MUST NOT 在仓库内创建、遗留、暂存或提交任何**未被适用 `.gitignore` 覆盖**且**不是本次工作意图交付物**的文件；特别地，临时/scratch 文件 MUST NOT 生成在忽略覆盖之外。**可复算判据**：原则正文含该禁止句与对例外集与意图交付物的限定；守卫按 SC-002 / SC-003 验证三态判定。
- **FR-004**: 宪法 MUST 声明两个校验点与违反处置：首次写入前做忽略状态校验；暂存/提交前做门控；违反被检出时 MUST 呈现（路径 + 原因），可逆清理自动执行、破坏性或治理保留动作仍按 `confirmation-gates` 治理；细则 MUST 由指针指向 owner 页，不在宪法复述。**可复算判据**：原则正文点名两个校验点与 `confirmation-gates` 指针；守卫与 SC-002 / SC-003 校验判定。

#### instructions 完整流程（US2）

- **FR-005**: instructions MUST 增加一个完整流程章节（双语标题；live `.specify/instructions.md` 与源 `templates/instructions-template.md` 同时承载），覆盖四阶段全链路：(1) 创建/生成前分类；(2) 落盘前忽略校验；(3) 暂存/提交前门控；(4) 清理与例外。章节 MUST 以摘要 + 指针形态接入既有流程入口：`artifact-commit-step.md`、`confirmation-gates.md`、`temp-directory-discipline.md`、`directory-governance.md`、owner 页与各阶段命令；MUST NOT 复述其他 owner 的规则表/阈值/枚举。**可复算判据**：live 与模板两侧存在该章节且四阶段与指针可定位（SC-001）。**clarify 裁决（2026-12-14）**：章节为新增顶层 `## Gitignore Discipline (忽略纪律)`（半角括号双语标题），`templates/instructions-template.md` 与 live `.specify/instructions.md` 同名同文；live 由 `generate-instructions.sh` 刷新（`test_instructions_section_propagation.py` 的节传播检查保持绿）；正文为四阶段摘要 + 指针（`.specify/shared/guidelines/gitignore-discipline.md`、`artifact-commit-step.md`、`confirmation-gates.md`、`temp-directory-discipline.md`、`directory-governance.md` 与各阶段命令），不复述 owner 规则表/阈值/枚举；既有章节只做必要的单行指针加法。
- **FR-006**: 阶段 1（创建/生成前分类）：agent 在写入仓库内任何路径前 MUST 先将目标路径归类为——(a) 意图交付物（应被版本控制跟踪）；或 (b) 临时/scratch/运行期产物（不得被跟踪）。归类为 (b) 时，路径 MUST 在创建前已被适用 `.gitignore` 覆盖；未被覆盖时 MUST NOT 创建，仅允许以下三条具名创建路径且 MUST NOT 存在第四出口：① 改选已忽略的受制裁落点；② 先在正确 owner 处落忽略规则（框架自有路径经 `templates/gitignore-specify-template` 与 `.specify/.gitignore`，项目路径进项目 `.gitignore`，见 FR-007）；③ 依 FR-015 的封闭例外规则修订 owner 页增补例外。**可复算判据**：按三态判定（意图交付物 / 已忽略 scratch / 未忽略且未声明）对路径分类；未覆盖且非意图交付物的路径无「显式授权」类创建出口，场景见 US2 与 SC-003。
- **FR-007**: 阶段 2（落盘前校验）：对仓库内临时/scratch/运行期路径，首次写入前 MUST 使用 git 的标准忽略查询原语 [[STR-001]]（`git check-ignore`，尊重全部 git 适用的 ignore 层）校验其已处于忽略状态；校验失败（未忽略）时 MUST 先按 owner 落忽略规则——框架自有 `.specify/` 运行期目录规则同趟落入 `templates/gitignore-specify-template` 与已安装 `.specify/.gitignore`，项目路径落入项目 `.gitignore`——或改用受制裁根（如 `~/tmp/<project>/<purpose>/`），MUST NOT 在校验前写入。**可复算判据**：已忽略路径查询返回已忽略且放行；未覆盖路径被拒（SC-002、SC-003）。
- **FR-008**: 阶段 3（暂存/提交前门控）：所有提交产出流程（命令、无人值守机制与收口）MUST 在暂存前判定候选路径集合：每个将进入暂存区的路径 MUST 是 (a) 本次运行声明的意图交付物，或 (b) 有记录授权的强制添加例外 [[STR-002]]（`git add -f`）；被 `.gitignore` 匹配的路径在未记录强制添加授权时 MUST NOT 被暂存；未被 `.gitignore` 匹配且不属于意图交付物的未跟踪路径 MUST 被标记且 MUST NOT 被暂存/提交；流程驱动的提交 MUST 按显式路径暂存（`artifact-commit-step` 既有的 never `git add -A` 纪律以指针接入，不复述）。**可复算判据**：候选集合三态判定 + 红/绿反例（SC-002、SC-003）。**clarify 裁决（2026-12-14）**：门控由 FR-014 的判定载体执行，授权记录形态见 FR-015。
- **FR-009**: 阶段 4（清理与生命周期收束）：临时/scratch 物 MUST 在工作项结束时清理（`temp-directory-discipline` 既有清理与 trap 义务以指针接入）；需要保留为证据时 MUST 明确说明保留原因与可被下一回合找到的位置；清理属可逆动作，按 `confirmation-gates` 自动执行并报告；破坏性或治理保留动作（如对已跟踪文件的 `git rm`、强制添加、推送）保留其既有门控。**可复算判据**：场景验证清理发生或证据保留被明示；门控分类与 `confirmation-gates` 一致（SC-003、SC-006）。

#### OSOT 所有权与既有 owner 页（US4）

- **FR-010**: 完整规则正文（分类步骤、校验原语、门控判定、例外条件与违反处置）MUST 拥有**恰一个**权威 owner 页；宪法与 instructions MUST 只承载原则/流程摘要 + 指向该 owner 页的路径指针（pointer-not-copy，宪法 XIV / OSOT）；owner 页的仓库路径 MUST 在宪法原则与 instructions 章节中被点名。owner 页的最终落点（默认新建 `shared/guidelines/gitignore-discipline.md` 及其 `.specify/shared/guidelines/` 镜像，见 A-02）由 clarify/plan 裁定，但无论落点为何，定义点计数 MUST = 1。**可复算判据**：规则正文出现处计数 = 1；宪法/instructions 只含摘要与指针（SC-001、SC-005）。**clarify 裁决（2026-12-14）**：owner 页落点定为新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md` 由 `sync-mirrors.py --write` 生成并保持 byte-identical，不手改镜像）；该页 upfront 声明 ownership，承载完整规则正文（创建前分类、落盘前校验原语、暂存/提交前门控判定、五项例外与条件、违反处置、与既有 owner 的边界），并作为全仓唯一定义点（计数 = 1）；宪法原则与 instructions 章节按路径点名该页。
- **FR-011**: 与既有 owner 页的所有权边界 MUST 显式且无冲突：`temp-directory-discipline.md` 继续拥有临时目录落点根/清理/例外；`directory-governance.md` 继续拥有目录命名/登记/运行期根；`artifact-commit-step.md` 继续拥有提交暂存步骤与 deletion-surface 审计；`confirmation-gates.md` 继续拥有门控判据与清单；`scan-temp-usage.py` 继续拥有框架临时用法扫描；既有 owner 页 MUST NOT 被改写来复制新规则正文；需要交叉引用时只做指针加法。**可复算判据**：各 owner 页既有断言不回退、定义点计数 = 1、指针可解析（SC-005、SC-007）。**clarify 裁决（2026-12-14）**：既有 owner 页的既有正文零改写——`temp-directory-discipline.md`、`directory-governance.md`、`confirmation-gates.md` 与 `scan-temp-usage.py` / `scan-confirmation-gates.py` 保持原文与规则不变；唯一强制的既有 owner 页编辑是 `shared/workflow/artifact-commit-step.md` 的 `## The step` 暂存步前追加一行指向 owner 页/门控的指针（纯加法、不改既有步骤文本）；新 owner 页向各既有 owner 写边界指针；既有守卫断言不得削弱。
- **FR-012**: 既有相关机制 MUST 被保留且不被重写：`.specify/.gitignore` 的框架自有规则（新增运行期目录 → 同趟落 `templates/gitignore-specify-template` 与已安装副本）保持；`generate-instructions.sh` 的忽略 pattern 追加行为保持；`scan-temp-usage.py` 的扫描边界保持；既有守卫测试的断言 MUST NOT 被削弱。**可复算判据**：既有守卫相对基线零新增失败；模板与安装副本 byte-identical（SC-004、SC-007）。

#### 可机械判定的守卫（US3）

- **FR-013**: MUST 至少存在一个确定性、自动化守卫（pytest 契约测试和/或经既有 `scripts/bash/run-tests.sh` 执行的脚本）把约束变成可判定断言，且至少含以下红反例与绿例：(a) 暂存一个未被 `.gitignore` 覆盖且未声明为意图交付物的新路径 → 判红/拒绝；(b) 暂存一个被 `.gitignore` 覆盖且无记录强制添加授权的路径 → 判红/拒绝；(c) 未跟踪、未暂存的已忽略 scratch 不构成提交候选；(d) 声明为意图交付物的未忽略新文件（如本特性守卫自身）→ 放行；(e) 写入前忽略校验对已忽略受制裁根返回真、对未覆盖路径返回假。守卫 MUST 确定性、无网络、经唯一测试入口运行。**可复算判据**：上述红/绿用例逐项成立（SC-002、SC-003）。**clarify 裁决（2026-12-14）**：守卫模块落点定为新建 `tests/contract/test_gitignore_discipline.py`（经唯一入口 `scripts/bash/run-tests.sh` 运行，确定性、无网络，fixture 在 pytest `tmp_path` 下用 `git init` 构造并覆盖 worktree 形态）；最小红/绿集 = 本 FR 的 (a)–(e) 五项 + 例外/边界用例（FR-015 五项各自条件成立放行/不成立拒绝与原子写残留违规、FR-016 已跟踪文件不被静默移除只报告、FR-017 非 git 显式降级不产生假绿）+ 结构断言（live/template 宪法新原则与 instructions 四阶段章节存在、指针可解析、owner 页唯一定义点计数 = 1）；既有守卫模块断言不被削弱。
- **FR-014**: MUST 提供一个确定性候选路径判定（暂存/未跟踪路径集合 × [[STR-001]] 忽略查询 × 声明意图集合），供产生提交的流程与无人值守机制在暂存/提交前调用；其判决 MUST 由程序给出（MUST NOT 由模型判断）；违规时按 owner 页约定标记或阻断暂存；工作树中未暂存的未忽略未跟踪文件报告为 finding，不阻断无关合法提交；具体接口形态与复用载体（守卫函数/既有脚本）在 plan 阶段裁定，默认不新增常驻服务。**可复算判据**：对同一路径集合的运行得到同一判决；红/绿反例通过（SC-002、SC-003）。**clarify 裁决（2026-12-14）**：判定载体定为只读确定性脚本 `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py` 由 `sync-mirrors.py` 生成并 byte-identical；按脚本接口契约属 `optional-read-only` 豁免强制标志，推荐同形态 `-h/--help/--version`；单次进程、零写盘、无网络、不新增常驻服务）。接口形态：两个动作——(1) `check-ignore`（写入前校验）：经 `git check-ignore --stdin -z`（尊重全部 ignore 层与否定模式；NUL 分隔安全传递含空格/非 ASCII 路径）输出封闭三值 `ignored` / `not-ignored` / `non-git`，分别退出 0 / 1 / 非 0 显式降级（不得伪造通过）；(2) `classify`（候选路径门控）：输入候选路径集（显式路径或 stdin `-z`；流程提交取 `git diff --cached --name-only -z` 等显式候选）、本次声明的意图交付物集合与授权记录文件（FR-015(4)），逐路径输出封闭判决值 `intended` / `ignored-authorized`（放行）与 `ignored` / `unignored-undeclared`（拒绝）；全放行退出 0、任一拒绝退出 1、输入/环境错误退出 2；候选集之外的未跟踪未忽略文件仅报告 finding、不阻断无关合法提交。具体旗标拼写由 plan 定稿（须满足脚本接口契约）。调用方：所有流程驱动的提交在暂存前经唯一 owner `artifact-commit-step.md` 的单行指针接入调用（`/speckit.implement`、`/speckit.review` 收口、sdd-loop-driver stage integrator 等产生提交的流程与无人值守机制）；`artifact-commit-step.md` 不复述判定规则。

#### 边界与例外（US5）

- **FR-015**: 例外 MUST 是封闭、可判定的集合，包含且仅包含以下五项且条件明确：(1) **原子写临时文件**：与目标同目录、点号前缀或临时后缀，且在同一操作内被 rename 或删除；未清理的残留即违规；(2) **库/OS 管理的临时目录**：如 `tempfile.TemporaryDirectory()`、构建工具 staging、第三方工具运行目录；(3) **带日期/版本化的记录**：evidence、verification、review、history 等有意被跟踪的记录不是 scratch，MUST NOT 被 `.gitignore` 隐藏；(4) **显式 `git add -f` 授权** [[STR-002]]：有意为之且带原因与授权记录的覆盖（授权来源与记录形态见 A-08）；(5) **仓外路径**：如 `~/tmp/<project>/<purpose>/`，不在任何 git 仓库内，`.gitignore` 不适用。任何例外增补 MUST 修订 owner 页并同步修订本节封闭措辞；MUST NOT 存在隐含例外、MUST NOT 存在第六项。**可复算判据**：逐项用例在条件成立时放行、条件不成立时拒绝（SC-006）。**clarify 裁决（2026-12-14）**：例外五项维持封闭、不增不减；(1) 原子写临时文件与目标同目录、点号前缀或临时后缀且在同一操作内 rename/删除，残留即按 scratch 判违规；(2) 库/OS 临时目录与 (5) 仓外路径不适用 `.gitignore`；(3) 带日期记录（evidence / verification / review / history）为有意跟踪记录，若被宽 pattern 命中须修正规则或走 (4) 授权；(4) [[STR-002]] 授权记录形态固定为——一项一记录，落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行的 session / closeout 记录，不新建存储），字段封闭四项：`path`（仓库根相对路径）、`reason`（覆盖原因）、`authority`（`user` 及引文/指针，或运行记录中具名的有权裁定及其记录路径；agent 自我判定不是合法值）、`recorded_at`（ISO-8601 UTC）；门控经 `--authorization-file` 读取并由程序校验四字段齐全且 authority 合法，缺记录、字段不全或自我授权一律按无授权拒绝；增补任何例外 MUST 修订 owner 页。
- **FR-016**: 已跟踪文件：`.gitignore` 不解除已跟踪状态；本流程 MUST NOT 静默 `git rm --cached` 或删除被忽略模式匹配的已跟踪文件；发现时 MUST 作为 finding/异常呈现并由显式处置决定（移除动作按 `confirmation-gates` 治理）。**可复算判据**：fixture 中已跟踪文件不被静默移除；行为被报告（SC-006）。
- **FR-017**: 非 git / git 不可用降级：当工作目录不在 git 工作树内或 git 不可用时，`git check-ignore` 无法运行；流程 MUST 显式声明该事实并降级（仅使用受制裁根/声明规则，MUST NOT 伪造「已通过检查」的读数）。**可复算判据**：fixture 构造非 git 上下文，降级被显式记录，不产生假绿（SC-006）。
- **FR-018**: 既有非流程驱动的宽暂存引用（如 `git-utils` 的保存命令文档、todo/implement 的待确认命令文本）不在本线改写范围内；本线约束的是流程驱动产物提交（`artifact-commit-step` 是唯一 owner 的提交步骤）与新增门控；若需要衔接，只加指针注记、不重写既有条目。**可复算判据**：范围闭合（SC-009）与既有守卫不回退（SC-007）。

#### 分发、自托管与范围（US6）

- **FR-019**: 框架源与分发：新规则 MUST 落在框架源——`templates/constitution-template.md`、`templates/instructions-template.md`、owner 页源（`shared/...`，默认 `shared/guidelines/gitignore-discipline.md`）、必要的 `templates/gitignore-specify-template` 调整——并经由既有分发路径到达下游：`sync-mirrors.py` 投影到 `.specify/` 镜像、`specify init` 复制模板/共享页/`.specify/.gitignore`、instructions 生成/刷新流程使已初始化项目收到新章节。`.specify/` 镜像 MUST 由既有生成器产生且与源 byte-identical，MUST NOT 手改。**可复算判据**：fresh init fixture 收到原则/流程/owner 页与 `.specify/.gitignore`；镜像 `--check` 无新增漂移（SC-004）。
- **FR-020**: 宪法修订 MUST 遵循既有 double-landing 契约与守卫计数约定：同趟更新 live 宪法、`templates/constitution-template.md`、`skills/internal/manage-constitution/SKILL.md` 的 MUST-include 清单与既有守卫钉值（`tests/contract/test_constitution_double_landing.py` 的 template/live/command 计数与 watchlist、`tests/contract/test_fast_fail_discipline.py` 的版本/section 计数钉值）；钉值更新 MUST 保持既有守卫绿。**可复算判据**：两守卫模块相对基线零新增失败且计数与两侧实际一致（SC-004、SC-007）。
- **FR-021**: 零新机制与范围纪律：本特性 MUST NOT 新增守护进程、常驻服务、linter 服务、跟踪/登记系统或第二套分类数据文件（宪法 IX）；守卫复用既有 `run-tests.sh` 与既有脚本面；除 instructions 流程与门控方向外不新增强制工作流步骤；MUST NOT 修改 `confirmation-gates.md` 判据、`scan-temp-usage.py` 规则或削弱既有守卫；MUST NOT 收敛仓内既有未忽略文件。**可复算判据**：变更集范围闭合（SC-009）与结构化搜索/守卫读数（SC-010）。
- **FR-022**: 交付写作合规：新增规范正文中的核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现；面向人的消息遵守 User-Facing Comprehension；任何包含性/稳定性声明 MUST 满足 Closed-Set Claims 五要件（基线参照物、比较单元、可派生允许差异集、补集断言 + 结构不变量、无未定义聚合词）——本规格 SC-009 即按其书写。**可复算判据**：守卫/评审抽查与 SC-009 可判定性（SC-010）。
- **FR-023**: 自托管收口：实现完成时本仓 live `.specify/constitution.md` 与 `.specify/instructions.md` 携带新规则且与各自源/镜像一致；既有相关守卫（`test_temp_directory_discipline.py`、`test_directory_governance.py`、`test_root_gitignore_anchoring.py`、`test_specify_gitignore_template.py`、`tests/integration/test_specify_gitignore_install.py`）经唯一入口相对冻结基线零新增失败；既有 spec 目录不被改写。**可复算判据**：失败名集合差 `comm -13` 为空；live 两侧节/原则可定位（SC-001、SC-007）。

### 显式排除项（Out of Scope）

- **不新增守护进程/服务**：不新增守护进程、linter 服务、常驻进程、登记系统或第二套分类数据文件（FR-021，宪法 IX）。
- **不重写既有 owner 页**：既有 owner 页正文不被改写为复制新规则；只允许指针加法与守卫钉值更新（FR-011、FR-012、FR-020）。
- **不收敛既有脏文件**：仓内既有未忽略文件与未跟踪脏文件不在本线追溯清理；门控只在候选暂存路径上拦截并报告（FR-014、FR-021）。
- **不改写既有 spec 与历史特性**：既有 spec 目录不被改写；只新增 125 产物与 125 注册行（表头同步）（FR-023）。
- **不改既有门控判据与扫描规则**：`confirmation-gates.md` 判据、`scan-temp-usage.py` 扫描边界与白名单规则不变（FR-012、FR-021）。
- **不重写非流程驱动的 git 引用**：`git-utils` 保存命令、todo/implement 待确认命令文本等不改写，必要时仅加指针（FR-018）。
- **不实现自定义忽略匹配器**：统一以 git 自身查询为唯一 oracle（FR-002、FR-007、Edge Cases）。
- **requirements 阶段不跑测试**：本阶段为文档型阶段，测试预算 `status=not-run-docs-only`（A-09）。

### Key Entities *(include if requirement involves data)*

- **Ignore Authority（忽略权威）**：项目 `.gitignore` 及 git 适用的全部 ignore 层（含 `.specify/.gitignore`、嵌套 `.gitignore`、`.git/info/exclude`、全局 excludes）；匹配语义由 git 决定，[[STR-001]] 是唯一查询原语。
- **Intended Deliverable（意图交付物）**：本次运行声明的、应被版本控制跟踪的交付路径（spec 制品、源码、测试、文档、注册表等）。
- **Scratch / Transient（临时物）**：非交付的临时/运行期文件；MUST 在创建前被 `.gitignore` 覆盖并在工作项结束清理。
- **Staging Gate（暂存门控）**：对候选路径集合的三态判定（意图交付物 / 被忽略 / 未声明且未忽略）加强制添加授权记录。
- **Exception（例外）**：FR-015 封闭五项及其条件。
- **Owner Page（规则所有者页）**：承载完整规则正文的单一定义点（默认 `shared/guidelines/gitignore-discipline.md`）。
- **Projection（投影/双落地）**：框架源 → 模板 / 镜像 / init / instructions 的生成分发面。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1 的一处引文即委托原文，逐字进入 `**Input**`（FR-001）；原文及其语言为 canonical，任何转述遵守 Commission Fidelity；FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 owner 页默认落点**：默认新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）承载完整规则正文；`temp-directory-discipline.md` 与 `directory-governance.md` 保留各自 scope 并以指针互引。clarify/plan 可裁定其他单一落点（如扩写既有 owner 页），但定义点计数 MUST = 1（FR-010、FR-011）。clarify 已裁定（2026-12-14）：新建 `shared/guidelines/gitignore-discipline.md` 为唯一 owner 页（镜像经 `sync-mirrors.py` 生成）；既有 owner 页既有正文零改写，仅 `artifact-commit-step.md` 加一行指针。
- **A-03 宪法形态**：默认新增一条独立原则（与 XVII Directory Governance 并列互补）；最终编号与措辞由 clarify/plan 裁定，双落地契约与守卫计数同趟更新（FR-002、FR-020）。clarify 已裁定（2026-12-14）：新增独立原则；live `XXVI` / template `XXV`；标题 `Gitignore Discipline (忽略纪律)`；计数 TEMPLATE 24→25 / LIVE 25→26 / COMMAND 17→18 / watchlist 11→12；live 版本 1.22.0→1.23.0（MINOR）与 fast-fail 钉值同趟更新。
- **A-04 instructions 形态**：默认在 `templates/instructions-template.md` 新增一个顶层 `## ` 章节（双语标题），并由既有生成/刷新流程使 live `.specify/instructions.md` 携带同一章节；既有章节只做必要的指针加法（FR-005、FR-019）。clarify 已裁定（2026-12-14）：顶层章节标题逐字 `## Gitignore Discipline (忽略纪律)`，经 `generate-instructions.sh` 进入 live。
- **A-05 守卫载体默认**：默认新建 `tests/contract/test_gitignore_discipline.py` 加一个可复用的确定性判定函数/脚本（供提交流程调用）；经唯一入口 `scripts/bash/run-tests.sh` 运行，不新增常驻服务；最终载体与接口在 plan 阶段裁定（FR-013、FR-014）。clarify 已裁定（2026-12-14）：守卫模块 `tests/contract/test_gitignore_discipline.py` + 只读门控脚本 `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）；门控接口形态见 FR-014、红/绿最小集见 FR-013。
- **A-06 忽略语义**：所有 git 适用的 ignore 层均以 git 自身语义为准，经 [[STR-001]] 查询；agent/守卫 MUST NOT 自写 pattern 匹配器（FR-002、FR-007）。
- **A-07 例外封闭**：例外集为 FR-015 的封闭五项（包含且仅包含该五项，不增不减）；clarify 可精化条件措辞，增补须修订 owner 页，MUST NOT 静默扩大（FR-015）。clarify 已确认（2026-12-14）：五项封闭、不增不减，条件精化见 FR-015。
- **A-08 强制添加授权形态**：显式 `git add -f` 例外须带原因与授权记录；授权权威 = 用户裁定或运行记录中明确记录的有权裁定（agent MUST NOT 自我授权）；记录字段形态由 clarify/plan 精化（FR-008、FR-015）。clarify 已裁定（2026-12-14）：落在既有带日期记录面（阶段 `test-evidence/` 或运行 session/closeout 记录）上一项一记录，四字段 `path` / `reason` / `authority` / `recorded_at`，由门控程序校验。
- **A-09 测试与证据**：守卫与场景测试证据在后续阶段采集；requirements 阶段为文档型阶段，E3 记录 `status=not-run-docs-only`（六字段）。clarify 阶段同为文档型阶段（E3 `status=not-run-docs-only`，`stage_base=5eb1aa31f`）。
- **A-10 特性绑定**：固定身份 125 按派发简报 §0 建立；Feature 125 注册为 `Draft`；clarify MUST 按 reuse-first 门复扫并裁定保留或改绑。clarify 复扫结果（2026-12-14）：保留绑定 125、不改绑（读数见 `test-evidence/clarify-facts.txt`）。
- **A-11 注册时机**：`.specify/features.md` 的 125 行、`**Total Features**`（119 → 120）与 `.specify/features/125-gitignore-discipline.md` 在本阶段同趟建立（符合要求与 124 先例）。
- **A-12 本线范围**：只改框架源 + 本仓 live 副本 + 本特性产物；既有 spec、历史特性行与既有 owner 页正文不重写（指针加法与守卫钉值除外）。
- **A-13 非 git 降级**：非 git 工作树（如 `specify init --no-git` 或导出副本）下忽略查询不可用；按 FR-017 显式降级并记录（仅受制裁根/声明规则，不伪造通过）。
- **A-14 非流程驱动引用**：`git-utils` 保存命令等既有宽暂存文本不在本线改写范围；仅流程驱动提交受门控约束（FR-018）。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（守卫收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-14）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 守卫经唯一入口运行，失败名相对冻结基线零新增（SC-002、SC-007） | FR-013, FR-014, FR-023 | EP-003 |
| RS-002 | Git CLI 忽略查询与暂存状态（`git check-ignore` / `git status` / `git diff --cached`） | signed-contract | Git 上游；本环境实测可用 | `git --version` 实测 `2.43.5`（2026-12-14）；零新增依赖 | `scripts/bash/common.sh` | 忽略查询为单一 oracle：已忽略 / 未忽略 / 非 git 三种 fixture 判决一致（SC-002、SC-003、SC-006） | FR-007, FR-008, FR-014, FR-017 | EP-002, EP-006 |
| RS-003 | 镜像同步（框架源 → `.specify/` 镜像） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-14） | `scripts/python/sync-mirrors.py` | `--check` 无新增失败对且触碰镜像 byte-identical（SC-004） | FR-019 | EP-004 |
| RS-004 | instructions 生成/刷新（模板 → live instructions） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/bash/generate-instructions.sh` 在位（实测 2026-12-14） | `scripts/bash/generate-instructions.sh` | live instructions 与模板同时携带新章节；刷新不丢失既有节（SC-001、SC-004） | FR-005, FR-019 | EP-004 |
| RS-005 | `specify init` 分发（模板 / shared / `.specify/.gitignore` 复制到客户项目） | signed-contract | 本仓既有 CLI（只消费，零改动） | `src/specify_cli/__init__.py` 在位（实测 2026-12-14） | `src/specify_cli/__init__.py` | fresh init fixture 收到原则/流程/owner 页与 `.specify/.gitignore`（SC-004） | FR-019 | EP-004 |
| RS-006 | 规则正文 owner 页（新增共享指南 + `.specify` 镜像） | in-scope | 本特性 | 不适用（仓内文档交付） | — | owner 页定义点计数 = 1；指针可解析；既有 owner 页不回退（SC-001、SC-005、SC-007） | FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-015, FR-016, FR-017 | EP-001 |
| RS-007 | 宪法原则 + 模板（live 与 template） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 两侧同时携带原则与指针；双落地钉值同趟更新且守卫绿（SC-001、SC-004） | FR-002, FR-003, FR-004, FR-020 | EP-001 |
| RS-008 | instructions 完整流程章节（模板与 live） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 两侧同时携带四阶段流程与指针，不复述 owner 规则（SC-001） | FR-005, FR-006, FR-007, FR-008, FR-009 | EP-001 |
| RS-009 | 确定性守卫与候选路径判定（pytest 契约测试 + 判定函数/脚本） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 红/绿反例逐项成立；确定性、无网络；经唯一入口运行（SC-002、SC-003、SC-006） | FR-008, FR-013, FR-014, FR-015, FR-016 | EP-003, EP-005 |
| RS-010 | `.specify/.gitignore` 模板与安装副本（框架自有运行期目录忽略规则） | in-scope | 本特性（如需新增/修订规则；否则只验证既有） | 不适用（仓内模板交付） | — | 模板与安装副本 byte-identical；`.tmp/` 与新增运行期目录规则齐备（SC-004、SC-007） | FR-007, FR-012, FR-019 | EP-004 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`Input` 字段的逐字文本义务）、FR-011（owner 页所有权边界的文档关系义务）、FR-018（既有非流程驱动引用的范围边界）、FR-021（零新机制与范围纪律的纪律性约束）、FR-022（写作与包含性声明合规）均不消费任何运行时能力；它们的验收分别由 SC-008、SC-005、SC-009、SC-010 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `templates/constitution-template.md` 与 `.specify/constitution.md` 可在既有原则表尾追加新原则并保持双落地；`skills/internal/manage-constitution/SKILL.md` MUST-include 清单与既有守卫钉值同趟可更新 | 本规格 § 现状锚点（template 24 / live 25 / COMMAND_COUNT 17 / watchlist 11；2026-12-14 实测） | verified | — |
| EP-002 | Git CLI 的 `git check-ignore` 在本仓与 fixture 仓库中可作为唯一忽略查询原语（已忽略 / 未忽略 verdict 可复算） | § 现状锚点（`git check-ignore -q .specify/.tmp/probe.txt` rc 0；`unignored-probe-xyz.txt` rc 1；git 2.43.5；2026-12-14 实测） | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/` 新增守卫，且既有失败名可冻结为名字级基线 | 待 plan/implement 实测收集与基线冻结 | unverified | — |
| EP-004 | 分发脚本（`sync-mirrors.py` / `generate-instructions.sh` / `specify init` 复制路径）覆盖本线触达的源（templates / shared / `.specify/.gitignore` / instructions） | 脚本在位（2026-12-14 实测）；精确覆盖待 plan 实测 | unverified | — |
| EP-005 | 既有相关守卫（temp-directory / directory-governance / root-gitignore / specify-gitignore-template / specify-gitignore-install）在位且其断言允许加法式扩展与同趟钉值更新 | § 现状锚点（五个模块合计 40 个测试函数；2026-12-14 实测） | verified | — |
| EP-006 | 非 git 上下文（无 `.git` 的 fixture 目录）下 `git check-ignore` 不可用且可被测试稳定观察 | 待 plan 实测 fixture 行为 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `046` / `083` / `091` / `111` / `124`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 规则层与流程层完整承载：live `.specify/constitution.md` 与 `templates/constitution-template.md` 携带 `.gitignore` 尊重原则（权威载体 + 硬禁止 + 两个校验点 + 指针）；live `.specify/instructions.md` 与 `templates/instructions-template.md` 携带四阶段完整流程章节并以指针接入既有流程入口；两侧均可被结构守卫定位，且完整规则正文定义点计数 = 1（承载：FR-002、FR-003、FR-004、FR-005、FR-006、FR-007、FR-008、FR-009、FR-010；判据：守卫输出 + 结构定位 + 计数 = 1；证据指针：守卫测试输出与文本定位记录） **Path**: final
- **SC-002**: 机械守卫可判定（红/绿反例）：对候选路径集合的确定性判定至少满足——(i) 未忽略且未声明意图的新路径入暂存 → 拒绝；(ii) 被忽略路径无记录强制添加授权入暂存 → 拒绝；(iii) 声明为意图交付物的未忽略新路径 → 放行；(iv) 未跟踪未暂存的已忽略 scratch 不构成提交候选；(v) 写入前忽略校验 [[STR-001]] 对已忽略受制裁根返回真、对未覆盖路径返回假；全部用例经唯一测试入口运行、确定性、无网络（承载：FR-007、FR-008、FR-013、FR-014；判据：红/绿用例逐项成立且可复跑；证据指针：守卫测试输出与 fixture 读数） **Path**: final
- **SC-003**: 端到端防误提交场景（fixture 仓库）：(1) agent 尝试在仓库内创建未忽略、未声明的临时文件 → 创建前/写入前检查拒绝；(2) 在受制裁已忽略根写入 scratch → 允许且不构成提交候选；(3) 工作树出现未忽略且未声明的未跟踪文件后，若将其纳入暂存 → 门控拒绝且未声明文件被标记；(4) 带记录授权的强制添加 → 按例外放行；(5) 工作项结束清理 → scratch 被删除或保留证据被明示（承载：FR-006、FR-007、FR-008、FR-009、FR-013、FR-014、FR-015；判据：场景逐步断言成立；证据指针：场景测试输出与证据文件） **Path**: final
- **SC-004**: 分发与双落地：fresh `specify init` fixture 项目收到模板化原则、流程章节、owner 页（或指向）与 `.specify/.gitignore`；`sync-mirrors.py --check` 对触碰镜像无新增漂移且镜像与源 byte-identical；双落地守卫钉值同趟更新（template/live/command 计数与 watchlist）且 `test_constitution_double_landing.py` / `test_fast_fail_discipline.py` 为绿（承载：FR-012、FR-019、FR-020；判据：fixture 断言 + `--check` 输出 + 守卫绿；证据指针：init fixture 输出、镜像检查输出与守卫输出） **Path**: supporting
- **SC-005**: OSOT 单一定义点与既有 owner 边界：完整规则正文在仓内定义点计数 = 1（owner 页）；宪法与 instructions 仅摘要 + 指针；既有 owner 页（`temp-directory-discipline.md`、`directory-governance.md`、`artifact-commit-step.md`、`confirmation-gates.md`）保留各自 scope、无重复正文、交叉指针可解析（承载：FR-010、FR-011、FR-012；判据：计数 = 1 + 指针解析 + 既有断言不回退；证据指针：检索命令输出与守卫输出） **Path**: supporting
- **SC-006**: 例外封闭集与边界可判定：FR-015 五项例外各自在条件成立时放行、条件不成立时拒绝；已跟踪文件不被静默移除且被报告（FR-016）；非 git 上下文显式降级、不产生假绿（FR-017）；增补例外须修订 owner 页的检查可定位（承载：FR-015、FR-016、FR-017；判据：逐项 fixture 用例 + 降级读数 + owner 页封闭集断言；证据指针：守卫输出与场景证据） **Path**: supporting
- **SC-007**: 既有守卫与机制不回退：`test_temp_directory_discipline.py`、`test_directory_governance.py`、`test_root_gitignore_anchoring.py`、`test_specify_gitignore_template.py`、`tests/integration/test_specify_gitignore_install.py` 以及 `scan-temp-usage.py` 与 `scan-confirmation-gates.py` 相对冻结基线零新增失败/违规；断言未被削弱；`.specify/.gitignore` 模板与安装副本 byte-identical（承载：FR-011、FR-012、FR-020、FR-023；判据：失败名集合差 `comm -13` 为空 + scanner 读数 + `cmp`；证据指针：定向测试输出与基线比较读数） **Path**: supporting
- **SC-008**: 委托原文逐字承载：`**Input**` 引文与派发简报 §1 逐字符一致（含 `@.gitignore` 原样，无改写/摘要/翻译）；证据记录在 `test-evidence/`（承载：FR-001；判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-009**: 范围闭合（closed-set-claims 五要件）：基线参照物 = feature base 提交 `aaccec31d`；比较单元 = plan 声明的产物类（Expected Artifact Set 四类 + 证据落点类）；允许差异集 = `plan.md` § Expected Artifact Set 的 33 个具名成员 ∪ C-23 证据落点类（`.specify/specs/125-gitignore-discipline/test-evidence/`、`.specify/specs/125-gitignore-discipline/notes/` 下全部文件与 `.specify/specs/125-gitignore-discipline/coverage-baseline.txt`；生成器依赖映射仅用于校验镜像/投影对子集）；允许集之外与基线逐字节一致，允许集之内通过结构不变量（语法、无未展开占位、既有节序列不变、指针可解析）；未定义聚合词清零；违规计数 = 0（承载：FR-018、FR-021、FR-022；判据：变更集与允许集之差 = 空 + 结构不变量逐项成立；证据指针：变更集清单与逐文件归类记录） **Path**: supporting
- **SC-010**: 零新机制与写作合规：无新增守护进程/服务/linter/登记系统/第二分类数据文件（结构化搜索与守卫断言）；新增/修改流程未引入非破坏性阻塞确认（`scan-confirmation-gates.py` 相对基线无新增违规）；新增规范正文满足双语/措辞约定且包含性声明非 void（承载：FR-021、FR-022；判据：搜索/扫描读数 + 评审核对；证据指针：扫描输出与评审记录） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 结构守卫对 live/template 宪法与 instructions 的解析输出（原则句、四阶段章节、指针目标、定义点计数）；文本定位记录。
- **SC-002 Source**: 守卫测试的红/绿用例逐项输出与退出码；fixture 路径集合与判定表记录。
- **SC-003 Source**: 端到端场景测试输出（模拟创建、写入、暂存、清理四步）与失败/通过断言。
- **SC-004 Source**: fresh init fixture 产物清单；`sync-mirrors.py --check` 输出；双落地守卫与 fast-fail 守卫输出。
- **SC-005 Source**: 全仓规则正文定义点检索命令与输出、交叉指针解析记录、既有 owner 页断言输出。
- **SC-006 Source**: 例外逐项 fixture 用例输出、已跟踪文件报告输出、非 git 降级记录。
- **SC-007 Source**: 唯一测试入口运行输出与失败名 `comm -13` 基线比较读数；`scan-temp-usage.py` / `scan-confirmation-gates.py` 输出；`cmp` 输出。
- **SC-008 Source**: 委托原文逐字符比对命令行、输出与差集读数（`test-evidence/verbatim-check.txt`）。
- **SC-009 Source**: 变更集清单（相对 `aaccec31d`）与逐文件归类记录、plan 的预期制品集与结构不变量读数。
- **SC-010 Source**: 结构化搜索输出（新增机制/服务/数据文件检查）、`scan-confirmation-gates.py` 相对基线读数、评审记录。

## Shared Strings *(if a string literal is consumed verbatim by tests, contracts, or snippets)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `git check-ignore` | FR-007, FR-014, SC-002 |
| `STR-002` | `git add -f` | FR-008, FR-015 |

**Citation convention**: FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析。

## Clarifications

### Session 2026-12-14（无人值守 requirements 阶段，自行裁决并记录）

- Q: 宪法承载形态——新增独立原则还是扩写既有 XVII Directory Governance？ → A: 默认新增独立原则（与 XVII 并列互补），宪法只承载原则与指针；最终编号与措辞由 clarify/plan 裁定，双落地契约与守卫计数同趟更新（A-03、FR-002、FR-020）。
- Q: 完整规则正文的 owner 落点？ → A: 默认新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）；`temp-directory-discipline.md` / `directory-governance.md` 保留各自 scope 并以指针互引；任何落点下定义点计数必须为 1（A-02、FR-010、FR-011）。
- Q: 「完整流程」的阶段边界？ → A: 四阶段——创建前分类 → 落盘前忽略校验 → 暂存/提交前门控 → 清理与例外；每阶段以指针接入既有 owner（A-04、FR-005…FR-009 的连续区间引用以具体行为准）。
- Q: 可机械守卫的断言口径？ → A: 路径集合三态判定（意图交付物 / 忽略覆盖 / 未声明未忽略）；红反例至少含「未忽略未声明入暂存」与「忽略文件无授权入暂存」；写入前用 [[STR-001]] 作单一 oracle；判决由程序给出（A-05、A-06、FR-013、FR-014）。
- Q: 例外封闭集的范围？ → A: 五项——原子写临时文件 / 库或 OS 临时目录 / 带日期记录 / 显式 [[STR-002]] 授权 / 仓外路径；增补须修订 owner 页，不存在隐含例外（A-07、A-08、FR-015）。

### Session 2026-12-14（无人值守 clarify 阶段，自行裁决并记录）

- Q: 宪法新原则的落位形态、编号与双落地计数如何裁定？ → A: 新增独立原则（不改 XVII Directory Governance），落两表表尾：live 编 `XXVI.`、template 编 `XXV.`（两侧编号各自独立、标题逐字一致）；双语标题逐字 `Gitignore Discipline (忽略纪律)`（半角括号——全角括号紧贴形态被 `bilingual-expression-check.py` 判 `full-width-parens` 红；同一标题形态用于 instructions 新顶层章节 `## Gitignore Discipline (忽略纪律)`）；原则只承载权威载体、硬禁止、两个校验点、`confirmation-gates` 指针、owner 页路径指针（`.specify/shared/guidelines/gitignore-discipline.md`）与零新机制句，不枚举例外五项；双落地同趟更新 `TEMPLATE_COUNT` 24→25、`LIVE_COUNT` 25→26、`COMMAND_COUNT` 17→18、watchlist 11→12，MUST-include 17→18，live 版本 1.22.0→1.23.0（MINOR）并更新 fast-fail 钉值（1.22.0→1.23.0、watchlist 长度 11→12）（FR-002、FR-020、A-03）。
- Q: 规则正文的 owner 页落点与既有 owner 页边界如何裁定？ → A: 落新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md` 经 `sync-mirrors.py --write` 生成、byte-identical，不手改镜像）；该页为唯一定义点（计数 = 1）；`temp-directory-discipline.md` / `directory-governance.md` / `confirmation-gates.md` 与两个扫描器既有正文零改写，唯一强制的既有 owner 页编辑是 `shared/workflow/artifact-commit-step.md` 暂存步前追加一行指针（纯加法）；instructions 新顶层章节 `## Gitignore Discipline (忽略纪律)` 由 `generate-instructions.sh` 同步到 live（FR-005、FR-010、FR-011、A-02、A-04）。
- Q: 三态判定与门控的接口形态、调用方及与 `artifact-commit-step` 的衔接？ → A: 判定载体 = 只读确定性脚本 `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`，同步生成；单次进程、零写盘、无网络）；动作 `check-ignore`（`git check-ignore --stdin -z` → `ignored` / `not-ignored` / `non-git`，非 git 显式非 0 降级不假绿）与 `classify`（候选路径集 × 意图交付物集 × 授权记录 → `intended` / `ignored-authorized` 放行、`ignored` / `unignored-undeclared` 拒绝；退出 0 / 1 / 2）；所有流程驱动提交经 `artifact-commit-step.md` 的单行指针在暂存前调用；候选集之外的未跟踪未忽略文件仅报告 finding（FR-008、FR-014）。
- Q: 例外封闭集条件如何精化，`git add -f` 授权记录形态是什么？ → A: 五项例外封闭不变；[[STR-002]] 授权记录 = 当前运行既有的带日期记录面（阶段 `test-evidence/` 或运行 session/closeout 记录，不新建存储）上一项一记录，封闭四字段 `path` / `reason` / `authority` / `recorded_at`（`authority` 为 `user` 及引文/指针或运行记录中具名的有权裁定；agent 自我判定非法）；门控经 `--authorization-file` 读取并由程序校验四字段齐全，缺记录、字段不全或自我授权按无授权拒绝（FR-015、A-07、A-08）。
- Q: 守卫落点与红/绿反例最小集如何裁定？ → A: 守卫模块 `tests/contract/test_gitignore_discipline.py`（经 `scripts/bash/run-tests.sh` 运行，确定性无网络，fixture 用 `tmp_path` + `git init`）；最小集 = FR-013 的 (a)–(e) + 例外/边界用例（FR-015 五项条件成立放行/不成立拒绝与原子写残留、FR-016 已跟踪文件只报告不静默移除、FR-017 非 git 显式降级不假绿）+ 结构断言（live/template 新原则与四阶段章节、指针可解析、定义点计数 = 1）（FR-013、A-05）。
- Q: Feature 绑定的 reuse-first 复扫（A-10）结果？ → A: **保留绑定 125、不改绑**。复扫读数：候选 `046` Implemented / `083` Ready for Review / `091` Completed / `111` Ready for Review / `124` Ready for Review 与近期 `115–124` 行均不以「尊重项目 `.gitignore` 与防误提交」为范围；`gitignore|check-ignore` 检索仅命中 `125` 行与 `109` 行历史备注的顺带提及；`125` 行与详情文件已在位（`Draft`）（A-10、§ Related Feature）。
