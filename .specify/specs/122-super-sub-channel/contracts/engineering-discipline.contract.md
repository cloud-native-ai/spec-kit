# Contract: 工程纪律与迁移兼容（engineering-discipline）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-015, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-031
**载体**: 框架源 `shared/`、`skills/`、`scripts/`；镜像经 `scripts/python/sync-mirrors.py` 与既有 publish → install → `specify init` 流程

本契约规定本特性在工程纪律面上的可判定义务：零新增机制、并发安全、脚本接口、目录治理、命名、两顶帽子与迁移兼容。

## 条款

- **C-055** (零新增机制): 变更集 MUST NOT 引入 `requirements.md` FR-021 的「零新增机制」封闭成员集中的任一成员。**词表治理**（消除三套词表并存时的裁定缺口）：① `requirements.md` FR-021 的成员集是**审计口径的唯一 owner**——本条判据、SC-007 的计数审计与全部契约测试一律以该成员集为准（`channel-owner.contract.md` C-015 引用的是 owner 页 § Zero Second Mechanism 的成员名，两者不是同一词表，且不构成第二套审计口径）；② owner 页 § Zero Second Mechanism 的成员名与边界由该节拥有，C-015 对它的和解义务是**兼容义务**（通道节 MUST 声明不新增该节所禁止的成员），不进入 SC-007 计数；③ 比对规则：实现前 MUST 逐成员对照——把 FR-021 的每个成员映射到 owner 页词表中语义最近的条目（或「无对应」）；映射为「无对应」的 FR-021 成员仍按 ① 计数审计；owner 页有而 FR-021 无的条目只按 ② 的兼容义务处理；同一次变更被两词表给出相反判定（一禁一允）时以 FR-021 为准，且 MUST 在 owner 页通道节具名记录该差异。**证据面**：③ 的逐成员对照表 MUST 作为结构审计读数（SC-007 的证据指针）的一部分落盘；相反判定时的差异记录 MUST 落在 owner 页通道节。判据：变更集结构审计中该成员集逐成员计数全为 0，计数单位为文件，「机制→文件」的二值判定方法按 `requirements.md` § Success Criteria 的度量口径（本契约不复述）。 (FR-021, FR-028)

- **C-056** (交付形态): 本特性的交付形态 MUST 落在提示词、脚本/配方与文档之内。`scripts/python/channel-probe.py` 是新增功能性脚本，受 C-058 约束。 (FR-021, FR-023)

- **C-057** (记录一文一件): 探测记录 MUST 一文一件——每次探测一个文件，落在既有派发日志目录下；MUST NOT 引入两个并发写者会写同一路径的共享可变状态；任何派生索引 MUST 即读即建。 (FR-022)

- **C-058** (脚本接口契约): 任何新增或修改的功能性脚本 MUST 满足脚本接口契约——`-h` / `--help` / `--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒。规则归 `shared/definitions/script-interface-definitions.md`。 (FR-023)

- **C-059** (目录治理): 本特性 MUST NOT 创建新的运行时目录或新的顶层目录。探测记录落既有派发日志目录；临时数据 MUST 只进受 `.gitignore` 覆盖的受许根。 (FR-024)

- **C-060** (命名有据): 新名字 MUST 按 Grounded Naming 的来源顺序决定。协议名 MUST 按其官方写法使用（A2A / ACP），MUST NOT 自造变体；通道成员标识 `protocol` / `stdio`、读数三值与理由集取自本规格 Key Entities 与 owner 页，MUST NOT 另起别名。 (FR-025)

- **C-061** (两顶帽子): 面向所有下游项目的改动 MUST 落在框架源（`skills/` / `shared/` / `scripts/` / `templates/` / `agents/` / `src/`），再经既有 publish → install → `specify init` / `scripts/python/sync-mirrors.py` 流程进入 `.specify/` 运行时副本；MUST NOT 只改 `.specify/` 实例副本。 (FR-026)

- **C-062** (镜像一致): 变更集内 `.specify/` 运行时副本的每一处改动 MUST 有对应框架源改动，或由既有同步命令产生；镜像一致性检查 MUST 通过——检查命令为 `python3 scripts/python/sync-mirrors.py --check`，判据是「无新增漂移」：`HEAD` 的失败对集合与编辑前实测并记录的 `BASELINE` 失败对集合逐对相同（失败对集合为空时该命令退出码 0；`BASELINE` 取法按 `requirements.md` 度量口径）。「对应框架源文件」的映射按 `plan.md` § Mirror Obligations 与 `feature-ref.md` § 镜像映射认定。 (FR-026)

- **C-063** (不新增 instructions 常驻节): 本特性 MUST NOT 修改 `templates/instructions-template.md` 的 `## Super Agent (相对逻辑角色)` 指针节，也 MUST NOT 新增 instructions 常驻节。通道维度的可达性由 owner 页、派发前置检查与派发面承载。 (FR-026, FR-028)

- **C-064** (既有判定纪律零改动): `requirements.md` FR-015 的「既有判定纪律」封闭成员集（该成员集由 FR-015 拥有，本契约按指针引用，MUST NOT 另立成员集）MUST 逐成员零改动。判据：逐成员在 `BASELINE` 与 `HEAD` 之间的规范化正文读数 diff 为空，比较对象是该成员在 `requirements.md` 度量口径的「FR-015 成员 → owner 文件映射」所载具名 owner 文件中的正文（该映射与 `BASELINE` 取法归 requirements 度量口径，本契约不复述），比较单位是成员级，MUST NOT 以整文件 diff 代替。 (FR-015, FR-028)

- **C-065** (阶段链不变): 本特性 MUST NOT 改阶段链，MUST NOT 新建第二 runner：既有 runner 只接受附加字段写入与附加探测段的接线，MUST NOT 被替换或分叉。 (FR-027, FR-028)

- **C-066** (测试优先与唯一入口): 实现阶段 MUST 按测试优先（先红后绿）进行，测试运行的唯一入口 MUST 是 `scripts/bash/run-tests.sh`；MUST NOT 以缩小选择、跳过、宣布 flaky 或重试至绿换取更快。 (FR-031)

- **C-067** (不承诺全宿主适配): 本特性 MUST NOT 承诺为所有宿主 agent CLI 适配协议通道；未适配的 CLI 保持 stdio 通道，其能力事实只做记录。 (FR-029)

- **C-068** (迁移兼容): 既有 runner 与既有线在通道维度引入后 MUST 继续可读可判；既有记录 MUST NOT 被改写，legacy 记录按既有 legacy 规则处理。 (FR-027)

- **C-069** (并发写者验证): 任何新增或变更的记录面 MUST 附带一个模拟两个写者的测试，断言两者落在不同路径。 (FR-022)

- **C-070** (确认门扫描零新增命中): 本特性对被确认门扫描器覆盖的交付文件（`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`）的新增正文 MUST NOT 使确认门扫描命中数高于实现入口基线。扫描器的分类规则、关键词表与阻断模式表归 `shared/guidelines/confirmation-gates.md` 与其可执行形态 `scripts/python/scan-confirmation-gates.py`，本契约不复述其词表。判据：这五个文件在实现前后的扫描命中数逐项不增（实现入口实测基线均为 0）。 (FR-026, FR-028)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-055 | FR-021, FR-028 | `test_channel_engineering.py::test_zero_new_machinery_audit` |
| C-056 | FR-021, FR-023 | `::test_delivery_form_within_prompt_script_doc` |
| C-057 | FR-022 | `::test_one_file_per_entry` |
| C-058 | FR-023 | `::test_script_interface_contract` |
| C-059 | FR-024 | `::test_no_new_directory` |
| C-060 | FR-025 | `::test_grounded_naming` |
| C-061 | FR-026 | `::test_two_hats_framework_source` |
| C-062 | FR-026 | `::test_mirror_consistency` |
| C-063 | FR-026, FR-028 | `::test_instructions_pointer_section_untouched` |
| C-064 | FR-015, FR-028 | `::test_existing_judgement_discipline_unchanged` |
| C-065 | FR-027, FR-028 | `::test_no_second_runner` |
| C-066 | FR-031 | `::test_red_first_via_runner` |
| C-067 | FR-029 | `::test_no_adaptation_promise` |
| C-068 | FR-027 | `test_carrier_and_settlement.py::test_legacy_records_untouched` |
| C-069 | FR-022 | `test_channel_engineering.py::test_two_writers_distinct_paths` |
| C-070 | FR-026, FR-028 | `::test_confirmation_gate_scan_adds_no_hits` |

## 守卫义务

- C-055 的审计对象是变更集文件清单；成员集按 `requirements.md` FR-021 的封闭成员集逐成员计数全为 0。逆样本：在变更集里种植一个带监听循环的脚本 → 红。
- C-058 的判据是逐脚本三项读数（`--help` 退出码 0 且无写入、`--version` 退出码 0 且无写入、未声明选项非零退出被拒）。
- C-062 的判据是 `scripts/python/sync-mirrors.py` 的镜像检查读数，且判据写成「本次触及的镜像对无**新增**漂移」——基线漂移 MUST 在编辑前实测并记录，MUST NOT 写成无法通过的绝对绿。
- C-063 的判据是 `tests/contract/test_instructions_budget_superagent_section.py` 既有断言全部继续通过。
- C-066 的红/绿读数 MUST 经 `scripts/bash/run-tests.sh` 采集并落 `test-evidence/`。
