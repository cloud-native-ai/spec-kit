# Analyze Findings — r5-a1 (Feature 137-file-spacetime-coordinate)

- **Worker**: a1（只读分析；叶子；不派发、不写状态脊）
- **读域**: requirements.md ↔ plan.md 一致性 / 宪法对齐 / 委托保真（含 R4 修复点 E-04、E-06、C-10、C-20、C-32 的独立确认）
- **权威参照**: `.specify/constitution.md`（v1.23.0，26 原则）、`.specify/shared/guidelines/one-source-of-truth.md`、`closed-set-claims.md`、`bilingual-expression.md`、`acceptance-hardening.md`、brief `brief-requirements.md`
- **分析时点**: 2026-12-23
- **扫描范围摘要**: 通读 `requirements.md`（406 行，22 FR / 10 SC / Clarifications / Assumptions / Shared Strings / Edge Cases / Runtime Stack / Execution Premises）、`plan.md`（480 行，Constitution Check / Decision Tensions T-001…T-005 / EAS / Fact Impact Sweep / Execution Premises / Inherited Blockers / SC Acceptance Coverage）、`contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md`、`data-model.md`（仅用于确认 R4 闭环与需求一致性）、`test-evidence/fact-impact-sweep.txt` § Additional 16 wiring-source measurement、`test-evidence/plan-gates.txt`、`test-evidence/eas-snapshot-a7e29a69f.txt`。未读取任何其他 worker 的 findings；未修改任何规格制品或代码。
- **输入保真复算（命令读数）**: `**Input**` 唯一比较窗口 payload（`requirements.md:18-19`，`User description: "` 与闭环 `"` 之间）= `len=195` 字符 / `423` UTF-8 字节 / `sha256=08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，与 brief §1 三项读数逐字一致。
- **R4 修复点独立确认（均已闭合，不再作为 finding）**:
  1. **E-04 成功表 `result` 约束**: `data-model.md:45,53,69` 明确 success 记录 `result` 固定为 `resolved`，失败类别属独立失败记录形状并带 `message`、无 success-only 字段；与 `contracts/engine-interface.contract.md:24,26`（C-23/C-24）及 `requirements.md:199`（FR-010 9 类闭集 / 退出码）一致。
  2. **C-32 小写范围**: `contracts/engine-interface.contract.md:42`（C-32）已将“小写”限定于 Git 对象标识（`commit`/`blob`），`filepath`/`locator`/`hash` 按 C-03/C-09 原样保真输出、不做大小写折叠；与 C-12（`:34`）、C-23/C-24、`requirements.md` FR-009/011/012 的小写表述（仅 commit ID / `format` 输入 / 前缀）无冲突（全量 grep「小写」复核，无“全部输出小写”残留主张）。
  3. **E-06/C-10/C-20 hash 动作面**: `data-model.md:99`、`contracts/coordinate-grammar.contract.md:30`（C-10）、`contracts/engine-interface.contract.md:18`（C-20）统一为：`format` 施 C-08 规范形（完整小写 40/64 位 `[0-9a-f]`，拒缩写/可变 ref/大写混合 hex）；`resolve` 走 E-03/C-05 词法三类（含大写/混合 hex 属 `mutable-ref`）；与 `requirements.md:196`（FR-007 仅 `format` 规范形）、`:200`（FR-011 三类含大写/混合 hex）一致。
  4. **E-04 resolve 失败形状**: `data-model.md:77` 的定位符失败 `{schema_version, action, result, input_form, locator?, message}` 与环境失败 `{schema_version, action, result, message}` 与 `contracts/engine-interface.contract.md:24`（C-23）及 `data-model.md:182`（V-11）一致。
- **其余复核结论（无发现）**: SC-001…SC-005 为 `final`（5 项 ≥ execution 类 1 项下限）、SC-006…SC-010 为 `supporting`，10 条 SC 定义行 `**Path**` 标记均恰一次且为行尾 token；`plan.md:467-480` 覆盖表 10/10 场景单元 `US<n> 场景 <m>` 均解析到存在的 `### User Story <n>`；22 个 FR 全部在 3 份契约中被引用（`FR-001…FR-022` 连续无缺）；宪法 Check 26 行全部 Pass、无 Fail，原则编号 I…XXVI 与 v1.23.0 名册一致；Decision Tensions T-001…T-005 六字段完整（antithesis 含“何时更优”、双极约束非空、二值 evidence、expected_sacrifice 绑定已声明 SC Source、revision_trigger 可重开），`test-evidence/plan-gates.txt` 的 `validate-decision-tensions.py` rc 0；Clarifications 10 条裁决均写回对应 FR/SC（Q-01/Q-02 在 plan 已裁定）；双语首选术语 `文件时空坐标(File Space-Time Coordinate)`（STR-007）与别名/旧名历史定位一致，无第二首选；EAS 27 成员与 `eas-snapshot-a7e29a69f.txt` 成员集及 `list_sha256=a7e29a69f…` 复算相等；`contract.yaml` 122 行且第 122 行为 `path-time-positioning`；`shared/declarations/facts/path-time-positioning.yaml` 顶层 5 键、consumers 7 项与 plan/C-30/data-model E-07 一致；`.specify/.tmp/` 已由 `.specify/.gitignore:30` 忽略；Inherited Blockers 声明的 10 个依赖产物路径全部存在。

## Findings

### r5-a1-F001

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:85`（Decision Tension T-001 `binding_constraints` -> `pole_b`）
- **Evidence**: `plan.md:85` 写作“既有 135 owner/fact/act 的 `escape_leader`/`escape_percent`/`escape_hash` token”；实际事实载体 `shared/declarations/facts/path-time-positioning.yaml:41` 为 `escape_lead: "%"`，`tests/contract/test_path_time_positioning_declarations.py:67` 与 plan 自身 F-1 pattern（`plan.md:238,240,242`）均为 `escape_lead`；同句“owner/fact/act”名词不完整（owner/fact 后应为 engine）。
- **Description**: T-001 反题侧引用了一个不存在的旧 token 名（`escape_leader`）并截断了证据主体名，属措辞/标识符笔误；不影响 T-001 的决策、双极约束与二值判据，但会误导按名核对旧 token 集合的读者。
- **Recommendation**: 将 `escape_leader` 更正为 `escape_lead`，并把“owner/fact/act”补全为“owner/fact/engine”（或列出具体路径）。

### r5-a1-F002

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:193`（FR-004）；交叉参照 `requirements.md:200`（FR-011）、`requirements.md:106`（US2 场景 3）、`requirements.md:174,178`（Edge Cases）、`contracts/coordinate-grammar.contract.md:36`（C-13）
- **Evidence**: FR-004 括注写“（若仓库根确有该路径的常规文件则按普通文件处理，否则 `path-absent`）”；而 FR-011 规定“树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（exit 1），路径在该提交树不存在 … MUST 判 `path-absent`”，Edge Cases:174 仅写“若不存在则 `path-absent`”，Edge Cases:178、US2 场景 3 与 C-13 均把树/符号链接/gitlink 判 `not-a-file`。
- **Description**: 对 `file://host/path@<hash>` 中 `host/path` 恰为已存在但非普通文件（树、符号链接、gitlink）的情形，FR-004 的“否则 `path-absent`”字面读法与 FR-011/C-13 的 `not-a-file` 分类不一致。FR-011 及契约更具体、实现可按其执行，故属需求措辞的次要语义歧义而非阻断缺口；但同一输入存在两类判决表述。
- **Recommendation**: 将 FR-004 括注改为“若不存在则 `path-absent`；存在但非普通文件按 FR-011 判 `not-a-file`”，或删除该括注中的分类结论并指向 FR-011/Edge Cases。

### r5-a1-F003

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:236`（§ Fact Impact Sweep Reading/Scope）、`plan.md:395`（EP-007）；`test-evidence/fact-impact-sweep.txt:715-733`
- **Evidence**: `requirements.md:205`（FR-015）要求“plan 的 Fact Impact Sweep MUST 实测并列出两类集合（改动/未改动）”。但 `plan.md:235-236` 声明 § Fact Impact Sweep 的 Scope 仅为 `tests/`（`--include='*.py'`），其 Reading 只列 6 个既有测试文件命中，未提及 16 个接线源；16 源实测位于 `test-evidence/fact-impact-sweep.txt:715` 的 `## Additional 16 wiring-source measurement (outside tests/; read-only)`（16 条纯指针命中在 717-732；733 行 `efficiency-model.md` 的 `git show <commit>:requirements.md` 已在 `contracts/declaration-and-wiring.contract.md:30` C-47 归类为既有 git 用法），且 C-47 明确“改动集合为 0”。`plan.md:395` EP-007 却把“16 源 grep 命中 16 条纯指针、零旧字面量”的出处写成“`test-evidence/fact-impact-sweep.txt` F-4/F-5”，而该文件/本 plan 的 F-4/F-5 是 tests 树的 `result_categories` 与 `contract.yaml` 组（`plan.md:278-299`），并非接线测量。
- **Description**: FR-015 的实质义务（实测并列出改动/未改动两类集合）已由 C-47 与该附加证据节满足，但被要求的 § Fact Impact Sweep 节缺少指向该读数的行，且 EP-007 的证据引用指向错误小节；按 citation 复核者会在 F-4/F-5 找不到“16 源”读数，降低可验证性。
- **Recommendation**: 在 `plan.md` § Fact Impact Sweep 的 Reading/Scope 增加一行指针（指向 `test-evidence/fact-impact-sweep.txt` § Additional 16 wiring-source measurement 与 C-47，写明 unchanged=16 / changed=0），并将 EP-007 引用由 `F-4/F-5` 更正为该附加节（如需保留 `contract.yaml` 可另引 F-5）。

## 汇总

- **CRITICAL**: 0
- **HIGH**: 0
- **MEDIUM**: 2（r5-a1-F002、r5-a1-F003）
- **LOW**: 1（r5-a1-F001）

- **零发现声明**: 未发现 CRITICAL 或 HIGH 级 finding；未发现宪法 unjustified Fail、未发现 SC 覆盖缺口、未发现 Input 逐字保真偏差、未发现 Clarifications 遗留未写回歧义、未发现 decision tension 承重字段缺失或 expected_sacrifice 未绑定 SC Source。R4 的 2 HIGH（E-04 成功表 `result` 约束、C-32 小写范围）与 2 个 sibling（E-06/C-10/C-20 hash 动作面、E-04 resolve 失败形状）均已独立确认闭合。
