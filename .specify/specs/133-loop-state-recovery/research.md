# Research — 133-loop-state-recovery（Phase 0：调研裁决与实测证据）

**Spec**: `.specify/specs/133-loop-state-recovery/requirements.md`（20 FR / 10 SC / 16 Assumptions / 8 Shared Strings；Clarifications 5 条已裁决）
**Date**: 2026-12-18
**Semantic source**: Feature 065 `requirements.md` B/C 区与五份契约（LS/RC/SP/SN/NR）；切片 065a 已交付信封/派生映射/产物映射为既定基座（`.specify/specs/065a-state-awareness/`）。
**Read-only external evidence**: ai-harness `.ah/specs/089-loop-state-interruption-lifecycle/requirements.md`（69 行）、`.ah/specs/090-loop-state-recovery/requirements.md`（72 行）与 `skills/external/ah-sdd-loop-driver/scripts/loop-state.py`（4836 行）。只作移植/对齐参考，非运行时依赖；冲突处按 133 requirements A-02 以 Feature 065 契约为准并记录。

## 1. Measured Evidence（2026-12-18，worktree `133-loop-state-recovery` 实测）

### M-01 — 既有引擎与 owner/文档锚点

- `wc -l` 实测：`skills/external/sdd-loop-driver/scripts/loop-state.py` 3262；`references/state-awareness.md` 171；`SKILL.md` 291；`docs/reference/skills/sdd-loop-driver.md` 145；`references/watch-model.md` 296；`references/stage-prompts.md` 491。
- 引擎锚点（`grep -n`）：`REFUSAL_OWNER = {"recover": "065c", "check-spine": "065b"}`（line 62）；`FORMS_065A` 六类（line 81）；`refusal_envelope()`（line 2115，`reason="not-implemented-in-065a"` line 2122）；`main()` 拒绝分支（line 3119）；`_SIG_DECLARED` 15 项（line 3210，不含任何恢复旗标）；`--action` choices 含 `snapshot/recover/check-spine`（默认 `snapshot`，line 3089；requirements § 现状锚点写作 3089 一致）。
- 既有测试规模：`tests/unit/test_loop_state_engine.py` 1619 行 / 58 个 `def test_`；`tests/contract/test_loop_state_contract.py` 751 行 / 21 个 `def test_`；`tests/contract/test_sdd_loop_driver_skill.py` 660 行 / 26 个 `def test_`。
- 运行实测：`python3 skills/external/sdd-loop-driver/scripts/loop-state.py --version` → `loop-state.py 0.0.22`（rc 0，单行）；`--help` → 当前参数面缺 6 个恢复旗标、退出码阶梯仍写「includes the 065a refusal envelopes」。

### M-02 — 镜像对子与基线

- `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` → `ok    skills/external/ == .specify/skills/ (35 files, byte-identical)`，rc 0。
- `MIRROR_PAIRS`（`scripts/python/sync-mirrors.py` line 93）：`skills/external → .specify/skills`（扁平，lenient，排除 `site`/`internal`）；`docs/` 无镜像。
- 本 spec 触达的镜像源为 `skills/external/sdd-loop-driver/scripts/loop-state.py`、`skills/external/sdd-loop-driver/references/state-awareness.md`、`skills/external/sdd-loop-driver/SKILL.md`（后两者已列 `MIRROR_FILES`，`tests/contract/test_sdd_loop_driver_skill.py` line 382–394）；`docs/reference/skills/sdd-loop-driver.md` 无镜像；`references/stage-prompts.md` 若仅增补最小指针亦在本对子内。

### M-03 — 阈值 owner 与可消费字段

- `bash skills/external/sdd-loop-driver/scripts/watch-target.sh --help` 的 `Defaults:` 行（line 97 / 232）：`window=200s, interval=3s, start-grace=30s, deadline-grace=120s, heartbeat-max-age=120s`；`watch-target.sh` 1404 行（不改）。
- 现有 `resolve_thresholds()`（loop-state.py lines 783–822）输出 `source`/`value_state`/`start_grace`/`deadline_grace`/`heartbeat_max_age`/`retry_limit`，**不含 `window`**；`watcher_defaults_from_help()` 已解析 `window`（line 775）但未透出 → 本设计把 `window` 作为追加字段透出（`thresholds.window`，不内置第二常量）。
- 心跳新鲜度在 `read_heartbeat_signal()` 用 `mtime_ns` 与 `thresholds.heartbeat_max_age` 计算（lines 978–1004）；阈值未知时 `fresh=null`，依赖阈值的形态不触发。
- watchbeat 读取字段：`run_id`/`stage`/`window`/`at`/`event`/`fresh`（lines 1006–1034）；新鲜度 = `now - at <= window + deadline_grace`（已知两者时）。

### M-04 — 环境与 RS 契约路径

- `git --version` → `git version 2.43.5`；`python3 --version` → `Python 3.11.11`；`pyproject.toml` line 7 `requires-python = ">=3.8"`。
- RS 表既引路径均实存：`scripts/bash/run-tests.sh`（19001 bytes）、`scripts/bash/common.sh`（17709 bytes）、`skills/external/sdd-loop-driver/scripts/watch-target.sh`（58778 bytes）、`scripts/python/sync-mirrors.py`（42287 bytes）。
- `scripts/bash/run-tests.sh` 与 `watch-target.sh --self-test` 本阶段未执行（文档型阶段，测试预算 `status=not-run-docs-only`）。

### M-05 — 现有 065a 状态脊读取与写入约定

- `read_spine()`（loop-state.py lines 718–753）读取 `pairs` 后仅按无前缀 `SPINE_FIELDS` 对齐，`spine_state` 单独按前缀读取；对 `spine_attempt` 等带前缀字段**当前不识别**。
- 既有测试夹具 `Workspace.write_spine()`（`tests/unit/test_loop_state_engine.py` lines 127–158）在 fence 内写 `spine_schema` / `spine_state` 前缀 + 其余无前缀键（`stage_started_at`/`attempt`/`salvage`…）；真实 ai-harness 2026-12 脊（`ai-harness/.ah/state/spec-kit-reconciliation-r3.md` lines 2–27）全量使用 `spine_` 前缀。
- 既有 `parse_spine_pairs()` 对重复键 first-wins；`check-spine` 的严格读取需独立解析以检出 `duplicate-key`（不能复用宽松读取）。

### M-06 — 事实影响搜索（全量见 `plan.md` § Fact Impact Sweep）

- `grep -rn --include='*.py' -F -e 'not-implemented-in-065a' tests/` → 1 命中：`tests/contract/test_loop_state_contract.py:152`（`affected`，须按 A-12 更新并披露）。
- `grep -rn --include='*.py' -E -e '065b|065c' tests/` → 2 命中：`tests/contract/test_loop_state_contract.py:141`（`affected`，同一拒绝钉值测试的参数化行）；`tests/unit/test_loop_state_engine.py:1464`（`coincidental`，失败消息措辞，断言在可写状态目录下仍成立）。
- `heartbeat-stalled` / `lifecycle-spine-violation` / `FORMS_065A` / `spine_recovery` / `--lock-wait` / `--break-lock` / `--salvage` 在 `tests/` 均零命中。
- `state-awareness.md` 文档锚点测试（`test_loop_state_contract.py` 的三向派生映射/产物映射/技能引用/文档值断言、`test_driver_stability_process.py` 的 `effective_reason` 断言、`test_sdd_loop_driver_skill.py` 的 `MIRROR_FILES`、`test_harness_triple_structure.py` 的 carrier 行）在保持既有章节/表不变的前提下 `coincidental`。

### M-07 — ai-harness 089/090 只读证据与差异

- 089 校验器既有词表（`ah-sdd-loop-driver/scripts/loop-state.py` lines 835–1050）：`machine-segment-missing`, `malformed-fence`, `malformed-line`, `duplicate-key`, `bare-state-key`, `non-spine-key`, `empty-value`, `schema-unsupported`, `state-missing`, `invalid-state`, `invalid-stage`, `invalid-integer`, `negative-attempt`, `invalid-epoch`, `invalid-verdict`, `invalid-evidence`, `missing-required-field`, `invalid-attempt`, `incomplete-salvage`, `unexpected-salvage-fields`, `verdict-state-conflict`, `branch-mismatch`, `base-commit-mismatch`（23 码）。
- ah 089 `do_check_spine` 信封：`schema_version, action, applied, result, steps, reason, violations, spine_path`；ah 090 `do_recover` 信封含 `operation, action, applied, result, steps, reason, detail, requires_salvage, requires_explicit_decision, decision, line_id, stage, spine_path, state_dir`；`PLACEHOLDER_RUN = "run-unknown"`（line 4122）。
- ah 089 差异点（按 133 requirements 对齐并记录）：
  1. `_fence_body_checked` 在 end marker 先于 begin marker 时 `text.index(FENCE_END, start)` 会抛 `ValueError`（crash）；本设计在索引前判序，稳定产出 `malformed-fence`。
  2. ah 的 `lifecycle-spine-violation` 额外排除 `pid_dead`；133 FR-005 / Edge Cases 的判据为「无存活进程、无新鲜心跳、无新鲜 watchbeat、无终态证据（或 `last_verdict` 与 running 矛盾）」，**不排除** `pid_dead`（死进程+无终态证据同样是生命周期违规警告）。取 133 判据。
  3. ah 的 `heartbeat-stalled` 使用 `ev_present(pid)` + `heartbeat.fresh is False` + 无退出记录，与 133 FR-004 一致，采纳。
  4. ah 的 `recover` 首写恢复记录为 `pending` 之后仅在动作末尾一次写 `applied`（未先落 pending）；133 FR-014 要求先写 `pending` 再执行副作用，本设计据此拆为「pending 写 → 副作用 → 回填 applied/failed」。
  5. ah 的 `watch` 缺省 window 为常量 `300`；133 澄清 Q-04 要求取解析后的 watcher `window` 阈值（未知时 `result=refused` / `reason=window-unknown`），本设计按 Q-04。
  6. ah 的 implement 未提交判断依赖 `uncommitted_artifacts`（对 implement 恒为空集）；本设计改为按 `IMPLEMENT_CODE_PATHSPEC` 做只读 `git status --porcelain` 检测（见 R-12）。
  7. ah 的 `--salvage` 仅在 `retry + salvage-not-recorded` 时重分类为 `resume`；本设计保留该重分类并在契约中写明合法性矩阵与 `ANOMALY:` 排除（见 R-10）。
- ah 真实状态脊（2026-12 样本）使用全 `spine_` 前缀键；ah `read_spine` 对前缀做剥离并兼容无前缀，与 R-05 读取适配一致。

### M-08 — Feature 065 / 058 依赖证据提取

- `.specify/features/065-loop-interruption-recovery.md`：`**Feature ID**: 065`，`**Status**: Planned`；无 `## Deferred` 节；`.specify/specs/065-loop-interruption-recovery/verification.md` 不存在（0 条抽取行）。
- `.specify/features/058-sdd-loop-driver.md`：`**Feature ID**: 058`，`**Status**: Implemented`；无 `## Deferred`。
- `.specify/specs/058-sdd-loop-driver/verification.md`：`SC-001_status=partial` … `SC-008_status=partial`（8 行，lines 15–43）+ `deferred_tasks=T031`（line 53）→ 9 条待处置抽取行（`058:SC-001_status`…`058:SC-008_status`、`058:deferred_tasks`）。

### M-09 — 基线门读数（本阶段开工前）

- `python3 .specify/scripts/python/validate-requirements.py .specify/specs/133-loop-state-recovery/requirements.md` → `status: ok`，0 error / 0 warning，403 lines / 30 definition rows / 8 shared strings，rc 0。
- `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/133-loop-state-recovery --stage requirements --repo .` → `decision=pass errors=0 advisories=0`，rc 0。
- flow-class lookup：`execution / - / source=declaration`（clarify 证据 `test-evidence/clarify-flow-class-lookup.txt`）。

### M-10 — 客户端中性约束（文档编辑护栏）

- `tests/contract/test_shipped_surface_client_neutrality.py` 以正则 `Feature \d{3}` / `.specify/specs/\d{3}-` / `.specify/features/\d{3}` 扫描 shipped roots（`templates/`,`shared/`,`skills/`,`agents/`）；`skills/external/sdd-loop-driver/references/state-awareness.md` **不在** `KNOWN_DEBT` 白名单 → 本次编辑该文档不得引入上述形态（用「065a 切片」「状态感知 owner」等中性措辞；既有 `065a-state-awareness` 路径形态不被该正则命中）。
- `tests/contract/test_harness_triple_structure.py` 以 `references/state-awareness.md` 的 §Stage Artifact Map 为 `driver-stage-artifacts` carrier；`test_loop_state_contract.py` 三向比对 §Derived Mapping 与 §Stage Artifact Map 表 → 两节表格保持原样（只追加其它章节/行）。

## 2. Decisions（R-01…R-16）

### R-01 承载形态：在既有 `loop-state.py` 单文件内扩展，保留既有动作默认值

- **Decision**: 065b/065c 全部落进 `skills/external/sdd-loop-driver/scripts/loop-state.py`（Python ≥3.8、标准库 + 既有 git CLI）；新增 6 个恢复专用旗标（`--apply`/`--salvage`/`--evidence`/`--window`/`--lock-wait`/`--break-lock`，不新增全局选项；运行身份取自快照信封 `run_id`），进入 `_SIG_DECLARED` 与 `--help`；保留 065a 的 `--action` 默认 `snapshot`（065a 已交付形态，FR-016 冻结快照面；不借机改变动作缺省）。
- **Rejected**: 新建第二引擎/模块文件（违反 FR-020、扩大镜像面与发布边界）；把恢复并进 `line-registry.py`（Registry 域属 Feature 064，须只读）。

### R-02 `recover` 复用同一快照求值器：以本脚本 `--action snapshot` 子进程求值

- **Decision**: `recover` 的求值阶段以同一脚本、同一解释器启动 `--action snapshot` 子进程（转发 `--line-id/--stage/--state-dir/--spec-dir/--repo/--spine/--probe/--watch-script/--start-grace/--deadline-grace/--heartbeat-max-age/--retry-limit`），捕获 stdout 解析唯一 JSON 信封；子进程失败（非 0/1 或不可解析）以 exit 2 退出。持锁后的重估调用同一求值函数。`recover` 自己的 stdout 只输出 recover 信封。
- **Rejected**: 在进程内重复实现一份快照逻辑（第二定义点、必然漂移）；直接 import 内部函数（耦合内部结构且绕过 CLI 行为契约）。

### R-03 `check-spine` 违规码词表：23 码 ah 089 原样词表 + 逐码规则

- **Decision**: 违规码采用 M-07 的 23 码封闭表（不改名，每类独立）；fence 判定修正 ah 的崩溃路径（先计数、再判序，`malformed-fence` 不抛异常）；违规按 C-03→C-10 规则顺序输出，每条 `{code, field, detail}`。
- **Rejected**: 另造 065 专属码名（违背 clarify Q-02 与 ah 词表沿用裁定、破坏跨仓可读性）；合并多条违例为一条（要求逐条点名、可区分）。

### R-04 身份校验（`spine_branch` / `spine_stage_base_commit`）语义

- **Decision**: 仅当 `--repo` 解析为存在的可读目录且机读段携带对应键时运行；`spine_branch` 与 `git rev-parse --abbrev-ref HEAD` 不等或分支不可解析 → `branch-mismatch`；`spine_stage_base_commit` 不可解析（`rev-parse --verify <ref>^{commit}` 非 0）或非 `HEAD` 祖先（`merge-base --is-ancestor` 非 0）→ `base-commit-mismatch`；git 调用失败不崩溃、失败本身计入相应违规 detail。`--repo` 缺失/不可读目录时跳过身份校验（不猜）。
- **Rejected**: 无 `--repo` 时自动探测 cwd 的 git（猜路径，违反 LS-05）；把身份查询失败当通过（FR-003 要求报违规）。

### R-05 状态脊读取适配与写入约定：前缀优先、兼容无前缀、写只用前缀

- **Decision**: 快照读取 `read_spine` 对 fence 内键做「去 `spine_` 前缀映射到既有 `SPINE_FIELDS`」并保留无前缀回退（同键两者并存时前缀优先）；`check-spine` 用独立严格解析器（不依赖宽松读取）；`recover` 写脊只用 `spine_` 前缀键（`spine_state`/`spine_stage`/`spine_attempt`/`spine_retry_reason`/`spine_stall_reason`/`spine_evidence`/`spine_salvage*`/`spine_recovery_*`/`spine_handoff_path`），不写裸 `state:`；写入时若把状态置为 `retrying`/`stalled` 且既有 `spine_last_verdict=DONE`，同时移除该冲突的 `spine_last_verdict` 行（使结果通过 SP-16/check-spine），其余未知 `spine_*` 键保留。`resolve_thresholds()` 追加透出 `window`（来源同源：`watch-target.sh --help` Defaults；不内置常量）。
- **Rejected**: 只写无前缀键（违反 SP 契约，`check-spine` 拒绝）；把快照读取改为严格（破坏 065a legacy 宽容与既有夹具）；在 recover 中另解析一次 watcher 阈值（第二来源）。

### R-06 `heartbeat-stalled` 检测判定

- **Decision**: 非 stale 的 `pid` 信号存在 且 非 stale 的 heartbeat `fresh is False`（`resolve_thresholds().heartbeat_max_age` 已知且 mtime 年龄超限）且无退出记录（status `exit_code` 缺失）→ 产出 `heartbeat-stalled`（`detector="065b"`，证据指针 pid + heartbeat）；`loop_state` 不因此形态改写（保持 `RUNNING` 等原派生值），不转 `STALLED`/`TIMEOUT`，不改写 065a 动作阶梯。
- **Rejected**: 把心跳停跳并入 `unwatched` 或新增超时判据（违反 FR-004/Edge Cases；deadline 仍是唯一超时判据）。

### R-07 `lifecycle-spine-violation` 检测判定（含与 ah 的差异）

- **Decision**: `spine_state == "running"` 且无任何存活证据（`pid_alive is not True` 且 `heartbeat_fresh is not True`）且无新鲜 watchbeat（`watchbeat_fresh is not True`，仅作 SN-34 的驱动者存在条件、不列入存活证据）且（无终态证据（无退出记录且无末行哨兵）**或** `spine_last_verdict` 存在且 ≠ `RUNNING`（与 running 矛盾））→ 产出 `lifecycle-spine-violation`（`detector="065b"`；证据指针 spine/watchbeat/pid；detail 建议写 `stalled` 或 `reentry-required`）。任一存活证据（pid 存活/心跳新鲜）存在即不报（Edge Cases 排除条件）；watchbeat 只证驱动者存在，不属存活证据、不参与存活判定（C-53(c)/C-54）。与 ah 089 的差异：不额外排除 `pid_dead`（133 FR-005/Edge Cases 判据覆盖该死进程无证据场景）；已按 A-02 记录。
- **Rejected**: 照搬 ah 的 `not pid_dead` 附加排除（与 FR-005 不符）；把终态 `last_verdict` 矛盾判为伪造完成（要求不伪造完成而指向 stop/落脊建议）。

### R-08 多形态固定序（I1–I8）

- **Decision**: `detect_interruptions` 输出按 SN-28…SN-35 的 I1–I8 固定序排列：`unwatched` → `dead-no-exit-record` → `deadline-overrun-live` → `heartbeat-stalled` → `artifacts-without-completion` → `stale-signal` → `lifecycle-spine-violation` → `remote-unreachable`；全部匹配项都列出，动作裁决一次消费完整形态集合。既有测试只断言形态存在/为空（`_find`/`in _forms`/`interruptions == []`），无顺序钉值 → 零重钉。
- **Rejected**: 保留 065a 的检测调用顺序（与 clarify Q-03「按 I1–I8 固定序全部列出」不符）。

### R-09 动作阶梯插入点（065b 两形态 + 065c stale-unisolated）

- **Decision**: 在现有 `action_ladder` 上做两处插入：① `stale-unisolated`（065a 明示推迟给 065c 的 AD-3）：`stale_signals` 非空且无法隔离（`state_dir` 未解析、不存在或不可写）→ `stop`（reason=`stale-unisolated`，位于证据缺口/远端判定之后、watch 行之前）；可写状态目录下 stale 不改变动作（065a 回归保持）；② `lifecycle-spine-violation` → `stop`（reason=`lifecycle-spine-violation`）插入在 watch 判定行之后、DONE/`verify` 行之前；`heartbeat-stalled` 不改写阶梯。`requires_explicit_decision=true` 当 `action=stop` 且（`loop_state=TIMEOUT` 且 `pid_alive is True` 或 reason=`stale-unisolated`）。尝试上限（C-47 原样）继续在候选之后统一应用。
- **Rejected**: 把 lifecycle 违规放 `watch` 之前（会覆盖 065a 的 `watch` 条件，违 clarify Q-03）；忽视 AD-3（065 契约 C 区与 065a 显式推迟义务落空）。

### R-10 `recover` 旗标矩阵、salvage 重分类与窗口解析

- **Decision**:
  - 恢复专用旗标仅 `--action recover` 合法（出现于其它 action 一律 exit 2）；`--lock-wait` 非负 float，缺省 2.0；`--break-lock` 仅随 `--apply`（否则 exit 2）；`--evidence` 可重复且仅随 `--salvage`（否则 exit 2）；`--salvage` 必带 ≥1 `--evidence`（否则 exit 2）。
  - `--salvage` 合法性裁决（R-10a）：决议动作为 `resume` 时合法（已记录 salvage 的再确认）；决议动作为 `retry` 且 reason=`salvage-not-recorded` 且日志末行非 `ANOMALY:` 时，重分类为 `resume` / reason=`salvage-accepted`；其它动作（含 `retry` 的其它 reason、`stop`/`watch`/`verify`/`none`、以及 `ANOMALY:` 末行）带 `--salvage` → exit 2。
  - 证据可定位性：每个 `--evidence` 先按（绝对路径）与（相对 `spec_dir` / `repo`）尝试定位；**至少一个**引用存在即可记录（全部写入 `spine_salvage_evidence`，逗号分隔）；一个都定位不到 → `result=refused`（exit 1，reason=`salvage-evidence-not-locatable`），dry-run 与 `--apply` 同样拒绝；不写脊。
  - `--window`：正整数，仅当裁决动作（含 salvage/implement 重分类后）为 `watch` 时合法，否则 exit 2；`watch` 的窗口值 = 显式 `--window` → 快照 `thresholds.window`（watcher `--help` 解析）；两者皆缺（窗口未知）→ dry-run 与 `watch --apply` 均以 `result=refused` / `reason=window-unknown`（exit 1）拒绝且零写（dry-run 的 `steps` 说明拒绝原因）；其余 dry-run 报告计划。
  - 运行身份：`run_id` = 快照信封 `run_id`（来源为 Registry 条目或状态脊记录）；缺失/空/字面量 `run-unknown`（占位）→ `result=refused` / reason=`no-run-identity`（exit 1），dry-run 与 `--apply` 同拒，绝不把占位身份写进脊。
- **Rejected**: 沿用 ah 的「允许 `--salvage` 同时撤销 `resume` 校验并静默放行任何 retry」（非 resume 动作带旗标须 exit 2）；逐条要求所有 evidence 全部存在（requirements 明写「至少一个可定位」）；`--window` 内置常量 300（违背 Q-04 不内置第二常量）。

### R-11 锁协议与 `--apply` 流程

- **Decision**: `--apply` 流程：① 求值与旗标裁决（含 run 身份、salvage 合法性、窗口解析）→ ② `none`/`verify` 直接 `already-applied`/`applied=false`/exit 0 零写（不加锁）；`resume`/`retry`/`stop` 的已应用幂等检查（见 R-14）命中且状态完好 → `already-applied` exit 0（stop 缺上送件除外，进入写流程）；`watch` 新鲜同 run/stage 标记 → `already-applied`；③ 获得锁：`<state-dir>/recover-<line>.lock` 以 `O_CREAT|O_EXCL`（0644）+ JSON holder（`pid`/`start`/`run_id`/`at`/`action`/`stage`）创建；竞争时有界轮询 `--lock-wait`（缺省 2.0s，步进 ~0.05s），超时返回 `result=locked` exit 1 + `detail.holder`（原样读取的 holder JSON，不可读时 `{"path":…,"unreadable":true}`）；`--break-lock` 在存在锁时把锁文件 `os.replace` 移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（冲突以 `-N` 后缀唯一化）后重试获取，绝不 unlink 旧锁；④ 持锁重新求值快照；快照 `recovery_action` 与原判定不同 → `refused` reason=`action-changed` exit 1 无副作用；⑤ 执行动作；⑥ finally 仅释放自身持锁（读锁文件比对 `pid`/`start`/`run_id`，不匹配或不可读则保留不删）；dry-run 从不加锁。
- **Rejected**: `flock`/自动清陈旧锁（LS-18 要求 stale 锁不自动清理、仅显式 `--break-lock` 移入隔离）；忽略持锁重估（RC-34 要求 action-changed 拒绝）；无条件 unlink 锁（会释放他人锁）。

### R-12 `retry` 隔离、`resume` 显式路径提交与 implement 特例

- **Decision**:
  - `retry` 载体集合 = `status`/`pid`/`heartbeat`/`hook`/`watchbeat`（`four_piece_paths` 对应文件 + `hook-event-<stage>.json`），**不含** log；隔离目录 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`（`attempt` 为递增前当前值，缺失按 0；`epoch` 为 UTC 秒；同名冲突追加 `-1`、`-2`… 唯一后缀；既有目录绝不覆盖）；逐文件 `os.replace` 原子移入；缺失载体不是错误；无 `run=` 信封且无法证明归属的载体按可疑隔离；删除数恒 0；全部计划移动成功后才写 `spine_state: retrying`、`spine_attempt: attempt+1`、`spine_retry_reason`、`spine_evidence`（隔离目录/移动指针）。
  - `resume` 提交路径集合：取快照 `uncommitted_artifacts`（相对 `spec_dir`），逐条校验属于该阶段 Stage Artifact Map（`artifacts[]` ∪ `owned_paths[]`，目录 artifact 展开为其下由 git 报告的未提交现有文件）；任一越界/绝对/`..` → 整次 `refused`（reason=`path-out-of-stage`）；`git ls-files -u` 非空（存在未合并条目/冲突）→ 整次 `refused`（reason=`unmerged-entries`）；repo/spec_dir 未解析 → `refused`（reason=`missing-context`）；`resume` 前提成立但 `spine_attempt` 缺失（attempt 未知）→ 不属拒绝，动作降级 `retry`（reason=`attempt-unknown`）且不产生提交；先 `git add -- <explicit repo-relative paths>` 再 `git commit -m "<RC-13 message>" -- <same paths>`；无未提交阶段产物且无冲突 → 不建空提交，仅写恢复记录并交回 U4。
  - implement 特例：`resume` 候选命中 implement 阶段时，另行只读执行 `git status --porcelain -- <IMPLEMENT_CODE_PATHSPEC>`；存在任何未提交/未跟踪代码或测试路径 → 动作改写为 `retry`（reason=`implement-code-uncommitted`）；已全部提交（只缺状态推进）→ 允许 `resume` 且不产生提交。
  - 提交消息：`docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)`（`<spec-key>` 为 spec 目录名；`<n>` 为数值 attempt——`resume` 仅当 attempt 已知时成立并产生提交；attempt 未知时动作降级 `retry(attempt-unknown)`，不产生提交）。
- **Rejected**: 依赖 `uncommitted_artifacts` 检测 implement 代码未提交（065a 对 implement 恒为空集，检测不到）；`git add -A` 或整树提交（FR-008 明确禁止）；移动 log（RC-19 明确 logs 不移动）。

### R-13 `stop` 上送件与显式决定位

- **Decision**: `stop --apply` 先写状态脊（`spine_state: stalled` + `spine_stall_reason` + `spine_evidence` + `spine_stage` + 恢复记录 `pending`），再生成上送件 `handoff-<line>-<epoch>.md`（state dir 内；同名冲突唯一后缀），然后回填恢复记录 `applied` 与 `spine_handoff_path`。上送件四要素（发现了什么 / 为何吃重（`derived=true` 根因类）/ 逐项可定位的中间产物（spine、四件套指针、watchbeat、artifacts、commits）/ 2–3 个可选处置）+ watcher 快照字段（`verdict`、`pid`、`heartbeat`、`rc`、`reason`、`grace_expired`；`grace_expired` 由 spine deadline + 解析后 deadline_grace + 当前时刻计算，不可得记 `null`）+ `process_action=none`；不发送信号、不删证据、不移除 worktree、不 push。`stop` 是成功求值（exit 0）；上送件或脊写失败 → `failed` exit 1；重复 `stop`：脊已 `stalled` 且 `spine_handoff_path` 文件存在 → `already-applied`；文件缺失 → 重建新上送件并更新指针，返回 `applied`。`requires_explicit_decision` 规则见 R-09。
- **Rejected**: 先写上送件后写脊（FR-011 要求先写脊）；同名上送件覆盖（FR-011 每事件一份永不覆盖）；用当前时间假造 `grace_expired`（不可得应为 null）。

### R-14 先写后动、恢复记录字段、幂等判定与失败可见性

- **Decision**: `resume`/`retry`/`stop` 的 `--apply` 统一三段：① 写恢复记录 `spine_recovery_result=pending`（同时写 `spine_recovery_action`/`spine_recovery_at`(ISO-8601 UTC)/`spine_recovery_run_id`/`spine_recovery_attempt`/`spine_recovery_reason`；`resume --salvage` 同趟写 `spine_salvage: accepted`/`spine_salvage_evidence`/`spine_salvage_at`；`stop` 同趟写 `stalled` 状态字段；`retry` 的 `pending` 写不递增 attempt）→ ② 执行副作用 → ③ 回填 `spine_recovery_result=applied`（或失败时 `failed` + `spine_recovery_failed_step`；`detail.failed_step`/`moved`/`remaining` 同报）；状态脊写入走临时文件 + flush + fsync + `os.replace`，fence 外散文逐字节保留，缺 fence 时追加带 `spine_schema: v1` 的机读段。幂等（仅 `--apply` 生效）：`spine_recovery_result == applied` 且 `spine_recovery_run_id == run_id` 且 `spine_recovery_action == action` 时，`resume`/`retry` 返回 `already-applied`（exit 0，不取锁不写）；`stop` 另要求 `spine_handoff_path` 文件存在，否则走重建；`pending`/`failed` 记录不短路重入，重入从脊与文件系统现状继续。失败结果一律 `failed` + exit 1，不被 `already-applied` 掩盖。
- **Rejected**: 只在动作末尾一次写 `applied`（ah 现状，违背 FR-014「先写 pending 再动、失败留 failed」）；按会话记忆判定已应用（违反 FR-014 可重入性）。

### R-15 双身份、文档与测试落点（概述；明细见契约）

- **Decision**: 框架源先行（`skills/external/sdd-loop-driver/` 的 `loop-state.py`/`SKILL.md`/`references/state-awareness.md` + 最小指针 `references/stage-prompts.md`）；`sync-mirrors.py --write --only skills/external/sdd-loop-driver` 生成 `.specify/skills/sdd-loop-driver/` 再 `--check` 零漂移；`docs/reference/skills/sdd-loop-driver.md` 同步更新（无镜像）；`references/watch-model.md` 不改。新增测试模块 4 个（unit 1 / contract 2 / integration 1）并仅按 A-12 更新 `tests/contract/test_loop_state_contract.py` 的拒绝钉值测试；`state-awareness.md` 编辑遵守 M-10 客户端中性（不引入 `Feature NNN`／具体 spec 路径形态），保留 §Derived Mapping 与 §Stage Artifact Map 两张被钉表格原样。
- **Rejected**: 手改镜像（双帽子禁令）；在 shipped reference 中复制派生映射/阈值表（OSOT 违反、触发三向比对失败）；把新测试塞进现有超大 module 而不分文件（定位与预算边界差）。

### R-16 需求措辞裁决（plan 记录，requirements 保持 clarify 已裁决原文不改写）

- **R-16a `--salvage` 合法性 vs 重分类**：requirements FR-007 / Edge Cases / Q-04 写「非 `resume` 动作带 `--salvage` exit 2」，而 FR-009 / US3 场景 3 / A-09 / Q-05 要求产物齐备无哨兵时以 `--salvage --evidence` 显式记录后可提交（该状态下快照裁决为 `retry(salvage-not-recorded)`）。统一读法（C-30 / R-10a / V-13）：「裁决动作」指含 `--salvage --evidence` 旗标重分类后的动作——仅当决议动作为 `resume`，或动作为 `retry(salvage-not-recorded)` 且日志末行非 `ANOMALY:` 时，`--salvage --evidence` 合法（后一情形重分类为 `resume(salvage-accepted)`）；其余未升级为 `resume` 的动作带 `--salvage` 一律 exit 2。requirements 已在 analyze repair-r1（2026-12-18）按该唯一读法对齐 FR-007/FR-008/FR-009/US3 场景 3/Edge Cases/A-09/SC-004，Clarifications 既有 Q 行原文保留并附 dated addendum。
- **R-16b `--window` 与 dry-run**：Q-04「`--window` 仅用于 `watch --apply`」与 dry-run 须给出同一 `steps[]` 计划并不冲突：plan 定义为「裁决动作（含重分类后）为 `watch` 时 `--window` 合法（dry-run 只报告计划不写入）；其它动作 exit 2；窗口取显式 `--window` 或快照 `thresholds.window`，两者皆缺时 dry-run 与 `watch --apply` 均 `refused(window-unknown)`（exit 1，零写）」。
- **R-16c `--break-lock` 句式**：Q-04「只随 `--apply` 有义」落读为带 `--break-lock` 而未带 `--apply` 是参数错误 exit 2（FR-007「不适用于所选动作的旗标为参数错误」），不静默忽略。
- **R-16d `lifecycle-spine-violation` 的判定矛盾范围**：FR-005/Edge Cases 措辞「记录的终态 `last_verdict` 与 running 矛盾」与 check-spine C-09「`running` 只接受缺席或 `RUNNING`」对齐，取更强且一致的口径：任何已记录且 ≠ `RUNNING` 的 `spine_last_verdict` 都构成矛盾（含 `DONE`/`FAILED`/`DEAD`/`TIMEOUT`/`INCOMPLETE`/`ANOMALY`/`NO_SIGNAL`）。
- **R-16e 父规格事实更正（不改写上游）**：requirements § 现状锚点记父 Feature 065 为 "17 条 SC 定义"；2026-12-18 实测 `.specify/specs/065-loop-interruption-recovery/requirements.md` 定义 `SC-001`…`SC-010` 共 10 条（52 条 FR 与 159 条款吻合）。plan 引用以实测 10 条为准；requirements.md 保留为 clarify 已固定原文，不在此阶段改写。
- **R-16f 父规格 `--run-id` 说明**：065 CLI 契约列有全局 `--run-id`，但 065a 已交付引擎未实现该选项；本特性不新增全局选项（133 requirements 的新增旗标封闭列表不含它），运行身份取自快照信封 `run_id`（Registry/状态脊）；该既有缺口不在本线范围。
