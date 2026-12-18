# Implementation Plan: 133-loop-state-recovery — Loop-State Recovery（补齐 Feature 065 的 065b/065c 剩余切片）

**Branch**: `133-loop-state-recovery` | **Date**: 2026-12-18 | **Spec**: `.specify/specs/133-loop-state-recovery/requirements.md`
**Requirement → Feature**: `133-loop-state-recovery` → Feature 065 SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）
**Input**: Specification from `.specify/specs/133-loop-state-recovery/requirements.md`（20 FR / 10 SC / 16 assumptions / 7 RS / 6 EP；Clarifications 5 条已写回），`.specify/constitution.md` v1.23.0，本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → 门禁 → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把委托原文（`requirements.md` `**Input**` 逐字承载）收敛为可判定、可复算的 065b/065c 剩余切片设计：

- **065b — `check-spine` 只读校验器（C-01…C-16）**：`loop-state.py --action check-spine` 严格校验状态脊 fenced 机读段——恰一对 `<!-- loop-state:begin -->` / `<!-- loop-state:end -->`（缺/重 → `machine-segment-missing`，end 先于 begin → `malformed-fence` 且不崩溃）、唯一且 `spine_` 前缀键（重复键 / 裸 `state:` / 非 `spine_` 键 / 空值各自违规码）、`spine_schema: v1`、封闭状态集与逐状态必填字段、字段类型/枚举、salvage 三字段一致性、状态/判定一致性；23 码封闭违规表沿用 ah 089 词表不改名；`--repo` 可读时校验 `spine_branch` 与 `spine_stage_base_commit`；信封 `schema_version=1`（`action=check-spine`、`applied=false`、`result=pass|failed`、`steps=[]`、`reason=valid|spine-invalid`、`violations[]`、`spine_path`），退出码 `0/1/2`，`--out` 复用 realpath 边界；快照读取适配 `spine_` 前缀剥离 + 无前缀回退；legacy 脊在 check-spine 拒绝而在 snapshot 降级求值。
- **065b — 两类中断形态与生命周期（C-49…C-57）**：`heartbeat-stalled`（I4 警告：pid 存在 + 心跳超过解析后的 `heartbeat-max-age` + 无退出记录；保持 `RUNNING`，不改写动作阶梯）；`lifecycle-spine-violation`（I7：`spine_state=running` 且无存活进程/新鲜心跳/新鲜 watchbeat 且（无终态证据或 `last_verdict` 与 running 矛盾）；任一存活证据存在即不报）；`interruptions[]` 按 I1–I8 固定序全部列出；动作阶梯在 `watch` 之后、DONE/`verify` 之前插入 `lifecycle-spine-violation ⇒ stop`；驱动者生命周期规则（同回合派发+监听、结束前写 `stalled`/`reentry-required`、watchbeat 写入义务、`check-spine` 两个调用点）写入 `SKILL.md` Hard Requirements 并指向 owner reference `references/state-awareness.md`。
- **065c — `recover` 恢复程序（C-17…C-48）**：默认 dry-run 零写零锁、`--apply` 才落盘；复用快照裁决的封闭动作集 `none/watch/verify/resume/retry/stop` 与结果封闭集 `dry-run|applied|already-applied|locked|refused|failed`；恢复专用旗标 `--apply`/`--salvage`/`--evidence`/`--window`/`--lock-wait`（缺省 `2.0`）/`--break-lock` 的合法性与退出码矩阵；无真实 run 身份拒绝；`resume` 只按显式路径提交阶段归属文件（`docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)`）、拒绝越界/未合并/冲突且不部分提交、implement 代码/测试永不自动提交（未提交改写 `retry`）；salvage 显式门（`--salvage --evidence` 至少一个可定位，`--apply` 先写 `spine_salvage*` 再提交）；`retry` 将旧 `status/pid/heartbeat/hook/watchbeat` 原子移入 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`（唯一目录、删除数 0、全成功才递增 attempt 与写 `retrying`、部分失败 `failed` + `moved[]`/`remaining[]`）；`stop` 先写 `stalled` 脊再生成唯一 `handoff-<line>-<epoch>.md`（四要素 + watcher 快照字段 + `process_action=none`，不 kill/删/移 worktree/push，活进程 `TIMEOUT` 记 `requires_explicit_decision=true`）；`watch --apply` 只刷新 `watchbeat`（`event=watch-return`，窗口取 `--window` 或快照 `thresholds.window`，未知 `refused(window-unknown)`）；`verify`/`none` 带 `--apply` 零写零锁；恢复记录 `spine_recovery_*` 先写 `pending` 再动、完成回填 `applied`、失败留 `failed` 与失败步骤；状态脊原子写（临时文件 + fsync + `os.replace`，散文逐字节保留）；同线锁 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL` + holder，有界等待，`--break-lock` 移入 `attempts/lock-<epoch>-<line>/` 不 unlink，持锁重估动作漂移 `refused(action-changed)`）；`stale-unisolated` 阶梯行补齐 065a 推迟义务。
- **兼容、双身份与守卫（C-58…C-70）**：`schema_version=1` 仅追加字段；`watch-target.sh`/`line-registry.py`/`watch-model.md`/阶段命令零改动；框架源先行、`.specify/skills/sdd-loop-driver/` 由 `sync-mirrors.py --write --only ...` 再生成并 `--check` 零新增漂移；`test_not_implemented_action_refusal_envelope` 唯一更新为新行为断言并披露；四个新测试模块（unit/contract×2/integration）经唯一入口 `scripts/bash/run-tests.sh` 运行并执行三项变异演练；不新增引擎/存储/服务/依赖/命令。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `requirements.md` `**Input**` 原文出现序）：

- `source_span`: `requirements **Input** 第 1 条委托原文（逐字原文见 requirements **Input**；对账原文）` · `kind`: `carried` · `target_span`: `Summary 全文与 contracts/ 全 70 条款（以 065b/065c 缺口收敛为可判定设计）`
- `source_span`: `requirements **Input** 第 2 条 follow-up 原文（G11 loop-state recovery 优先级选择）` · `kind`: `carried` · `target_span`: `Summary 065b/065c 范围与 feature-ref.md §1–§2`

## Technical Context

**Language/Version**: Python `>=3.8` 标准库 only（`skills/external/sdd-loop-driver/scripts/loop-state.py` 单文件扩展；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）；Markdown（owner reference、SKILL.md、docs 页、规格产物）。
**Primary Dependencies**: 零新增——复用 Git CLI（实测 `git version 2.43.5`）、`scripts/bash/run-tests.sh`（唯一测试入口）、`scripts/python/sync-mirrors.py`（镜像生成与核对）、消费 `watch-target.sh --help` 的 `Defaults:`（阈值 owner）；不调用网络/模型/外部服务。
**Storage**: 文件系统——状态目录（状态脊机读段、四件套、watchbeat、`attempts/` 隔离目录、`recover-<line>.lock`、`handoff-<line>-<epoch>.md`）与本地 git 工作树；无数据库、无新存储。
**Testing**: 唯一入口 `bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`，缺省 xdist 形态 `-n <effective> --dist load`，测试路径与参数原样转交）；本阶段为文档型阶段：`targeted-set-v1` 在 stage_base=`6cb3dfad0` 上无执行面变更，E3 行记 `status=not-run-docs-only`（六项缩减字段，`test-evidence/plan.jsonl`）；只跑确定性门与只读测量。
**Target Platform**: POSIX（macOS/Linux，与 runner 同一执行身份）；单次进程 CLI、无 GUI、无网络。
**Project Type**: 框架技能内的单文件引擎扩展（`sdd-loop-driver`）+ owner reference/技能手册/docs 页 + pytest 守卫；不新增顶层目录。
**Performance Goals**: 无运行时 SLA；单次 `recover` ≤ 两次快照求值（取锁前后各一次）+ 有界锁等待（缺省 2.0s）+ 本地 git 调用；无轮询、无 daemon。
**Constraints**: `schema_version=1` 仅追加字段；不自动 push/merge/删分支/改远端历史；不 kill 进程、不删证据/log/worktree、不自动清理 stale lock；只写文档化表面（状态脊机读段、`attempts/`、锁、handoff、watchbeat、显式 `--out`、resume 的本地提交）；既有 065a 语义/阈值 owner/Registry/阶段命令零改动；镜像由生成器产出并零新增漂移；客户端中性文档约束（shipped roots 不出现 `Feature 065`/框架 spec 路径）。
**Scale/Scope**: 1 个引擎文件（3262 行基线）+ 3 个 owner 文档编辑点（`state-awareness.md`/`SKILL.md`/`stage-prompts.md` 指针）+ 1 个 docs 页 + 4 个 `.specify/` 镜像；4 个新测试模块 + 1 个既有测试模块单点更新；plan 设计 bundle：4 份契约（70 条款 C-01…C-70）+ data-model（12 实体 / 13 不变量 / 20 校验规则）+ quickstart（S-1 已执行 + S-2…S-10 计划）+ feature-ref + research；生命周期载体 2 个（Feature 065 详情 + 索引行 065）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 需求已裁决为准**：Clarifications Q-01…Q-05 与 requirements 20 FR / 10 SC 是权威；plan 只细化落点与契约，不改 FR/SC 语义。
- **PA2 — `recover` 复用快照求值**：以本脚本 `--action snapshot` 子进程求值（research R-02）；持锁后重估同一路径。
- **PA3 — 前缀读取适配**：快照读 `spine_` 前缀剥离 + 无前缀回退；`recover` 只写前缀键（research R-05）。
- **PA4 — 与 ah 089/090 的差异已按 A-02 裁决**：malformed fence 不崩溃、lifecycle 不排除 `pid_dead`、先写 `pending`、window 取 watcher 值、implement 以 git status 检测代码未提交（research M-07）。
- **PA5 — 违规码词表封闭 23 码**：沿用 ah 089 既有拼写（clarify Q-02 / C-12）。
- **PA6 — `test_not_implemented_action_refusal_envelope` 单点更新**：唯一既有断言更新面，测试函数名保留作替换追踪；其它既有断言零削弱（C-61，Fact Impact Sweep）。
- **PA7 — 文档型阶段测试预算**：plan 不运行 pytest/`--self-test`；E3 记 `not-run-docs-only`；守卫与变异演练留待 implement。
- **PA8 — 镜像由生成器产出**：四个触达源经 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 投影，基线 `--check` 已实测 rc 0（35 files byte-identical）；判据为无新增漂移。
- **PA9 — 客户端中性**：`state-awareness.md` 不在 `KNOWN_DEBT`，编辑不得引入 `Feature \d{3}` 或框架 spec 路径形态（M-10）。
- **PA10 — 同作者审计**：plan 产物由本会话撰写；Constitution Check 与 Post-Generation Quality Gate 评分按 `.specify/shared/workflow/objective-analysis-gate.md` 委派 fresh-context 只读审计；结果落 `test-evidence/plan-audit.md`（不可用则标注降级）。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序逐条渲染）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（20 FR / 10 SC）派生；70 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | 绑定既有 Feature 065（clarify 裁定）；本阶段只更新 065 详情/索引的 plan 记录与 Last Updated，状态保持 `Planned`，不新建 Feature 行 |
| III | Intent-Driven Development | ✅ Pass | Summary 先述 065b/065c 价值与边界；Fidelity ledger 逐条回指 `**Input**`；research R-01…R-16 每项含被否方案与否决理由 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | C-01…C-70 条款先于实现；C-65 列四个新测试模块与单点钉值更新；C-66 变异演练与逆样本要求；implement 先红后绿 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新增 CLI/命令 |
| VI | Continuous Quality & Observability | ✅ Pass | 统一信封 `schema_version=1` + 退出码阶梯 + 违规/结果封闭集 + `--self-test` + 确定性门读数落 `test-evidence/plan-gates.txt` |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段只落 plan 设计制品；状态上限 `Planned`；`Implemented` 归 `/speckit.implement` |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 实测锚点 M-01…M-10 取自代码/测试/真实脊（`research.md`）；阈值与 watch 判定以 `watch-target.sh` 代码为准，文档镜像被契约测试钉住 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 单文件引擎扩展 + 既有 owner 文档编辑；零新 daemon/服务/存储/命令/依赖；复用既有镜像与测试入口 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新测试文件与规格文件均小写 kebab/既有命名；编辑落既有位置（`references/state-awareness.md`、`SKILL.md`、`docs/reference/skills/sdd-loop-driver.md`）；无保留名冲突 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动先落框架源 `skills/external/sdd-loop-driver/`，`.specify/skills/sdd-loop-driver/` 经 `sync-mirrors.py --write` 投影（不手改）；下游项目获得同一行为 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `sync-mirrors.py`、`run-tests.sh`、既有 git CLI、`watch-target.sh` 阈值发现与既有单文件引擎；零新生成器/构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Controlled Execution 与 Change Validation 维度：确定性校验阻断损坏脊、默认 dry-run 恢复、失败可见记录；claim 以实测读数支撑 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 引擎行为与规则表唯一 owner reference 为 `references/state-awareness.md`；驱动者生命周期规则按 FR-006 落 `SKILL.md` Hard Requirements 并指向该 owner reference（C-53/C-55）；derived 映射 owner 仍是 065a requirements；阈值 owner 仍是 `watch-target.sh`/`watch-model.md`；其它 references/docs 只按指针引用 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | quickstart 每个计划示例附 Premises 与验证路径；错误/拒绝 detail 为事实描述；文档按全局基准读者写作并给 owner 指针 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 必需输入不可读/用法错误 exit 2；违规逐条可区分；失败留 `failed` 记录与失败步骤；不静默清锁、不静默修复证据；同作者审计发现与处置落 `test-evidence/plan-audit.md` |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；状态目录内 `attempts/` 属实现运行时既有根；测试临时物走 `tmp_path`；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 名称取 requirements/ah 既有词：`check-spine`、`heartbeat-stalled`、`lifecycle-spine-violation`、`spine_recovery_*`、`attempts/`、`handoff-<line>-<epoch>.md`、`recover-<line>.lock` |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径/旗标/结果名即语义（`--salvage`/`--break-lock`/`already-applied`/`window-unknown`）；封闭集在契约单点列出并由测试钉住 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫均为小 fixture 测试，经唯一 runner 默认并行档运行；不改 runner 参数；无慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新旗标进入 `_SIG_DECLARED`/`--help`（C-62）；`-h`/`--help` 零副作用、`--version` 单行、未声明选项非零退出；`--out` 是唯一显式写路径（recover 按动作另有文档化写面） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 阶段入口与收尾重读 requirements/constitution；方向审计按驱动协议由驱动 checkpoint 记录；同作者审计结果落 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；同作者审计由 fresh-context 只读子代理执行并记录；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；`loop-state.py` 为既有机器面 CLI，面向不变；`docs/` 页为文档面更新 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文由 requirements `**Input**` 逐字承载（SC-010）；Summary 携带 owner 形态 fidelity ledger（`source_span`/`kind`/`target_span`，按原文序） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch：只读测量在既有 worktree/受制裁根；变更集只含 Expected Artifact Set 与规格子树证据类；临时探针清理 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，0 Fail，0 Partial；`Complexity Tracking` 为 N/A。

**Re-check after Phase 1**: 2026-12-18 — 设计产物（`research.md`、`data-model.md`、4 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① C-01…C-70 条款与 requirements 20 FR / 10 SC 全覆盖（`feature-ref.md` §5/§6）；② data-model 的 12 实体 / 13 不变量 / 20 校验规则与契约条款一致；③ `--help`/`_SIG_DECLARED`/退出码/结果封闭集与 `data-model.md` §2 矩阵一致；④ Fact Impact Sweep `affected` 仅落 C-61 钉值测试；⑤ 变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类，无未定义聚合词。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — `check-spine` 违规码沿用 ah 089 既有 23 码词表，而非另造 065 原生码名

- **decision**: `check-spine` 的 `violations[].code` 逐字沿用 ah 089 校验器既有 23 码词表（含 `machine-segment-missing`/`schema-unsupported`/`branch-mismatch`/`base-commit-mismatch` 等），不改名、不新增第二套拼写。
- **antithesis**: 在 065 契约内另造一套 065 原生的违规码名（例如以契约条款编号命名的 `SP-21-...` 码）；当只面向本仓 065 消费者、且希望码名与 SP 条款一一对应而不依赖另一仓的词表时它更优——文档自洽性更强、无需跨仓词表对照。
- **binding_constraints**:
  - pole_a: FR-003 与 clarify Q-02 要求违规码拼写沿用 ah 089 既有词表不改名，且每类违规独立可区分、完整码表成文可对照。
  - pole_b: 违规码表应由本仓 065 契约自身命名并与 SP 条款一一对应，不引入任何外部仓词表作为第二命名来源或人工对照维护。
- **discriminating_evidence**: 以逐类违规夹具矩阵运行 `check-spine`，对每条违规断言之 `code` 属于 23 码封闭表且不同违规类别的 `code` 互不相同；结果二值：全部夹具各自命中唯一登记码（是/否）。
- **expected_sacrifice**: SC-001 Source ↑ 满足 pole_a 即牺牲 pole_b：`check-spine` 的违规码表与文档必须长期维护一份与 ah 089 词表的对照关系（含 SP 条款未命名的 `branch-mismatch`/`base-commit-mismatch`），无法与 065 SP 条款编号一一对应；外部词表演进时本仓需人工比对而不自动同步。
- **revision_trigger**: 若任一 065 契约/文档消费者或契约门（clause/analyze）判定某 ah 继承码名与 SP 条款冲突，或两个不同违规类别只能共用一个码名 → 重开，评估在 065 契约内修订码名映射并经 clarify 裁决。

### T-002 — 同线恢复锁采用 `O_CREAT|O_EXCL` 锁文件 + 显式 `--break-lock`，而非 `flock` 内核锁

- **decision**: `recover --apply` 的互斥采用 `<state-dir>/recover-<line>.lock` 文件（`O_CREAT|O_EXCL`，JSON holder 元数据），有界等待超时返回 `locked`，陈旧锁绝不自动清理，仅显式 `--break-lock` 移入 `attempts/` 隔离后重取。
- **antithesis**: 使用 POSIX `flock(2)` 在锁文件描述符上加内核建议锁（进程崩溃自动释放，无需显式破锁）；当同机单写者为主、希望崩溃后零人工介入即可重新恢复时它更优——无需人工 `--break-lock`。
- **binding_constraints**:
  - pole_a: 锁状态必须跨主机/跨写者可观察（holder `pid`/`start`/`run_id`/`at`/`action`/`stage`），且疑似 stale 锁 MUST NOT 被自动清理——只有显式 `--break-lock` 才能移入隔离目录（LS-18/RC-35）。
  - pole_b: 写者崩溃或异常退出后锁必须自动释放，恢复者无需人工干预即可零步骤重入恢复。
- **discriminating_evidence**: 夹具持有锁后由第二个写者 `recover --apply --lock-wait <小值>` 运行，断言返回 `result=locked` 且 `detail.holder` 为 holder 元数据；再停掉第一写者而保留锁文件，不带 `--break-lock` 运行仍返回 `locked`，带 `--break-lock` 时旧锁移入 `attempts/lock-<epoch>-<line>/` 且调用成功；结果二值：两种观察均成立（是/否）。
- **expected_sacrifice**: SC-007 Source ↑ 满足 pole_a 即牺牲 pole_b：进程异常退出后锁文件不会自动释放，恢复者必须先显式 `--break-lock` 才能继续；崩溃后的零干预重入让位于可审计的显式破锁。
- **revision_trigger**: 同一线连续两个恢复周期因崩溃后遗留锁而失败且只能人工 `--break-lock` 收场（≥2 次），或跨主机文件系统上 `O_CREAT|O_EXCL` 原子性被实测破坏 → 重开，评估在保留 `locked`/holder 语义前提下引入显式租约过期或内核锁。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/133-loop-state-recovery/
├── requirements.md               # 权威需求（clarify 已写回，20 FR / 10 SC）
├── checklists/
│   └── requirements.md           # 需求质量清单（requirements/clarify 阶段已产）
├── plan.md                       # 本文件
├── research.md                   # Phase 0：M-01…M-10 实测 + R-01…R-16 裁决
├── data-model.md                 # Phase 1：E-01…E-12 / I-01…I-13 / V-01…V-20
├── contracts/
│   ├── check-spine.contract.md            # C-01…C-16
│   ├── recovery-program.contract.md       # C-17…C-48
│   ├── interruption-forms.contract.md     # C-49…C-57
│   └── compatibility-and-tests.contract.md # C-58…C-70
├── quickstart.md                 # 快速验证路径（S-1 已执行基线 + S-2…S-10 计划）
├── feature-ref.md                # Feature 065 绑定、FR/SC 映射、镜像映射
├── tasks.md                      # tasks 阶段输出（本阶段不创建，是制品集成员）
├── verification.md               # implement 阶段输出（本阶段不创建，是制品集成员）
└── test-evidence/                # 规格子树证据类（plan.jsonl / plan-gates.txt / plan-audit.md 等）
```

### Source Code (repository root)

```text
skills/external/sdd-loop-driver/                     # 框架源（唯一编辑面）
├── scripts/loop-state.py                            # 065b check-spine + 两类形态；065c recover/锁/隔离/上送件/恢复记录；CLI 旗标/help/self-test
├── references/state-awareness.md                    # owner reference：入口、八类形态、check-spine 规则、恢复动作/锁/隔离/上送件/恢复记录、生命周期
├── references/stage-prompts.md                      # 仅最小指针增补（不改变阈值缺省 owner）
└── SKILL.md                                         # Hard Requirements 生命周期/check-spine/recover 纪律 + References 更新
.specify/skills/sdd-loop-driver/                     # 运行时镜像（sync-mirrors.py 生成，禁止手改）
├── scripts/loop-state.py
├── references/state-awareness.md
├── references/stage-prompts.md
└── SKILL.md
docs/reference/skills/sdd-loop-driver.md             # 文档页更新（入口/动作面/与 watcher、Registry 关系；无镜像）
tests/
├── unit/test_loop_state_spine_recovery.py           # 新增：校验矩阵、两类形态、阶梯、纯逻辑
├── contract/test_loop_state_check_spine_contract.py # 新增：check-spine CLI/信封/退出码/违规码/身份/out 边界
├── contract/test_loop_state_recovery_contract.py    # 新增：recover 信封/旗标矩阵/零写/help/self-test/文档与镜像 pin
├── integration/test_loop_state_recovery_matrix.py   # 新增：resume/retry/stop/watch/锁/并发/幂等/065a 回归
└── contract/test_loop_state_contract.py             # 修改：仅 test_not_implemented_action_refusal_envelope 更新并披露
```

**Structure Decision**: 本特性扩展现有 `sdd-loop-driver` 技能的单文件引擎 `scripts/loop-state.py`（3262 行基线）与其 owner reference / 技能手册 / docs 页，不新增顶层目录、独立包、服务或存储；运行时镜像 `.specify/skills/sdd-loop-driver/` 由 `scripts/python/sync-mirrors.py` 生成（禁止手改）；新增 4 个测试模块（unit / contract×2 / integration）与 1 个既有 contract 模块的单点钉值更新；`references/watch-model.md` 与 `scripts/watch-target.sh` / `scripts/line-registry.py` 不在编辑面。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/133-loop-state-recovery/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/133-loop-state-recovery/research.md` | standard-spec-stage | create | Phase 0 实测与裁决 |
| `.specify/specs/133-loop-state-recovery/data-model.md` | standard-spec-stage | create | 逻辑模型 E/I/V |
| `.specify/specs/133-loop-state-recovery/quickstart.md` | standard-spec-stage | create | S-1 已执行基线 + S-2…S-10 计划场景 |
| `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md` | standard-spec-stage | create | C-01…C-16 |
| `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md` | standard-spec-stage | create | C-17…C-48 |
| `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md` | standard-spec-stage | create | C-49…C-57 |
| `.specify/specs/133-loop-state-recovery/contracts/compatibility-and-tests.contract.md` | standard-spec-stage | create | C-58…C-70 |
| `.specify/specs/133-loop-state-recovery/feature-ref.md` | standard-spec-stage | create | 绑定、FR/SC 映射、镜像映射 |
| `.specify/specs/133-loop-state-recovery/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/133-loop-state-recovery/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `skills/external/sdd-loop-driver/scripts/loop-state.py` | feature-delivery | modify | 框架源：check-spine / 两类形态 / recover（单文件扩展） |
| `.specify/skills/sdd-loop-driver/scripts/loop-state.py` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | feature-delivery | modify | 框架源：owner reference 更新 |
| `.specify/skills/sdd-loop-driver/references/state-awareness.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 框架源：Hard Requirements + References |
| `.specify/skills/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | 框架源：最小指针增补 |
| `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | 镜像（同上） |
| `docs/reference/skills/sdd-loop-driver.md` | feature-delivery | modify | 文档页更新（无镜像） |
| `tests/unit/test_loop_state_spine_recovery.py` | pinned-test | create | 新 unit 守卫（校验矩阵/形态/阶梯/纯逻辑） |
| `tests/contract/test_loop_state_check_spine_contract.py` | pinned-test | create | 新 contract 守卫（check-spine CLI/信封/退出码/身份/out） |
| `tests/contract/test_loop_state_recovery_contract.py` | pinned-test | create | 新 contract 守卫（recover 信封/旗标/零写/help/文档镜像 pin） |
| `tests/integration/test_loop_state_recovery_matrix.py` | pinned-test | create | 新 integration 守卫（resume/retry/stop/watch/锁/并发/幂等/回归） |
| `tests/contract/test_loop_state_contract.py` | pinned-test | modify | Fact Impact Sweep `affected` 唯一成员：`test_not_implemented_action_refusal_envelope` 更新为新行为断言并披露（C-61） |
| `.specify/features/065-loop-interruption-recovery.md` | lifecycle-target | modify | Feature 065 详情：plan 阶段 Latest Review / Related Specifications / Last Updated；状态保持 `Planned` |
| `.specify/features.md` | lifecycle-target | modify | 索引 065 行 Last Updated 与 header；`Total Features` 不变，无 `133` 行 |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。绑定 Feature 065 已有注册行（不新建 133 行）；plan 无状态迁移（保持 `Planned`），只更新 Last Updated 与 plan 阶段记录。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-18，`research.md` M-02）：`python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` → `ok    skills/external/ == .specify/skills/ (35 files, byte-identical)`，rc 0。判据为**本 spec 触及的镜像对无 NEW drift**；不写与既有漂移无关的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `skills/external/sdd-loop-driver/scripts/loop-state.py` | `.specify/skills/sdd-loop-driver/scripts/loop-state.py`（pair `skills/external → .specify/skills`，扁平） | `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` 后 `--check --only skills/external/sdd-loop-driver` 无新增漂移；`cmp` 逐字节一致 |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | `.specify/skills/sdd-loop-driver/references/state-awareness.md`（同上） | 同上 |
| `skills/external/sdd-loop-driver/SKILL.md` | `.specify/skills/sdd-loop-driver/SKILL.md`（同上） | 同上；并保持 `tests/contract/test_sdd_loop_driver_skill.py` 的 `MIRROR_FILES` 镜像断言通过 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（同上） | 同上 |
| `docs/reference/skills/sdd-loop-driver.md`、四个新测试模块、`tests/contract/test_loop_state_contract.py`、规格子树、注册表 | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` §4 同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include='*.py'`；单文件或三模块窄域时在条目 scope 内具名）——既有钉住断言的宿主树。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 5` 行 / 1 个测试函数（`test_not_implemented_action_refusal_envelope` 的注释、参数化与断言：lines 138/141/146/152/155）；其余全部命中为 `coincidental`。

### F-1 — token: `not-implemented-in-065a`（065a 拒绝信封 reason 字面量）

- **pattern**: `'not-implemented-in-065a'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'not-implemented-in-065a' tests/`
- **hits**:
  - affected `tests/contract/test_loop_state_contract.py:152`（`test_not_implemented_action_refusal_envelope`）— current: `assert envelope["reason"] == "not-implemented-in-065a"` — expected re-pin: 移除该拒绝期望，替换为已实现行为断言（`check-spine` 不再返回拒绝信封、合法脊 `result=pass`/exit 0、违规脊 `result=failed`/exit 1；`recover` 不再返回拒绝信封、`result` ∈ 封闭集且 `reason != "not-implemented-in-065a"`）并保留函数名为替换追踪（C-61）

### F-2 — token: `065b`（拒绝归属 owner 字面量）

- **pattern**: `'065b'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e '065b' tests/`
- **hits**:
  - affected `tests/contract/test_loop_state_contract.py:141`（参数化行）— current: `@pytest.mark.parametrize("action,owner", [("recover", "065c"), ("check-spine", "065b")])` — expected re-pin: 删除该拒绝参数化，改为已实现行为的直接断言/新参数化（不再以 `owner=065b` 为期望；C-61）

### F-3 — token: `065c`

- **pattern**: `'065c'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e '065c' tests/`
- **hits**:
  - affected `tests/contract/test_loop_state_contract.py:141` — current: 同上参数化行 — expected re-pin: 同上（C-61）
  - coincidental `tests/unit/test_loop_state_engine.py:1464` — reason: 仅失败消息措辞（`"mere staleness must not change the suggested action (isolation is 065c)"`）；断言在可写状态目录下仍成立（C-47 保持 stale 不改变动作），不修改该既有测试

### F-4 — token: `check-spine`（现有 CLI 动作名引用）

- **pattern**: `'check-spine'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'check-spine' tests/`
- **hits**:
  - coincidental `tests/contract/test_loop_state_contract.py:105` — reason: help 文本断言检查三动作名存在；`check-spine` 仍在动作面且 help 仍需列出
  - affected `tests/contract/test_loop_state_contract.py:138` — current: 注释行（含 `LS-02` 与 `recover / check-spine structured refusal, per-action owner` 措辞）— expected re-pin: 注释改为已实现行为描述（不再称 structured refusal）
  - affected `tests/contract/test_loop_state_contract.py:141` — current: 参数化行 `action=check-spine/owner=065b` — expected re-pin: 同 F-2 更新
  - coincidental `tests/contract/test_loop_state_contract.py:728` — reason: `--help` 的 `--action` choices 列表断言 `["snapshot", "recover", "check-spine"]` 保持不变

### F-5 — wording: `refusal`（拒绝钉值测试措辞，钉值宿主单文件）

- **pattern**: `'refusal'`
- **scope**: `tests/contract/test_loop_state_contract.py`（钉值宿主文件）
- **command**: `grep -n -F -e 'refusal' tests/contract/test_loop_state_contract.py`
- **hits**:
  - affected `tests/contract/test_loop_state_contract.py:138` — current: 注释行（含 `LS-02` 与 `structured refusal` 措辞）— expected re-pin: 已实现行为注释（同 F-4）
  - coincidental `tests/contract/test_loop_state_contract.py:142` — reason: 测试函数名 `test_not_implemented_action_refusal_envelope` 保留作替换追踪，函数体更新（C-61）
  - affected `tests/contract/test_loop_state_contract.py:146` — current: `assert proc.returncode == 1, f"{action} refusal must exit 1, got {proc.returncode}"` — expected re-pin: 已实现退出码断言（check-spine pass exit 0 / 违规 exit 1；recover 非 `not-implemented` 路径）
  - affected `tests/contract/test_loop_state_contract.py:155` — current: `assert envelope.get("message"), "refusal envelope needs a user-readable message"` — expected re-pin: 移除拒绝信封 `message` 断言，改断已实现信封字段
  - coincidental `tests/contract/test_loop_state_contract.py:308` — reason: 注释 `# T008 / C-11..C-13: --probe acceptance, refusals and local-evidence isolation` 属 probe 拒绝用例，不变

### F-6 — token: `heartbeat-stalled`（新形态名）

- **pattern**: `'heartbeat-stalled'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'heartbeat-stalled' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-7 — token: `lifecycle-spine-violation`（新形态名）

- **pattern**: `'lifecycle-spine-violation'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'lifecycle-spine-violation' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-8 — token: `FORMS_065A`（六类词表常量）

- **pattern**: `'FORMS_065A'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'FORMS_065A' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-9 — token: `spine_recovery`（恢复记录字段前缀）

- **pattern**: `'spine_recovery'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'spine_recovery' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-10 — token: 新增恢复旗标 `--apply` / `--salvage` / `--window` / `--lock-wait` / `--break-lock` / `--evidence`（loop-state 钉值测试三模块窄域）

- **pattern**: `'--apply|--salvage|--window|--lock-wait|--break-lock|--evidence'`
- **scope**: `tests/unit/test_loop_state_engine.py`、`tests/contract/test_loop_state_contract.py`、`tests/contract/test_sdd_loop_driver_skill.py`（引擎/技能钉值宿主三模块；其它特性测试对 `--apply`/`--window` 的同名使用与 `loop-state.py` 无关）
- **command**: `grep -rn --include='*.py' -E -e '--apply|--salvage|--window|--lock-wait|--break-lock|--evidence' tests/unit/test_loop_state_engine.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-11 — count: `six` 形态计数表述（`six detectors` / `six forms` / `六类`）

- **pattern**: `'six detectors|六类|six (forms|detectors|declared)'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -E -e 'six detectors|六类|six (forms|detectors|declared)' tests/`
- **hits**:
  - coincidental `tests/contract/test_clause_coverage.py:187` — reason: 另一特性（条款覆盖）注释的 `six forms`，与本线八类/六类计数无关
  - coincidental `tests/contract/test_skill_reference_matrix.py:187` — reason: 另一特性（技能引用矩阵）失败消息中的 `six forms`，非本引擎断言
  - coincidental `tests/contract/test_skill_reference_grammar.py:211` — reason: 另一特性（技能引用语法）针对其自身 data-model 的 `six forms` 断言
  - coincidental `tests/contract/test_ledger_reconciliation.py:12` — reason: 无关特性 docstring 的 `six declared integers`
  - coincidental `tests/contract/test_isomorphism_map.py:12` — reason: 无关特性 docstring 的 `six declared columns`
  - coincidental `tests/unit/test_loop_state_engine.py:12` — reason: 既有测试模块 docstring 描述其 T007 六类形态测试组（六类仍存在且行为不变；新增两类测试落新模块）

### F-12 — token: `state-awareness.md`（owner reference 锚点引用）

- **pattern**: `'state-awareness.md'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'state-awareness.md' tests/`
- **hits**:
  - coincidental `tests/contract/test_loop_state_contract.py:27` — reason: `REF` 路径常量；文档路径不变，§Derived Mapping/§Stage Artifact Map 表保持原样
  - coincidental `tests/contract/test_loop_state_contract.py:295` — reason: 三向派生映射测试的存在性断言；文档保留两表
  - coincidental `tests/contract/test_loop_state_contract.py:566` — reason: Stage Artifact Map 五维比对；表保持原样
  - coincidental `tests/contract/test_loop_state_contract.py:638` — reason: 三向派生映射比对；表保持原样
  - coincidental `tests/contract/test_loop_state_contract.py:681` — reason: SKILL.md §References 必须含 `references/state-awareness.md` 行；该行保留并更新描述
  - coincidental `tests/contract/test_loop_state_contract.py:683` — reason: 同上断言失败消息
  - coincidental `tests/contract/test_loop_state_contract.py:711` — reason: docs 页必须指向 owner reference；保留
  - coincidental `tests/contract/test_binding_model.py:168` — reason: 另一绑定模型测试的错误消息文本
  - coincidental `tests/contract/test_driver_stability_process.py:18` — reason: 读取 `STATE` 文本并断言 `effective_reason` 仍存在；本设计保留该词
  - coincidental `tests/contract/test_harness_triple_structure.py:581` — reason: 注释说明 `driver-stage-artifacts` carrier；§Stage Artifact Map 保留
  - coincidental `tests/contract/test_harness_triple_structure.py:584` — reason: carrier 清单含该 owner reference；保留
  - coincidental `tests/contract/test_sdd_loop_driver_skill.py:388` — reason: `MIRROR_FILES` 已列该 reference；本特性不新增文件，清单不变
  - coincidental `tests/unit/test_loop_state_engine.py:18` — reason: docstring 说明 mirror 归属；无语义变化

### F-13 — token: `_SIG_DECLARED`（script-interface 声明块）

- **pattern**: `'_SIG_DECLARED'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e '_SIG_DECLARED' tests/`
- **hits**:
  - coincidental `tests/unit/test_document_utils_pdf_interface.py:147` — reason: 另一脚本（document-utils pdf 接口）的 `_SIG_DECLARED = ()` 断言；与 `loop-state.py` 无关

### F-14 — wording: `结构化拒绝`（文档/测试措辞，零命中）

- **pattern**: `'结构化拒绝'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e '结构化拒绝' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

## Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 既有 `loop-state.py`（065a）引擎、状态脊解析与动作裁决是实现 065b/065c 的承载 | M-01：`skills/external/sdd-loop-driver/scripts/loop-state.py` 3262 行；`REFUSAL_OWNER` line 62；`FORMS_065A` line 81；`refusal_envelope` line 2115；`--action` choices 含三动作；既有测试 58 + 21 个 `def test_`（2026-12-18 实测） | verified | — |
| EP-002 | Git CLI 可提供提交、索引与身份查询，支撑 resume 提交集合与 check-spine 身份校验 | M-04/M-07：`git --version` 2.43.5；既有引擎 `run_git` 已用 `rev-parse`/`diff`/`ls-files`；设计新增 `ls-files -u`/`merge-base --is-ancestor`/`status --porcelain` 均为既有 git 子命令 | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 入口在位（`scripts/bash/run-tests.sh` 19001 bytes；`scripts/bash/common.sh` 17709 bytes）；本阶段为文档型阶段（测试预算 `not-run-docs-only`）未执行 collection/baseline；implement 阶段自测收集并冻结失败名基线的实测 → `unverified` | unverified | — |
| EP-004 | `sync-mirrors.py` 的镜像对子覆盖 `skills/external/sdd-loop-driver/` 源与 `.specify/skills/sdd-loop-driver/` 投影，并可 `--check`/`--write` | M-02：`scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` → `ok skills/external/ == .specify/skills/ (35 files, byte-identical)` rc 0；`MIRROR_PAIRS` 含 `skills/external → .specify/skills`（扁平）；四份触达源不在 `PROJECTED_FILES`（须 byte-identical） | verified | — |
| EP-005 | 既有 loop-state 测试模块在位且允许扩展（含更新拒绝钉值测试） | M-01/M-06：`tests/unit/test_loop_state_engine.py` 1619 行 / 58 测试；`tests/contract/test_loop_state_contract.py` 751 行 / 21 测试；`tests/contract/test_sdd_loop_driver_skill.py` 660 行 / 26 测试；Fact Impact Sweep 唯一 `affected` 为 `test_not_implemented_action_refusal_envelope`（C-61 授权更新并披露） | verified | — |
| EP-006 | `watch-target.sh` 与 `watch-model.md` 在位且仍是阈值/判定唯一 owner | M-03/M-04：`skills/external/sdd-loop-driver/scripts/watch-target.sh` 1404 行，`--help` 含 `Defaults: window=200s, interval=3s, start-grace=30s, deadline-grace=120s, heartbeat-max-age=120s`；`references/watch-model.md` 296 行在位（2026-12-18 实测） | verified | — |

## Inherited Blockers

*Owner: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `065`: `.specify/features/065-loop-interruption-recovery.md`
- `058`: `.specify/features/058-sdd-loop-driver.md`, `.specify/specs/058-sdd-loop-driver/verification.md`

三源抽取读数（M-08，2026-12-18 实测）：`065` 详情无 `## Deferred` 节且 `.specify/specs/065-loop-interruption-recovery/verification.md` 不存在 → 0 条抽取行；`058` 详情无 `## Deferred` 节；`058` verification 的 `blocked|deferred|partial` 状态行共 8 行（`SC-001_status`…`SC-008_status` 均为 `partial`）加非空 `deferred_tasks=T031` 一行 → 共 9 条待处置，全部 `not-applicable`。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `058:SC-001_status` | not-applicable | — | this-slice | 058 自身分阶段验收状态（partial）；058 是 U0–U6/watcher 正交 owner，本线不继承其测量（`.specify/specs/058-sdd-loop-driver/verification.md:15`） |
| 2 | `058:SC-002_status` | not-applicable | — | this-slice | 同上（partial，line 19）；058 的断点形态演练待其自身 T031 |
| 3 | `058:SC-003_status` | not-applicable | — | this-slice | 同上（partial，line 23）；058 的变异演练延后不归本线 |
| 4 | `058:SC-004_status` | not-applicable | — | this-slice | 同上（partial，line 27）；058 的异常注入演练延后不归本线 |
| 5 | `058:SC-005_status` | not-applicable | — | this-slice | 同上（partial，line 31）；058 的双拓扑演练延后不归本线 |
| 6 | `058:SC-006_status` | not-applicable | — | this-slice | 同上（partial，line 35）；058 的 git 审计演练延后不归本线 |
| 7 | `058:SC-007_status` | not-applicable | — | this-slice | 同上（partial，line 39）；058 的并行演练延后不归本线 |
| 8 | `058:SC-008_status` | not-applicable | — | this-slice | 同上（partial，line 43）；058 自身收束项不构成本特性前提 |
| 9 | `058:deferred_tasks` | not-applicable | — | this-slice | 058 的 `deferred_tasks=T031`（line 53，用户指定目标项目的全闭环演练）是 058 自身延后任务；本线不改 058 流程、不认领它 |
| 10 | — | not-applicable | — | — | 零行读数：`065` 详情无 `## Deferred` 且无 065 `verification.md`；`058` 详情无 `## Deferred`；9 条抽取行已全部处置，不连接任何其他源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 0: Research Review

- **Standalone research file**: [`research.md`](./research.md) — 实测证据 M-01…M-10 与 16 条裁决 R-01…R-16（承载形态、快照子进程复用、23 码违规表与 fence 崩溃修正、身份校验、前缀读取适配与写入约定、`heartbeat-stalled`、`lifecycle-spine-violation`（与 ah 差异）、I1–I8 顺序、动作阶梯插入点（stale-unisolated / lifecycle）、recover 旗标与 salvage 重分类、锁协议、retry/resume/implement 特例、stop 上送件、先写后动与幂等、双身份/文档/测试落点）。
- **Exploration pass（降级路径已披露）**：本阶段对引擎/owner 文档/既有测试/父 065 契约与 ai-harness 089/090 只读证据做定向实测（`wc -l` / `grep -n` / `--help` / `--version` / `sync-mirrors --check` / 事实搜索），未依赖 Explore 子代理的整文件摘要；所有读数与命令见 `research.md` M-01…M-10（可复算）。
- **Docs & memory consulted**: `.specify/constitution.md`（v1.23.0，26 原则）、`requirements.md`（clarify 已裁决）、`.specify/specs/065-loop-interruption-recovery/contracts/`（LS/RC/SP/SN/NR）、`.specify/specs/065a-state-awareness/contracts/`、`skills/external/sdd-loop-driver/scripts/watch-target.sh --help`、既有 `tests/` 锚点、`.specify/shared/workflow/acceptance-hardening.md`、`.specify/shared/guidelines/decision-tension.md`。
- **Unknowns**: 无；待澄清项计数为 0（requirements `marker-count` pass）。
- **Deliberate deviations disclosed**: (1) plan 未运行 `/speckit.plan` 的 setup 脚本（固定身份 worktree 已预建、spec 目录手工 scaffold，沿用 requirements/clarify 结构）；(2) 快照读取适配的必需性与 `thresholds.window` 追加已在 C-16/C-57 披露为兼容增量；(3) 与 ah 089/090 的差异按 A-02 对齐 Feature 065 契约/requirements 并在 research M-07 记录。
- **Requirement wording adjudications（plan 记录，requirements 保持 clarify 已裁决原文不改写；详见 research R-16）**：(a) `--salvage` 合法性按 FR-009 + US3 场景 3 + Q-05 落读（`resume` 或 `retry(salvage-not-recorded)` 且末行非 `ANOMALY:` 时重分类为 `resume(salvage-accepted)`；其余非 `resume` 动作带 `--salvage` 一律 exit 2，C-30）；(b) `--window` 在裁决动作为 `watch` 时合法（dry-run 只报告计划、不写入），`watch --apply` 缺省取快照 `thresholds.window`、未知 `refused(window-unknown)`；(c) `--break-lock` 未随 `--apply` 为参数错误 exit 2（不静默忽略）；(d) `lifecycle-spine-violation` 的判定矛盾口径与 check-spine 状态一致性对齐：任何已记录且 ≠ `RUNNING` 的 `spine_last_verdict` 均视为与 `running` 矛盾；(e) 父 Feature 065 的 SC 定义实测为 `SC-001`…`SC-010` 共 10 条（requirements § 现状锚点写作 17 条为陈旧读数，plan 以实测为准、不改写上游）；(f) 065 CLI 契约列出但 065a 未实现的全局 `--run-id` 不在本特性新增旗标闭集内，本设计不新增该选项，运行身份取自快照信封 `run_id`（Registry/状态脊）。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-18):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 12 entities（E-01…E-12）+ 13 invariants（I-01…I-13）+ 20 validation rules（V-01…V-20）+ 旗标/动作矩阵 |
| Contracts | `contracts/` | 4 files, 70 clauses（C-01…C-70）：`check-spine`（C-01…C-16）、`recovery-program`（C-17…C-48）、`interruption-forms`（C-49…C-57）、`compatibility-and-tests`（C-58…C-70） |
| Quickstart | `quickstart.md` | S-1 已执行基线（5 条只读命令的实测读数）+ S-2…S-10 计划场景（逐例 Premises + route (b) 钉值测试） |
| Feature reference | `feature-ref.md` | 10 delivery roots + 5 mirror mapping rows（4 source→mirror + 1 no-mirror）+ FR→clause 20 rows + SC→evidence 10 rows + cross-feature 4 rows + registry/lifecycle |
| Research | `research.md` | M-01…M-10 实测 + R-01…R-16 裁决 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | plan-gates.txt / plan.jsonl / plan-audit.md（审计记录）/ research-measurements.txt（只读测量） |

契约形态读数（2026-12-18，`clause_extract.py` 逐文件复算）：四份契约的条款定义行均可提取且形态 `md-bold-closed`，clause id 连续 C-01…C-70；`pre-analyze-check --stage plan` 的门读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US2 场景 1 | `check-spine` 合法/违规夹具矩阵与退出码/违规码断言（C-01…C-15；`tests/contract/test_loop_state_check_spine_contract.py`、`tests/unit/test_loop_state_spine_recovery.py`；证据 ptr `test-evidence/` 守卫输出） |
| SC-002 | US1 场景 1 | 两类形态正/逆样本、I1–I8 与动作阶梯断言 + 065a 回归对照（C-49…C-52、C-57；unit/integration 守卫输出） |
| SC-003 | US3 场景 1 | dry-run 零写/同 `steps[]`、`verify`/`none` 零写、`watch` 刷新与 `already-applied`（C-17…C-26、C-45、C-46；contract 守卫输出） |
| SC-004 | US3 场景 2 | `resume` 显式路径提交范围、拒绝无部分提交、salvage 先写脊后提交、implement 改写、重复执行（C-27…C-31；integration 守卫输出） |
| SC-005 | US3 场景 4 | `retry` 隔离目录/删除数 0/部分失败 `moved[]`+`remaining[]`/重复 `already-applied`（C-32、C-33；integration 守卫输出） |
| SC-006 | US3 场景 5 | `stop` 上送件四要素 + watcher 字段 + `process_action=none`、零信号/零删除/零 worktree 移除、显式决定位、重复重建（C-34、C-35；integration 守卫输出） |
| SC-007 | US4 场景 1 | 锁竞争 `locked` + holder、stale 锁不自动清理、`--break-lock` 移入 attempts、`action-changed`、两线并发、原子写与散文保留、`failed` 记录（C-37…C-44、C-47；integration 守卫输出） |
| SC-008 | US5 场景 1 | 文档章节/规则句定位（`SKILL.md`/`state-awareness.md`/docs 页）、`sync-mirrors.py --check --only skills/external/sdd-loop-driver` 零新增漂移、`cmp` 与依赖扫描（C-53…C-56、C-63、C-64） |
| SC-009 | US6 场景 2 | 唯一入口 `run-tests.sh` 守卫输出、三项变异演练红跑记录、失败名基线 `comm -13` 差为空、拒绝钉值测试更新披露（C-61、C-65…C-69） |
| SC-010 | US6 场景 3 | `test-evidence/verbatim-check.txt`（`**Input**` 逐字子串）、相对 feature base 的变更集清单与 EAS 归类、结构化搜索与依赖清单读数（C-58、C-60、C-70） |

