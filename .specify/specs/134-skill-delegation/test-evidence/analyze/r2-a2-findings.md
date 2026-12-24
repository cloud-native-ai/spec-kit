# analyze-r2-a2 Findings — 134-skill-delegation（round 2 全量复跑）

- **package**: `analyze-r2-a2` / run `r20261221T070615Z-134a` / line `134-skill-delegation`
- **date**: 2026-12-21
- **read_domain**: `.specify/specs/134-skill-delegation/{plan,research,data-model,quickstart,feature-ref}.md` + `test-evidence/analyze/a2-findings.md`（口径 owner：`analyze-artifacts` SKILL + 2 references）
- **scope note**: 仅以读域内文件为判定依据；域外引用标 `cross-domain`，不作为判定依据。
- **round 2 mode**: 全量复跑（repair-r1 触碰全部 3 个声明域，增量复检 full-rerun 强制条件成立）。
- **counts（round 2 findings）**: CRITICAL 0 / HIGH 0 / MEDIUM 3 / LOW 6（total 9，全部为 carried-over open 项；round 2 **new findings = 0**）。
- **carried dispositions（a2 round 1 共 10 条）**: fixed 1 / deferred 9 / rejected 0；**residue（open MEDIUM/LOW）= 9**。
- **并发读数**: requested=24 / effective=1 / effective_reason=single-unit（本包单单元分析）。

## Round 2 Findings

> `a2-R2-F001…F009` 均为 round 1 未关闭项在本轮全量复跑中的重新检出（逐条标注 `(carried over a2-Fxxx)`），锚点已按 repair-r1 后文本复核。已关闭的 a2-F001 不重复上报；repair-r1 未引入新的不一致。

### a2-R2-F001 (carried over a2-F002) — T-003 证据计数「11 条」与同节及 PA3/M-04/R-04「9 条」冲突

- **id**: a2-R2-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（Decision Tension T-003 裁定证据）
- **artifact**: `plan.md:125`（T-003 pole_a）；`plan.md:127`（T-003 discriminating_evidence）；`plan.md:46`（PA3）；`research.md:34`（M-04）；`research.md:109`（R-04）
- **statement**: T-003 pole_a 仍称「实测把 references 纳入会新增 11 条噪声/误报」，而同节 discriminating_evidence、PA3、research M-04/R-04 均记为「9 条噪声/候选」；同一测量五处文本值 11/9/9/9/9 不一致，且「误报」与「候选」措辞漂移。
- **evidence**: `plan.md:125`「新增 11 条噪声/误报（软交接/边界说明/路径约定）」；`plan.md:127`「references-inclusive 为 9 条噪声/候选」；`plan.md:46`「实测参考文档带来 9 条噪声/候选」；`research.md:34`「额外 9 条噪声/候选」；`research.md:109`「实测 9 条噪声/候选」。
- **recommendation**: 以实测 9 条统一五处（或重跑 `test-evidence/m04-audit-probe.txt` 并同步全部 locus）；措辞统一为同一术语。

### a2-R2-F002 (carried over a2-F003) — R-06「编辑 13 个共享根源文件」与其枚举 20 及各制品 20 不符

- **id**: a2-R2-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（共享根编辑范围）
- **artifact**: `research.md:119`（R-06）；`plan.md:40`（Scale/Scope）；`feature-ref.md:18-42`（§2 23 行）；`plan.md:188-258`（EAS）
- **statement**: research R-06 仍写「编辑 13 个共享根源文件」，但其随后枚举 12 个具名文件 + 8 个回填技能 `SKILL.md` = 20 个文件；plan Scale/Scope（20 = 13 技能文件 + 7 非技能共享根）与 feature-ref §2（3 create + 20 modify）及 EAS 均为 20 个既有共享根编辑。「13」与全 bundle 的 20 冲突。
- **evidence**: `research.md:119`「编辑 13 个共享根源文件——」后逐项列出 12 个具名路径并追加「8 个回填技能 `SKILL.md`」（12+8=20）；`plan.md:40`「20 个既有共享根文件编辑（13 个技能 `SKILL.md`/清单 + 7 个非技能共享根：…）」；`feature-ref.md:18-42` 23 行 = 3 create + 20 modify。
- **recommendation**: 将 R-06 的「13」更正为「20」（13 个技能文件 + 7 个非技能共享根），与 EAS/feature-ref 对齐。

### a2-R2-F003 (carried over a2-F004) — 归一化目标类型域不一致且等价比较键未定义

- **id**: a2-R2-F003
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 计划 → 任务 / 实现（检查器目标归一化与重复/环/未声明比较逻辑）
- **artifact**: `research.md:102`（R-03）；`data-model.md:15`（E-01）；`data-model.md:60`（E-04）；`data-model.md:68`（E-05）；`data-model.md:91`（E-07）；`data-model.md:201,203,208`（V-06/V-08/V-13）
- **statement**: R-03 与 E-01/E-05 允许归一化结果为 `skill`（name 或 path+layer），但 E-04 `normalized_targets` 打字为 `skill name set`、E-07 `target` 打字为 `skill name`；同时 V-06 重复、V-08 环、V-13 未声明判定均比较「归一化目标」，未定义 name 与 path+layer 两种形态之间的同一性键（同一技能两种写法是否判重复/同目标）。
- **evidence**: `research.md:102`「结果须为 `skill`（name 或 path+layer）」；`data-model.md:15`「`target_normalized` | skill name / path+layer」；`data-model.md:68`「`normalized_target` | skill name \| path+layer \| null」；`data-model.md:60`「`normalized_targets` | skill name set」；`data-model.md:91`「`target` | skill name」；`data-model.md:201`「同一声明内归一化目标第二次起」、`203`「经声明边可达回源技能」、`208`「不在源技能声明归一化目标集中」均未给比较键。
- **recommendation**: 统一归一化输出类型与比较键（如 canonical identity `(name, layer?)` 或统一折叠为 skill name），同步修正 E-04/E-07 类型，并在 V-06/V-08/V-13 写明按该键比较。

### a2-R2-F004 (carried over a2-F005) — Project Structure 注释「8 技能中的 7 个外部技能声明回填」计数错误

- **id**: a2-R2-F004
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:168-169`（Project Structure 注释）；`plan.md:221-246`（EAS 技能行）；`feature-ref.md:34-41`（§2 技能行）
- **statement**: 注释称 external 7 目录承载「8 技能中的 7 个外部技能声明回填」，但 8 个回填技能实为 5 外部 + 3 内部；7 个外部目录中仅 5 个回填声明，另 2 个（create-skills/improve-skills）是接入面。
- **evidence**: `plan.md:168-169`「8 技能中的 7 个外部技能声明回填」；`plan.md:221-246` 与 `feature-ref.md:34-41` 逐行标注：manage-instructions/manage-todo/research-feature（3 内部回填）+ sdd-loop-driver/sdd-project-setup/sdd-house-keeping/humanize-conclusion/coaching-skills（5 外部回填）；create-skills 与 improve-skills 标注为接入面指针。
- **recommendation**: 注释改为「5 个外部技能声明回填 + 2 个外部接入面技能」，与 EAS/feature-ref 一致。

### a2-R2-F005 (carried over a2-F006) — 「镜像映射表（10 行）」与 feature-ref §3 实际 11 行不符

- **id**: a2-R2-F005
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:546`（Phase 1 summary）；`feature-ref.md:50-62`（§3 表）
- **statement**: plan 称 feature-ref「镜像映射表（10 行）」，feature-ref §3 表实际为 11 个数据行（10 条镜像行 + 1 条 no-mirror 行）；只有按「排除 no-mirror 行」理解才等于 10，口径未写明。
- **evidence**: `plan.md:546`「镜像映射表（10 行）」；`feature-ref.md:52-62` 逐行计数 = 11 行（其中第 62 行为 `docs/、tests/、规格子树、注册表 | —（无镜像 / 无分发义务）`）。
- **recommendation**: 写明「10 条镜像对 + 1 条 no-mirror 行（11 行）」或将计数改为 11。

### a2-R2-F006 (carried over a2-F007) — 证据路径 `test_evidence/` 下划线拼写与全篇 `test-evidence/` 不一致

- **id**: a2-R2-F006
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: none
- **artifact**: `plan.md:493`（EP-006）；`plan.md:533`（Docs & memory consulted）；对照 `plan.md:46,88,92,152,286,548,562,565`、`quickstart.md:17`、`feature-ref.md:116`
- **statement**: EP-006 与 Docs & memory consulted 两处证据写作 `test_evidence/...`（下划线），全篇其余证据路径均为 `test-evidence/`（连字符）；按字面解析指向非约定目录（修复后仍存，本轮补录 `plan.md:533` 第二 locus）。
- **evidence**: `plan.md:493`「`test_evidence/clarify-binding-rescan.txt`」；`plan.md:533`「`test_evidence/clarify-cross-skill-audit.txt`」；`plan.md:46`「`test-evidence/m04-audit-probe.txt`」；`plan.md:152`「`test-evidence/`」；`quickstart.md:17`「`test-evidence/plan-gates.txt`」。
- **recommendation**: 两处统一更正为 `test-evidence/`（并核对实际文件名）。

### a2-R2-F007 (carried over a2-F008) — 检查器 `--repo` 缺省解析规则欠指定

- **id**: a2-R2-F007
- **severity**: LOW
- **category**: underspecification
- **propagation_surface**: 计划 → 任务 / 实现（检查器 CLI 缺省 `--repo` 解析）
- **artifact**: `research.md:83`（R-01）；`data-model.md:146-157`（E-12）、`data-model.md:209,211`（V-14/V-16）；`quickstart.md:56`（S-6 Premises）
- **statement**: R-01 与 data-model 将 `--repo <root>` 声明为可选旗标，但未定义缺省值解析；只有 quickstart S-6 写「缺省脚本树根」，未说明是脚本所在仓库根还是 CWD，属欠指定。
- **evidence**: `research.md:83`「CLI `--action check [--repo <root>] [--format text|json]`」（无 default 说明）；`quickstart.md:56`「`--repo <root>`（缺省脚本树根）」；`data-model.md:146-157`（E-12 字段无 repo 缺省）、`209`/`211`（V-14/V-16 未提缺省）。cross-domain：`contracts/` C-36 可能已钉（不在本包读域，不作判定依据）。
- **recommendation**: 在 R-01/data-model（或 C-36）钉死缺省解析规则与取值，并让 quickstart 引用同一定义。

### a2-R2-F008 (carried over a2-F009) — 镜像写入命令 `--only` 选择器两种形态并存

- **id**: a2-R2-F008
- **severity**: LOW
- **category**: inconsistency
- **propagation_surface**: 计划 → 实现（镜像命令示例）
- **artifact**: `research.md:83`（R-01）；`plan.md:270,274,276,279`（Mirror Obligations Verify 列）
- **statement**: research R-01 写 `sync-mirrors.py --write --only scripts/python/skill-delegation-check.py`（文件路径形态），plan Mirror Obligations 写 `--write --only scripts`（对子名形态）；同一 `--only` 选择器出现两种语法，按其一执行可能失败。
- **evidence**: `research.md:83`「经 `sync-mirrors.py --write --only scripts/python/skill-delegation-check.py`」；`plan.md:274`「`--write --only scripts` → `--check --only scripts`」；`plan.md:270,276,279` 其余行用 `--only shared/templates/skills/external/skills/internal`。cross-domain：`--only` 语法 owner `scripts/python/sync-mirrors.py`（不在读域，不作判定依据）。
- **recommendation**: 统一为 `sync-mirrors.py` 实际支持的形态（对子名或路径前缀二者择一），并同步 R-01 与 plan 表。

### a2-R2-F009 (carried over a2-F010) — Inherited Blockers 声明 10 条抽取行但表编号至 11 行

- **id**: a2-R2-F009
- **severity**: LOW
- **category**: ambiguity
- **propagation_surface**: none
- **artifact**: `plan.md:507`（Extraction reading）；`plan.md:511-521`（行 1–11）
- **statement**: 抽取段称「合计 10 条抽取行，全部逐条处置如下」，表却编号至 11 行；第 11 行为零行读数元行，在 Source row / Carrier / Carrier slice 列填 `—`（不在 1–10 行的 `NNN:row` / `this-slice` 形态内），可能造成行数口径歧义或被行校验器判为非法值域。
- **evidence**: `plan.md:507`「合计 10 条抽取行」；`plan.md:511-520` 为 10 条 source row（`058:SC-001_status`…`122:deferred_tasks`）；`plan.md:521` 编号 11，Source row / Carrier / Carrier slice 均为 `—`。cross-domain：表形态与值域 owner `.specify/shared/workflow/acceptance-hardening.md` § Inherited Blockers（不在读域）。
- **recommendation**: 按 owner 形态把第 11 行改为表外注记，或补齐合法值域/去编号。

## Carried Dispositions（round 1 a2 全部 10 条）

| round 1 id | severity | status | disposition | 理由 / 复核证据 |
|------------|----------|--------|-------------|-----------------|
| a2-F001 | HIGH | fixed | fixed | repair-r1 已真正关闭：`plan.md:88`（XXVI）、`plan.md:92`（Re-check ⑤）、`data-model.md:192`（I-14）、`feature-ref.md:137`（§8）四处均改为指向 `requirements.md` SC-010「允许差异集」单一公式 owner（附 EAS 快照 `test-evidence/eas-snapshot-896b3f05d.txt`；注册载体由 EAS lifecycle-target 成员承载）；全读域检索「变更集/允许差异集」无互斥复制残留。 |
| a2-F002 | MEDIUM | open | deferred | `plan.md:125` 仍为「11 条噪声/误报」，其余四处为「9 条噪声/候选」；residue → `a2-R2-F001`。 |
| a2-F003 | MEDIUM | open | deferred | `research.md:119` 仍为「编辑 13 个共享根源文件」；residue → `a2-R2-F002`。 |
| a2-F004 | MEDIUM | open | deferred | `data-model.md:15/60/68/91` 类型域与 V-06/V-08/V-13 比较键未变；residue → `a2-R2-F003`。 |
| a2-F005 | LOW | open | deferred | `plan.md:168-169` 注释未改；residue → `a2-R2-F004`。 |
| a2-F006 | LOW | open | deferred | `plan.md:546`「10 行」与 feature-ref §3 11 行未改；residue → `a2-R2-F005`。 |
| a2-F007 | LOW | open | deferred | `plan.md:493` 未改，且 `plan.md:533` 同缺陷并存；residue → `a2-R2-F006`。 |
| a2-F008 | LOW | open | deferred | `research.md:83`/`quickstart.md:56`/`data-model.md:146-157` 缺省解析仍未指定；residue → `a2-R2-F007`。 |
| a2-F009 | LOW | open | deferred | `research.md:83` 与 `plan.md:274` `--only` 两形态并存；residue → `a2-R2-F008`。 |
| a2-F010 | LOW | open | deferred | `plan.md:507` 与表第 11 行（`plan.md:521`）形态未改；residue → `a2-R2-F009`。 |

- **carried counts**: fixed = 1 / deferred = 9 / rejected = 0。

## Residue Rows（round 1 开放 MEDIUM/LOW，round 2 全量复跑存在性复核）

| id | severity | status | disposition | 当前锚点 | 映射 round 2 finding |
|----|----------|--------|-------------|----------|----------------------|
| a2-F002 | MEDIUM | open | deferred | `plan.md:125` vs `plan.md:46,127` / `research.md:34,109` | a2-R2-F001 |
| a2-F003 | MEDIUM | open | deferred | `research.md:119` vs `plan.md:40` / `feature-ref.md:18-42` | a2-R2-F002 |
| a2-F004 | MEDIUM | open | deferred | `data-model.md:15,60,68,91,201,203,208` / `research.md:102` | a2-R2-F003 |
| a2-F005 | LOW | open | deferred | `plan.md:168-169` vs `plan.md:221-246` / `feature-ref.md:34-41` | a2-R2-F004 |
| a2-F006 | LOW | open | deferred | `plan.md:546` vs `feature-ref.md:50-62` | a2-R2-F005 |
| a2-F007 | LOW | open | deferred | `plan.md:493,533` vs `plan.md:46,152` / `quickstart.md:17` | a2-R2-F006 |
| a2-F008 | LOW | open | deferred | `research.md:83` / `data-model.md:146-157,209,211` / `quickstart.md:56` | a2-R2-F007 |
| a2-F009 | LOW | open | deferred | `research.md:83` vs `plan.md:270,274,276,279` | a2-R2-F008 |
| a2-F010 | LOW | open | deferred | `plan.md:507` vs `plan.md:511-521` | a2-R2-F009 |

- **residue count**: 9（MEDIUM 3 / LOW 6）；无 rejected。

## Round 2 全量复核读数（无新发现项的证据）

- **已修复 HIGH 复核（a2-F001）**：读域四 locus（`plan.md:88,92`、`data-model.md:192`、`feature-ref.md:137`）现均为 SC-010 单源指针，无第二种允许集公式；EAS 69 成员快照与注册载体（lifecycle-target）叙述一致。
- **Q-02 一致性**：CLI `--action check [--repo <root>] [--format text|json]`、退出码 0/1/2、fact 5 键（finding_labels / declaration_grammar / driver_loop_targets / execution_context_verbs / audit_exclusion_markers）、`contract.yaml` append-only 登记行在 plan（19-20,45）、research（83,89-96）、data-model（135-144,146-157,194-215）、quickstart（56-70）、feature-ref（21-23）五处一致。
- **Decision Tensions**：`plan.md:94-129` 位于 `## Constitution Check` 与 `## Project Structure` 之间；T-001…T-003 ID 唯一递增，decision / antithesis / binding_constraints(pole_a+pole_b) / discriminating_evidence / expected_sacrifice / revision_trigger 六字段齐全非空。
- **Constitution Check 与 Complexity Tracking**：`plan.md:61-88` 26 行（I…XXVI）= 25 Pass + 1 Partial（XIV）+ 0 Fail；`plan.md:90,92` 复述一致；`plan.md:527` Complexity Tracking 唯一行 XIV 与 T-002 自洽。
- **SC Acceptance Coverage**：`plan.md:554-565` 10 行（SC-001…SC-010）逐行给出验收场景、测试模块与条款引用，与 `feature-ref.md:107-116` §5 一致；FR→条款 `feature-ref.md:68-101` 34 行（FR-001…FR-034）齐备。
- **Expected Artifact Set / Mirror / Fact Impact Sweep**：EAS `plan.md:188-258` 69 成员 = 11 standard-spec-stage + 46 feature-delivery + 10 pinned-test（4 create + 6 modify）+ 2 lifecycle-target；`plan.md:268-280` Mirror Obligations 11 行（10 镜像 + 1 no-mirror）与 `feature-ref.md:50-62` 同表；FIS `affected` 6 个既有测试文件（F-7 文件 4 + F-8/F-9 去重后 2）与 pinned-test modify 6 行一致。F-006 计数措辞未改已列 residue。
- **overlap adjudication**：`feature-ref.md:129-137` §8 读数 `current_paths=23`、`overlaps=180`（147 same-path + 33 nested-path）与 §2 23 行（3 create + 20 modify）及 `plan.md:40` Scale/Scope 一致；「不主张第二交付面」与 plan Decision Tensions / SC-010 单源复核规则一致。
- **data-model ↔ contracts 对齐**：E-01…E-13 / I-01…I-14 / V-01…V-20 计数在 `data-model.md` 与 `plan.md:543,544` 一致；实体/规则引用的条款 id（C-13…C-41、C-50、C-53）落位在 feature-ref §4 映射内（contracts 正文 cross-domain，不作判定依据）。
- **quickstart**：S-1 已执行基线 7 条命令读数与 `research.md` M-02/M-09、`feature-ref.md:131` 及 plan Phase 1 摘要自洽；S-2…S-11 逐例含 Premises + Verification route (b) 且测试名/条款引用一致。
- **无第二套机制/存储/运行时**：E-10 / E-13 / I-04、plan Constraints 与 Summary 叙述一致（round 1 已关闭命题，不重复上报）。
- **零新发现声明**：round 2 对 A 重复 / B 歧义 / C 欠指定 / D 宪法 / E 覆盖 / F 不一致 / G 特性链接 / I Decision Tension 各 pass 在修复后文本上重扫；新增缺陷 0；全部活跃缺陷均为 round 1 carried-over open 项（9 条）。H 清单面不在本包读域（cross-domain）。
- **异常行**：未发现异常。
