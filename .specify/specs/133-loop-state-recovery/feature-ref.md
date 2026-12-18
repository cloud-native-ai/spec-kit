# Feature Reference: 133-loop-state-recovery

**Bound Feature**: **Feature 065** — SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）
**Spec**: `.specify/specs/133-loop-state-recovery/requirements.md`（20 FR / 10 SC / 16 Assumptions / 8 Shared Strings；clarify 5 条裁决已写回）
**Plan Bundle**: `plan.md` + `research.md` + `data-model.md` + `contracts/`（4 文件 / 70 条款）+ `quickstart.md` + 本文件
**Date**: 2026-12-18

## 1. 绑定关系（clarify 2026-12-18 已裁定，本阶段沿用）

- 本规格是 Feature 065 的剩余切片（**065b** 中断生命周期与 `check-spine` + **065c** `recover` 恢复程序）演化规格；MUST NOT 新建 Feature 133 行/详情（reuse-first；先例 `121-stateful-skills`→013、`065a-state-awareness`→065）。
- Feature 065 的终态由 `.specify/features.md` 065 行 `Status` 列承接；本 plan 阶段 065 保持 `Planned`（已在 2026-10-21 由 065a plan 自 Draft 推进；本阶段无 Draft→Planned 迁移可做，也不得落 `Implemented`）；Feature 065 详情承接交付/验收记录。
- 语义来源：Feature 065 伞规格 `requirements.md` B/C 区与五份契约（LS/RC/SP/SN/NR）；065a 已交付 `snapshot` / `--probe` / `--self-test` 与六类形态为既定基座（不重定义、不回归）。

## 2. 切片边界（065b / 065c 在本 plan 的落点）

| 切片 | 主题 | 本 plan 落点 |
|------|------|--------------|
| 065a（既有，冻结） | `snapshot` / `--probe` / `--self-test` / 六类形态 / derived 映射 / Stage Artifact Map | 只做读取适配（前缀剥离 + 无前缀回退）、`thresholds.window` 追加与 I1–I8 顺序；`REFUSAL_OWNER` 拒绝路径被实现替代 |
| 065b（本特性） | 两类中断形态（`heartbeat-stalled` / `lifecycle-spine-violation`）+ `check-spine` 只读校验器 + 驱动者生命周期规则/文档 | C-01…C-16、C-49…C-57；引擎同文件扩展；owner reference `references/state-awareness.md` + `SKILL.md` + docs 页 + `stage-prompts.md` 最小指针 |
| 065c（本特性） | `recover` 恢复程序：默认 dry-run、`--apply` 才落盘；动作封闭集与结果封闭集；salvage 门；隔离；上送件；同线锁；恢复记录；幂等 | C-17…C-48；同上引擎 + 测试四模块 |

下游扩展点（保持）：`--action` 三动作面不变；信封 `schema_version=1` 仅追加字段；八类词表封闭；watch 判定/阈值与 Registry 语义仍归既有 owner。

## 3. 共享交付根（declared delivery roots，非镜像源）

| 交付根 | Action | 形态 |
|--------|--------|------|
| `skills/external/sdd-loop-driver/scripts/loop-state.py` | modify | 065b 校验器 + 两类形态 + 阶梯插入；065c `recover` + 锁/隔离/上送件/恢复记录；CLI 旗标/help/self-test |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | modify | owner reference：入口表、八类形态、check-spine 规则与违规码指针、恢复动作/锁/隔离/上送件/恢复记录字段、生命周期与 watchbeat |
| `skills/external/sdd-loop-driver/SKILL.md` | modify | Hard Requirements：生命周期/ watchbeat / `check-spine` 调用点 / `recover` dry-run 纪律；References 描述更新 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | modify | 最小指针增补（U2 派发前与 Stall Handling 的 `check-spine`/watchbeat/恢复 owner 指针；不改阈值缺省） |
| `docs/reference/skills/sdd-loop-driver.md` | modify | 状态感知章节更新：`check-spine`/`recover` 实际能力与调用形态（不再称结构化拒绝），指向 owner reference |
| `tests/unit/test_loop_state_spine_recovery.py` | create | 新 unit 守卫（校验矩阵、两类形态、阶梯、纯逻辑） |
| `tests/contract/test_loop_state_check_spine_contract.py` | create | 新 contract 守卫（check-spine CLI/信封/退出码/违规码/身份/out 边界） |
| `tests/contract/test_loop_state_recovery_contract.py` | create | 新 contract 守卫（recover 信封/旗标矩阵/零写/help/self-test/文档与镜像 pin） |
| `tests/integration/test_loop_state_recovery_matrix.py` | create | 新 integration 守卫（resume/retry/stop/watch/锁/并发/幂等/065a 回归） |
| `tests/contract/test_loop_state_contract.py` | modify | 仅按 A-12 更新 `test_not_implemented_action_refusal_envelope` 为已实现行为断言并披露 |

非共享根（不参与 overlap 比较）：`.specify/skills/sdd-loop-driver/` 镜像、`.specify/specs/133-loop-state-recovery/` 规格子树、`.specify/features/065-loop-interruption-recovery.md` 与 `.specify/features.md`。

## 4. 镜像映射（two hats）

**Baseline（编辑前，2026-12-18 实测）**：`python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` → `ok    skills/external/ == .specify/skills/ (35 files, byte-identical)`，rc 0。判据为**本 spec 触及的镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `skills/external/sdd-loop-driver/scripts/loop-state.py` | `.specify/skills/sdd-loop-driver/scripts/loop-state.py`（pair `skills/external → .specify/skills`，扁平） | `sync-mirrors.py --write --only skills/external/sdd-loop-driver` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | `.specify/skills/sdd-loop-driver/references/state-awareness.md`（同上） | 同上 | 同上 |
| `skills/external/sdd-loop-driver/SKILL.md` | `.specify/skills/sdd-loop-driver/SKILL.md`（同上） | 同上 | 同上 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（同上） | 同上 | 同上 |
| `docs/reference/skills/sdd-loop-driver.md`、四个测试模块、规格子树、注册表 | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## 5. FR → 条款映射（20 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-70 | `contracts/compatibility-and-tests.contract.md` |
| FR-002 | C-03, C-04, C-05, C-06, C-07, C-08, C-09, C-16 | `contracts/check-spine.contract.md` |
| FR-003 | C-01, C-02, C-10, C-11, C-12, C-13, C-14, C-15 | `contracts/check-spine.contract.md` |
| FR-004 | C-49, C-50, C-57 | `contracts/interruption-forms.contract.md` |
| FR-005 | C-49, C-51, C-52, C-57 | `contracts/interruption-forms.contract.md` |
| FR-006 | C-53, C-54, C-63 | `contracts/interruption-forms.contract.md`、`contracts/compatibility-and-tests.contract.md` |
| FR-007 | C-17, C-18, C-19, C-20, C-21, C-22, C-23, C-26, C-30, C-45, C-46, C-48, C-62 | `contracts/recovery-program.contract.md`、`contracts/compatibility-and-tests.contract.md` |
| FR-008 | C-27, C-28, C-29, C-31 | `contracts/recovery-program.contract.md` |
| FR-009 | C-08, C-30, C-36 | `contracts/check-spine.contract.md`、`contracts/recovery-program.contract.md` |
| FR-010 | C-32, C-33 | `contracts/recovery-program.contract.md` |
| FR-011 | C-34, C-35 | `contracts/recovery-program.contract.md` |
| FR-012 | C-24, C-25, C-26, C-54 | `contracts/recovery-program.contract.md`、`contracts/interruption-forms.contract.md` |
| FR-013 | C-16, C-37, C-38 | `contracts/recovery-program.contract.md`、`contracts/check-spine.contract.md` |
| FR-014 | C-21, C-33, C-42, C-43, C-44, C-46 | `contracts/recovery-program.contract.md` |
| FR-015 | C-39, C-40, C-41, C-47 | `contracts/recovery-program.contract.md` |
| FR-016 | C-16, C-57, C-58, C-59, C-61, C-70 | `contracts/check-spine.contract.md`、`contracts/interruption-forms.contract.md`、`contracts/compatibility-and-tests.contract.md` |
| FR-017 | C-56, C-63, C-64 | `contracts/interruption-forms.contract.md`、`contracts/compatibility-and-tests.contract.md` |
| FR-018 | C-65, C-66, C-67, C-68, C-69 | `contracts/compatibility-and-tests.contract.md` |
| FR-019 | C-54, C-55, C-56 | `contracts/interruption-forms.contract.md` |
| FR-020 | C-60, C-70 | `contracts/compatibility-and-tests.contract.md` |

## 6. SC → 证据映射（10 行）

| SC | 条款 | 证据形式（implement 后落入 `test-evidence/` 与守卫输出） |
|----|------|--------------------------------------------------------|
| SC-001 | C-01…C-15 | `check-spine` 合法/违规矩阵与退出码/违规码断言输出（unit/contract 守卫） |
| SC-002 | C-49…C-52, C-57 | 两类形态正/逆样本与动作裁决断言 + 065a 回归对照读数 |
| SC-003 | C-17…C-26, C-45, C-46, C-62 | dry-run 零写、`verify`/`none` 零写、`watch` 刷新与信封字段断言 |
| SC-004 | C-27…C-31 | 临时 git 仓库 resume 提交路径集合、拒绝、salvage 先写脊后提交、implement 改写、重复执行断言 |
| SC-005 | C-32, C-33 | 隔离目录清单、删除数 0、部分失败 `moved[]`/`remaining[]`、重复 retry 断言 |
| SC-006 | C-34, C-35 | 上送件四要素 + watcher 字段 + `process_action=none`、零信号/零删除、重复重建断言 |
| SC-007 | C-37…C-44, C-47 | 锁竞争 `locked` + holder、`--break-lock` 移锁、`action-changed`、两线并发、原子写与散文 diff、`failed` 记录断言 |
| SC-008 | C-53…C-56, C-63, C-64 | `SKILL.md`/`state-awareness.md`/docs 章节定位、`sync-mirrors.py --check` 输出、`cmp` 与依赖清单读数 |
| SC-009 | C-61, C-65…C-69 | `run-tests.sh` 守卫输出、三项变异演练红跑、冻结失败名基线 `comm -13`、拒绝钉值更新披露 |
| SC-010 | C-58, C-60, C-70 | `verbatim-check.txt`、相对 feature base 的变更集清单与 EAS 归类、结构化搜索与依赖清单读数 |

## 7. 跨特性边界

| 候选 Feature | Status | 本线边界 |
|--------------|--------|----------|
| `065` SDD 循环中断感知与状态恢复 | Planned | 绑定为剩余切片演化规格；不新建 Feature 行；不改写 065/065a 既有规格目录；终态由 features.md 065 行承接 |
| `058` 无人值守 SDD 循环驱动机制 | Implemented | 正交 owner：只扩展其技能引擎与文档引用；U0–U6、状态脊、哨兵、watcher 判定/阈值与 `watch-target.sh` 不改 |
| `064` Subagent 并发归属、CLI 能力档案与生命周期解耦 | Implemented | 只读 Registry 条目与既有路径解析；不改 Registry/lease/reservation/ownership 语义 |
| `063` SDD 循环效率优化 | Implemented | 只消费两槽位测试预算/plan 约束语义；不改其规则或阶段流程 |

## 8. 注册表 / 生命周期

- `.specify/features.md`：065 行 `Status` 保持 `Planned`（clarify 裁定绑定、plan 无迁移权落到 `Implemented`）；追加 plan 阶段 Last Updated 记录（`133-loop-state-recovery` plan 产物落盘、门读数指针）；header `Last Updated` 同步；`Total Features` 保持 123，无 `133` 行。
- `.specify/features/065-loop-interruption-recovery.md`：`Last Updated` / `Latest Review` 追加 2026-12-18 plan 记录（产物、契约/数据模型计数、门读数、状态保持 `Planned`）；`Related Specifications` 增加本 spec 的 Plan 指针。
- 状态上限 `Planned`；`Implemented` 归 `/speckit.implement`，`Ready for Review` 归 `/speckit.review`。
