# Feature Reference: 139-efficiency-retrospective（Efficiency Retrospective / 效率回顾）

**Feature ID**: 139
**Feature Name**: Efficiency Retrospective（效率回顾）
**Spec**: `.specify/specs/139-efficiency-retrospective/requirements.md`（22 FR / 11 SC / 33 definition rows / Clarifications Session 2026-12-24 五条 Q/A）
**Bundle**: `plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（3 文件 38 条款 C-01…C-38）+ `quickstart.md`
**Date**: 2026-12-24

## 1. 绑定关系（requirements 阶段裁定；plan 沿用）

- 独立 Feature 139（`Efficiency Retrospective（效率回顾）`）；reuse-first 裁决：无既有 Feature 拥有「跨 26 个效率相关 spec 的实效回顾 + 失配判定 + 失效维修/流程再审视分流」职责，故新建（requirements § Related Feature 裁决表已记录）；不改绑 075/086/093/098/110/136 等被回顾 Feature，不改其任何状态/制品。
- 两载体：`.specify/features.md` 139 行与 `.specify/features/139-efficiency-retrospective.md`。requirements 阶段落 `Draft`、`Total Features` 132 → 133；本 plan 阶段两载体同趟 `Draft → Planned`、`Total Features` 保持 133、`Last Updated` 同趟更新；`/speckit.plan` MUST NOT 落 `Implemented`（C-35）。
- 被回顾对象（只读）：26 个纳入 spec（24 活跃 + 2 归档，清单 owner 为 requirements § 回顾范围与分类体系）。历史线索：主仓只读状态脊 138 第 380 行（brief 授权只读引用，不写入）。

## 2. 交付落点（plan 固定；全部 repo-relative）

**A — 回顾记录**（`.specify/specs/139-efficiency-retrospective/retrospective/`）：
- `scope-decision-2026-12-24.md`（范围全量决策表 + 元数据基线行）
- `records/<spec-dir-name>__<mechanism-id>.json`（逐机制记录，一元一件；稳定键 `<spec-dir-name>#<mechanism-id>`）
- `evidence-gaps.json`（证据缺口清单）
- `clue-reverification-2026-12-24.json`（历史线索独立复核记录）
- `concurrency-record.json`（并发单元/归并/冲突/读数）

**B — 判决与分流记录**（`.specify/specs/139-efficiency-retrospective/verdict/`）：
- `verdict-summary.md`（判定/失配/可维修性/分流/gap 披露摘要）
- `routing.json`（可机械复算的分流记录）

**C — 处置交付物**（`.specify/specs/139-efficiency-retrospective/disposition/`）：
- `delivery-index.md`（A/B/C → 验证证据索引，恒存在）
- `repair-requirements/index.md`（恒存在；triggered 表 / not-triggered 占位）
- `repair-requirements/<spec-dir-name>__<mechanism-id>.md`（仅 repair 触发时，一元一件）
- `reexamination-report-2026-12-24.md`（恒存在；触发为报告，未触发为占位）

**确定性闭合检查脚本**：
- `scripts/python/retrospective-closure-check.py`（框架源）
- `.specify/scripts/python/retrospective-closure-check.py`（strict 镜像）

**目录种类注册**：
- `shared/definitions/framework-map.md`（新增 `Efficiency retrospective carrier` 行）
- `.specify/shared/definitions/framework-map.md`（镜像）

**守卫测试**：
- `tests/contract/test_retrospective_closure_contract.py`（create）
- `tests/contract/test_path_time_positioning_wiring.py`（modify：唯一既有 pinned test 重钉，见 §6）

**动态一元一件族（不在 EAS 行内静态枚举，按合同命名规则由执行期生成）**：
- `retrospective/records/<spec-dir-name>__<mechanism-id>.json`（每个稳定键恰一文件；键集合由 A 范围与逐 spec 拆解决定）
- `disposition/repair-requirements/<spec-dir-name>__<mechanism-id>.md`（仅 repair 分支触发时；与 `F_rep` 1:1）
闭包检查与 `disposition/delivery-index.md` 对这两族执行存在性、命名派生与 1:1 校验；静态 EAS 表列出固定骨架成员，动态族的成员数在 implement 执行期由记录集合决定并在闭包证据中留痕（不谎报静态计数）。

## 3. 镜像义务（Mirror Obligations）

基线：`sync-mirrors.py --check` 在 plan 起点 rc 0（templates 22、skills/external 540、skills/internal 163、agents 20、scripts 147、shared 153 文件逐字节一致 + 6 projections ok）。判据为**本 spec 触及的镜像对无 NEW drift**。

| Source file (edited) | Mirror / generated copies | Verify |
|---|---|---|
| `scripts/python/retrospective-closure-check.py`（create） | `.specify/scripts/python/retrospective-closure-check.py`（pair `scripts → .specify/scripts` strict，无 projection） | `diff -q` 两文件一致；`sync-mirrors.py --check` 无 NEW drift（rc 0） |
| `shared/definitions/framework-map.md`（modify） | `.specify/shared/definitions/framework-map.md`（pair `shared → .specify/shared`） | 逐字节一致；`sync-mirrors.py --check` 无 NEW drift（rc 0） |
| 规格子树、`tests/`、`test-evidence/`、`.specify/features.md`、`.specify/features/139-efficiency-retrospective.md` | —（无镜像 / 无分发义务；**no mirror** surfaces） | 无镜像生成；`tests/` 与 `test-evidence/` 与规格子树不进入 sync-mirrors 对 |

## 4. FR → 契约条款映射（22 FR）

| FR | 条款 |
|----|------|
| FR-001 | C-37 |
| FR-002 | C-01, C-02 |
| FR-003 | C-01, C-02, C-30 |
| FR-004 | C-01, C-03 |
| FR-005 | C-04, C-05, C-06 |
| FR-006 | C-06, C-08, C-10 |
| FR-007 | C-07, C-08, C-10, C-30 |
| FR-008 | C-08, C-09 |
| FR-009 | C-07, C-11, C-30 |
| FR-010 | C-12 |
| FR-011 | C-15, C-16, C-17, C-30 |
| FR-012 | C-07, C-30 |
| FR-013 | C-17, C-19, C-20 |
| FR-014 | C-17, C-21, C-22, C-30 |
| FR-015 | C-10, C-18, C-23, C-24 |
| FR-016 | C-05, C-31, C-32, C-33 |
| FR-017 | C-16, C-18, C-19, C-22, C-23, C-24, C-25, C-27, C-28, C-29, C-30, C-38 |
| FR-018 | C-13, C-33 |
| FR-019 | C-14, C-34 |
| FR-020 | C-35 |
| FR-021 | C-36 |
| FR-022 | C-14, C-26, C-38 |

## 5. SC → 验证证据映射（11 SC）

| SC | 验证路径 / 证据 |
|----|-----------------|
| SC-001 | `retrospective/scope-decision-2026-12-24.md`（140 候选全量决策表 + 元数据基线行）+ `test-evidence/scope-scan-2026-12-24.txt`；闭合检查 V-01…V-04；`tests/contract/test_retrospective_closure_contract.py`（范围/计数/域变异用例）；C-01, C-02, C-03, C-30 |
| SC-002 | `retrospective/records/*.json` 记录全集 + `disposition/delivery-index.md`；闭合检查 V-05…V-09、V-12；新契约测试（记录键/文件名/配对/字段用例）；C-04, C-05, C-06, C-07, C-10, C-29, C-30 |
| SC-003 | 每条记录的 E-03 四元组与 `retrospective/evidence-gaps.json`；闭合检查 V-10…V-13；新契约测试（指针源/运行证据根/缺口相等用例）；C-08, C-09, C-10, C-13, C-29 |
| SC-004 | 记录的 `mismatch_kind` + 成对 `claim_pointer`/`counter_pointer`；`retrospective/clue-reverification-2026-12-24.json`（四子主张 + outcome + 独立指针）；闭合检查 V-09、V-10、V-14；C-07, C-11, C-12, C-29, C-30 |
| SC-005 | `verdict/routing.json` 与记录全集复算比对；闭合检查 V-15、V-16；新契约测试（篡改 disposition 命中 `routing-recompute-mismatch`）；C-15, C-16, C-17, C-29, C-30 |
| SC-006 | `disposition/repair-requirements/index.md` + 派生文件名条目（1:1 于 `F_rep`）+ 七标签字段；未触发占位；闭合检查 V-17；C-17, C-19, C-20, C-29 |
| SC-007 | `disposition/reexamination-report-2026-12-24.md`（四节 + 断言—证据映射表 + 可行性闭域 + 条件项）；未触发占位；闭合检查 V-18；C-17, C-21, C-22, C-29, C-30 |
| SC-008 | `disposition/delivery-index.md`（A/B/C 三行 + 路径可解析）+ `test-evidence/closure-check.json`（`decision=pass`、`findings=0`）+ 门序 A→B→C 校验；C-18, C-23, C-24, C-25, C-26, C-27, C-28, C-29, C-38 |
| SC-009 | `retrospective/concurrency-record.json`（单元/写面/归并/冲突/读数三字段/串行原因码）+ 闭合检查 V-20；C-05, C-13, C-31, C-32, C-33 |
| SC-010 | plan 阶段：base `feae9889b6979aa201ec8d11babca171a2beb425`、变更集归类、两载体 `Draft → Planned` 与 `Total Features` 133、既有行未动、无 push/切分支/worktree 操作；实现阶段：`retrospective/`、`verdict/`、`disposition/` 落盘 + EAS 圈定；C-14, C-26, C-34, C-35, C-38 |
| SC-011 | `test-evidence/verbatim-check.txt`（207 chars / 579 bytes / SHA-256 `840fb193b9cc5b9cc9886fa689dc5bd94390fda9b44cf18aa1e88e84e311dea7`）+ `test-evidence/plan-gates.txt` + `test-evidence/plan.jsonl`（E3 `not-run-docs-only` 六字段）+ wrap-up 记录（run_id `r20261224T151500Z-139a`）；C-36, C-37 |

## 6. Fact Impact Sweep 与 pinned-test 触碰面

**Sweep 读数**：10 个事实类——测试树 9 类 F-1…F-9（含 token/count/wording/structural），scope `tests/`（`--include=*.py --include=*.mjs`），原始命中与命令落 `test-evidence/fact-impact-sweep.txt`；全仓非测试交付面 F-10，scope 为全仓工作树（排除 `.git` 与 dated 只读面），读数落 `test-evidence/fullrepo-scan.txt`。**affected: 1** 个测试节点（文件 1），其余测试命中全部 `coincidental`；F-1/F-2/F-3/F-6/F-9 为零命中，F-4/F-5/F-7/F-8 有命中但除下述节点外均 coincidental。F-10 对 26 个纳入 spec、归档/历史 dated 路径与其他 spec 目录判只读不改（diff=0），对计划实现交付路径判 plan 阶段缺席属预期。

**唯一 affected（须同趟重钉）**：
- `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` — current: `assert len(lines) == len(baseline_lines) + 4; assert len(extra_lines) == 4; allowed_extra_tokens=(OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL)` — expected re-pin: `assert len(lines) == len(baseline_lines) + 5; assert len(extra_lines) == 5; allowed_extra_tokens=(OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL, "Efficiency retrospective carrier")`（并对新增行执行 `_check_neutral_line`；126 先例，见 M-14 / C-38）。

**Coincidental 分组（理由）**：
- F-4（`Total Features`，9 行 / 4 文件）：`test_registry_completeness.py` 与 `test_analyze_report_persistence.py` 动态正则比对 header 与行数（不硬编码 133）；`test_anchor_layout_migrate.py`、`test_migrate_us2_safety.py` 为临时夹具计数（2/3），与本特性无关。
- F-5（载体词，1 行）：`test_migrate_us4_equivalence.py` 的文案字符串 `disposition/status`，与三段落盘无关。
- F-7（`framework-map.md`，52 行 / 17 文件）：除上述 affected 节点外，其余为「特定行存在 / 镜像逐字节 / 动态参数化」型断言（`test_superagent_definitions.py`、`test_general_best_practices.py`、`test_framework_map_archive_row.py`、`test_skill_delegation_surfaces_contract.py`、`test_pinning_distribution.py`、`test_prompt_adherence_owner.py`、`test_path_time_positioning_wiring.py` 其余节点、`test_stateful_skill_surfaces.py`、`test_store_layout_live_refs.py`、`test_analyze_report_persistence.py`、`test_communication_channel.py`、`test_runtime_store_layout.py`、`test_directory_governance.py`、`test_pin_audit_wiring.py`、`test_superagent_zero_mechanism.py`、`test_dogfooding_practice.py`、`tests/integration/test_path_time_positioning_init.py`）；新增一行不改变这些断言（行中不含其定位 token，镜像同步、目录字典不变）。
- F-8（`133`，11 行）：全部为 Feature 133 / 历史记录字符串，与本特性无关。

**EAS pinned-test 成员**：`tests/contract/test_retrospective_closure_contract.py`（create，新守卫）、`tests/contract/test_path_time_positioning_wiring.py`（modify，唯一 affected 重钉）。其余 `tests/` 断言零触碰。

## 7. §overlap 裁决（与既有 spec 的边界）

**实测**：`python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/139-efficiency-retrospective --repo . --json-out .specify/specs/139-efficiency-retrospective/test-evidence/overlap-plan.json` → `decision=overlap`、`checked=121`、`current_paths=2`（`scripts/python/retrospective-closure-check.py`、`shared/definitions/framework-map.md`）、`overlaps=30`（`same-path` 22 / `nested-path` 8；28 个其他 spec）、rc 1。完整 JSON 落 `test-evidence/overlap-plan.json`。

**裁决原则**：overlap-check 按共享根比较『本特性声明的共享根路径』与其他特性实际交付面；本特性绝大多数交付物位于新的规格子树 `.specify/specs/139-efficiency-retrospective/`（feature-internal，不参与比较）与 `tests/`（不在比较根）。两条共享根声明的裁决：

1. **`shared/definitions/framework-map.md`（22 same-path + 1 nested `shared/definitions`）**：允许的 additive 单行注册。framework-map 是单一 owner 的共享布局图（单一所有者状态例外），本特性只为新目录种类追加一行 client-neutral 注册行（C-38）；其他特性历史提交已合并且只读，不被改写。135 的守卫 `test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` 按 126 先例同趟重钉（+5 + 允许 token），是唯一既有 pinned-test 触碰。不构成归属冲突。
2. **`scripts/python/retrospective-closure-check.py`（7 nested `scripts/python`）**：允许的 additive 新文件。对方 7 个 spec 在历史 feature-ref 里把 `scripts/python` 目录作为 delivery token 声明；本特性只在既有文档化引擎目录内新增独立文件（+ strict 镜像），不改其文件、不新建目录。无 same-path 碰撞。

**逐条记录（30 条，与 overlap-plan.json 对应）**：

| relation | current_path | other_spec | other_path | 裁决 |
|---|---|---|---|---|
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `027-feedback-mechanism` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `033-docs-command` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `same-path` | `shared/definitions/framework-map.md` | `048-derive-command` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `056-probe-handler-system` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `067-loop-efficiency-hardening` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `same-path` | `shared/definitions/framework-map.md` | `073-record-retention-and-housekeeping` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `078-coaching-skills` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `084-harness-triple-structure` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `088-speckit-visualization` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `089-script-interface-contract` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `nested-path` | `shared/definitions/framework-map.md` | `089-script-interface-contract` | `shared/definitions` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `089-script-interface-contract` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `nested-path` | `scripts/python/retrospective-closure-check.py` | `093-concurrency-by-default` | `scripts/python` | 裁决：允许（additive 新文件）——对方声明的是既有共享目录 `scripts/python`（历史 delivery token）；本特性新增独立脚本文件 + strict 镜像，不改其文件、不新建目录；无同路径碰撞。 |
| `same-path` | `shared/definitions/framework-map.md` | `095-superagent-role` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `097-speckit-migrate-command` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `100-seal-slice-archive` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `105-runtime-store-layout` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `107-decision-governance` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `109-prompt-adherence` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `110-context-management` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `111-general-best-practices` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `112-decision-batch-panel` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `113-surface-interface-classification` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `120-pinning-methodology` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `121-stateful-skills` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `126-analyze-report-persistence` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `132-pinning-audit` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `134-skill-delegation` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `135-path-time-positioning` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |
| `same-path` | `shared/definitions/framework-map.md` | `137-file-spacetime-coordinate` | `shared/definitions/framework-map.md` | 裁决：允许（additive 单行注册）——只新增 `Efficiency retrospective carrier` 一行并同步镜像；不改其他行/其他特性交付面；135 的 framework-map 行数守卫按 126 先例同趟重钉；无内容归属冲突。 |

## 8. 范围闭合、生命周期与证据

- **EAS**：`plan.md` § Expected Artifact Set（`standard`）：standard-spec-stage 10、feature-delivery 固定成员 13（含脚本源+镜像 2、framework-map 源+镜像 2、A/B/C 固定骨架文件 9）、pinned-test 2、lifecycle-target 2（合计 27）；另有两类动态一元一件族按合同命名规则由执行期生成（见 §2）。完整成员表与快照见 `plan.md` 与 `test-evidence/eas-members.txt`。
- **生命周期载体**：`.specify/features.md` 139 行 `Planned`（`Total Features` 保持 133，其他行不动）；`.specify/features/139-efficiency-retrospective.md` `Status: Planned` + `## Planned Delivery` 两条指针行 + Status Tracking plan 记录。
- **阶段证据**：`test-evidence/{plan-gates.txt,plan-measurements.txt,plan-audit.md,plan.jsonl,fact-impact-sweep.txt,overlap-plan.json,plan-gitignore-gate.txt,eas-members.txt,fullrepo-scan.txt}`；requirements 阶段证据（`scope-scan-2026-12-24.txt`、`pre-scan-clue-2026-12-24.txt`、`verbatim-check.txt`、`requirements.jsonl` 等）保持只读不改。
- **Wrap-up**：unit-id `skill:create-plan`、run_id `r20261224T151500Z-139a`；Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞、不外发）/ Token Reflection（不虚构）/ Close-out（gitignore-gate classify + `.specify/retention/closeout/` receipt）；提交按显式路径，不 `git add -A`/`.`，不 push、不切分支、不建删 worktree、不写主仓。
