# Feature 137 — Analyze repair-r2

- **worker**: analyze repair-r2 执行者（叶子；不派发驱动、不写状态脊、不加载驱动/循环技能）
- **日期**: 2026-12-23
- **worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate`
- **baseline HEAD**: `c37ec947a`（repair-r1 之后）
- **输入 findings**: `test-evidence/analyze/verify-r2.md`（fresh-context 独立复核 confirm 的 4 条 R2 HIGH：r2-a2-F001、r2-a2-F002、r2-a2-F003、r2-a3-F001）与 `test-evidence/analyze/r2-a2-findings.md`、`r2-a3-findings.md`
- **协议边界**: 未改变协议设计（仍 `file://<filepath>@<hash>`、last-`@` 切分、零转义、9 类结果、结构化 `{filepath, hash}`）；仅做制品一致性、sweep 覆盖与分层措辞修复
- **门读数**: 见 `test-evidence/repair-r2-gates.txt`（全部 rc=0）

**结论**: **4/4 confirmed HIGH 已关闭**（r2-a2-F001、r2-a2-F002、r2-a2-F003、r2-a3-F001）；另以低风险方式关闭 1 条可选 MEDIUM（r2-a3-F002 blockedBy 传递闭包，折入任务图边与依赖说明）；其余 MEDIUM/LOW 留作 residue（**24 条：MEDIUM 10 / LOW 14**）。

---

## 1. r2-a2-F001（HIGH）— `format` 前缀分支不可达

**根因**: FR-007、FR-008、US3 场景 3、SC-003 把「缺失 `file://` 前缀」列入 `format` 的 `invalid-locator`（exit 1）拒绝清单；但按 C-08/C-18/C-19/C-10/C-20，`format` 无文本输入面（只收结构化 `{filepath, hash}`，`--locator` 用法错误 exit 2，携带 `locator`/`prefix` 等未知键 exit 2），该分支不可达且自相矛盾。

**修复（全部按「前缀级拒绝归文本定位符动作 `parse`/`resolve`/`check`（C-01/C-06）；`format` 只保留结构化 C-08 拒绝面 + C-10/C-20 schema 级 exit 2」对齐）**:
- `requirements.md:121`（US3 场景 3）：format 拒绝清单移除「缺失 [[STR-004]] 前缀」；补明前缀拒绝归 `parse`/`resolve`/`check`（C-01/C-06）、`format` 无文本输入面/前缀分量、携带 `locator`/`prefix` 等未知键属畸形结构化输入 exit 2（C-08/C-10/C-18/C-20）。
- `requirements.md:196`（FR-007）：移除「缺失 [[STR-004]] 前缀」拒绝项；畸形结构化输入未知键加入 `locator`/`prefix` 等文本/前缀键；补明 `format` 只收 `{filepath, hash}`、无文本输入面、前缀级拒绝归 `parse`/`resolve`/`check`（C-01/C-06、C-08、C-18）。
- `requirements.md:197`（FR-008）：`format` 句改写为「只接受结构化 `{filepath, hash}`、无文本输入面（无前缀分量；携带 `locator`/`prefix` 等未知键按 C-10/C-20 exit 2）；hash 含 `#` 等非法字符（含 selector）或非规范时间组件 → `invalid-locator`（exit 1）；非法路径 → `unsafe-path`（exit 1）」；缺失前缀拒绝明确归 `parse`/`resolve`/`check`。
- `requirements.md:338`（SC-003）：format 拒绝清单移除「缺 [[STR-004]]」；补明前缀拒绝归文本定位符动作、`format` 仅结构化 `{filepath, hash}` 无前缀分量、未知键 exit 2。
- `contracts/coordinate-grammar.contract.md:26`（C-08）：明确前缀级拒绝归文本定位符动作（`parse`/`resolve`/`check`；C-01、C-06）；`format` 结构化输入携带 `locator`/`prefix` 等键属未知键，按 C-10/C-20 畸形结构化输入退出 2。
- `contracts/engine-interface.contract.md:28`（C-25）：`missing scheme prefix 'file://'` 标注为文本定位符动作 `parse`/`resolve`/`check`；`format` 无文本输入面、前缀级拒绝不可达。

**修复后读数**:
- `format` 拒绝清单不再含「缺失 `file://` 前缀」：requirements FR-007/FR-008/US3-3/SC-003 四处剩余 `缺失 [[STR-004]]` 均为「前缀级拒绝归 `parse`/`resolve`/`check`」归属句；C-08/C-25 同步。
- 门禁：`validate-requirements` 0 error / 0 warning；`pre-analyze --stage plan/tasks` pass（见 `repair-r2-gates.txt`）。

---

## 2. r2-a2-F002（HIGH）— 值域副本张力（分层裁决）

**根因**: C-30/T-005 同句既要求精确校验 `canonical_form_tokens`（`file://`/`@`）与 `exit_codes`（0/1/2），又禁止「第二份对外值域副本」；T-005 反题/判据把这两组协议标量键值列入被拒硬编码表，M-04「沿用同一骨架，替换闭集」按字面保留 135 的 `STATEMENT_LISTS` 硬编码成员表 + 集合相等断言。

**修复（统一分层裁决，贯穿所有落点）**:
- **层 A（允许且必须）**: schema/键集/类型 + 协议标量常量校验（顶层键集 `{fact, kind, statement, consumers, former_carriers}`、`statement` 精确 6 键、成员集类型/结构、`canonical_form_tokens` 恰 2 键且值为 `scheme_prefix: "file://"`/`filepath_hash_separator: "@"`、`exit_codes` 恰 3 键且值为 `ok: 0`/`locator-failure: 1`/`input-error: 2`；这些协议标量常量由 C-01/C-02/C-25/C-27 固定，校验它们不构成第二份闭集成员副本）。
- **层 B（禁令对象）**: 四个封闭成员词表 `actions`/`time_input_categories`/`result_categories`/`workspace_observations` 的成员仅来自该次 fact 读取结果并作为唯一发射词汇；引擎代码 MUST NOT 硬编码与事实并行的成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值；失配/损坏/结构键集不合 exit 2；四成员词表被篡改加入未实现成员时不靠第二份表检测（T-005 expected_sacrifice）。

**分层裁决落点清单**:
- `contracts/engine-interface.contract.md:38`（C-30）：重写为 `declaration fact layered startup validation and no second member table`，逐层写明 (A)/(B)、失败退出 2、`statement` 键集残留 `anchor_kinds` exit 2、四成员词表检测代价；`:71` 可追溯性行同步；`:8` 头部「启动断言」→「分层启动校验」。
- `plan.md:123-132`（T-005）：decision/antithesis/binding_constraints（pole_a/pole_b）/discriminating_evidence/expected_sacrifice/revision_trigger 全字段按分层重写；反题仅针对四成员词表硬编码副本 + 集合/键集合相等断言，并显式声明层 A 标量/键集校验允许且必须保留；判据拆为「(i) 无四成员硬编码表/集合断言 + (ii) 层 A 校验在位」。
- `plan.md:47`（Constitution VI）、`:55`（XIV）、`:395`（Complexity Tracking）：改为分层口径（层 A schema/协议标量校验 + 层 B 四成员词表读取驱动）。
- `requirements.md:203`（FR-013）：分层声明事实启动校验(declaration-fact startup validation)全文；`:137`（US4 场景 3）、`:180`（Edge 事实与登记）、`:272`（Declaration Fact 实体）、`:289`（A-11）、`:305`（RS-002）、`:308`（RS-005）、`:339`（SC-004）、`:404`（Clarification Q7）、`:127`（US4 概述）与 `:280`（A-02）同步；事实内容义务（`statement` 不得残留 `anchor_kinds`/已移除类别）与引擎检测口径区分保留。
- `research.md:17`（M-04）：135 现状保留为实测描述；137 续句改写为「沿用 CLI/IO 骨架；`_require_fact`/`_validate_fact_body` 改为分层启动校验；层 B 四成员词表由读取结果驱动，不保留 `STATEMENT_LISTS` 等硬编码成员表与集合/键集合相等断言」；`:64-66`（R-07）与 `:78`（R-10）同步。
- `data-model.md:165`（I-12）、`:187`（V-18）：分层措辞与失败条件同步；V-18 注明四成员未实现成员不靠第二份表检测（T-005 代价）。
- `tasks.md:22`（DoD-4）：分层启动校验摘要；`tasks.md:175`（T007）、`:239`（T029）、`:243`（T033）、`:263`（T042）、`:169`/`:235`/`:237`/`:250`/`:383` 同步；T033 明确不保留 `STATEMENT_LISTS` 类硬编码成员表/集合相等断言。
- `feature-ref.md:23`（引擎交付根绑定）、`quickstart.md:211`（S-6 标题）、`checklists/requirements-quality-2026-12-23.md:71`（CHK030）同步分层措辞。

**修复后读数**:
- 规格检索（不含历史 dated repair-r1/analyze）：`启动断言` = 0 命中；`无第二份硬编码值域副本` / `硬编码第二份对外值域副本` = 0 命中；`相等断言` 仅存于 T-005 被拒反题「动作/被拒方案」描述、M-04 的 135 现状描述，以及新措辞中的否定禁令（「无集合/键集合相等断言」「不做…集合相等断言」）。
- `validate-decision-tensions.py`：`status: ok`，5 records，0 error / 0 warning（T-005 expected_sacrifice `SC-004 Source ↓` 合法映射）。
- `pre-analyze-check --stage plan` / `--stage tasks`：均 `decision=pass errors=0 advisories=10`。

---

## 3. r2-a2-F003（HIGH）— Fact Impact Sweep 漏计

**根因**: F-1/F-2 未覆盖两类核心变更事实——① 结构化键名 `{temporal, path, anchor?, content_identity?}` → `{filepath, hash}`；② Python f-string/变量形态旧 `<token>:<path>` 夹具（字面 `<commit>:` pattern 匹配不到 `f"{...}:src/app.py"`、`"HEAD:..."`、`"@:..."`）；导致 F-1/F-2 hit/affected 节点清单不完整、plan:236「其余命中全部 coincidental 或零命中」不实、多个必改节点及 `init.py:151/157` 未入清单、`test_bare_at_rejected_as_unsupported_temporal` 缺新协议等价裁决。

**修复**:
- `plan.md:236`（Reading）：修正为 F-1…F-11，注明 F-10/F-11 为 repair-r2 补入的旧结构化键名与冒号形态搜索组；删除「其余命中全部 coincidental 或零命中」不实声明，改为按组标注并给出 F-10/F-11 并集去重读数（engine 215 / grammar 109 / init 2 行）。
- `plan.md:251-262`（F-2）：literal pattern 81 行读数保留为「字面 pattern 命中」，补入 F-10 71 / F-11 144 行、并集 215 行；engine/grammar/declarations/init 命中说明与遗漏节点 `init.py:151/157` 补齐（init 新增 affected 行）。
- **新增 `plan.md:342-352`（F-10 — 旧结构化键名）**: pattern 覆盖 `temporal|temporal_input|anchor` 准引号键、`["path"] ==` 输出键断言与 `"path": "<path-like>"` 结构化值；scope 为 6 个 pinned-test 模块（全 `tests/` 同 pattern 309 行，其中非 6 模块 163 行均为无关模块 JSON `"path"`/`"anchor"` 键，已注记）；hits 146 行（engine 71 / grammar 73 / init 1；owner:178 为文案词表 coincidental）；逐节点列出 expected re-pin（`{temporal,path,anchor?}` → `{filepath,hash}`、输出键 `temporal_input/path/anchor` → `filepath/hash`、`payload["path"]`→`payload["filepath"]`）。
- **新增 `plan.md:353-364`（F-11 — 冒号形态旧 `<token>:<path>` 夹具）**: pattern 覆盖 `:src/`、f-string 冒号+斜杠/花括号插值、字面 `HEAD:`/`@:`；scope 同上 6 模块；hits 185 行（engine 144 / grammar 36 / declarations 2 / wiring 2 / init 1），逐文件列出 affected/coincidental（engine 214/235/288、grammar 184、declarations 202、wiring 215/477 现有 git 用法及 f-string 误命中判 coincidental；declarations 312 旧 `--locator FULL40:src/app.py` 判 affected）。
- **`plan.md:365-370` 遗漏节点等价裁决**: 逐节点给出新协议重钉——
  - `test_bare_at_rejected_as_unsupported_temporal`（engine.py:2080-2098）：旧 `@:src/app.py` → `unsupported temporal expression`；新协议 `@:src/app.py` 缺 `file://` 前缀 → `invalid-locator` `missing scheme prefix 'file://'`（C-01/C-25）；`@` 不被 C-05 禁止（结构化 `hash` 可含字面 `@`，E-03），重钉为前缀拒绝断言 + 结构化含 `@` 正例（保留节点名与强度，不删除/跳过/放宽）。
  - `test_path_safety_rejections`（grammar.py:347-388）：新形态 `_parse(f"file://{path}@{FULL40}")`、`_format({"filepath":..., "hash":FULL40})`；`%2e%2e` 逃逸断言改写为零转义字面/`unsafe-path` 等价断言；空路径消息按 C-25 更新。
  - `test_time_variant_classification_and_rejected_expressions`（grammar.py:392-433）：候选/拒绝 token 改为 `file://src/app.py@{token}`、`payload["hash"]`/`filepath`、format `{filepath,hash}`，保留原分类/拒绝断言。
  - 其余 8 个 engine 遗漏节点（`test_single_entry_four_actions` 6、`test_cli_flags_option_matrix_help_version_unknown_option` 4、`test_repository_discovery_and_environment_results` 3、`test_no_state_explicit_invocation` 2、`test_time_normalization_and_object_type_fixtures` 10、`test_workspace_observation_four_values` 11、`test_explicit_repo_nested_worktree_bare_shallow` 2、`test_bare_at_rejected_as_unsupported_temporal` 3）与 engine/grammar 其余节点按 F-1/F-2/F-10/F-11 重钉面统一改写。
- `test-evidence/fact-impact-sweep.txt`：重排为 F-1…F-9 后插入 **F-10（146 行原始命中）** 与 **F-11（185 行原始命中）** 两块（共 671 行），含 pattern/command 与分类注记。
- `tasks.md`：Basis、Plan-Derived Coverage intro/sources、Fact Impact Sweep 行更新为 F-1…F-11；rows 29–33 更新节点读数与 init F-10/F-11 行；`:114` premise 快照 `sed -n '236p'` 与新 plan 行一致（保持 421 行不变）。
- `test-evidence/plan-derived-coverage.txt`：affected 6 文件的 F-10/F-11/并集读数刷新，注明 EAS 27 / FR/clause 计数不变。
- `research.md:27`（M-12）、`:83`（R-11）：补记 F-10/F-11 与遗漏节点；`requirements.md` / `contracts` / `data-model.md` 的 F-1/F-2 覆盖口径无需改（新增仅 plan sweep 与派生覆盖）。

**修复后读数**:
- F-10 原始命中 146 行（engine 71 / grammar 73 / init 1 / owner coincidental 1）；F-11 原始命中 185 行（engine 144 / grammar 36 / declarations 2 / wiring 2 / init 1）；并集去重：engine 215、grammar 109、declarations 2、wiring 2、owner 1、init 2。
- `plan.md` 中 verify-r2 点名的 10 个遗漏节点与 `init.py:151/157` 全部可检索（F-10/F-11/等价裁决节）；`test_bare_at_rejected_as_unsupported_temporal`、`test_path_safety_rejections`、`test_time_variant_classification_and_rejected_expressions` 均含显式新协议等价裁决。
- EAS：`plan.md` EAS 27 成员与 `eas-snapshot-a7e29a69f.txt` 27 成员 / `list_sha256=a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1` 不变；`account-clause-coverage` claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok 不变。

---

## 4. r2-a3-F001（HIGH）— 3 处残留旧「相等断言」措辞

**根因**: repair-r1 闭合 a1-F001 值域冲突后，`tasks.md:239`（T029）、`tasks.md:263`（T042）、`feature-ref.md:23` 仍写「declaration fact startup equality assertion / fact startup equality assertion / 事实启动相等断言」，与 C-30/FR-013/T-005 的「无第二份硬编码成员词表」语义冲突；`requirements.md:127` 为泛化「声明事实启动断言」。

**修复**:
- `tasks.md:239`（T029）：改为 `declaration-fact layered startup validation (layer A: schema/key-set/type + protocol scalar constant validation; layer B: four member vocabularies from the fact read result as the sole emitter vocabulary, no hardcoded second member table or set/key-set equality assertion; mismatch/corrupt exit 2)`。
- `tasks.md:263`（T042）：改为 `declaration-fact layered startup validation (top-level/statement key-set, type/structure + protocol scalar constants; four member vocabularies from the fact read result as the sole emitter vocabulary; no hardcoded second member table; mismatch/corrupt exit 2)`。
- `feature-ref.md:23`：改为「声明事实分层启动校验（顶层/statement 键集、类型/结构与协议标量常量校验；四成员词表来自读取结果并作为唯一发射词汇；无硬编码第二份成员表或集合/键集合相等断言；失配/损坏 exit 2）」。
- `requirements.md:127`（US4 概述）：改为「声明事实分层启动校验（schema/键集/类型与协议标量常量校验；四成员词表以读取所得值域为唯一发射词汇、不硬编码第二份成员表）」。
- 同步消除其余泛化「启动断言」措辞（tasks `:15/:169/:235/:237/:250/:383`、plan `:47`、research `:64/:78`、quickstart `:211`、contracts/engine-interface `:8`、requirements `:137/:280/:305`），统一为「声明事实分层启动校验」口径。

**修复后读数**:
- 全规格（requirements/plan/contracts/data-model/research/tasks/quickstart/feature-ref/checklist）检索 `equality assertion` / `相等断言`：仅命中 ① T-005 被拒反题与 M-04 的 135 现状描述；② 新措辞中的否定禁令（`no ... equality assertion`、`无集合/键集合相等断言`、`不做集合/键集合相等断言`）；零处把「事实启动相等断言」作为要求/指令。
- `validate-tasks.py`：`PASS — 0 error(s), 0 warning(s)`；`validate-requirements.py`：`0 error(s), 0 warning(s)`。

---

## 5. 可选顺带修复（低风险 MEDIUM，非本轮 4 条 HIGH 必需）

- **r2-a3-F002（MEDIUM）blockedBy 传递闭包不全**: 补齐显式依赖边——
  - `tasks.md:264` T043 `[blockedBy: T042,T038,T015,T022,T024]`（覆盖所验证的 owner 第 3/5/6 章编辑）；
  - `tasks.md:268` T047 `[blockedBy: T046,T016]`（glossary 编辑）；
  - `tasks.md:269` T048 `[blockedBy: T047,T017]`（framework-map 编辑）；
  - `tasks.md:285` T053 `[blockedBy: T052,T018,T023,T028]`（将 US1/US2/US3 验证分支接入 close-out 链）；
  - `tasks.md:286` T054 `[blockedBy: T053,T016,T017]`（glossary/framework-map 编辑）；
  - `tasks.md:316-317` Phase Dependencies 同步说明该等边。
- **读数**: 61 个任务行、无坏引用/自依赖/环；从 T061 传递闭包可达 61/61（`missing=[]`）；`validate-tasks.py` PASS（blockedBy 全可解析、green 认领单调）。

---

## 6. PLAN-EDIT 声明（plan-owned minor 一致性修复）

- `PLAN-EDIT: plan.md — r2-a2-F002（T-005 六字段分层重写 + Constitution VI/XIV + Complexity Tracking 分层口径）+ r2-a2-F003（Reading/F-2 更新、新增 F-10/F-11 搜索组、遗漏节点等价裁决、并集读数修正）；分类=minor`
- `PLAN-EDIT: contracts/coordinate-grammar.contract.md — r2-a2-F001（C-08 前缀级拒绝归 parse/resolve/check + locator/prefix 未知键 exit 2 措辞同步）；分类=minor`
- `PLAN-EDIT: contracts/engine-interface.contract.md — r2-a2-F001（C-25 `missing scheme prefix 'file://'` 归属文本定位符动作）+ r2-a2-F002（C-30 分层重写、可追溯性行、头部措辞）；分类=minor`
- `PLAN-EDIT: data-model.md — r2-a2-F002（I-12 分层校验 + V-18 失败条件与 T-005 代价）；分类=minor`
- `PLAN-EDIT: research.md — r2-a2-F002（M-04/R-07/R-10 分层口径）+ r2-a2-F003（M-12/R-11 F-10/F-11 与遗漏节点）+ r2-a3-F001（R-07 标题/措辞）；分类=minor`
- `PLAN-EDIT: feature-ref.md — r2-a3-F001（engine 交付根绑定改为声明事实分层启动校验）；分类=minor`
- `PLAN-EDIT: quickstart.md — r2-a3-F001（S-6 标题改为分层启动校验）；分类=minor`

**非 plan-owned 一致性修正（允许类）**:
- `requirements.md`：r2-a2-F001（FR-007/FR-008/US3-3/SC-003）、r2-a2-F002（FR-013/US4-3/Edge/Entity/A-11/RS-002/RS-005/SC-004/Q7/A-02）、r2-a3-F001（US4 概述）。
- `tasks.md`：r2-a3-F001（T029/T042/DoD-4/T007/T033 及泛化措辞）、r2-a2-F003（F-1…F-11 引用、Plan-Derived Coverage rows 29–33、premise 快照一致）、r2-a3-F002（blockedBy 边）。
- `checklists/requirements-quality-2026-12-23.md`：CHK030 分层校验措辞（`validate-checklist.py` 0 error / 0 warning）。
- `test-evidence/fact-impact-sweep.txt`、`test-evidence/plan-derived-coverage.txt`：F-10/F-11 原始命中与覆盖读数。

---

## 7. 4/4 confirmed HIGH 关闭矩阵与 residue

| Finding | Severity | 状态 | 主要落点 |
|---------|----------|------|----------|
| r2-a2-F001 | HIGH · confirm | **Closed** | requirements FR-007/FR-008/US3-3/SC-003；C-08、C-25 |
| r2-a2-F002 | HIGH · confirm | **Closed** | C-30、T-005、FR-013、SC-004、M-04、I-12、V-18、T033、DoD-4、feature-ref/quickstart/checklist 等分层落点 |
| r2-a2-F003 | HIGH · confirm | **Closed** | plan Fact Impact Sweep F-2/F-10/F-11 + 遗漏节点裁决；fact-impact-sweep.txt 原始命中；tasks/research/plan-derived-coverage 同步 |
| r2-a3-F001 | HIGH · confirm | **Closed** | tasks T029/T042、feature-ref:23、requirements:127 + 泛化启动校验措辞统一 |
| r2-a3-F002 | MEDIUM（可选） | **Closed** | tasks blockedBy 边（T043/T047/T048/T053/T054）与依赖说明；T061 闭包 61/61 |

**residue（未修 findings 转 implement，共 24 条：MEDIUM 10 / LOW 14）**:
- r2-a1（5 条）：MEDIUM 2（F001、F002）；LOW 3（F003–F005）。
- r2-a2（11 条）：MEDIUM 4（F004–F007）；LOW 7（F008–F014）。
- r2-a3（8 条）：MEDIUM 4（F003、F004、F005、F006）；LOW 4（F007–F010）。

---

## 8. 门与证据

- 确定性门全文读数：`test-evidence/repair-r2-gates.txt`（validate-requirements、validate-decision-tensions、clause_extract、validate-tasks、account-clause-coverage、decomposition-check --mode tasks、pre-analyze-check --stage tasks/plan、sync-mirrors --check、validate-checklist、git diff --check 均 rc=0）。
- 关键读数汇总：requirements `0 error(s), 0 warning(s)`（407 行）；decision tensions `5 record(s), 0 error`（469 行）；contracts `16+21+15=52` continuous（C-01…C-52）；tasks `PASS 0/0`（61 tasks，421 行）；coverage `claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok`；pre-analyze `stage=tasks|plan decision=pass errors=0 advisories=10`；sync-mirrors `rc=0`（shared 152 / scripts 146 等 byte-identical）；checklist `0 error / 0 warning`；EAS 27 成员与 `list_sha256=a7e29a69f…` 不变；blockedBy 闭包 `61/61 reachable from T061`。
- 并发读数：`requested=24` / `effective=1` / `effective_reason=single-unit`。

