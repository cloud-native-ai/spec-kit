# Research — 139-efficiency-retrospective（Efficiency Retrospective / 效率回顾）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**Date**: 2026-12-24
**方法**：只读实测（summary-first；单次脚本聚合读取，不整文件转储）；所有读数为本 worktree 的 dated 事实（plan 起点 HEAD `7a2c7bbcb211dad29bfd739c6ef84b62b6acfed4`，feature base `feae9889b6979aa201ec8d11babca171a2beb425`），**不是**逐机制「生效/未生效」判决——逐机制判定是 FR-005…FR-012 在 implement 阶段的交付物。完整读数另存 `test-evidence/plan-measurements.txt`；Fact Impact Sweep 原始命中另存 `test-evidence/fact-impact-sweep.txt`。

## Phase 0 — 实测发现（M-01…M-20）

### M-01 — git 基线与历史可达性

- 命令：`git rev-parse HEAD`、`git rev-parse feae9889b6979aa201ec8d11babca171a2beb425`、`git log --oneline | wc -l`、`git log --reverse --format='%ci' | head -1`、`git log -1 --format='%ci'`。
- 读数：`HEAD=7a2c7bbcb211dad29bfd739c6ef84b62b6acfed4`（clarify records checkpoint 02）；base 可解析；commits=4766；首提交 `2025-08-21 15:54:32 -0700`，末提交 `2026-12-24 23:40:19 +0800`。
- 结论：完整 git 历史（含被回顾 spec 的提交、diff、消息）可只读访问；FR-008 的「git 提交历史与 diff」证据源可达，无需额外网络或基础设施。plan 起点工作树唯一未跟踪项为新建的 `plan.md`（`scaffold` 之后）。

### M-02 — spec 语料可枚举性与健康检查

- 命令：`ls -d .specify/specs/[0-9]* | wc -l`；`ls -d .specify/archive/specs/[0-9]* | wc -l`；逐目录 `test -d` 与 `test -f requirements.md`。
- 读数：活跃 spec 目录 122（含 139 自身；既往活跃 121，与 requirements 基线一致）；归档 spec 目录 19；纳入基线 26（活跃 24 + 归档 2）目录全部存在且 `requirements.md` 存在（24/24 活跃 + 2/2 归档）。
- 结论：范围穷尽可复算（FR-002…FR-004、SC-001）；`test-evidence/scope-scan-2026-12-24.txt`（223 行，计数行 `in_scope_active=24 / in_scope_archive=2 / excluded_active=97 / excluded_archive=17`）可作为基线快照来源。

### M-03 — `.specify/exec-quant/` 记录格式与可得读数

- 命令：`ls .specify/exec-quant/records/*.json | wc -l`；对全部记录做一次 Python 聚合（`schema_version`、`unit_type`、`quality.*.provenance`）；读取最新记录 JSON 键；`wc -l` 旧聚合文件。
- 读数：`records/*.json` 891 个文件（全部 `schema_version=2`；`unit_type`：skill 385 / command 501 / custom-unit 5）；`scores/*.json` 2；`aggregated/` 23 目录；旧 `records.jsonl` 59 行、`scores.jsonl` 1 行（只读回退）；record 顶层键 `kind, schema_version, unit_id, unit_type, run_id, run_id_resolution, collected_at, agent, config, llm, quality, qualification, truncated`；`quality` 键 `elapsed_ms, tokens, errors, satisfaction, exit_code`；质量字段来源分布：`elapsed_ms:carried` 212 / `not_evaluated` 679，`tokens:not_evaluated` 887 / `carried` 4，`errors:value` 129 / `not_evaluated` 762，`satisfaction:not_evaluated` 891，`exit_code:not_evaluated` 891；时间跨度 `20261021T085946403145Z-15763fca.json` .. `20261224T153917812129Z-81be3d58.json`。
- 结论：量化存储可读且按条文件布局（一记录一文件）；token 与 satisfaction 绝大多数为 `not_evaluated`，elapsed 仅约 24% carried——回顾必须如实按缺口披露（FR-007、FR-008），不得把记录计数当作生效证据。**plan 阶段不据此下任何机制判决。**

### M-04 — `.specify/session/` 的 run-determination 格式

- 命令：`ls .specify/session/*.md | wc -l`；`ls .specify/session/*run-determination* | wc -l`；解析最新记录 JSON 块；对 965 条 run-determination 记录做一次 Python 聚合统计四轴 `verdict`。
- 读数：`session/*.md` 979；其中 run-determination 965；时间跨度 `20261009T032028Z-...` .. `20261224T153917Z-run-determination-speckit-clarify-r20261224t151500z-139a.md`；记录顶层键 `kind, schema_version, unit_id, unit_type, run_id, feature, feature_id, determined_at, settled_at, complexity, qualification, axes, provenance, change_point, passive_trigger`；四轴 `token_consumption, elapsed, artifact_correctness, satisfaction`，每轴含 `verdict, reason, signal, measurement, baseline, evidence_refs`；轴判定分布：`token_consumption:not_evaluated` 965；`elapsed:not_evaluated` 864 / `regressed` 69 / `improved` 32；`artifact_correctness:not_evaluated` 882 / `ok` 69 / `regressed` 14；`satisfaction:not_evaluated` 852 / `accepted` 110 / `rejected` 3；`qualification`: qualified 962 / partial 3。
- 结论：运行判定记录可读且含逐轴 verdict 与测量块；token 轴全为 `not_evaluated`，elapsed/artifact 有部分实测读数——回顾可用作运行证据源，但必须逐指针定位与 as-of，且缺口显式（FR-006…FR-008）。

### M-05 — `.specify/feedback/` 条目结构

- 命令：`ls .specify/feedback/*.md | wc -l`；`ls .specify/feedback/introspection/* | wc -l`；读取最新条目 frontmatter；`grep -h '^disposition:' .specify/feedback/*.md | sort | uniq -c`。
- 读数：`feedback/*.md` 1018；`introspection/` 21；条目 frontmatter 键含 `id, unit_id, unit_type, run_id, scope, probe, kind, slice, feature, feature_id, partial, created, summary`（部分含 `disposition, disposition_reason, introspection_ref`）；`disposition` 计数 `processed` 703、`ignored` 156（其余条目无该字段）。最新条目 `20261224T153925Z-speckit-clarify.md`（unit_id `/speckit.clarify`，run_id `r20261224T151500Z-139a`）。
- 结论：反馈存储按条文件（一文一件）可读；可用作机制 friction / 使用侧证据源（FR-008）；不构成效率生效的充分证据，须与运行记录交叉。

### M-06 — `.specify/retention/` 与 `.specify/evidence/`

- 命令：`ls .specify/retention/closeout/* | wc -l`；`ls .specify/retention/plans/* | wc -l`；`find .specify/evidence -type f | wc -l`。
- 读数：closeout receipts 329（每 run 一份 receipt，含 run id、covered records、commit hash）；plans 1；`.specify/evidence` 161 文件。
- 结论：收口/留存记录可读，可定位每次运行产出的记录集合与提交哈希（FR-008）。

### M-07 — 各 spec `test-evidence/` 与证据可得性差异

- 命令：`ls -d .specify/specs/*/test-evidence | wc -l`；对 26 个纳入项逐目录 `test -d test-evidence`。
- 读数：全仓 74 个 spec 有 `test-evidence/`；纳入 24 个活跃 spec 中 16 个有、8 个无（`035-token-efficiency`、`044-reduce-confirmation-flows`、`055-conflict-free-stores`、`058-sdd-loop-driver`、`059-exec-quant-recording`、`061-subagent-cli-config`、`064-subagent-concurrency`、`065-loop-interruption-recovery`）；归档 2 项中 `066-loop-state-awareness-a` 有、`069b-isomorphism-migration-metrics` 无；样本目录递归文件计数：093=117、136=150、138=224（136 顶层 `ls` 141 条目含 1 子目录；统一以递归文件计数为准）。
- 结论：证据可得性并不均匀，8+1 个纳入 spec 无 test-evidence——其逐机制记录很可能落 `not_evaluated` + 缺口，或依赖 git/运行记录等其他证据源；这是 FR-007/FR-008 预期内的缺口，不是缺陷，更不得以估计填补。

### M-08 — 具名 owner 文档/引擎静态存在性（pre-scan 复核）

- 命令：`wc -l` 逐个具名文件。
- 读数：`shared/guidelines/token-efficiency.md` 54 行；`shared/definitions/subagent-definitions.md` 226；`shared/declarations/facts/concurrency-class.yaml` 58；`serial-reason.yaml` 62；`effective-concurrency.yaml` 35；`scripts/python/concurrency-check.py` 1575；`.specify/skills/sdd-loop-driver/references/efficiency-model.md` 421；`stage-prompts.md` 502；`scripts/python/context-audit.py` 724；`scripts/python/measure.py` 530；`scripts/python/exec-quant.py` 1540；`scripts/python/run-determination.py` 1830。
- 结论：requirements 现状锚点列出的九个具名 owner 文档/引擎在位（与 `test-evidence/pre-scan-clue-2026-12-24.txt` R1 一致），另核实三个运行/测量声明/引擎补充（`serial-reason.yaml` 62、`effective-concurrency.yaml` 35、`run-determination.py` 1830），合计 12 个文件。**存在 ≠ 生效**（FR-007）：本读数只证明证据/机制载体存在，不构成任何判决。

### M-09 — 机制接线点静态读数（dated，非判决）

- 命令：`grep -rl 'concurrency-check.py' templates/ skills/ scripts/`（排除脚本自身）；同样对 `context-audit.py`、`measure.py`、`run-determination.py`、`exec-quant.py`。
- 读数：`concurrency-check.py` 仅 1 个非脚本框架文件引用 `skills/internal/run-agent/SKILL.md`（其运行时镜像 `.specify/skills/internal/run-agent/SKILL.md` 存在）；`context-audit.py` 仅 `templates/instructions-template.md`（指针）；`measure.py` 入口 `templates/commands/measure.md`；`run-determination.py` 在 templates/skills 树 88 个文件被引用；`exec-quant.py` 89 个文件。
- 结论：接线面可直接用 grep / 代码读取复算（FR-008）；这些读数按 FR-007 只能是 landing/wiring 证据或静态反证来源，不能充当「实际生效」的正向运行证据。

### M-10 — 测试运行器默认开关与测试预算纪律

- 命令：读取 `scripts/bash/run-tests.sh` 头部注释与关键行；`grep -n 'default is process parallelism\|fast.*default\|--full\|--serial' scripts/bash/run-tests.sh`。
- 读数：第 9 行声明默认进程并行 `-n <effective> --dist load`；第 14 行 `--serial` 三种合法串行情形；第 20–21 行两档 tier：`fast` 默认排除 `slow`、`full`（`--full`）跑全部；第 52–56 行脚本接口 usage/effects/codes；第 92–95 行 `--serial/--full/--workers` 解析；第 343 行 tier 解析（`tier=caller` 等）。
- 结论：测试默认并行与 fast tier 是代码所有者（最终权威在脚本）；回顾可用静态读取 + 运行证据核实其是否被实际使用（FR-005、FR-008）。

### M-11 — sdd-loop-driver 的 efficiency-model 与 stage-prompts

- 命令：`grep -n '^## ' .specify/skills/sdd-loop-driver/references/efficiency-model.md`；`sed -n '45,49p' .specify/skills/sdd-loop-driver/references/stage-prompts.md`。
- 读数：`efficiency-model.md` 421 行、7 个 `##` 节（1 快车道、2 两槽位测试预算、3 Plan 只小修约束、4 进度可见与驱动解耦、5 大特性拆分门、6 确定性预检、7 跨特性重叠预检）；`stage-prompts.md` 第 45–49 行 4 条批处理纪律 + 1 条 token-efficiency 指针。
- 结论：机制文档在位、章节数可复算；实效判定留给执行期（FR-006）。

### M-12 — 历史线索（138 状态脊第 380 行）与主仓只读计数

- 命令：`sed -n '380p' /storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md`；`ls /storage/project/cloud-native-ai/spec-kit/.specify/state/*.md | wc -l`；`grep -l 'fast-lane=opt-in'`；`grep -lE 'requested24|agent_concurrency_requested|requested=24'`。
- 读数：第 380 行含字面「效率专题结论（历史效率手段多未接线/默认未启/无测量，建议做效率维修/流程再审视）」；主仓状态脊 249 个；含 `fast-lane=opt-in` 10 个；含 `requested24`/`agent_concurrency_requested`/`requested=24` 30 个（与 pre-scan R6 一致）。
- 结论：该句是历史运行记录（待复核假设），不是已证实结论；FR-010 要求独立复核并逐子主张给指针（`retrospective/clue-reverification-2026-12-24.json`）。主仓状态脊为 brief 授权的只读路径，不写入。

### M-13 — 镜像基线与既有 `scripts/python/` 引擎放置先例

- 命令：`python3 .specify/scripts/python/sync-mirrors.py --check`；查看 `scripts/python/` 下 validator/engine 命名与 `script_interface_cli.py`。
- 读数：同步检查 rc 0（`templates/` 22、`skills/external/` 540、`skills/internal/` 163、`agents/` 20、`scripts/` 147、`shared/` 153 文件逐字节一致；6 条 projection ok）；确定性校验器在 `scripts/python/`（`validate-requirements.py`、`validate-tasks.py`、`validate-decision-tensions.py`、`closure-acceptance-check.py`、`concurrency-check.py` 等），`script_interface_cli.py` 提供 `guard_argv` / `configure_parser`；`scripts → .specify/scripts` 是 strict 镜像对。
- 结论：闭合检查脚本放 `scripts/python/retrospective-closure-check.py` 并镜像到 `.specify/scripts/python/`（C-27）；新增一个脚本使 scripts pair 147→148，测试树无文件数 pin（Fact Impact Sweep F-6 零命中）。

### M-14 — 目录治理与 framework-map 注册面（含既有 pin）

- 命令：读取 `shared/definitions/framework-map.md` 行 63–64 与 `shared/guidelines/directory-governance.md` §2–§3；`grep -c '^|' shared/definitions/framework-map.md`；读取 `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows`。
- 读数：framework-map 75 行、三列表格；Feature specs 行（行 63）与 Analyze report carrier 行（行 64）是目录种类注册先例；directory-governance §3 要求「新目录种类在创建同趟登记到区域目录图」；`test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` 以 135 feature-base 为基线断言 framework-map `len(lines) == len(baseline_lines) + 4`、`len(extra_lines) == 4`、`allowed_extra_tokens=(OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL)`（126 曾按同一先例把 +3 调为 +4 并追加允许 token）。另有 52 行/17 文件触及 `framework-map.md` 的测试为「特定行存在 / 镜像一致 / 动态解析」型，不钉总行数。
- 结论：A/B/C 三个新 spec 子目录（`retrospective/`、`verdict/`、`disposition/`）属「既有树下的新目录种类」，必须在同趟登记到 `shared/definitions/framework-map.md`（client-neutral 行，不含 `Feature \d{3}` 与 `.specify/specs/\d{3}-` 字面），并同步更新 135 的那一个 pinned test（+5 与允许 token）——这是本特性唯一既有 pinned test 重钉（T-001、C-38/feature-ref §6）。镜像 `shared/ → .specify/shared/` 同步（M-13）。

### M-15 — requirements 阶段产物与门读数基线

- 命令：读取 `test-evidence/{requirements-validator.txt,flow-class-lookup.txt,pre-analyze.txt,decomposition-plan.txt,overlap.txt,requirements.jsonl,scope-scan-2026-12-24.txt}`；`wc -l requirements.md`。
- 读数：`requirements.md` 443 行（validator 扫描计数；`wc -l` 为 442 因末行无换行）/ 33 definition rows / 0 shared strings；`validate-requirements.py` status ok 0 error / 0 warning；`flow-class-check --action lookup` → execution / - / source=declaration；`pre-analyze --stage requirements` pass（0 error / 0 advisory，fr=22 sc=11）；`decomposition-check --mode plan` proceed（fr=22）；`overlap` clear（current_paths=0）；E3 requirements.jsonl `not-run-docs-only`（stage_base `feae9889b...`）；scope-scan 140 候选 → 26 纳入。
- 结论：requirements 基线健康；plan 可据此填充模板并按同一组门复跑。

### M-16 — 状态载体现状

- 命令：`grep -n '^| 139 ' .specify/features.md`；`cat .specify/features/139-efficiency-retrospective.md`。
- 读数：features.md 139 行 `Status: Draft`，`**Total Features**: 133`（133 数据行）；详情 `**Status**: Draft`，含 `## Status Tracking` 一条 requirements 记录；无 `## Planned Delivery` 节（需 plan 阶段按模板补两条指针行）。
- 结论：plan 阶段两载体同趟 `Draft → Planned`、`Total Features` 保持 133、`Last Updated` 同趟更新（FR-020、C-35），不改其他行状态。

### M-17 — scripts/python 脚本接口契约与扫描面

- 命令：读取 `scripts/python/closure-acceptance-check.py` 尾部与 `validate-decision-tensions.py` 的 `guard_argv` 用法；`grep -rn '147 files|scripts/ ==|retrospective-closure' tests/`。
- 读数：既有 Python 校验器通过 `from script_interface_cli import configure_parser, guard_argv` 支持 `-h/--help`、`--version`、未声明选项 exit 2；无测试 tree pin 脚本总数（零命中）。
- 结论：新脚本按同一模板声明 `--spec-dir/--repo/--json/--json-out`，exit 0/1/2，只读（唯一写 `--json-out`），`--help/--version` 零副作用（C-27、C-28）。

### M-18 — 回顾并发承载 owner 与只读边界

- 命令：读取 `shared/declarations/facts/{concurrency-class.yaml,serial-reason.yaml,effective-concurrency.yaml}`、`shared/definitions/subagent-definitions.md` § The Concurrency Obligation 指引。
- 读数：`commands`/`skills` 属 `concurrent-by-default`（obligation `must-concurrent`，unit_form `work-package`）；串行原因码封闭集含 `single-unit`（factual）、`write-conflict`、`budget-reserve` 等；生效并发度计算为 `max-interval-overlap`，字段 `requested/effective/effective_reason`，`effective` 可为字面 `not_evaluated`，三字段同行记录。
- 结论：回顾执行期（implement）必须默认并发（≥2 只读复核单元当范围跨 ≥2 维度或 spec），写面互斥，按稳定键归并；并发读数/串行原因码只按指针复用既有 owner，不另立度量（FR-016、C-31…C-33）。

### M-19 — 证据源路由与 `not_evaluated` 缺口语义

- 命令：读取 `requirements.md` § 判定细则 → § 证据指针与缺口、§ 判定边界与合法配对；对照 M-03/M-04/M-07 的分布读数。
- 读数：证据指针统一四元组 `{source, locator, reading, as_of}`；`gap_reason` 闭集 `{no-record, store-unreachable, record-incomplete, not-recomputable}`；正向 verdict（`effective`/`partially_effective`）须运行证据指针；`not_effective` 的 `unwired`/`wired-not-activated` 允许静态反证；`not_evaluated` 必填 gap 三项。
- 结论：执行期大量机制可能落在 `not_evaluated`（M-03 token/satisfaction 几乎全是 not_evaluated、M-07 若干 spec 无 test-evidence）——这是设计预期；执行时按缺口披露并原样携带到 B/C，不做估算（C-08…C-10）。

### M-20 — 未能证实事项与对待方式

| 未证实事项 | 为什么不能在此证实 | 对待方式 |
|---|---|---|
| 26 个纳入 spec 的逐机制 `verdict` / `mismatch_kind` / `repairability` | 属于 implement 阶段回顾执行（FR-005…FR-012）；plan 阶段不得预判（requirements Q-01） | plan 只固定记录 schema、指针规则、闭合检查与分流谓词；执行期逐条取证 |
| 分流分支最终命中哪支 | 依赖全部机制记录的 verdict/repairability（Q-01） | `routing.json` 由执行期按谓词机械推导；三分支交付物路径与 not-triggered 占位均已固定 |
| `retrospective-closure-check.py` 的真实行为 | 新脚本属 implement 交付（plan EAS feature-delivery）；plan 阶段不写实现代码 | 契约 C-27…C-30 + 新守卫 `tests/contract/test_retrospective_closure_contract.py` 钉住；quickstart S-2…S-8 route (b) 逐例声明前提 |
| `.specify/exec-quant` 的 token/satisfaction 读数 | 记录自身即 `not_evaluated`（M-03） | 如实记缺口，不推断；可按 `gap_reason=no-record` / `record-incomplete` 记录 |
| 主仓脏文件状态下的 master ref 一致性 | 主仓为隔离项（只读状态脊仅按 brief 授权引用） | 不写入、不依赖主仓工作树；证据以本 worktree 与只读 spine 引用为准 |
| 计数随执行漂移（exec-quant/session/feedback 条数、plan 自身记录） | 记录型存储持续增长 | 所有读数标注捕获日期与 `plan-measurements.txt`；后续重读以新 dated 读数替换，不改写本记录 |

## 设计裁决（R-01…R-16）

- **R-01 — 三段落盘目录**：A=`retrospective/`、B=`verdict/`、C=`disposition/`（均在 `.specify/specs/139-efficiency-retrospective/` 下，kebab-case、path-is-semantic）。理由：FR-015 的 A/B/C 三段与门序需在磁盘上可机械区分；`retrospective/records/` 与 `disposition/repair-requirements/` 下再分一元一件目录。新目录种类按目录治理在 `shared/definitions/framework-map.md` 登记（M-14）。
- **R-02 — 一元一件与文件名派生**：机制记录 `<spec-dir-name>__<mechanism-id>.json`（`key.replace('#','__')`），维修需求 `<spec-dir-name>__<mechanism-id>.md`（同派生规则）；稳定键 `key` 保持权威 `<spec-dir-name>#<mechanism-id>` 存于文件内；`<mechanism-id>` = `M-<两位以上数字>` 按来源 spec 宣称文档顺序分配。理由：FR-005 要求文件名由稳定键派生且跨重跑稳定；`#` 不进入文件名避免 URL fragment / shell 歧义；`__` 在 kebab-case 名称中不会原生出现。
- **R-03 — 机制记录格式**：JSON 对象（stdlib `json` 可解析、无 YAML 依赖）。字段：`key, source_spec, mechanism_id, dimension[], criterion, claim{summary,pointer}, landed{status,summary,pointer}, runtime_evidence{status,summary,pointer}, verdict, mismatch_kind, repairability, repair_reason, claim_pointer, counter_pointer, gap, lineage, as_of`。`claim_pointer`/`counter_pointer` 在 `mismatch_kind != none` 时必填成对；`repair_reason` 在 `non_repairable` 时必填；`gap` 仅在 `not_evaluated` 时必填非空，其余为 null；`runtime_evidence` 用显式 `{"status":"pointer"|"gap"|"not-applicable", ...}` 表达，缺省不得省略字段。数据模型见 `data-model.md` E-02/E-03/E-04/E-05。
- **R-04 — 证据指针四元组与源判定**：指针 `{source, locator, reading, as_of}`；`source` 为仓内相对路径或可复算命令（`git ...` / `python3 ...`）或 brief 授权的只读状态脊绝对路径；`as_of` 为 `YYYY-MM-DD`。正向运行证据指针的 `source` 限于运行证据根（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、`.specify/specs/<key>/test-evidence/`、`.specify/archive/specs/<key>/test-evidence/`、授权主仓状态脊路径）或运行时读数可复算命令（`git `/`python3 ` 前缀且命令文本以路径 token 引用至少一个上述运行存储根或授权状态脊路径）；仅读取代码/模板/配置/spec 宣称路径的静态读命令（如 `git show HEAD:templates/...`、读取 `requirements.md`/源码的 `python3 -c`）MUST NOT 落入正向运行证据根，只可作静态反证或定位指针；静态反证（未接线/默认关闭/未被调用）可指代码/模板/配置/调用图路径，但不得用于正向 verdict。闭合脚本按前缀＋命令文本中运行存储根路径 token 机械判定（C-08、E-03、I-09、V-11）。
- **R-05 — 缺口清单与传递**：`retrospective/evidence-gaps.json` 为 `{schema, as_of, gaps:[{key, gap_reason, gap_location, unblock}]}`，按 `key` 升序；必须与全部 `not_evaluated` 记录的 `gap` 字段集合精确相等（无漏、无多）；`routing.json` 的 `F_not_evaluated`/`gap_count` 与 `delivery-index.md` 的缺口披露必须与其一致（C-10、C-16、C-24）。
- **R-06 — 历史线索复核记录**：`retrospective/clue-reverification-2026-12-24.json` 为 `{schema, as_of, clue_pointer, outcome, subclaims[]}`；`outcome` 取 requirements 闭集四值；`subclaims` 必须恰含四个固定 id：`unwired`、`default-off`、`no-measurement`、`repair-or-reexamine-suggestion`，每条含 `claim`、`finding`（`supported|refuted|not_evaluated`）与 `conclusion_pointer`（四元组，独立实测指针）；不得把线索原件当 `conclusion_pointer`（C-12）。
- **R-07 — 分流记录**：`verdict/routing.json` 为 `{schema, as_of, disposition, F, F_rep, F_non, F_not_evaluated, gap_count, rules, input{record_count, keys_sha256, in_scope_specs}, branch_order, branches{repair, re-examine}}`；`F/F_rep/F_non/F_not_evaluated` 为升序键数组；`input.keys_sha256` = 排序键以 `\n` 连接后的 SHA-256（末尾换行与否由契约钉死：`"\n".join(sorted(keys))` 无末尾换行）；`branches` 每支 `{status: triggered|not-triggered, reason}`；`branch_order` 为 `["repair","re-examine"]`、`["repair"]` 或 `["re-examine"]`。闭合脚本从记录全集复算并与记录比对（C-15、C-16）。
- **R-08 — 未触发占位与交付形态**：`disposition/repair-requirements/index.md` 恒存在（`status: triggered|not-triggered`；未触发时 `reason:` 非空、目录无其他条目；触发时表格列出每个 `F_rep` key → 派生文件名，每个 `F_rep` key 恰一 `.md` 文件，标签 `source_spec/claim_pointer/failure_evidence/target_behavior/acceptance_criteria/affected_surfaces/handoff` 必填且非空）；`disposition/reexamination-report-2026-12-24.md` 恒存在（未触发为占位 `**status**: not-triggered` + `**reason**:`；触发时 `**status**: triggered` + `**feasibility**:` ∈ 四值闭集 + 4 个固定节标题 + `## 断言—证据映射` 表，每行 `evidence` 非空且 `status ∈ {supported, not_evaluated}`，`viable-with-conditions` 时 `**conditions**:` 必填非空）；`disposition/delivery-index.md` 的固定表恰有 A/B/C 三行且路径可解析（C-17…C-24）。
- **R-09 — 闭合检查脚本**：`scripts/python/retrospective-closure-check.py`（+ `.specify/scripts/python/` 镜像）。CLI：`--spec-dir <dir>`（必填）、`--repo <root>`（默认脚本所在检出根）、`--json`、`--json-out <file>`（唯一写）；`-h/--help`、`--version`、未声明选项 exit 2；退出码 0 pass / 1 findings / 2 input error；JSON envelope `{action:"check", decision, findings[], measured{}, checked_at}`。**闭合取值域从 `<spec-dir>/requirements.md` 的唯一 owner 段落运行时解析**（表格行与定义段落，见 C-30），脚本不携带第二份闭集常量；解析失败 exit 2，不静默默认（C-27…C-30）。检查项闭集见 C-29 与 data-model V-01…V-20。
- **R-10 — 并发记录**：`retrospective/concurrency-record.json` 为 `{schema, as_of, split_key, units[], merge{order_independent, duplicate_keys, unique_keys, conflicts[]}, stage_reading{requested, effective, effective_reason, serial_reason}}`；每 unit `{unit_id, dimensions[], specs[], ownership, write_surface, requested, effective, effective_reason, serial_reason}`；`split_key ∈ {dimension, spec-slice}`；范围跨 ≥2 维度或 spec 时 `len(units) ≥ 2`；`write_surface` 为 `read-only-return` 或互不重叠的按条路径/前缀；`merge.order_independent=true`、`duplicate_keys=0`、`unique_keys=record_count`；冲突 `resolution ∈ {rule-1, rule-2, rule-3, escalated-fast-fail}` 且 `evidence_pointers` 非空；读数三字段必填，`effective` 为整数或字面 `not_evaluated`；串行回退（`effective < 2` 且 `requested > 1` 或 `effective=not_evaluated` 时若串行）`serial_reason` 必填，取值以 `serial-reason.yaml` 为 owner（C-31…C-33）。
- **R-11 — 范围决策表格式**：`retrospective/scope-decision-2026-12-24.md` 含 `**Baseline counts**: candidates=140 active=121 archive=19 in=26 in_active=24 in_archive=2 out=114` 元数据行与固定列表格 `| spec_dir | location | decision | criterion | dimension | rationale |`；`location ∈ {active, archive}`；`decision ∈ {IN, OUT}`；`criterion`、`dimension` 取值来自 requirements owner（维度可多个、逗号分隔；OUT 记 `-`）；每行 `rationale` 非空；闭合脚本按元数据行校验计数、目录存在性与闭集取值，并推导 IN 集合供「每个 IN spec ≥1 record、无 OUT spec record」检查（C-01…C-03）。
- **R-12 — 范围与取值单一 owner**：闭集（criteria、D1–D8、verdict、mismatch_kind、repairability、repair 理由码、disposition、clue_outcome、gap_reason、feasibility、合法配对表）的唯一 owner 是 `requirements.md` § 回顾范围与分类体系 / § 分类取值与谓词 / § 判定细则。plan/contracts/data-model 只按路径引用不复制表；脚本运行时解析 owner；`data-model.md` 只定义结构、不变量与校验规则。
- **R-13 — 布局登记与唯一既有测试重钉**：`shared/definitions/framework-map.md` 增一行 `Efficiency retrospective carrier`（三列、client-neutral：使用 `.specify/specs/<ID>-<slug>/{retrospective,verdict,disposition}/`，不含编号）并同步镜像；`tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` 按 126 先例重钉（`+4`→`+5`、`extra_lines == 4`→`5`、`allowed_extra_tokens` 增补新行唯一 token）并在新守卫里覆盖该行中性/形态（C-38、feature-ref §6）。
- **R-14 — 门禁与 E3**：plan 阶段 docs-only，`test-evidence/plan.jsonl` 记 `not-run-docs-only` 六字段（stage_base=`7a2c7bbcb211dad29bfd739c6ef84b62b6acfed4`）；确定性门全跑并落 `test-evidence/plan-gates.txt`：`validate-requirements.py`、`clause_extract.py`（连续 C 编号）、`validate-decision-tensions.py`、`pre-analyze-check.py --stage plan`、`overlap-check.py --json-out`、`flow-class-check.py --action lookup`、`sync-mirrors.py --check`；不运行测试套件、严禁 `--full`（C-34…C-37）。
- **R-15 — 事实影响**：Fact Impact Sweep 10 个事实类——测试树 9 类（F-1…F-9，token/count/wording/structural）中 5 类零命中、其余仅 coincidental；唯一 affected 为 `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows`（F-7）；新守卫 `tests/contract/test_retrospective_closure_contract.py` 为 create（pinned-test）。全仓非测试交付面 1 类（F-10，见 plan § Fact Impact Sweep 与 `test-evidence/fullrepo-scan.txt`）对 dated 只读面判 diff=0。原始测试命中落 `test-evidence/fact-impact-sweep.txt`。
- **R-16 — 假设与未证实披露**：M-20 表逐条列明未证实处与对待方式；plan 的 Execution Premises 记录 EP-001…EP-006 的复核状态（EP-005 在 plan 阶段仍 `unverified`，由 implement 首次运行闭合脚本时转 verified）；不虚构任何 runtime 数值。
