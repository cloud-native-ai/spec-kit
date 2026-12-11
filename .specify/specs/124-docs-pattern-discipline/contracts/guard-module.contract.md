# Contract: 机械守卫模块与自指（guard-module）

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**FR 覆盖**: FR-020, FR-021
**载体**: `tests/contract/test_docs_pattern_discipline.py`（单一具名路径；经 `scripts/bash/run-tests.sh` 运行）

本契约规定守卫模块的五个可机械断言面、对应的反例义务、评审维度的切分与自指保证。R1/R2 的规则内容归 owner 页与前三份契约，本契约只规定守卫的判定形态。

## 条款

- **C-22** (five mechanical faces): `tests/contract/test_docs_pattern_discipline.py` MUST 承载下列五个可机械断言面，且每面至少一个反例判红、可经唯一入口 `scripts/bash/run-tests.sh` 复跑；断言只判文档结构与集合，不判运行时行为；MUST NOT 新增 linter 服务、常驻进程或第二套离线扫描器。(FR-020)
  - **C-22.1** (face 1 — link): 断链反例（夹具树中指向不存在目标的相对链接）经既有 `docs-utils.py --action validate` 判 `broken-link` 红；变更集文档的 markdown 相对链接全部解析到存在目标。(FR-020)
  - **C-22.2** (face 2 — orphan): 孤儿反例（夹具中不落在索引链传递闭包 R 内的文档，按 C-13 的源集与孤儿谓词；含 A↔B 无起点循环）判红；变更集文档与 `test-evidence/` 冻结孤儿基线做名称级集合差 → 空（零新增；方向 = `current − baseline`）。(FR-020)
  - **C-22.3** (face 3 — declaration): 无声明反例经既有引擎 reader 面（引擎的非空行窗口常量、`**Readers**:` / `**Reading scenario**:`、值非空）判 `reader-declaration-missing`；变更集文档零 finding。(FR-020)
  - **C-22.4** (face 4 — source pointer): 派生投影缺失 [[STR-001]] 指针的反例判红（近拷贝判定复用既有 duplicate 面的 `DUPLICATE_FUZZY_MIN = 40` 语义：与声明 owner 文本共享归一化长行且无命名该 owner 的相邻 `Source:` 行）+ `Source:` 行按 C-05.1 的封闭文法行级判定（两路径形 token、目录路径、不可解析路径判红；正例判绿；**fenced code block 内的同形行不计**）。(FR-020)
  - **C-22.5** (face 5 — owner landmarks): owner 页 R1 节含两问判别（恰两条）、无 owner 不入文句、恰四项边界（`B1`…`B4`）；R2 节含单一索引裁决句（点名 docs 根索引层）与 Documentation Map 非第二索引角色句。(FR-020)
- **C-23** (self-reference): 本线交付/修改的文档（含 owner 页新增节与命令/技能中的指针）MUST 自身满足 R1（模式论述与指针形态，不复制 owner 枚举）与 R2（Readers/Purpose 声明；不新增孤儿）。既有文档的既有缺口不因本线扩大；本线 MUST NOT 新造孤儿或无声明文档；owner 页新增节 MUST 以指针指向 create-docs baseline 等其他 owner 的枚举而非重列。可复算判据：对变更集内文档运行本线检查 → 通过；变更前后孤儿 / 无声明集合差为空（SC-010）。(FR-021)

## 评审维度（NOT in pytest）

以下判断 MUST 由评审 / checklist 承担，MUST NOT 被宣称为已机械保证：
- 锚点完整性与稳定性（标题锚点的语义判定，A-07）；
- R1 的语义判断（模式 vs 具体事实的边界情形、混合表格逐单元判定）；
- **三态判定表的存在与三态归属**（C-04：守卫只解析两问地标、不读取表体；表体语义归 requirements FR-004——analyze 回环 2 补入，执行者 = 本评审维度与 T027 自查）；
- **投影新鲜度**（C-05.3：指针只保证 owner 可指认与路径可解析；投影值是否随 owner 漂移而过期由评审与 reconcile 承担——analyze 回环 2 补入，执行者 = 本评审维度与 T027 自查）；
- Documentation Map 角色句之外的叙事一致性；
- 冻结基线的诚实性（基线是否在编辑前采集、是否覆盖全主体集）。

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-22.1…C-22.5 | FR-020 | `test_docs_pattern_discipline.py` 各面反例函数（红）+ 变更集绿断言 |
| C-23 | FR-021 | 变更集文档的 R1/R2 检查通过；孤儿/无声明名称级集合差为空（SC-010） |

**SC 归属（具名证据生产者）**：face 1–5 的判红输出与变更集读数承载 SC-003（三反例判红）与 SC-005（索引一致性机械面 + 义务接线定位记录，后者由 T017 产出 `test-evidence/sc-005-wiring.txt`）；SC-006 的计数检索由 T018 产出（`test-evidence/single-owner-readings.txt`，计数对象按 requirements § 度量口径）。

## 守卫义务

- 守卫 MUST 经 `SPECKIT_PYTHON` 解析的唯一入口运行；pytest 模块不属脚本接口契约必需集（`pytest-module` 排除）。
- 守卫 MUST NOT 复制 `docs-utils.py` 的链接解析或 `doc-consistency-check.py` 的 reader 语义——两处均经既有引擎在进程内调用（`tests/script_api.py::run_engine_in_process` 的既有模式）。
- 守卫 MUST NOT 修改或削弱既有 docs 契约测试（`test_docs_command_template.py` 等）；其断言集合只增不减。
