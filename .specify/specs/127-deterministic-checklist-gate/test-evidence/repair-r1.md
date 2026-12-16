# analyze 门回环修复记录 — repair-r1

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 1（repair-r1）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 9/9（a1-F001、a1-F002、a1-F003、a2-F001、a2-F002、a3-F001、a3-F002、a3-F013、a3-F014）
- **Plan constraint**: active（plan_commit / approved_baseline_commit = `9be935a54`）— plan-owned 触碰均按一致性/完整性修复处理，逐条见下方 `PLAN-EDIT:` 段。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r1-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（9/9）

### 1. a1-F001（HIGH，requirements.md）— 闭合词汇/阈值单一定义点归属矛盾
- `requirements.md` SC-002：由「规则名称、闭合词汇（引擎单一常量）与红/绿示例落方法指引单一定义点」改为「规则叙述（含规则名称）与红/绿示例落方法指引 owner 页，闭合词汇/阈值只按路径+常量名引用引擎模块级常量（唯一机器可读定义点）且方法指引不复述第二份词表/阈值，其它载体只按指针引用」。
- `requirements.md` RS-010 Joint acceptance：由「校验器/lint 规则与闭合词汇落此单一定义点」改为「规则叙述/溢出声明语法/红/绿示例落此 owner 页，闭合词汇/阈值只按路径+常量名引用引擎模块级常量（SC-002、SC-003）」。
- `requirements.md` US3 叙述段：同步把「规则口径与闭合词汇落在 checklist 方法指引」对齐为「规则口径落 checklist 方法指引 owner 页，闭合词汇/阈值按路径+常量名引用引擎模块级常量」。
- 以 FR-014 / FR-017 为准，未改 FR/SC 语义范围；validate-requirements 0/0。

### 2. a1-F002（HIGH，requirements.md）— FR-018 调用命令补 `--json`
- `requirements.md` FR-018 调用命令串补为 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <requirements.md> --json`，与同句「该次 `--json` 输出写入证据文件」及 FR-019 的 U4 复跑命令一致。

### 3. a1-F003（HIGH，requirements.md）— SC-009/FR-028 允许集纳入 checklists/ 类目
- `requirements.md` FR-028 与 SC-009 的「比较单元」显式增补「（含 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下后续阶段 dated checklist 产物类）」；Closed-Set Claims 五要件与「未定义聚合词清零」表述不变。

### 4. a2-F001（HIGH，plan.md / data-model.md）— `--repo` 失败语义与 C-04 对齐
- 以 `contracts/engine-interface.contract.md` C-04 与 `data-model.md` E-12/V-03 为准：
  - `plan.md` PA4：改为「`--repo` 显式给出且非存在目录 → 退出 2；未给 `--repo` 且默认仓库根不可解析（非 git 工作树）时仅 `file-line` 检查 `degraded` + `repo-unresolvable` warning + 总 `status=degraded`（无 error 时退出 0）」。
  - `plan.md` T-002 标题、decision、discriminating_evidence：同步补入「显式非法 `--repo` → 退出 2」与「仅默认仓库根不可解析降级」，消解标题与 decision 的自相张力。
  - `data-model.md` E-4 说明句补明 degraded 条件为「未给 `--repo` 且默认仓库根不可解析」；E-12/V-03 契约语义未改。

### 5. a2-F002（HIGH，plan.md / data-model.md / feature-ref.md）— SC-009 允许集补 checklists/ carve-out
- 与 #3 同一裁决：把 `.specify/specs/127-deterministic-checklist-gate/checklists/`（后续阶段 dated checklist 产物类）显式纳入 Evidence-sink class / 证据落点类：
  - `plan.md` Constraints（L65）、PA11、Re-check ④、Project Structure（`checklists/` 注释）、Evidence-sink class（L519）。
  - `data-model.md` E-15 `EvidenceSinkClass` 与 I-12「范围包含」。
  - `feature-ref.md` SC-009 证据行。
- 公式保持 `变更集 ⊆ Expected Artifact Set ∪ 证据落点类`（闭合并可判定），五要件不变。

### 6. a3-F001（HIGH，tasks.md）— 三条 lint 红/绿 fixture 与 lint-mode parity 归属
- `tasks.md` T003：新增三条 lint 规则（`scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference`）的红/绿 fixture 授权（红 fixture 产出规则名 label finding 且 exit 1；绿 fixture 零 finding 且 exit 0；C-22），承载列表补 FR-010、FR-011、FR-012、FR-013。
- `tasks.md` T004：新增 `--lint <RULES>` 选择模式 parity 断言（重复/逗号枚举/`all` 去重保序，规则名作 `checks[].label`/`findings[].label`，与结构模式同接口/JSON schema/退出码/零写盘；非法规则名 exit 2；C-07/C-23）。
- `tasks.md` T021/T022：明确引用 T003 的 lint fixture 子集与 T004 的 lint-mode parity 子集；Plan-Derived Coverage 行 38/39 备注同步。
- 任务总数仍 48（≤160）；42 条 `[green:]` 仍各认领一次（无缺失/重复）。

### 7. a3-F002（HIGH，contracts/check-rules.contract.md 与 contracts/lint-rules.contract.md）— 补齐两个闭合常量成员集
- `contracts/lint-rules.contract.md` C-17：补齐 `QUESTION_AUXILIARIES` 闭合 16 项（Are/Is/Do/Does/Did/Can/Could/Will/Would/Should/Shall/May/Must/Has/Have/Had，与 research.md Q3/C-D4 一致）与 `PREDICATE_LEADERS` 明确闭合 24 项（defined/define/specified/documented/quantified/clarified/addressed/included/excluded/required/consistent/measurable/measured/covered/identified/validated/verified/tracked/mapped/referenced/resolved/tested/described/listed，覆盖 methodology Required Patterns 谓词）。
- `contracts/check-rules.contract.md` C-15：常量名单中二者后补指针「（闭合成员集见 `contracts/lint-rules.contract.md` C-17）」，常量名与 owner 指针不变。

### 8. a3-F013（CRITICAL，tasks.md / contracts）— 宪法 XXVI 两个校验点义务
- `tasks.md` T001：首次写入前增加 Pre-Write Ignore Check（`.specify/shared/guidelines/gitignore-discipline.md` § 2–3；`python3 scripts/python/gitignore-gate.py check-ignore` 查询候选路径，scratch 须读 `ignored`、意图交付物读 `not-ignored` 并声明 intended；读数记入同一证据文件）。
- `tasks.md` T024、T039：创建 `.specify/.tmp/` 受制裁临时根之前增加 `gitignore-gate.py check-ignore .specify/.tmp/<temp-root>` 期望 `ignored`（exit 0）并记读数。
- `tasks.md` T042 与 Notes 提交纪律：staging/提交前按 `.specify/shared/guidelines/gitignore-discipline.md` § 4 与 `.specify/shared/workflow/artifact-commit-step.md` 运行 `python3 scripts/python/gitignore-gate.py classify` 门控显式候选路径（exit 0；违规呈现路径与理由并阻断；按显式路径暂存，禁止 `git add -A`），读数记入 scope-closure 证据。
- `contracts/adjacent-distribution-guard.contract.md` C-42：补入同一两个校验点义务与 owner 指针（`gitignore-gate.py check-ignore` / `classify`、`.specify/shared/workflow/artifact-commit-step.md`），不新增机制。

### 9. a3-F014（CRITICAL，tasks.md）— Pre-Status-Flip Gate 顺序重排
- 交换 T047/T048 内容与依赖：新 **T047**（`blockedBy: T046`）为 Completion Gate final re-validation（GATE-1…GATE-5 复跑与读数记录、`verification.md` 每 SC 的 `SC-NNN_status=` 行齐备、任务零 open）；新 **T048**（`blockedBy: T047`）为两生命周期载体同步（`features/<ID>.md` 与 `features.md` 127 行，仅在 T047 终验通过后按 implement closure reading 翻转）。
- `tasks.md` T046 明确每 SC 均带 `SC-NNN_status=` 行；Plan-Derived Coverage 行 12（verification.md → T047）、行 48/49（carriers → T048）、行 50（evidence tasks 含 T047）同步；Phase 10 Purpose、Phase Dependencies、MVP 步骤叙述同步为先终验后状态翻转。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — PA4 与 T-002（标题/decision/discriminating_evidence）按 C-04 对齐 `--repo` 失败语义（a2-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — Constraints（L65）、PA11、Re-check ④、Project Structure（`checklists/` 注释）、Evidence-sink class（L519）显式纳入 `checklists/` dated checklist 产物类（a2-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — E-4 degraded 条件澄清；E-15 EvidenceSinkClass 与 I-12 纳入 `checklists/` 类目（a2-F001/a2-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md` — minor — C-15 为 `QUESTION_AUXILIARIES`/`PREDICATE_LEADERS` 补闭合成员集指针（a3-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md` — minor — C-17 补齐 `QUESTION_AUXILIARIES`（16 项）与 `PREDICATE_LEADERS`（24 项）闭合成员集（a3-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md` — minor — C-42 补入 `.specify/shared/guidelines/gitignore-discipline.md` 两个校验点义务与既有脚本/接线指针（a3-F013）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` — minor — SC-009 证据行补 `checklists/` 类目显式 carve-out（a2-F002）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9），无新增/删除定义；行数 402、definition rows 37、shared strings 6 不变。
- 语义差异：仅矛盾消除——FR-018 命令串补 `--json`（a1-F002）；FR-028/SC-009 比较单元显式纳入 `checklists/` 类目（a1-F003）；SC-002/RS-010 归属表述对齐 FR-014/FR-017（a1-F001）；US3 叙述同步对齐。**Input** 五段原文与 Flow Class/Flow Type 行未改。

## 确定性门读数
见 `test-evidence/repair-r1-gates.txt`：validate-requirements 0/0；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0）；decomposition-check `proceed`（fr 28 / task 48）；validate-decision-tensions 0/0；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
