# R4 Analysis Findings — Worker a1（requirements ↔ plan 一致性 / 宪法对齐 / 委托保真）

- **worker**: a1（r4-a1；repair-r3 之后 R4 复跑）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`、`plan.md`、`.specify/constitution.md`、brief `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/brief-requirements.md`；权威参照 `one-source-of-truth.md`、`closed-set-claims.md`、`bilingual-expression.md`、`decision-tension.md`、`acceptance-hardening.md`；另对 plan 引用的证据做事实复测（`test-evidence/fact-impact-sweep.txt`、`verbatim-check.txt`、`eas-snapshot-a7e29a69f.txt`、`plan-gates.txt`、`.specify/features.md`）。
- **分析时点**: 2026-12-23
- **扫描范围摘要**:
  - `requirements.md`（407 行；FR-001…FR-022 / SC-001…SC-010 / STR-001…STR-008 / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007 / Clarifications 10 条 / Edge Cases / 相邻边界 14 行 / 采用分类 14 行）全文。
  - `plan.md`（480 行；Constitution Check 26 行 / Decision Tensions T-001…T-005 / EAS 27 成员 / Fact Impact Sweep F-1…F-12 / Execution Premises EP-001…EP-007 / Inherited Blockers 14 行 / SC Acceptance Coverage 10 行）全文。
  - 确定性复算：`**Input**` payload = 195 chars / 423 UTF-8 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`（与 brief §1、FR-001、SC-009、`verbatim-check.txt` 全等）；`validate-requirements.py` rc 0（407 lines / 32 definition rows / 8 shared strings，0 error / 0 warning）；`validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate` rc 0（5 records，0 error / 0 warning）；`.specify/features.md` `**Total Features**: 130` 与 130 数据行一致，135/136 行 `Ready for Review`、137 行 `Planned`；`git diff 2e4bfa60a… -- .specify/specs/135-path-time-positioning .specify/specs/136-sdd-loop-efficiency` 空；EAS 快照 27 成员与 plan EAS 表 27 行逐项相等；`.specify/.tmp/` 经 `git check-ignore` 命中 `.specify/.gitignore:30:.tmp/`；Inherited Blockers 声明的 20 个依赖产物路径全部存在。

## R3 五条 HIGH 闭合独立复核（四区分）

repair-r3（adb5afccc）确立的四区分在 requirements ↔ plan 两制品间逐项复核，未发现残留冲突：

1. **文本形 3 部分 vs 结构化 2 键**：`requirements.md:105/194/266` 与 `plan.md:348-349/377` 一致声明文本形态三部分（前缀 / filepath / hash）、结构化值恰 `{filepath, hash}` 两键且前缀不是字段；全文无「结构化 3 键」或 `prefix` 字段的相反表述（`grep` 全部命中均为「不是字段/不参与键集/无前缀分量」）。
2. **各动作结构化面权限**：`plan.md:377` + `research.md` R-01 固定 `parse`/`check` 仅文本、`resolve` 文本或结构化、`format` 仅结构化；`requirements.md:121/196-199` 无矛盾（`format` 无文本输入面、`resolve` 显式「文本或结构化」）。`check` 输入面在 FR-009 中措辞偏中性，记为 F002（MEDIUM，非阻断）。
3. **层 A1 + 层 A2 vs 层 B**：`requirements.md:127/137/180/203/289/308/339/404` 与 `plan.md:55/125-132/437` 三层划分、对象与边界一致；「无第二份硬编码值域副本」在所有出现处均限定「专指层 B」；全文无「两层」或旧型两层表述。
4. **错误消息 taxonomy**：requirements 出现的 3 个消息字面量（`invalid choice for --action: <value>`、`unsupported temporal expression`、`selector is not part of a file coordinate`）与 plan 用法逐字一致；plan 侧其余模板（`missing scheme prefix 'file://'`、`missing '@' separator`、`empty filepath component`、`empty hash component`、`non-canonical temporal component`）属 Q-01 归 plan 的输出文案，未被 requirements 反向声明；旧消息模板仅出现在 `plan.md:367-369` 的 F-12 检索 pattern（移除目标）中。

结论：在本读域内，R3 的一致性修复面未见残留矛盾，未发现新的 CRITICAL/HIGH。

## Findings

### r4-a1-F001

- **Severity**: MEDIUM
- **Location**: `plan.md:395`（§ Execution Premises EP-007 Evidence）；`test-evidence/fact-impact-sweep.txt:715-733`（§ Additional 16 wiring-source measurement）；对照 `research.md:19,70`（M-06）
- **Evidence**:
  - `plan.md:395` 写 `test-evidence/fact-impact-sweep.txt` **F-4/F-5**（16 源 grep 命中 16 条纯指针、零旧字面量；`contract.yaml` 登记不变见 F-5）。
  - 实际 F-4（`fact-impact-sweep.txt:173`）是 `result_categories|RESULT_CATEGORIES` 的 tests/ 检索，F-5（`fact-impact-sweep.txt:195`）是 `contract.yaml|CONTRACT_BASELINE_LINES…` 的 tests/ 检索；二者均非 16 接线源测量。
  - 16 接线源原始读数位于 `fact-impact-sweep.txt:715-733`（§ Additional 16 wiring-source measurement），共 17 行命中：`717-732` 为 16 个接线源的纯指针行，`733` 为 `skills/external/sdd-loop-driver/references/efficiency-model.md:225` 的 `git show <commit>:requirements.md`（既有 git 用法、非接线源）；该 17 行区块结尾没有分类行，归类说明只存在于 `research.md:19,70`（M-06：16 条纯指针 + 1 条 coincidental）。
- **Description**: 一个标记为 `verified` 的 Execution Premise 的证据指针指向了错误的证据小节（F-4/F-5 而非 Additional 16 wiring-source measurement），且被引用的证据区块自身缺少对第 17 行（efficiency-model.md）的分类注记。实质测量结论（16 源零改动）在 `research.md` M-06 与同一证据文件内可复核，故不构成语义不一致或覆盖缺口，属证据可追溯性的次要缺陷。
- **Recommendation**: 将 `plan.md:395` 的证据引用改为 `research.md` M-06 + `test-evidence/fact-impact-sweep.txt` § Additional 16 wiring-source measurement；并在 `fact-impact-sweep.txt:733` 后补一行分类注记（16 pointer / 0 changed；`efficiency-model.md:225` 为既有 git 用法 coincidental）。

### r4-a1-F002

- **Severity**: MEDIUM
- **Location**: `requirements.md:198`（FR-009）、`:121`（US3 场景 3）、`:338`（SC-003）；对照 `plan.md:377`（F-12 等价裁决）与 `research.md` R-01
- **Evidence**:
  - FR-009（`requirements.md:198`）：`parse` 写「纯词法解析单条**文本**定位符」，`resolve` 写「单条定位符（**文本或结构化**）」，`format` 由 FR-007/FR-008 写「只接受结构化、无文本输入面」，而 `check` 写「接受**一条或多条定位符** + 显式 `--repo`」，未限定为仅文本定位符、也未写明拒绝 `--structured`。
  - `plan.md:377` / `research.md` R-01 固定：`parse` 仅文本输入面、禁 `--structured`；`check` 亦仅文本输入面（C-12）；结构化仅 `resolve` 与 `format` 承载。
  - 两制品无直接矛盾（Q-01/A-11 把 CLI 旗标与结构化字段归 plan），但需求级读者不能仅凭 FR-009 判定 `check` 是否接受结构化输入，须打开 plan 侧 C-12。
- **Description**: 四区分中「各动作结构化面权限」在 requirements 侧对 `check` 留下中性表述，与 plan 侧已裁定的 `check` 仅文本输入面之间存在表述不对称（非语义冲突）。属次要需求可判定性缺口。
- **Recommendation**: 在 FR-009 的 `check` 句补「仅文本定位符输入面（`--structured` 不适用，exit 2）」并在 SC-003/US3 场景 3 同步一词；或显式引用 plan 的选项矩阵条款（C-12）。

### r4-a1-F003

- **Severity**: LOW
- **Location**: `requirements.md:279`（Assumptions A-01）
- **Evidence**: A-01 写「派发 brief §1.1 的用户委托原文及其语言为 canonical」；brief 文件（`/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/brief-requirements.md`）的委托原文标题为 `## 1. 用户委托原文`，全文无 `1.1` 子节（`grep -n "1\.1" brief-requirements.md` 无命中，rc=1）。
- **Description**: 一个不存在的交叉引用编号（§1.1），不影响委托原文逐字保真本身（已复算 195/423/08479d9b… 与 brief 完全一致）。
- **Recommendation**: 将 `brief §1.1` 改为 `brief §1`。

### r4-a1-F004

- **Severity**: LOW
- **Location**: `plan.md:66`（Constitution Check 行 XXV）
- **Evidence**: 行 XXV 写「本 plan 不转述或改写委托原文，三要点（双语术语+`file://`、只定位文件去 selector、`<filepath>@hash`）逐项落契约与任务」。该行实际给出了一处三要点压缩转述，但未附 Commission Fidelity 台账或指向 requirements.md § Overview 台账/`**Input**` 的稳定锚点（plan 仅在 `plan.md:5` 的 Input 字段指向 requirements.md）。
- **Description**: 宪法 XXV 要求「每一次转述 MUST 附一份台账」「执行提示词 MUST 内嵌原文块或按稳定锚点引用它」。规范原文与完整六项台账已在 `requirements.md` § Overview（`:42-49`）与 FR-001 完整落位（逐字复算通过），plan 该行若被严格读作「转述」则缺台账指针；属合规行文可改进点，不影响输入保真实质。
- **Recommendation**: 在该行补「见 requirements.md § Overview 委托保真台账（FR-001）」的锚点指针，或删去括号内的三要点压缩转述、只保留 `**Input**` 与 FR 指针。

### r4-a1-F005

- **Severity**: LOW
- **Location**: `plan.md:471,477,479`（§ Success Criteria Acceptance Coverage 的 Acceptance scenario 列）
- **Evidence**: `plan.md:471` SC-001 → `US1 场景 1`（而 SC-001 `requirements.md:336` 同时覆盖 US1 场景 1–3：术语检索、`file://` 前缀形态、镜像/framework-map）；`plan.md:477` SC-007 → `US5 场景 4`（SC-007 `requirements.md:342` 另含相邻边界/采用分类表更新，对应 FR-016 与 US5 场景 3）；`plan.md:479` SC-009 → `US6 场景 1`（SC-009 `requirements.md:344` 的 ② 范围闭合对应 US6 场景 3）。
- **Description**: 覆盖表的场景列对多场景 SC 只记了单一代表场景；对应证据指针（C-41…C-45、EAS/dirty-file 基线等）已列出且全部 SC-Scenario 编号均真实存在，因此属映射表述不完整而非覆盖缺口。
- **Recommendation**: 为多场景 SC 列出全部对应场景号（如 SC-009 → `US6 场景 1 + 场景 3`；SC-001 → `US1 场景 1–3`）。

## 汇总

- **严重度计数**: CRITICAL 0 / HIGH 0 / MEDIUM 2（F001、F002）/ LOW 3（F003、F004、F005）。
- **CRITICAL/HIGH 清单**: 无。
- **零发现声明（按检查类）**:
  - **FR → plan 覆盖**: 22/22 无缺口（requirements 22 FR 均由 plan Summary/Design/Tension/Fact Impact Sweep/契约 C-01…C-52 或 feature-ref 的 22 行 FR→clause 映射承接；Plan 中 FR 编号多以区间引用，非缺失）。
  - **SC → 验收证据映射**: SC-001…SC-010 均有 Verification path 与证据指针，全部 10 行在位；仅 F005 的次场景列举不完整（LOW）。
  - **宪法对齐**: plan Constitution Check 26 行（I…XXVI）与 `.specify/constitution.md` v1.23.0 的 26 原则标题与顺序逐条一致，26 Pass / 0 Fail，未见无理由 Fail；抽核证据指针（`.specify/workflow/git.md`、`script_interface_cli.py`、`declaration_reader.py`、`run-tests.sh`）均存在。
  - **Decision Tensions**: T-001…T-005 均含 decision / antithesis（可独立采纳 + 更优条件）/ binding_constraints 双极 / discriminating_evidence（二值）/ expected_sacrifice（绑定已声明 SC Source）/ revision_trigger；`validate-decision-tensions.py` 0 error（5 records）；承重（触及语法契约/宪法 XIV 等）。
  - **Input 逐字保真**: 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，与 brief 与 `verbatim-check.txt` 全等，保留换行/13 空格/3 前导空格。
  - **双语术语唯一首选与可检索**: `[[STR-007]]` = `文件时空坐标(File Space-Time Coordinate)`（半角紧贴）在定义/要求面（FR-003、SC-001、SC-008、A-04、Clarifications Q6）一致；别名集与旧名降位一致；无第二首选术语。
  - **clarify 裁决写回**: Clarifications Session 2026-12-23 共 10 条裁决全部在 FR/SC/A 中有对应落点（last-`@`、零转义、9 类结果、content_identity 移除、旧格式拒绝、双语术语、事实键集与三层、时间与归一化、glossary 处置、生命周期边界）；遗留 Q-01/Q-02 已由 plan（research/contracts/Fact Impact Sweep）裁定。
  - **execution 类 final SC 下限**: 规则要求 ≥1 个 final 路径准则（`acceptance-hardening.md:381-384`）；本规格 SC-001…SC-005 为 `final`（5 个）、SC-006…SC-010 为 `supporting`，每个 SC 行末 `**Path**: final|supporting` 恰一次且为行尾；下限满足。
  - **三层启动校验 / 错误消息 / 文本三部分 vs 结构化两键**: 无残留矛盾（见上节 R3 复核）。
- **可接受设计选择（非 finding）**:
  - 文档标题 / `Feature Name` / features.md 描述使用 `File Space-Time Coordinate（文件时空坐标）`（全角括号、英文在前）或 `文件时空坐标（File Space-Time Coordinate）`（全角），与 STR-007 半角形态不同；该写法沿袭 135 的 Feature Name 既有惯例（`Path-Time Positioning（文件路径的时空定位）`），且 `requirements.md`/`plan.md`/`features.md` 不在 bilingual-expression 覆盖定义面封闭集内；定义面（owner/glossary/framework-map）仍按 FR-003/SC-001/SC-008 逐字 STR-007，故视为可接受。
  - `.specify/features.md` 137 落账行记 `10 shared strings`：该条为 requirements 阶段 dated 记录，当时 requirements 确含 STR-009/STR-010（其后 clarify/repair 零转义裁决移除，现为 8 shared strings，validate-requirements 读数 8）；属历史 dated 记录，不按现行事实引用。
