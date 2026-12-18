# Contract: 兼容边界、双身份、文档与测试守卫（C-58…C-70）

**Scope**: Feature 065 剩余切片 065b/065c 的非回归边界、Script Interface 契约、文档与镜像义务、测试模块与变异演练、范围闭合。
**Owner note**: 既有非回归契约（NR-01…NR-14）与测试矩阵（NR-15…NR-21）的语义来源为 `.specify/specs/065-loop-interruption-recovery/contracts/non-regression-and-tests.md`；测试唯一入口与预算规则 owner 是 `AGENTS.md` § Testing 与 `.specify/shared/guidelines/test-execution-efficiency.md`；镜像机制 owner 是 `scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS`。

## 1. 非回归边界

- **C-58**: 既有 065a 行为 MUST 保持零回归：`snapshot` / `--probe`（两形状、互斥 exit 2）/ `--self-test` / derived `loop_state` 映射 / Stage Artifact Map / `recovery_decision` 结构 / `schema_version=1` 既有字段语义与退出码 `0/1/2` 阶梯不变；增量字段只允许追加（含 `thresholds.window` 与新增 `interruptions[]` 条目）；既有六类形态夹具的 `loop_state`、形态条目与动作裁决与升级前一致。(FR-016, SC-009)
- **C-59**: 不修改以下 owner 面：`skills/external/sdd-loop-driver/scripts/watch-target.sh`（判定状态机、信号优先级、退出码 0/10–16、`--self-test` 用例与阈值缺省保持不变）、`skills/external/sdd-loop-driver/scripts/line-registry.py`（Registry/lease/reservation/ownership 语义与字段不变）、`references/watch-model.md`（watch 判定唯一 owner，不写恢复规则）；不改各 `/speckit.*` 阶段命令内部流程、三段骨架、哨兵字面量、确认门与 fast-fail 纪律。(FR-016, FR-019, SC-009)
- **C-60**: 零新增机制与依赖：只使用 Python 3.8+ 标准库与既有 git CLI；不新增第二套状态感知/恢复机制、第二个引擎、第二份状态存储、常驻服务/daemon、外部服务、模型调用或网络依赖；不自动 push/merge/删分支/改远端历史、不 kill 进程、不删日志/信号/worktree、不自动清理 stale lock、不静默修复证据缺口（隔离只能移动、清理只能显式）。(FR-020, SC-010)

## 2. 钉值测试更新边界与 Script Interface

- **C-61**: 既有测试断言 MUST NOT 被削弱；唯一允许并必须的更新是 `tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope`：它从钉住结构化拒绝（`reason=not-implemented-in-065a`、`owner=065b/065c`、exit 1）更新为已实现行为断言——`--action check-spine` 不再返回拒绝信封（合法脊 → `result=pass`、exit `0`；违规脊 → `result=failed`、exit `1`），`--action recover` 不再返回拒绝信封（无 `--apply` → 合法 dry-run 或输入拒绝，`result ∈` 封闭集且 `reason != not-implemented-in-065a`）；该更新在实现提交与收尾汇总显式披露，参数化不再以 `owner=065b/065c` 为期望。其余既有断言（含 help/退出码/watcher DATA 10–16/派生映射三向比对/Stage Artifact Map 五维/镜像列表/硬需求只读）保持不变。(FR-016, SC-009)
- **C-62**: Script Interface Contract：新增旗标（`--apply`、`--break-lock`、`--evidence`、`--lock-wait`、`--salvage`、`--window`）MUST 进入 `_SIG_DECLARED` 与 `--help` 选项词表（排序与现有形态一致）；`-h`/`--help` 零副作用并展示三动作、退出码阶梯语义、watcher `10–16` 数据声明与 dry-run 缺省；`--version` 单行 `<script-name> <framework-version>` 退出 0；未声明选项（含 `--` 之后的选项形式 token）MUST 非零退出且不触达主动作；`--help` 不再声称 `recover`/`check-spine` 返回拒绝信封。(FR-007, SC-003)
- **C-63**: 文档落点：`skills/external/sdd-loop-driver/SKILL.md` 的 Hard Requirements（生命周期 four 条与 `check-spine` 调用点、`recover` 默认 dry-run/`--apply` 纪律）与 References 行（`references/state-awareness.md` 描述更新为八类检测与恢复 owner）；`skills/external/sdd-loop-driver/references/state-awareness.md` 更新入口表（删除「拒绝态」行改为 `check-spine`/`recover` 调用形态）、删除两类形态「保留不检测」行与「隔离归 065c」推迟注记、增加 `check-spine` 规则与违规码指针章节、恢复动作/锁/隔离/上送件/恢复记录字段章节、生命周期与 watchbeat 写入章节；`docs/reference/skills/sdd-loop-driver.md` 更新入口/动作面/与 watcher 和 Registry 的关系（不再称结构化拒绝）；`references/stage-prompts.md` 仅允许最小指针增补（如在 U2 派发前与 Stall Handling 处指向 `state-awareness.md` 与 `check-spine` 调用点，保留 `retry_limit`/超时缺省 owner）；文档取值与代码一致。(FR-006, FR-017, SC-008)

## 3. 双身份与镜像

- **C-64**: 全部行为与文档编辑先落框架源 `skills/external/sdd-loop-driver/`；`.specify/skills/sdd-loop-driver/` 由 `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` 再生成，MUST NOT 手改镜像；验证以 `--check --only skills/external/sdd-loop-driver` 零漂移（判据为相对编辑前实测基线的 NEW drift 为零；基线见 `plan.md` § Mirror Obligations）。`docs/reference/skills/sdd-loop-driver.md` 与测试/规格子树无镜像。(FR-017, SC-008)

## 4. 测试矩阵、变异演练与自测

- **C-65**: 测试落点（全部经唯一入口运行）：
  - `tests/unit/test_loop_state_spine_recovery.py`（新）——`check-spine` 合法/违规矩阵（缺 fence、`malformed-fence`、schema 不支持、重复键、裸 `state:`、非 `spine_` 键、空值、非法枚举、逐状态缺字段、salvage 一致性、状态/判定矛盾、身份不符）、两类新形态正/逆样本（planned: `test_heartbeat_stalled_warning_and_inverse_samples`、`test_lifecycle_spine_violation_and_exclusions`）、I1–I8 顺序与动作阶梯插入（planned: `test_interruption_order_i1_i8_and_ladder_insertion`；stale-unisolated / lifecycle / salvage 重分类 / implement 改写）与纯逻辑隔离/锁辅助。
  - `tests/contract/test_loop_state_check_spine_contract.py`（新）——`check-spine` CLI 边界、信封与退出码 `0/1/2`、违规码封闭表逐码、`--out` 边界、身份校验（临时 git repo）、只读 mtime 审计与 legacy 脊分工。
  - `tests/contract/test_loop_state_recovery_contract.py`（新）——`recover` 信封字段与 `result` 封闭集、旗标合法性矩阵（exit 2 情形）、dry-run 零写、无 run 身份拒绝、`verify`/`none` 零写、`watch` 刷新/窗口未知、`--help`/`--version`/`_SIG_DECLARED`/未声明选项（含 `--` 后）、文档与镜像/owner reference 一致性、`--self-test` 输出契约。
  - `tests/integration/test_loop_state_recovery_matrix.py`（新）——临时 git 仓库夹具：`resume` 提交路径集合/拒绝/无变更/salvage/implement 特例/重复执行、`retry` 隔离目录/部分失败/零删除/重复执行、`stop` 上送件四要素 + watcher 字段 + `process_action=none`/不杀进程/显式决定位/重复重建、`watch` 刷新与 `already-applied`、锁竞争/`--break-lock`/`action-changed`/两线并发、065a 快照回归对照与缺失/未知证据。
  - `tests/contract/test_loop_state_contract.py`（改）——仅 C-61 的钉值更新。
- **C-66**: 变异演练 MUST 记录于 `verification.md`（或阶段证据）：分别移除「无 watcher 检测（`unwatched`）」、「旧信号隔离（`retry` 移动）」、「salvage 门（未记录 salvage 不得 `resume`）」任一行为时，至少一条具名测试转红（删去行为后运行该测试并记录红跑）；只在通过路径运行的绿为失败演练；每个新检查配逆样本（含心跳新鲜、有存活证据的 running 脊、可写状态目录下的 stale、空目录/无哨兵/非 `--apply` 等不触发或零写反例）；既有 `watch-target.sh --self-test` 与 065a 快照/Registry 兼容测试保持绿色。(FR-018, SC-009)
- **C-67**: `--self-test` 更新：移除既有 `REFUSAL_OWNER` 拒绝循环（`REFUSAL_OWNER` 退化为空映射兼容缝）；新增 `check-spine` 通过/违规用例与 `recover` 关键路径用例（dry-run 零写、salvage 门、锁竞争/`--break-lock`、retry 隔离、stop 上送件、watch 刷新），不依赖真实进程或网络；保持 `ok <name>` / `FAIL <name> — <detail>` 行形态与末行 `SELF-TEST: N passed, M failed` 及退出码语义（全部通过才 exit 0）。(FR-018, SC-003)
- **C-68**: 兼容夹具与无副作用约束：测试以 `tmp_path` 自建状态目录/临时 git 仓库；覆盖 legacy 无前缀脊与全 `spine_` 前缀脊两种读取；`--out` 边界与 probe 互斥等 065a 契约测试保持通过；新增测试确定性、无网络、无外部服务、不写调用仓库状态；不新增 env 变量或全局单例状态。(FR-016, FR-018, SC-009)
- **C-69**: 测试执行唯一入口为 `bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`，缺省 xdist 形态 `-n <effective> --dist load`，测试路径与参数原样转交）；失败名基线差用 `comm -13` 与冻结基线比较并记录；不得直接调用解释器级 pytest 命令；新增测试须被 runner 正常收集并在默认并行档稳定通过。(FR-018, SC-009)
- **C-70**: 范围闭合：变更集限于 `plan.md` § Expected Artifact Set 声明的框架源、运行时镜像、owner 文档/引用、测试模块与规格产物/证据类；不新增 Feature 133 行/详情（绑定 Feature 065，clarify 已裁定）；不改写既有 065/065a 规格目录与 Feature 历史记录；`**Input**` 逐字承载在 plan 阶段不被改写；无第二套状态感知/恢复机制、无 daemon/外部依赖、无自动破坏性动作；`schema_version=1` 兼容仅追加字段。本特性流程 MUST 遵守 Gitignore Discipline（owner：`.specify/shared/guidelines/gitignore-discipline.md`）的两个校验点：首次写入仓库内 scratch/运行期路径前以 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>` 查询忽略状态（`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/` 再写；`notes/`、`test-evidence/` 等意图交付物/dated record 按类目放行）；staging/commit 前以 `python3 .specify/scripts/python/gitignore-gate.py classify`（候选路径分类门控，调用点接线 `.specify/shared/workflow/artifact-commit-step.md`）对显式候选路径门控，被拒候选 MUST NOT 暂存或提交。(FR-001, FR-016, FR-020, SC-010)
