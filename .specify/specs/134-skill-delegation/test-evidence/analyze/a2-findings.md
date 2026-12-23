# analyze-a2 Findings — 134-skill-delegation（plan 设计 bundle）

- **package**: `analyze-a2` / run `r20261221T070615Z-134a` / line `134-skill-delegation`
- **date**: 2026-12-21
- **read_domain**: `.specify/specs/134-skill-delegation/{plan,research,data-model,quickstart,feature-ref}.md`（口径 owner：`analyze-artifacts` SKILL + 2 references）
- **scope note**: 仅以读域内文件为判定依据；域外引用标 `cross-domain`，不作为判定依据。
- **counts**: CRITICAL 0 / HIGH 1 / MEDIUM 3 / LOW 6（total 10）

## Findings

### a2-F001 — 范围闭合「变更集」允许集三处公式互斥

- **id**: a2-F001
- **severity**: HIGH
- **category**: inconsistency
- **propagation_surface**: SC-007 / SC-010 范围闭合验收与 plan re-check ⑤（计划 → 任务 / 实现）
- **artifact**: `data-model.md:192`（I-14）；`plan.md:88`（Constitution Check XXVI）；`plan.md:92`（Re-check after Phase 1 ⑤）；`feature-ref.md:137`（§8 复核规则）；`plan.md:188-258`（EAS 表）
- **statement**: 同一对象「变更集」的允许集在三份制品中给出互斥公式：data-model I-14 允许 `EAS ∪ 规格子树证据类 ∪ 注册载体 ∪ wrap-up 记录类`；plan XXVI 与 Re-check ⑤ 只允许 `EAS ∪ 规格子树证据类`；feature-ref §8 要求 `变更集 ⊆ plan.md § Expected Artifact Set`（连规格子树证据类都不纳入）。任一公式作为 SC-007/SC-010 闭合判据都会把另一公式下的合法产物判为越界。
- **evidence**: `data-model.md:192`「变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类 ∪ 注册载体 ∪ wrap-up 记录类」；`plan.md:88`「变更集只含 EAS 与规格子树证据类」；`plan.md:92`「变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类，无未定义聚合词」；`feature-ref.md:137`「implement 阶段的变更集必须 ⊆ `plan.md` § Expected Artifact Set」。EAS 表（`plan.md:188-258`）不含 `test-evidence/` 证据文件与 wrap-up 记录类（run-determination/exec-quant/feedback 记录），故三式对 `test-evidence/` 与 wrap-up 记录的判定互不相同（可复算：逐行对照 EAS 69 成员）。
- **recommendation**: 收敛为单一公式并让其余两处改为指针（例如 `变更集 ⊆ EAS ∪ 规格子树证据类 ∪ wrap-up 记录类`，并注明注册载体已由 EAS 的 lifecycle-target 成员承载）。

### a2-F002 — T-003 证据计数「11 条」与同节及 PA3/M-04「9 条」冲突

- **id**: a2-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（Decision Tension T-003 裁定证据）
- **artifact**: `plan.md:125`（T-003 pole_a）；`plan.md:127`（T-003 discriminating_evidence）；`plan.md:46`（PA3）；`research.md:34`（M-04）
- **statement**: T-003 的 pole_a 称「实测把 references 纳入会新增 11 条噪声/误报」，但同节 discriminating_evidence 与 PA3、research M-04 均记为「9 条噪声/候选」；同一测量三个文本值（11/9/9/9）不一致，且「误报」与「候选」措辞漂移。
- **evidence**: `plan.md:125`「新增 11 条噪声/误报」；`plan.md:127`「references-inclusive 为 9 条噪声/候选」；`plan.md:46`「实测参考文档带来 9 条噪声/候选」；`research.md:34`「额外 9 条噪声/候选」。
- **recommendation**: 以实测 9 条统一四处（或重跑 `test-evidence/m04-audit-probe.txt` 并同步全部 locus）。

### a2-F003 — R-06「编辑 13 个共享根源文件」与其枚举 20 及各制品 20 不符

- **id**: a2-F003
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（共享根编辑范围）
- **artifact**: `research.md:119`（R-06）；`plan.md:40`（Scale/Scope）；`feature-ref.md:18-42`（§2 23 行）；`plan.md:188-258`（EAS）
- **statement**: research R-06 写「编辑 13 个共享根源文件」，但其自身随后枚举 12 个具名文件 + 8 个回填技能 SKILL.md = 20 个文件；plan Scale/Scope 与 feature-ref §2（3 create + 20 modify）及 EAS 均为 20 个既有共享根编辑（13 个技能 SKILL.md/清单 + 7 个非技能共享根）。「13」与全 bundle 的 20 冲突。
- **evidence**: `research.md:119` 标题句「编辑 13 个共享根源文件——」后逐项列出 12 个具名路径并追加「8 个回填技能 `SKILL.md`」（12+8=20）；`plan.md:40`「20 个既有共享根文件编辑（13 个技能 `SKILL.md`/清单 + 7 个非技能共享根）」；`feature-ref.md:18-42` 23 行 = 3 create + 20 modify。
- **recommendation**: 将 R-06 的「13」更正为「20」（13 个技能文件 + 7 个非技能共享根），与 EAS/feature-ref 对齐。

### a2-F004 — 归一化目标类型域不一致且等价比较键未定义

- **id**: a2-F004
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（检查器目标归一化与重复/环/未声明比较逻辑）
- **artifact**: `research.md:102`（R-03）；`data-model.md:15`（E-01）；`data-model.md:60`（E-04）；`data-model.md:68`（E-05）；`data-model.md:91`（E-07）；`data-model.md:201,203,208`（V-06/V-08/V-13）
- **statement**: R-03 与 E-01/E-05 允许归一化结果为 `skill`（name 或 path+layer），但 E-04 `normalized_targets` 打字为 `skill name set`、E-07 `target` 打字为 `skill name`；同时 V-06 重复、V-08 环、V-13 未声明判定均比较「归一化目标」，未定义 name 与 path+layer 两种形态之间的同一性键（同一技能两种写法是否判重复/同目标）。
- **evidence**: `research.md:102`「结果须为 `skill`（name 或 path+layer）」；`data-model.md:15`「`target_normalized` | skill name / path+layer」；`data-model.md:68`「`normalized_target` | skill name \| path+layer \| null」；`data-model.md:60`「`normalized_targets` | skill name set」；`data-model.md:91`「`target` | skill name」；`data-model.md:201`「同一声明内归一化目标第二次起」、`203`「经声明边可达回源技能」、`208`「不在源技能声明归一化目标集中」均未给比较键。
- **recommendation**: 统一归一化输出类型与比较键（如 canonical identity `(name, layer?)` 或统一折叠为 skill name），同步修正 E-04/E-07 类型，并在 V-06/V-08/V-13 写明按该键比较。

### a2-F005 — Project Structure 注释「8 技能中的 7 个外部技能声明回填」计数错误

- **id**: a2-F005
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:168-169`（Project Structure 注释）；`plan.md:221-246`（EAS 技能行）；`feature-ref.md:34-41`（§2 技能行）
- **statement**: 注释称 external 7 目录承载「8 技能中的 7 个外部技能声明回填」，但 8 个回填技能实为 5 外部 + 3 内部；7 个外部目录中仅 5 个回填声明，另 2 个（create-skills/improve-skills）是接入面。
- **evidence**: `plan.md:168-169`「8 技能中的 7 个外部技能声明回填」；`plan.md:221-246` 与 `feature-ref.md:34-41` 逐行标注：manage-instructions/manage-todo/research-feature（3 内部回填）+ sdd-loop-driver/sdd-project-setup/sdd-house-keeping/humanize-conclusion/coaching-skills（5 外部回填）；create-skills 与 improve-skills 标注为接入面指针。
- **recommendation**: 注释改为「5 个外部技能声明回填 + 2 个外部接入面技能」，与 EAS/feature-ref 一致。

### a2-F006 — 「镜像映射表（10 行）」与 feature-ref §3 实际 11 行不符

- **id**: a2-F006
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:546`（Phase 1 summary）；`feature-ref.md:50-62`（§3 表）
- **statement**: plan 称 feature-ref「镜像映射表（10 行）」，feature-ref §3 表实际为 11 个数据行（10 条镜像行 + 1 条 no-mirror 行）；只有按「排除 no-mirror 行」理解才等于 10，口径未写明。
- **evidence**: `plan.md:546`「镜像映射表（10 行）」；`feature-ref.md:52-62` 逐行计数 = 11 行（其中第 62 行为 `docs/、tests/、规格子树、注册表 | —（无镜像 / 无分发义务）`）。
- **recommendation**: 写明「10 条镜像对 + 1 条 no-mirror 行（11 行）」或将计数改为 11。

### a2-F007 — 证据路径 `test_evidence/` 下划线拼写与全篇 `test-evidence/` 不一致

- **id**: a2-F007
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:493`（EP-006）；对照 `plan.md:46,152,286,548`、`quickstart.md:17`
- **statement**: EP-006 证据写作 `test_evidence/clarify-binding-rescan.txt`（下划线），全篇其余证据路径均为 `test-evidence/`（连字符）；按字面解析指向非约定目录。
- **evidence**: `plan.md:493`「`test_evidence/clarify-binding-rescan.txt`」；`plan.md:46`「`test-evidence/m04-audit-probe.txt`」；`plan.md:152`「`test-evidence/`」；`quickstart.md:17`「`test-evidence/plan-gates.txt`」。
- **recommendation**: 更正为 `test-evidence/clarify-binding-rescan.txt`（并核对实际文件名）。

### a2-F008 — 检查器 `--repo` 缺省解析规则欠指定

- **id**: a2-F008
- **severity**: LOW
- **category**: underspecification
- **propagation_surface**: 计划 → 任务 / 实现（检查器 CLI 缺省 `--repo` 解析）
- **artifact**: `research.md:83`（R-01）；`data-model.md:146-157`（E-12）、`data-model.md:209,211`（V-14/V-16）；`quickstart.md:56`（S-6 Premises）
- **statement**: R-01 与 data-model 将 `--repo <root>` 声明为可选旗标，但未定义缺省值解析；只有 quickstart S-6 写「缺省脚本树根」，未说明是脚本所在仓库根还是 CWD，属欠指定。
- **evidence**: `research.md:83`「CLI `--action check [--repo <root>] [--format text|json]`」（无 default 说明）；`quickstart.md:56`「`--repo <root>`（缺省脚本树根）」；`data-model.md:146-157`（E-12 字段无 repo 缺省）、`209`/`211`（V-14/V-16 未提缺省）。cross-domain：`contracts/` C-36 可能已钉（不在本包读域，不作判定依据）。
- **recommendation**: 在 R-01/data-model（或 C-36）钉死缺省解析规则与取值，并让 quickstart 引用同一定义。

### a2-F009 — 镜像写入命令 `--only` 选择器两种形态并存

- **id**: a2-F009
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: 计划 → 实现（镜像命令示例）
- **artifact**: `research.md:83`（R-01）；`plan.md:270,274,276,279`（Mirror Obligations Verify 列）
- **statement**: research R-01 写 `sync-mirrors.py --write --only scripts/python/skill-delegation-check.py`（文件路径形态），plan Mirror Obligations 写 `--write --only scripts`（对子名形态）；同一 `--only` 选择器出现两种语法，按其一执行可能失败。
- **evidence**: `research.md:83`「经 `sync-mirrors.py --write --only scripts/python/skill-delegation-check.py`」；`plan.md:274`「`--write --only scripts` → `--check --only scripts`」；`plan.md:270,276,279` 其余行用 `--only shared/templates/skills/external/skills/internal`。cross-domain：`--only` 语法 owner `scripts/python/sync-mirrors.py`（不在读域，不作判定依据）。
- **recommendation**: 统一为 `sync-mirrors.py` 实际支持的形态（对子名或路径前缀二者择一），并同步 R-01 与 plan 表。

### a2-F010 — Inherited Blockers 声明 10 条抽取行但表编号至 11 行

- **id**: a2-F010
- **severity**: LOW
- **category**: ambiguity
- **propagation_surface**: none
- **artifact**: `plan.md:507`（Extraction reading）；`plan.md:511-521`（行 1–11）
- **statement**: 抽取段称「合计 10 条抽取行，全部逐条处置如下」，表却编号至 11 行；第 11 行为零行读数元行，在 Source row / Carrier / Carrier slice 列填 `—`（不在 1–10 行的 `NNN:row` / `this-slice` 形态内），可能造成行数口径歧义或被行校验器判为非法值域。
- **evidence**: `plan.md:507`「合计 10 条抽取行」；`plan.md:511-520` 为 10 条 source row（`058:SC-001_status`…`122:deferred_tasks`）；`plan.md:521` 编号 11，Source row / Carrier / Carrier slice 均为 `—`。cross-domain：表形态与值域 owner `.specify/shared/workflow/acceptance-hardening.md` § Inherited Blockers（不在读域）。
- **recommendation**: 按 owner 形态把第 11 行改为表外注记，或补齐合法值域/去编号。

## 已核对未发现项（读域内）

- Q-02 裁定一致性：CLI `--action check [--repo] [--format text|json]`、0/1/2 退出码、fact 5 键（finding_labels / declaration_grammar / driver_loop_targets / execution_context_verbs / audit_exclusion_markers）与 `contract.yaml` 登记行在 plan/research/data-model/quickstart/feature-ref 五处一致。
- 7 类 finding 标签（V-01 / R-02 / F-3）一致；`delegation-depth-exceeded` 明列为运行时拒绝理由而非静态 finding（R-03/Data-model）。
- Decision Tensions T-001…T-003：位于 `## Constitution Check` 与 `## Project Structure` 之间，ID 唯一递增，decision/antithesis/binding_constraints(pole_a+pole_b)/discriminating_evidence/expected_sacrifice/revision_trigger 六字段齐全非空。
- Constitution Check：26 行（I…XXVI），25 Pass + 1 Partial（XIV）+ 0 Fail，与 Complexity Tracking 唯一行及 T-002 叙述自洽。
- SC Acceptance Coverage 10 行与 feature-ref §5 10 行条款引用逐行一致；FR 34 行覆盖 C-01…C-60 全部 60 条款，10 个 SC 亦覆盖全部 60 条款。
- EAS 共 69 个成员（11 standard-spec-stage + 46 feature-delivery + 10 pinned-test + 2 lifecycle-target），与 Mirror Obligations（10 镜像行 + 1 no-mirror 行）及 Fact Impact Sweep affected 6 个既有测试文件自洽。
- overlap adjudication：declared delivery roots 23 行 = 3 create + 20 modify，与 `current_paths=23`、`overlaps=180`（147/33）读数一致，无第二交付面主张。
- 无第二套机制/存储/运行时：E-10/E-13/I-04、plan Constraints 与 Summary 叙述一致，均指向既有 owner。
- quickstart S-1 七条命令读数与 research M-01/M-02/M-09、feature-ref §8 一致；S-2…S-11 逐例含 Premises 与 Verification route (b)。
