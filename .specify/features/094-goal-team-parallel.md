# Feature Detail: Goal/Team Parallel

**Feature ID**: 094
**Name**: Goal/Team Parallel
**Description**: Deliver binding, writability, unified archive migration, handoff, and territory checks; Feature 101 continues the model as anchor_slug and anchor.md.
**Status**: Ready for Review
**Created**: 2026-11-09
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 094（Goal/Team Parallel）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 094（Goal/Team Parallel）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

085 把 goal/team 当作「临时」对象：定义住在 spec 目录里、生命周期挂在一次 spec 上、默认是 SDD 的下位物。
本特性重定义绑定关系并把档案收拢到一处：**goal** 是设计师画的目标，**team** 是施工队；两者与 spec 是
**三向绑定**（`goal_slug` / `team_slug` / `handoff_ref`），不是父子。目标是让 goal 线、team 线与 SDD 线三条线
可以真正并行：任何一条都不要求另一条先存在，复杂 spec 用一份交接契约（`handoff.md`）把目标转给施工队，
施工队只能写自己的 territory 并逐任务回执。

上游 2026-11-09 已把全局 goal 档案目录从 `.specify/goal/` 改名为 `.specify/anchoring/`（定义文件名仍
`goal.md`）；本特性按该实况重述路径词汇（D4），并把「临时/全局」从分类判据改为由 binding 回答的归属。

## Latest Review

2026-11-22 implementation audit: binding records, writability checks, unified archive migration, handoff, and territory refusal are delivered. Feature 101 continues the current model as `anchor_slug` and `anchor.md`; the two disclosed supporting partial criteria do not alter the existing Ready for Review status.

## Key Changes

- `scripts/python/goal-utils.py`：绑定记录（`owner` / `owner_id` / `origin`）+ 引擎独写 + 字节级重写规则；
  作用域取值集由现值 `global` / `spec` / `auto` 改为 `goal` / `teams` / `auto`（`spec` 出域；成员命名档案行，
  不命名目录——goal 档案行目录为 `.specify/anchoring/`，定义文件名仍 `goal.md`）；新增 `binding` 读动作、
  `migrate-archive`、`probe-residual`、`handoff-decision`；可写性由函数 `writable(kind, binding, bound_teams)` 判定。
- 统一存档：goal 档案行 `.specify/anchoring/<slug>/goal.md`、team 档案行 `.specify/teams/<slug>/team.md`；
  迁移为显式命令、幂等可恢复、**archive-not-delete**（源树移入 `.specify/archive/goal-team/trees/`，
  逐条回执落 `receipts/`）。
- 交接契约 `<spec-dir>/handoff.md`（八个必填节）+ 施工队回写 `<spec-dir>/writeback/<T-NNN>.yaml`（一任务一件）。
- 声明层两条事实：命令族闭集 `goal-team-command-family.yaml`、交接门槛 `goal-team-handoff-threshold.yaml`；
  `contract.yaml` 新增登记位（今日无此登记位 — R-11 实测）。
- owner 面重写：路由裁决层级段的「临时 = 下位」表述、驱动 SKILL（`skills/external/sdd-loop-driver/SKILL.md`
  的 `Goal/Team（085）` 段与其镜像）与 checkpoint 协议、状态脊键（`temp_goal_slug` / `temp_team_slug` /
  `temp_scope_spec_dir` → `goal_slug` / `team_slug` / `origin_spec_dir`，旧键保留只读别名并在声明的版本点移除）、
  `/speckit.goal` `/speckit.team` `/speckit.feedback` 模板、框架地图。

## Plan Notes

- **方案（planned 2026-11-09）**：`plan.md` + `research.md`（R-01…R-31 实测）+ `data-model.md`（13 实体）+
  `contracts/`（5 页 113 条款，C-1…C-113：binding-and-lifecycle C-1…C-30 / unified-archive-and-migration
  C-31…C-52 + C-112…C-113 / handoff-contract C-53…C-70 / command-family-and-declarations C-71…C-90 /
  owner-rewrites-and-tests C-91…C-111）+ `quickstart.md`（9 走查 S-0…S-8）+ `feature-ref.md`
  （FR 43/43、SC 12/12 映射与 085 处置表）。
- **合规**：Constitution 22 项全 Pass；Complexity Tracking 无 violation，另有一条裁决记录（plan 阶段基线是
  46 条串行 `FAILED` 名单（第三次连跑仍为同一名单），红先模块由实现阶段按 C-109 落）。
- **承重裁决**：T-001 统一存档而非双存档；T-002 可写性由函数判定而非禁令清单；T-003 三维绑定；T-004 取值集
  `goal` / `teams` / `auto`（成员命名档案行；目录改名 `anchoring` 不触发成员改名）；T-005 交接门槛 = 单条声明事实；
  T-006 迁移归 `/speckit.goal migrate-archive`；T-007 门槛写成声明事实。
- **阶段门读数（plan 阶段）**：`pre-analyze-check --stage plan` → pass / errors=0；`decomposition-check --mode plan`
  → proceed（fr=43）；`validate-decision-tensions` → 7 条记录 0 error。
- **执行模型（本特性自身的设计对象）**：plan 6 包、implement 约 10 任务/包且 ≤6 并发（worktree 写隔离 +
  integration queue）、review 4 段并行；比较面始终是串行 `FAILED` id 名单，不按并行模式的计数比较。
- **tasks（2026-11-09）**：`tasks.md` 85 行（T001–T085）/ 7 包（15+17+19+8+18+6+2）；`validate-tasks` 0 error
  + 1 条已披露前向边（`T043 → T054`，同包内、原因记录在 Package Map）。
- **checklist（2026-11-09）**：`checklists/` 40 项，100% 可追溯；两条门均以红先行证明（mutation probe → fail），
  8 行 fail 判为 requirements 缺陷、转为 analyze 输入。
- **analyze 第 1 轮（2026-11-09）**：1 CRITICAL + 5 HIGH 阻断 implement；14 条发现落
  `notes/analyze-round1-findings.md`。**analyze-repair（round 1）** 全部闭合（L-03 残余见下），修复账
  `notes/analyze-round1-repair.md`。
- **analyze 第 2 轮（2026-11-09）**：六个修复目标经文件级核验 genuinely closed；修复账
  `notes/analyze-round2-repair.md`。
- **analyze 第 3 轮（2026-11-09）**：**NOT-READY — 2 HIGH**（H-1 条款 id 冲突：C-53/C-54 跨 handoff / archive
  两页重复，113 标记 / 111 去重 id；H-2 GATE-6 覆盖率声明与实测矛盾（exit 1：1 条超基线 `085#C-014`、
  1 个 parse-doubt `067`、baseline-delta fail；`fr: 42` 过期））+ 4 MEDIUM + 5 LOW；合并结论与决策表 D1–D5
  见 `notes/analyze-round3-findings.md`。修复账：`notes/analyze-round3/repair-r1.md`（契约/任务侧）与
  `notes/analyze-round3/repair-r2.md`（需求/规划/注册侧）；**repair round 3 已收口（2026-11-09，commit
  84d8765f，H-1/H-2 闭合、六门全绿；注册行刷新 2c704003）**。
- **analyze 第 4 轮（2026-11-09）**：验证完成 —— VA PASS（H-1/H-2 闭合文件级复核 + 门复测）；VB FAIL，4 LOW
  （VB-1 注册状态滞后、VB-2 `tasks.md:483` 证据指针、VB-3 `research.md` 44 vs 46、VB-4 092 身份残留）；
  VC FAIL，D4 锚定拆分（contracts 9 行 / 8 条款 HIGH、tasks 5 行、quickstart 4 行、feature-ref 1 行、data-model
  2 条规则；M-1…M-8 / L-1…L-3）。三份记录：`notes/analyze-round4/{va-closures,vb-consistency,vc-anchoring}.md`；
  **锚定修复波次完成**（`aeadddd2`），终验 FV1/FV2 完成（残余 4 项簿记已就地修正）；下一阶段 = checkpoint 06 → implement 门。
- **renumber（2026-11-09）**：本线由 `092-goal-team-parallel` 改号为 `094-goal-team-parallel`（commit
  `29c3aa08`）；`092` 留给 Non-Disposable 的 archive pointer。裸 `092` 在本仓有三个谱系，禁止裸 token 扫描。
- **残余**：L-03 —— 已由 analyze 第 4 轮修复波次处理（2026-11-09）：`team/094-goal-team-parallel/team.md` 的
  世代名改为 `SDD Temporary Team 094`，`territory.write` 的 `.specify/goal/**` 改为 `.specify/anchoring/**`、
  `.specify/features/092-non-disposable.md` 改为 `.specify/.specify/features/094-goal-team-parallel.md`；C-107 的扫描面不含
  `.specify/specs/**` 这一事实不变。

## Successor Note — 2026-11-12 (Feature 101)

Successor: **Feature 101 — Anchor / Goal Realignment** (`.specify/features/101-anchor-goal-realignment.md`; spec `.specify/specs/101-anchor-goal-realignment/`). One-way back reference; this Feature's status and every dated record above are unchanged.

- This Feature renamed the directory `.specify/goal/` → `.specify/anchoring/` but deliberately left two surfaces untouched: the definition file name (`goal.md`) and the scope value set (`goal` / `teams` / `auto`). Feature 101 completes both — the definition file inside each slug directory is `anchor.md`, and the archive member of the scope value set is `anchor`; action-level Goal definitions live in the separate `.specify/goals/<slug>/goal.md` store.
- The team binding field `goal_slug` becomes `anchor_slug`; the three-value scope grammar and the archive layout otherwise keep the shape this Feature declared.
- The owners are Feature 101's spec and the two definition pages it names; this note restates none of their rules.
