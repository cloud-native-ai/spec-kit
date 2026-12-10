# Contract: 定向契约测试（contract-test）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**FR 覆盖**: FR-020, FR-021, FR-022, FR-023
**载体**: `tests/contract/test_commission_fidelity.py`（pytest 模块；不要求脚本接口契约）。

本契约规定守卫测试的路径、断言能力、先红后绿与「不是 linter」的边界。它不规定 owner 文档的内容契约（归前者两份契约）。

## 条款

- **C-20** (single path, single entry): 本线 MUST 提供单一具名路径的守卫模块 `tests/contract/test_commission_fidelity.py`（A-09 的缺省路径，plan 阶段裁定沿用，不改名）；测试 MUST 经唯一入口 `scripts/bash/run-tests.sh` 收集与运行（pytest 参数透传，路径选择生效；2026-12-10 实测该入口对既有 `tests/contract/` 模块收集有效，见 `research.md` M-06）。(FR-020)
- **C-21** (six assertion classes): 测试 MUST 至少覆盖六类结构断言，且各类在模块内可定位：① owner 文档五节与字段封闭集存在且可解析（`^## ` 节计数恰为 5——「仅携带」半句的判定）；② 台账取值域完全性（`kind` 三值、`disposition` 三值、五字段必填条件与至少十例分支负例——分支清单归 C-08）；③ 要件四类各一个 `changes` 样例与一个 `unchanged` 反例；④ 回译四步成文（每步含输入/输出/判定）；⑤ 适用面映射覆盖声明的接触点封闭集（表体行数恰六 + 六项点名 + 逐行标注与判据）；⑥ 原则草案与 owner 文档的指针一致性（原则含指针、不含字段表；owner 按名称引用原则、不引用编号、不转述义务标签与 Rationale 结论句）。(FR-021)
- **C-22** (red first): 测试 MUST 先红后绿：在 owner 文档落盘前运行并留下红读数，红的原因为**结构缺失**（文件 / 节 / 可解析样例不存在），MUST NOT 是断言自身错误（导入错误、正则笔误、测试夹具错误）；红读数与原因判读 MUST 记录在 `test-evidence/`（`red-first-*.txt`），落盘后转绿。红跑的时机与命令 MUST 在 `verification.md` 留痕。(FR-022)
- **C-23** (not a linter): 测试 MUST NOT 成为 linter / 评分器 / 登记系统 / 新流程步骤：它只判文档结构与封闭集，MUST NOT 引入运行时检测（不扫描运行时记录、测试逻辑不写仓库树内任何文件、不调用网络）、MUST NOT 实施自动强制或新流程步骤、MUST NOT 新增功能性脚本。文件写边界可判定：**测试逻辑零写仓库树**——判据 = ①测试运行前后两次 `git status --porcelain` 的输出在剔除缓存路径行（`?? .pytest_cache/`，若出现）后逐行一致（相对判据：运行不新增或改变任何非缓存路径的状态；在干净树上等价于输出为空）∧ ②测试代码静态审计无仓库树写调用（写调用只允许出现在 `tmp_path` 派生路径上）。解释器 / 运行器生成的缓存路径（`__pycache__`、`.pytest_cache`）不是测试逻辑的写，不计入判据——`__pycache__` 被 `.gitignore` 覆盖、不出现于该输出，`.pytest_cache` 行按上述剔除规则豁免；运行侧可选以 `PYTHONDONTWRITEBYTECODE=1` 与 pytest `-p no:cacheprovider` 抑制两者生成（可选项，不改变唯一入口前提）。唯一允许的文件写是 pytest `tmp_path`（仓库外临时目录）内为反向样本复制的 owner 文档副本——副本可被删/改并随临时目录回收，MUST NOT 回写仓库树。测试模块是 pytest 模块，不属脚本接口契约的必需集（宪法 XXI 的 `pytest-module` 排除）。(FR-023)

## 可追溯性

| 条款 | FR | 计划测试 / 判定 |
|------|-----|-----------------|
| C-20 | FR-020 | 测试文件存在且被唯一入口收集（implement 阶段记录命令与输出） |
| C-21 | FR-021 | 六类断言分布于 `test_commission_fidelity.py` 的 18 个测试函数（见 § 断言分布） |
| C-22 | FR-022 | `test-evidence/red-first-*.txt` + `verification.md` 留痕 |
| C-23 | FR-023 | 断言集合审计（review 阶段）+ 变更集无新脚本（SC-007） |

## 断言分布（测试函数 → 契约条款）

| 测试函数 | 断言类 | 条款 |
|----------|--------|------|
| `test_owner_document_five_sections` | ① | C-05、C-21① |
| `test_owner_mirror_byte_identical` | ① | C-04、C-21① |
| `test_ledger_field_closed_set` | ① | C-07、C-21① |
| `test_ledger_value_domains_and_required_conditions` | ② | C-08、C-21② |
| `test_ledger_completeness_negative_cases` | ② | C-08、C-21② |
| `test_ledger_placement_and_ordering` | ② | C-09 |
| `test_canonical_carrier_forms` | ② | C-10 |
| `test_load_bearing_classes_and_discriminator` | ③ | C-11、C-21③ |
| `test_class_samples_one_changes_one_unchanged` | ③ | C-12、C-21③ |
| `test_terminology_merge_ban` | ③ | C-13 |
| `test_back_translation_four_steps` | ④ | C-14、C-21④ |
| `test_back_translation_timing_and_dispositions` | ④ | C-15、C-21④ |
| `test_both_hops_anchor_obligation` | ④ | C-16 |
| `test_mapping_closed_set_coverage` | ⑤ | C-17、C-21⑤ |
| `test_mapping_rows_shape` | ⑤ | C-17、C-18、C-21⑤ |
| `test_principle_draft_six_obligations_and_rationale` | ⑥（草案完备性） | C-02、C-21⑥ |
| `test_principle_pointer_consistency` | ⑥ | C-06、C-21⑥ |
| `test_principle_draft_has_no_field_tables` | ⑥ | C-06、C-21⑥ |

## 守卫义务

- 每个解析辅助必须由对应测试与其反向样本共用：反向样本在 `tmp_path` 复制 owner 文档、删/改一个结构面、断言转红、复原转绿；反向样本是测试自身的灵敏度证明，不是对生产树的红声明。
- 测试 MUST NOT 硬编码 owner 文档的成员名单作为**读入口**：字段名、取值域、类别样例数与映射行从 owner 文档解析；测试内的期望集合是宪法 XIV 允许的测试钉值（owner 变更时守卫转红是设计意图）。
- 测试逻辑不创建、不修改仓库树内的任何文件；对被测工件的全部断言只读。唯一的文件写是 pytest `tmp_path`（仓库外）内的夹具副本：反向样本在其内复制 owner 文档并删/改结构面，副本随临时目录回收、不回写仓库树。「测试逻辑零写仓库树」是 C-23 与 T024 的可判定判据，复算读数 = ①测试运行前后两次 `git status --porcelain` 输出剔除 `?? .pytest_cache/` 行（若出现）后逐行一致 ∧ ②测试代码静态审计无仓库树写调用；解释器 / 运行器生成的缓存路径（`__pycache__`、`.pytest_cache`）不计入判据——`__pycache__` 被 `.gitignore` 覆盖、不出现于该输出，`.pytest_cache` 行按剔除规则豁免；运行侧可选以 `PYTHONDONTWRITEBYTECODE=1` 与 `-p no:cacheprovider` 抑制生成（可选项，不改变唯一入口前提）；`tmp_path` 副本不构成对该判据的违反。测试模块不满足脚本接口契约的必需集（pytest 模块），也不得实现文档修正动作。
