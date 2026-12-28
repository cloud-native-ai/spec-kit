# State Awareness — 快照入口、中断形态与恢复动作（owner reference）

> **所有权边界（先读这一段）**
>
> - 本文件是状态感知与恢复的 **owner reference**：拥有快照入口与调用形态、八类中断形态检测表、`check-spine` 校验规则摘要与违规码指针、恢复程序（动作/结果封闭集、锁、隔离、上送件、恢复记录字段）、生命周期与 watchbeat 写读契约、probe 契约、§Stage Artifact Map 与 §恢复动作建议。
> - **`loop_state` 派生映射（FR-004 的八条优先级）的唯一 owner 是 FR-004**。§Derived Mapping 只做镜像与指针，不拥有该表；本文件任何位置都不得声称拥有它。
> - watch 判定（状态机、信号优先级、退出码 10–16）的唯一 owner 是 `references/watch-model.md`；本文件只描述聚合器**消费**其输出的方式。
> - `提交齐备` 谓词与候选动作的先后次序，owner 是中断与动作契约 C-46（`IA-14`）；§恢复动作建议 只记录引擎落地读法。
> - 运行时机器权威是 `.specify/scripts/loop-state.py`（`STAGE_ARTIFACTS` / `DERIVED_MAPPING` / 动作阶梯 / `VIOLATION_CODES` / 恢复程序），本文件是它的人类可读镜像；契约测试逐项钉住两侧一致（`C-50`、`FR-004` 三向比对）。
> - 运行时镜像 `.specify/skills/sdd-loop-driver/references/state-awareness.md` 由 `.specify/scripts/python/sync-mirrors.py` 生成，**MUST NOT 手改**。

---

## 入口与调用形态

入口：`.specify/scripts/loop-state.py`（Python ≥ 3.8，仅标准库，无常驻进程、无网络轮询）。一次调用输出一个 `schema_version=1` 的 JSON 信封。`snapshot` 与 `check-spine` **只读**（唯一写路径是显式 `--out`）；`recover` 默认 dry-run 零写，`--apply` 只写文档化表面（状态脊机读段、`attempts/`、锁、上送件、watchbeat、显式 `--out`、resume 的本地提交）。

| 形态 | 命令 | 用途 |
|------|------|------|
| 快照 | `loop-state.py --action snapshot --line-id <line> [--stage <stage>] [--state-dir …] [--spec-dir …] [--repo …] [--spine …] [--watch-script …] [--out …]` | 读本地证据，聚合 `loop_state` / 中断形态 / 恢复动作 |
| 远端探针 | `loop-state.py --action snapshot --line-id <line> --probe <file>` | 只消费调用方采集的 probe JSON；不读本地证据、不调本地 watcher |
| 校验 | `loop-state.py --action check-spine --line-id <line> [--spine …] [--state-dir …] [--spec-dir …] [--repo …] [--out …]` | 只读严格校验状态脊机读段；`result=pass\|failed`，`violations[]` 为 23 码封闭表 |
| 恢复 | `loop-state.py --action recover --line-id <line> [--stage <stage>] [--state-dir …] [--spec-dir …] [--repo …] [--spine …] [--watch-script …] [--apply] [--salvage --evidence <ref>…] [--window <int>] [--lock-wait <float>] [--break-lock] [--out …]` | 默认 dry-run 零写零锁；`--apply` 按裁决动作落盘（`result` ∈ 结果封闭集） |
| 自测 | `loop-state.py --self-test` | 自建临时夹具跑内建用例；末行 `SELF-TEST: N passed, M failed` |

路径解析顺序（owner：`contracts/loop-state-cli.md` C-4 与 R-02）：显式参数 → Registry 条目 → 环境约定 → `null`。解析不出的路径保持 `null`，不猜、不回退到 cwd。

## 证据读取契约

聚合器消费五类证据源：状态脊、Line Registry、四件套（`pid-*` / `status-*` / `log-*.log` / `heartbeat-*.log`）、watchbeat 标记（`watchbeat-*`）与阶段产物 + git 提交。

**监听读数（114）**：`requested` / `effective` / `effective_reason`；`effective_reason` 取值含 `host-tool-timeout`（owner：`references/watch-model.md` §6）。

**四件套信封**：空格分隔的 `key=value`（首见优先，镜像 `watch-target.sh` 的读法）。阈值 `start-grace` / `deadline-grace` / `heartbeat-max-age` 的缺省值 owner 是 `.specify/scripts/watch-target.sh --help` 的 `Defaults:` 行，本引擎不内置第二套数字；发现失败时 `thresholds.value_state=unknown`，依赖该阈值的判定不触发。`retry_limit` 缺省值 owner 是 `references/stage-prompts.md` § Stall Handling。

**证据源 vs 必需输入**：证据源不可读 → 记 `status=missing`、值用 `null`，仍以退出码 `0` 完成求值；必需输入（`--line-id`、显式 `--probe` 文件）缺失 / 不可解析 → 退出码 `2`，不进入求值。

**完成哨兵**：日志**最后非空行** `== <STAGE>-DONE` 才算完成证据。更早出现的哨兵字样（其后仍有非空行，例如 `ANOMALY: …`）不构成完成证据；`false_completion` 与 `artifacts-without-completion` 是同一条判据互斥的两侧。哨兵谓词的 owner 是 FR-004，本节只记录读法。

**stale 归属**：`run=` 与当前尝试不符、文件 mtime 早于 `stage_started_at`、或既无 `run=` 也无 `line=` 且无 meta 佐证的裸信封 → 列入 `stale_signals[]` 并从本次求值排除。被排除的信号不参与 `loop_state`、产物与动作求值。可写 state dir 下 stale 信号保持可隔离（`retry` 归档旧载体），不改变候选动作；state dir 未解析、不存在或不可写时动作落 `stop`（`reason=stale-unisolated`，见 §恢复动作建议）。

### watchbeat 读取契约

watchbeat 是**驱动侧写入、本引擎只读消费**的观察标记，字段为空格信封：

| 字段 | 语义 | 缺失时 |
|------|------|--------|
| `run=` | 写入时的尝试标识 | 不作为归属证据；仅当当前尝试已知时用于 `run-mismatch` |
| `stage=` | 阶段名 | 按 `null` 处理，不推断 |
| `window=` | 该标记自身的观察窗口（秒） | **不判“过期”分支**，只保留“标记缺失”分支 |
| `at=` | 写入时刻（epoch 秒） | 新鲜度记 `fresh=null` |
| `event=` | 事件名（如 `watch-window`） | 原样透传 |

新鲜度 = `now - at <= window + deadline-grace`；`deadline-grace` 不可得时不判过期。age 类派生数字**不输出**（信封只给原始 `at` / `mtime_ns`）。`snapshot` 只读、MUST NOT 创建或修复该标记；驱动者写入义务与 `recover watch --apply` 的 `event=watch-return` 刷新契约见 §驱动者生命周期与 watchbeat 写入契约。

## 八类中断形态

每条形态含 `form` / `detail` / `evidence[]` / `detector`；不同根因各自成条，同一根因的多个文件合并为一条并在 `evidence[]` 列全部指针；`interruptions[]` 按 I1–I8 固定序全部列出（`detector` 为 `065a` 或 `065b`）。两类 065b 形态由本引擎确定性检测。

| 形态 | 归属 | 触发判据（读法） |
|------|------|------------------|
| `unwatched` | 065a 检测 | 阶段运行中且无终态证据时：watchbeat 标记缺失（缺失分支）或年龄 > `window=` + deadline-grace（过期分支）；已写出末行哨兵时不触发 |
| `dead-no-exit-record` | 065a 检测 | 无退出记录，`pid` 记录存在且进程已死 / start token 不符；绝不据此判 `DONE` |
| `deadline-overrun-live` | 065a 检测 | `stage_deadline_epoch` 可读、`now ≥ deadline + grace`、进程仍存活、且无退出记录与末行哨兵；处置指向继续观察 |
| `heartbeat-stalled` | 065b 检测（警告型） | 非 stale 的 `pid` 信号存在 且 非 stale 的 heartbeat `fresh is False` 且 无退出记录；证据含 `pid` 与 `heartbeat`；阈值未知（`fresh=null`）不触发；**不改变** `loop_state`（保持 `RUNNING` 或原派生值）、不改写动作阶梯；逆样本：心跳新鲜 / 无 pid 记录 / 有退出记录 |
| `artifacts-without-completion` | 065a 检测 | 产物映射可建立、必需产物齐备、且无末行哨兵（无论退出记录/退出码） |
| `stale-signal` | 065a 检测 | 命中 run 不符 / mtime 早于 `stage_started_at` / 无信封 legacy 三类之一；被列入的信号从本次求值排除 |
| `lifecycle-spine-violation` | 065b 检测 | `spine_state` 为 `running` 且无任何存活证据（`pid_alive is not True` 且 `heartbeat_fresh is not True`）且无新鲜 watchbeat（`watchbeat_fresh is not True`，只证驱动者存在、不是存活证据）且（无终态证据 或 `spine_last_verdict` 存在且不等于 `RUNNING`）；证据指针含 spine / watchbeat / pid；detail 建议写 `stalled` 或 `reentry-required`，绝不伪造完成；`pid_dead` 不构成排除；任一存活证据存在时排除 |
| `remote-unreachable` | 065a 检测 | `--probe` 形状 (b) 证明远端不可达；证据指针指向 probe 文件 |

未派发（`not-dispatched`）不是中断形态：它是 `loop_state=UNKNOWN` 的一个 reason，`interruptions[]` 保持为空，四件套 / watchbeat / artifacts / commits 全部记 `na`。

## Stage Artifact Map

> **取值 owner 是 `.specify/shared/declarations/facts/driver-stage-artifacts.yaml#/statement`**（`stages` / `implement_code_pathspec`），`.specify/scripts/loop-state.py` 经共享读取入口取用；下表是该声明的渲染，逐项一致由契约测试钉住（`C-50`）。改映射先改声明，本文件与引擎不得各自成为第二个来源。

本表镜像 `.specify/scripts/loop-state.py` 的 `STAGE_ARTIFACTS`，逐项一致由契约测试钉住。路径相对解析后的 `spec_dir`；`owned_paths[]` 是**条件产物**：存在才进入提交路径集合，缺失不判不完整。

| 阶段 | `artifacts[]` | `owned_paths[]` | `commit_required` | `no_change_allowed` |
|------|---------------|-----------------|-------------------|---------------------|
| `requirements` | `requirements.md` | — | true | false |
| `clarify` | `requirements.md` | — | true | true |
| `plan` | `plan.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md` | `research.md` | true | false |
| `tasks` | `tasks.md` | — | true | false |
| `checklist` | `checklists/` | — | true | false |
| `analyze` | — | — | false | true |
| `implement` | — | — | true | false |
| `review` | `review.md` | — | true | false |

读表要点：

- **产物完整性**只由“文件存在且非空”判定；目录类产物要求目录存在且至少含一个非空文件；`checklist` 另要求自 `stage_base_commit` 起新增/改动的 checklist 文件。
- `stage_base_commit` 缺失或不可解析 → `artifacts.complete=null`、`value_state=unknown`，**不判不完整**、不计入 `false_completion`；`commits.value_state=unknown` 且不回退 HEAD 猜测。
- `analyze` 无必需文件产物 → `complete=true`（vacuous truth），`commit_required=false`，`commits.status=na`。
- `implement` 以**代码/测试路径**的提交证据表达完整性（`src/`、`skills/`、`.specify/scripts/`、`tests/`、`.specify/templates/`、`agents/`），仅文档提交不算；`artifacts.status=na`。
- `stage` 未知时映射不可建立：spec 路径可读 → `status=present`/`value_state=unknown`，否则 `status=missing`/`value_state=na`；不拿别的阶段顶替。

## Derived Mapping

**本节的映射表唯一 owner 是 `requirements.md` FR-004（parent `#FR-004`）。** 下表只镜像该条的八条优先级子句，逐项一致由契约测试比对；本文件不拥有、不改写、不解释该表。

| 子句 | `loop_state`（子句内判定次序） |
|------|--------------------------------|
| `1` | `STALLED`, `REENTRY_REQUIRED` |
| `2` | `ANOMALY`, `FAILED`, `DONE`, `INCOMPLETE` |
| `3` | `DONE`, `INCOMPLETE` |
| `4` | `DEAD` |
| `5` | `TIMEOUT` |
| `6` | `NO_SIGNAL` |
| `7` | `RUNNING` |
| `8` | `UNKNOWN` |

消费约束（来自 FR-004，不在此重述判据）：

- 存在活动 watch target 时 `loop_state` 与 watcher 判定**逐字一致**且 `verdict_source=watcher`；聚合器 MUST NOT 改写、降级或升级该判定。
- 无 watch target 时 `verdict_source=derived`，按上表子句次序取首个命中项；与状态脊 `last_verdict` 冲突只报嵌套 `spine.consistent=false`，不得静默择一。
- 子句 2–3 的“产物齐备”用文件侧完整性（目录/非空），子句 5 的 TIMEOUT 在活进程下仍判 `TIMEOUT`，处置按动作表落到 `watch`。

## Probe 契约

`--probe <file>` 是**必需输入**：文件不可读、JSON 不可解析、形状不符一律退出码 `2`。提供 `--probe` 时 MUST NOT 读取本地状态脊 / 四件套 / 产物 / git 证据，MUST NOT 调用本地 watcher；与 `--spine` / `--state-dir` / `--spec-dir` / `--repo` / `--watch-script` 同时出现一律退出码 `2`（互斥）。

| 形状 | 必需键 | 输出 |
|------|--------|------|
| (a) 快照信封 | `schema_version=1`、`watch_verdict`、`evidence` | 逐字消费 probe 的 `spine` / `registry` / `watch_verdict` / `evidence`；本地只重算 `interruptions` / `recovery_action` / `false_completion` / `missing_artifacts` / `spine.consistent`；`loop_state` 在 `watch_verdict.present=true` 时取 probe verdict，否则走 derived；`evidence_source=probe` |
| (b) 最小可达性 | `schema_version=1`、`reachable=false`、`reason` | `loop_state=STALLED`、`loop_state_reason=remote-unreachable`、`interruptions[]` 含 `remote-unreachable`、动作 `stop`；全部信号与 artifacts / commits 记 `missing`，`watch_verdict.detail=probe-unreachable` |

拒绝路径（均退出码 `2`）：不可解析、`schema_version≠1`、形状 (b) 的 `reachable=true`（无可求值证据）、probe 的 `line_id` 与 `--line-id` 不一致、缺 `schema_version`、两种形状都不匹配、以及与本地路径参数并用。未知字段一律忽略。

probe 模式下不执行本地 git 证据计算，因此 `uncommitted_artifacts=[]` 是“本次未计算”，不是“已全部提交”；`paths.state_dir` / `spec_dir` / `repo` / `spine` 全为 `null`，只有 `paths.probe` 指向输入文件。

## 恢复动作建议

`recovery_action` 是封闭集 `none` / `watch` / `verify` / `resume` / `retry` / `stop` 中的恰好一个，对相同输入可复现。**候选行号与先后次序的 owner 是中断与动作契约 C-46**；本表只记录引擎的落地读法（含 C-46 明文要求的“行 8–10 不重判 STALLED / REENTRY_REQUIRED”，以及 C-47 对 `resume` / `retry` / `stop` 三类候选的上限改写）。

| 顺序 | 触发面 | 动作 | `reason` |
|------|--------|------|----------|
| 1 | `not-dispatched` | `none` | `not-dispatched` |
| 2 | 远端不可达（probe 形状 b） | `stop` | `remote-unreachable` |
| 3 | `loop_state=UNKNOWN`（非未派发） | `stop` | `evidence-gap` |
| 3a | `stale_signals` 非空且 state dir 无法隔离（未解析 / 不存在 / 不可写） | `stop` | `stale-unisolated`（`preconditions` 说明不可隔离原因，`requires_explicit_decision=true`） |
| 4 | `unwatched` ∨ `deadline-overrun-live` ∨ `RUNNING` ∨ 活进程 `TIMEOUT` | `watch` | `deadline-overrun-live` / `unwatched` / `running` |
| 4b | `lifecycle-spine-violation` 形态 | `stop` | `lifecycle-spine-violation` |
| 5 | `DONE` ∧ `commit_required=false`（含 `commits.status=na`） | `verify` | `done-complete` |
| 6 | `DONE` ∧ `commits.value_state=unknown` | `verify` | `commit-baseline-unknown` |
| 7 | `DONE` ∧ 产物齐备 ∧ 提交齐备 | `verify` | `done-complete` |
| 11 | `STALLED` ∨ `REENTRY_REQUIRED` | `stop` | `stalled-handoff` |
| 8 | 产物齐备 ∧ 末行非 `ANOMALY:` ∧（末行哨兵 ∨ salvage 完整记录） | `resume` | `salvage-accepted` / `artifacts-uncommitted` |
| 9 | 产物齐备 ∧ 无末行哨兵 ∧ 无完整 salvage | `retry` | `salvage-not-recorded` |
| 10 | `false_completion=true` | `retry` | `false-completion` |
| 12 | 其余终态（`INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL`） | `retry` | `terminal-retry` |
| 13 | 兜底（终态与产物/提交证据相互矛盾） | `stop` | `evidence-gap` |

门与上限：

- **C-47 尝试上限**：`attempt` 已知且 `attempt ≥ retry_limit` 时，候选为 `resume` / `retry` / `stop` 的一律改写为 `stop`（`reason=attempts-exhausted`）——按 C-47 字面清单执行，已是 `stop` 的候选同样改标，其原 `reason` 让位于上限事实。`watch` / `none` / `verify` 不受此限。`attempt` 未知时 MUST NOT 给 `resume`：降级 `retry`，`recovery_decision.blocked_by` 记 `attempt-unknown`。
- **C-48 salvage 门**：仅当状态脊同时具备 `salvage=accepted`、非空 `salvage_evidence`、非空 `salvage_at` 才算“完整记录”；否则按未记录处理，候选不得为 `resume`。`resume --salvage --evidence` 的第一趟写同时写入 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at`（在提交之前）。
- **C-49 只建议**：快照的 `stop` 只是建议——不杀进程、不删证据、不移除 worktree；活进程的 `TIMEOUT` 优先落 `watch`，停线只能在最终快照与用户显式决定之后由 `recover stop --apply` 执行。
- `recovery_decision` 始终内嵌 `action` / `reason` / `preconditions[]` / `blocked_by[]`（以及记入记录的 `requires_explicit_decision`），且 `action` / `reason` 与顶层 `recovery_action` / `recovery_reason` 相等。`blocked_by` 非空时必须能解释“为什么没采用更高优先级动作”。
- **reason 词表封闭**：快照侧 `not-dispatched` / `remote-unreachable` / `evidence-gap` / `unwatched` / `deadline-overrun-live` / `running` / `done-complete` / `commit-baseline-unknown` / `stalled-handoff` / `salvage-accepted` / `artifacts-uncommitted` / `salvage-not-recorded` / `false-completion` / `terminal-retry` / `attempts-exhausted` / `stale-unisolated` / `lifecycle-spine-violation`；`recover` 侧另含 `no-run-identity` / `window-unknown` / `action-changed` / `salvage-evidence-not-locatable` / `implement-code-uncommitted` / `attempt-unknown` / `path-out-of-stage` / `unmerged-entries` / `missing-context`。MUST NOT 使用词表外 `reason`（`detail` 可给补充诊断文本）。

## `check-spine` 校验规则

`--action check-spine` 是只读校验动作：读状态脊（显式 `--spine` 或 Registry 条目解析），严格校验 fenced 机读段并输出 `schema_version=1` 信封（`action="check-spine"`、`applied=false`、`result=pass|failed`、`steps=[]`、`reason=valid|spine-invalid`、`violations[]`、`spine_path`）。退出码：0 = pass；1 = 违规；2 = 必需输入不可读/用法错误。

规则摘要（严格解析器，独立于宽松快照读取）：

- **fence 与行规则**：`<!-- loop-state:begin -->` / `<!-- loop-state:end -->` 恰一对应（缺失 → `machine-segment-missing`；end 先于 begin → `malformed-fence` 不崩溃）；机读行必须 `key: value`（`malformed-line`）；键唯一（`duplicate-key`）；禁止裸 `state:`（`bare-state-key`）；键必须以 `spine_` 开头（`non-spine-key`）；值非空（`empty-value`）；未知 `spine_*` 键保留且不报违规。
- **schema 与取值域**：`spine_schema` 必须 `v1`（`schema-unsupported`）；`spine_state` 必填且在封闭集（`state-missing` / `invalid-state`）；`spine_stage` 属于八个已知阶段（`invalid-stage`）。
- **类型与逐状态必填**：`spine_attempt` 非负整数、epoch 正整数、`spine_last_verdict` 属于 watcher 判定集、`spine_evidence` 至少一个非空指针；逐状态缺必填字段 → `missing-required-field`；`retrying` 要求 `attempt > 0`（`invalid-attempt`）；salvage 一致性（`incomplete-salvage` / `unexpected-salvage-fields`）；状态/判定矛盾 → `verdict-state-conflict`。
- **身份校验**（仅 `--repo` 可读且键存在时）：`spine_branch` 对 `git rev-parse --abbrev-ref HEAD`（`branch-mismatch`）；`spine_stage_base_commit` 可解析且为 `HEAD` 祖先（`base-commit-mismatch`）。
- **违规码封闭表**：共 23 码，运行期唯一机器权威是 `.specify/scripts/loop-state.py` 的 `VIOLATION_CODES`（含 `machine-segment-missing`、`malformed-fence`、`schema-unsupported`、`verdict-state-conflict`、`branch-mismatch`、`base-commit-mismatch` 等）；输出顺序按规则序 C-03→C-10。
- **legacy 分工**：legacy 无 fence 脊在 `check-spine` 被拒（`machine-segment-missing`），在 `snapshot` 降级求值（`schema=legacy`）；两者都不改写脊。
- **只读与 `--out`**：除显式 `--out`（realpath 必须落在 state dir / repo 之外，否则 exit 2 且不留文件；合法目标原子写且与 stdout 相同）外零写。

## 恢复程序（`recover`）

`--action recover` 复用快照裁决（`recovery_decision` 内嵌）；`action` 为动作封闭集 `none` / `watch` / `verify` / `resume` / `retry` / `stop` 中恰好一个；`result` 为结果封闭集 `dry-run` / `applied` / `already-applied` / `locked` / `refused` / `failed`；退出码 0 = 成功（dry-run / applied / already-applied 与成功 stop）、1 = refused / locked / failed、2 = 参数错误或必需输入不可读不可解析（不复用 watcher 10–16）。**默认 dry-run 零写、零提交、零移动、零加锁**，输出与 `--apply` 相同的动作、reason 与 `steps[]` 计划；只有显式 `--apply` 才落盘。

- **专用旗标**：`--apply`、`--salvage`、`--evidence <ref>`（可重复）、`--window <int>`、`--lock-wait <float>`（缺省 `2.0`，非负）、`--break-lock`；非 `--action recover` 出现任一 → exit 2；`--salvage` 须带至少一个 `--evidence` 且仅裁决动作（含重分类后）为 `resume` 时合法（`retry(salvage-not-recorded)` 且末行非 `ANOMALY:` 时重分类为 `resume(salvage-accepted)`）；`--evidence` 仅随 `--salvage`；`--break-lock` 仅随 `--apply`；`--window` 仅在动作（含重分类后）为 `watch` 时合法，缺省取快照 `thresholds.window`，两者皆缺 → `refused(window-unknown)` exit 1 零写。
- **输入拒绝（dry-run 与 `--apply` 同拒，零写）**：缺失/空/占位 `run_id`（`run-unknown`）→ `refused(no-run-identity)`；salvage 证据全不可定位 → `refused(salvage-evidence-not-locatable)`；窗口未知 → `refused(window-unknown)`；缺 `state_dir`/`stage`/`repo`/`spec_dir` → `refused(missing-context)`。
- **零写动作**：`none`（仅 `reason=not-dispatched`）与 `verify`（`loop_state=DONE` 是完成候选，交回 U4）即使 `--apply` 也零写零锁，返回 `already-applied`、`applied=false`；`watch --apply` 只刷新 `watchbeat-<line>-<stage>`（单行空格信封 `run=<run_id> stage=<stage> window=<int> at=<epoch> event=watch-return`，原子替换），新鲜同 run/stage 标记已存在 → `already-applied`，不写脊、不写恢复记录、不递增 attempt、不提交。
- **`resume`**：只按显式路径提交该阶段归属（Stage Artifact Map）且未提交的现有文件，绝不整树暂存；绝对路径/`..`/越界 → `refused(path-out-of-stage)`；未合并条目/冲突 → `refused(unmerged-entries)`；repo/spec_dir 未解析 → `refused(missing-context)`；整次拒绝且无部分提交；无未提交产物不建空提交；`attempt` 缺失时降级 `retry(attempt-unknown)`；`stage=implement` 检出未提交代码/测试 → 改写 `retry(implement-code-uncommitted)`；提交消息 `docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)`；`--salvage` 第一趟写先记 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交。
- **`retry`**：把旧 `status` / `pid` / `heartbeat` / `hook-event-<stage>.json` / `watchbeat` 逐文件 `os.replace` 移入隔离目录 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`（`attempt` 为递增前值、缺失按 0；`epoch` 为 UTC 秒；同名冲突 `-1`、`-2`… 顺延，既有目录绝不覆盖；删除数恒为 0；log 永不移动）；全部移动成功后才写 `spine_state: retrying`、`spine_attempt: <最近 attempt+1>`、`spine_retry_reason`、`spine_evidence` 并回填恢复记录 `applied`；部分失败 → `failed` exit 1，回报 `moved[]`/`remaining[]` 且不递增。
- **`stop`**：先写 `spine_state: stalled` + `spine_stall_reason` + `spine_evidence` + `spine_stage` + 恢复记录 `pending`，再在 state dir 内生成一份上送件 `handoff-<line>-<epoch>.md`（同名冲突唯一后缀、每事件一份永不覆盖；四要素：发现了什么 / 为何吃重（`derived=true`）/ 中间产物逐项可定位 / 2–3 个可选处置；watcher 快照字段 `verdict`/`pid`/`heartbeat`/`rc`/`reason`/`grace_expired` 不可得写 `null`；`process_action=none`），回填 `spine_recovery_result=applied` 与 `spine_handoff_path`。绝不发送信号、删证据/日志、移除 worktree 或 push；`requires_explicit_decision=true` 当且仅当 `action=stop` 且（`loop_state=TIMEOUT` 且 `pid_alive is True`，或 `reason=stale-unisolated`）。重复 stop：已 `applied` 且上送件存在 → `already-applied`；上送件缺失 → 重建并返回 `applied`。
- **恢复记录（状态脊机读字段）**：全部带 `spine_` 前缀：`spine_recovery_action`（`resume`/`retry`/`stop`）、`spine_recovery_result`（封闭集 `pending`/`applied`/`failed`）、`spine_recovery_at`（ISO-8601 UTC）、`spine_recovery_run_id`、`spine_recovery_attempt`（十进制数值字符串；`resume` 仅当 attempt 已知才成立）、`spine_recovery_reason`，可选 `spine_recovery_failed_step`（失败时）与 `spine_handoff_path`（stop 时）。`watch` / `verify` / `none` 不写恢复记录。`--apply` 先写 `pending` 再执行副作用，成功后回填 `applied`，失败回填 `failed` 与失败步骤；状态脊写入采用同目录临时文件 + flush + fsync + `os.replace`，fence 外散文逐字节保留，缺 fence 追加带 `spine_schema: v1` 的机读段，未知 `spine_*` 键保留，置 `retrying`/`stalled` 时移除冲突的 `spine_last_verdict: DONE`。
- **幂等与失败可见**：幂等命中 = `spine_recovery_result=applied` + 同 `action` + 同 `run_id`（stop 另需 `spine_handoff_path` 文件存在）→ `already-applied`、`applied=false`、零副作用且不取锁；`pending`/`failed` 不短路重入；幂等短路仅对 `--apply` 生效。失败（暂存/提交失败、部分移动失败、脊写失败、上送件写失败）→ `result=failed`、exit 1、`applied=false`、`detail.failed_step`，脊可写时回填 `spine_recovery_result=failed` + `spine_recovery_failed_step`，不被 `already-applied` 掩盖也不自动重试。缺失保持 `missing`、未知保持 `unknown`，无法判定分支落 `stop` 带原因上送，绝不猜测 `resume`。
- **同线锁**：每次需要写入的 `--apply`（`watch`/`resume`/`retry`/`stop`）在重估与应用前获取 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL`，0644），holder JSON 键为 `pid` / `start` / `run_id` / `at` / `action` / `stage`；竞争时有界轮询 `--lock-wait` 秒，超时返回 `result=locked`、exit 1 并附 `detail.holder`（原样 holder JSON；不可读时 `{"path": …, "unreadable": true}`）；`locked` 与 `already-applied` 严格区分。陈旧锁 MUST NOT 自动清理；只有显式 `--break-lock` 才把旧锁 `os.replace` 移入 `attempts/lock-<epoch>-<line>/`（唯一目录名）后重取，绝不 unlink 旧锁。持锁后 MUST 重新求值快照；`recovery_action` 变化 → `refused(action-changed)` exit 1、`detail.current_action` 记新动作、无副作用并释放自身锁。正常结束只释放自身持有的锁（比对 `pid`/`start`/`run_id`，不匹配或不可读则保留）；dry-run 从不加锁；`verify`/`none` 与输入拒绝不取锁。每次调用只操作自身 `line_id` 的路径与锁，无 manifest/批量判定/共享可变聚合（两线并发互不干扰）。
- **`--out`**：复用 realpath 边界（落在 state dir / repo 内 exit 2 且不留文件），合法目标原子写入且内容与 stdout 信封相同。

## 驱动者生命周期与 watchbeat 写入契约

驱动者（加载驱动手册的根 super agent）的生命周期义务与 watchbeat 写入义务（规则全文同时写入 `SKILL.md` Hard Requirements）：

- **同回合派发+监听**：U2 派发与首个 U3 监听窗口 MUST 在同一驱动回合内启动；只派发不监听属生命周期违规。
- **结束会话前先写脊**：驱动者确须结束会话前 MUST 把状态脊写为 `stalled` 或 `reentry-required`（含当前阶段、已试次数、最近判定与证据指针）并显式上报；静默退出不是合法输出。
- **watchbeat 写入义务**：驱动者在每个 U3 窗口开始写 `<state-dir>/watchbeat-<line>-<stage>`（`event=watch-window`）、窗口返回刷新（`event=watch-return`）；单行空格信封字段为 `run=<run_id>`、`stage=<stage>`、`window=<整数秒>`、`at=<整数 epoch>`、`event`；写入 MUST 原子覆盖（临时文件 + 替换或单行短写）。该标记**只证驱动者存在**、不是存活证据、不参与完成/存活判定（也不参与 `loop_state`、`DONE`、attempt 计数或任何 watcher 判定）。`snapshot` 只读消费不写；`recover watch --apply` 只刷新 `event=watch-return`（不写脊、不写恢复记录、不递增 attempt）。watch 判定与阈值的唯一 owner 仍是 `references/watch-model.md`。
- **`check-spine` 调用点**：`check-spine` 在每次 U2 派发前与写 `stalled` 前运行，并在写 `reentry-required` 前同样运行；非零结果阻断该动作并把校验结果记录到状态脊（以脊散文或未知 `spine_*` 字段记录，不新增被校验器要求的必填键）。

### 上下文预算与阈值前交接（context budget & pre-threshold handoff）

本小节是 driver 上下文预算纪律与阈值触发语义的详细 owner；`SKILL.md` Hard Requirements 只给运行期指针/摘要，其他文件只引用本小节，不复制阈值表，调优 MUST 只改本小节并同步守卫字面量。

- **禁止整份回读（CB-02）**：driver MUST NOT 把 `raw-*.jsonl`、大 `log-*.log` 或整份 evidence 原文读入自身会话上下文；例外仅限当前编辑目标，或低于 `.specify/shared/guidelines/token-efficiency.md` § 小文件阈值，或按该文件 § 升级阶梯逐级升级并记录理由。
- **摘要来源与上限（CB-03）**：driver 消费 watcher 状态、verdict、evidence 或日志时 MUST 只消费脚本摘要、verdict 计数/失败名、`git diff --stat` 或 `loop-state.py --action snapshot` 的字段投影；每个 driver 工具输出的摘要规模 MUST 不超过 `.specify/shared/guidelines/token-efficiency.md` § 小文件阈值（只以指针引用，不复制阈值表），超限读取仅按 CB-02 例外处理。
- **投影恢复（CB-04）**：窗口返回或阶段边界时 driver MUST 用脚本摘要或 `loop-state.py --action snapshot` 投影恢复状态上下文，MUST NOT 重读整份日志或 raw 流来“恢复现场”；`snapshot` 只读语义保持不变。
- **阈值触发（CB-05，单点 owner）**：driver 观测到上下文使用达到配置窗口的 **80%** 或宿主触发一次压缩事件时（二者先到为准）MUST 在继续下一阶段/下一监听窗口之前执行下面的交接投影；该阈值数值与触发语义单点定义在本小节，其他文件只引用本小节，调优 MUST 只改本小节并同步守卫字面量。
- **客户端中性与边界节奏（CB-06）**：触发规则 MUST 客户端中性，不要求任何客户端专有字段（仓内未定义的字段一律不得作为必需输入）；宿主可观测上下文比例或压缩事件时按 CB-05 触发；宿主不暴露此类读数或信号时，driver MUST 在每个阶段/包边界检查点强制执行同一交接投影，并在收到压缩事件时立即执行；MUST NOT 要求客户端 API 扩展，也不得凭猜测声明未达阈值。
- **状态脊交接记录（CB-07）**：交接 MUST 写入既有状态脊机读 fence（`<!-- loop-state:begin -->` … `<!-- loop-state:end -->`），携带键集：`spine_schema: v1`、`spine_state: reentry-required`、`spine_stage`（八个已知阶段之一）、`spine_attempt`（非负整数）、`spine_last_verdict`（watcher 判定集 `RUNNING/DONE/INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL` 内任一；`reentry-required` 接受任意已记录判定）、`spine_evidence`（至少一个非空指针的逗号分隔列表）与 `spine_next_action`（driver 必填；`next_action` MUST 写作 `spine_next_action`，作为未知 `spine_*` 键被保留且不报违规）。`check-spine` 对 `reentry-required` 的逐状态必填集合恰为 `spine_stage`、`spine_attempt`、`spine_last_verdict`、`spine_evidence`（加上全局 `spine_schema`/`spine_state` 共六键，不含 `spine_next_action`）；非 `spine_` 前缀键触发 `non-spine-key`，空值触发 `empty-value`，缺必填键触发 `missing-required-field`。MUST NOT 新建第二状态存储、第二台账或守护进程。
- **写前校验（CB-08）**：`check-spine` 在既有“每次 U2 派发前与写 `stalled` 前运行”之外扩展为写 `reentry-required` 前同样运行；非零结果阻断该交接动作并把校验结果记录到状态脊（以脊散文或未知 `spine_*` 字段记录，不新增被校验器要求的必填键）。既有 `check-spine` 退出码 0/1/2 与 `result=pass|failed` 语义不变。
- **重入复用与在跑工作保持（CB-09）**：交接后续跑 MUST 复用既有 `loop-state.py` 的 snapshot / check-spine / recover 与 `reentry-required` 重入通道；MUST 保留运行中子进程身份（不 kill 子进程、不丢 runner 身份、不删证据）；MUST NOT 重派已完成阶段（续跑状态只从状态脊/既有记录读取，不依赖会话记忆）；MUST NOT 新建第二状态存储、第二台账或守护进程；既有 `snapshot` 只读与 `recover` 默认 dry-run（零写零锁零提交，只有 `--apply` 才落盘）语义保持不变。
- **置 `reentry-required` 而非 `stalled`（CB-10）**：上下文预算/边界交接 MUST 置 `spine_state: reentry-required`，不得置 `stalled`（`stalled` 仍需 `spine_stall_reason` 且与 `DONE` 判定冲突，只用于停线上送）；`reentry-required` 下 `spine_last_verdict` 接受任意已记录判定，不得额外强制 RUNNING 冲突规则——既有 `check-spine` 的 `verdict-state-conflict` 判定只适用于 `done`/`retrying`/`stalled`/`running`，不适用于 `reentry-required`。
- **晚到或后台化 watcher 结果重导（CB-11）**：watcher tool_result 晚于窗口/期限交付或被宿主移入后台时，driver MUST 用 `watch-target.sh --once` 与 `loop-state.py --action snapshot` 重新导出权威状态并按既有 U4/U5 规则路由：不把晚到的 `DONE`/`FAILED`/`ANOMALY` 误判为超时，也不因窗口到期伪判完成；收到 `TIMEOUT` 后先跑一次 `--once` 最终快照，`pid=alive` 且 `heartbeat=fresh` 时不得仅凭 TIMEOUT 停线或杀进程。HR4（先写脊后动）、HR5（同回合派发+监听、结束会话前写 `stalled`/`reentry-required`）、HR9（监听命令携带字面量递增 `--iter`）原文与 watcher 判定状态机/退出码 10–16 MUST 保持不变。

## 退出码与只读边界

- 退出码封闭集：`0` 求值成功（任何 `loop_state` 都是数据，不编码为退出码）、`1` 拒绝 / 校验失败 / 锁竞争 / 应用失败、`2` 参数错误或必需输入不可读不可解析。
- watcher 的判定码 `10–16` 是**数据**：只写入 `watch_verdict.exit_code`，本入口不复用、不重定义。
- 快照不写状态脊、四件套、Registry 或工作树，也不改 mtime；`--out` 是唯一写路径，目标与父目录先 `realpath` 再与解析后的 state dir / repo 比较（比较先于创建临时文件），落在其内以退出码 `2` 拒绝且不留文件；写入走同目录临时文件 + 原子替换，内容与 stdout 信封相同。

## 引用关系

- 摘要是本文件入口表的引擎落读；运行入口与参数/退出码契约的机器权威是 `.specify/scripts/loop-state.py` 与 `--help`。
- 中断形态与恢复动作条款：本文件 §八类中断形态、§恢复动作建议、§`check-spine` 校验规则、§恢复程序（`recover`）与 §驱动者生命周期与 watchbeat 写入契约。
- 产物映射与提交证据读法：§Stage Artifact Map；信封字段与不变量：§Derived Mapping 与 §证据读取契约。
- watch 判定语义：`references/watch-model.md`（owner）。派发与阶段 prompt：`references/stage-prompts.md`。U4 核验清单与 plan-owned 集合：`references/stage-prompts.md` § Independent Verification、`references/efficiency-model.md` §3.1。
- `SKILL.md` 与其它 references MUST 引用本文件的章节，不复制上表。
