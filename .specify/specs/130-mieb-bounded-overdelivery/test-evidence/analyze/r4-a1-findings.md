# analyze-r4-a1 findings — requirements × contracts × tasks (round 4, incremental re-check, read-only)

- Line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / package `analyze-r4-a1` / date 2026-12-18
- Repair under review: commit `a789286b3`（repair-r3：`r3-a1-F001` 确认 HIGH 的 SC-002 变异演练两腿措辞对齐；`git show --stat`：`requirements.md` +4/-2，另 2 文件为证据 `test-evidence/repair-r3-gates.txt`、`test-evidence/repair-r3-notes.md`；无 PLAN-EDIT）
- Read domain (judgment basis): `.specify/specs/130-mieb-bounded-overdelivery/` 规格制品（requirements.md / plan.md / data-model.md / quickstart.md / feature-ref.md / research.md / contracts/ / tasks.md）+ `.specify/constitution.md` + `.specify/features.md` / `.specify/features/130-mieb-bounded-overdelivery.md`（one-hop 只读核对）
- Method owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` § Rounds / § Incremental re-check protocol + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Method: **incremental re-check** — 复检范围恰为 (i) round-3 修复 loci（`requirements.md` SC-002 判据句 `:363` 与 SC-002 Source `:377`）+ (ii) 其一跳邻居（直接复述/引用 SC-002 或变异演练两腿语义的段落）；未触碰域具名复用并附内容哈希，不重开全量检测。
- Validation layer: 不适用于本包（分析包，非验证器）；本轮无新 C/H，未进入验证波。
- Write surface: this file only; strict read-only; 未修改任何既有文件；无 commit/push/journal/branch。
- Findings total (new in round 4): **0** — CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 0 → **无 open CRITICAL/HIGH**。
- Anomalies: 未发现异常

## Round record

### Touched-loci set (round 3 repair, commit a789286b3)
| Repaired locus | File:line | Diff summary |
|---|---|---|
| SC-002 判据句（变异演练两腿） | `requirements.md:363` | 旧「改动条目中一个值即改变判决且无需改引擎源码（变异演练；…）」→「改动条目声明值即改变声明的期望结局且无需改引擎源码——阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（变异演练；…）」 |
| SC-002 Source | `requirements.md:377` | 旧「改动条目一个值并观察判决变化的变异演练（命令行与输出捕获）。」→「改动条目声明值并观察声明的期望结局改变的变异演练——阈值腿改变判决（`small` → `bounded-max`），cap 腿改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（命令行与输出捕获）。」 |

仅此 2 行改动；`git diff --name-only 4bb76c5e1 a789286b3` 仅 `requirements.md` + 两份 `test-evidence/repair-r3-*` 记录，无 plan-owned 文件（无 PLAN-EDIT；`audit-plan-changes` base 4bb76c5e1→a789286b3 touched=[] classification=none）。

### Reused domains（具名复用，内容哈希经 `sha256sum` 复核，与任务书申报值逐字一致；不重检）
- `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`（除 SC-002 两 loci）sha256=`7f44240f3d6abe240dfe549677e8687d5fb1a0b9461a2bcdb60ec1bc0ecdbc1e`
- `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements.md` sha256=`8227313c03963ef2f84343244ff63254d8de0d35556de41a6fb9153d16dd73a9`
- `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements-quality-2026-12-18.md` sha256=`b4db439ef857eedba8b1ce608c317700b52d34392f9dc7ae08acfa20f93d2bcc`
- `.specify/features.md` sha256=`248ff6eedf2b5218892a99dc52e5521e09dbff4899849a8555540c89300e7e7f`
- `.specify/features/130-mieb-bounded-overdelivery.md` sha256=`84fe690587f7a0667e59218e2cdf16f102a3aaee7a2b1e7712d78ef19de41f74`
- `.specify/specs/130-mieb-bounded-overdelivery/plan.md` sha256=`6813a6f6bb79b60582a0aa7dce91561c521abc1946207c930c4e9b051beac5f2`
- `.specify/specs/130-mieb-bounded-overdelivery/data-model.md` sha256=`06ea3b322cb3a99b3228fb0d0591acdbaf584ed4ea676b8e6f1f25f025c2a83d`
- `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` sha256=`916b171dc12e5216bcdfb55f67450027a64d20861782f88b558b408d2f429765`
- `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md` sha256=`88f11d7583f0207087f373c46d64d48ada789ad24b027cf111efe6ecb2414f96`
- `.specify/specs/130-mieb-bounded-overdelivery/research.md` sha256=`1324fc3de327e73e203841f64c8ca8f2a7058b257450585537f281ca52af38d1`
- `.specify/specs/130-mieb-bounded-overdelivery/tasks.md` sha256=`19d65c0e10334fbe9cb44412623174f6f3a480d4f6e3c48dd4be96803ae3397b`
- `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md` sha256=`0d06a7212b91457d834d8973886347e370b40d7384ff48216dc544f87edb6e46`
- `.specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md` sha256=`5638e898af83e459e5431903a365970a3b838ef3e83a952b4fc71d544dfcea0f`
- `.specify/specs/130-mieb-bounded-overdelivery/contracts/owner-and-delta-policy.contract.md` sha256=`51f8e909d52f0d919d53b927f36b3a291de7f5626313e40a930edb64c9299bad`
- `.specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md` sha256=`b252b5819cf53fc22b83c8bbf9158a87f44022bf883c8fe4cf40f04aad36418d`
- `.specify/constitution.md` sha256=`9e54f7753441e69dc2b8f239b1f1c5809f9ed88174aaa20edaa1765978b821d0`

### One-hop neighbors re-checked（修复 loci 的直接引用/复述面）
- 契约层（两腿口径逐字一致，自 repair-r2 起未改动）：C-13 `declarations-and-projections.contract.md:14`（判决仅由 degree 经 `bounded_max_at` 导出）、C-17 `:18` + 追溯行 `:31`、C-41 `scenarios-and-guards.contract.md:12`、C-42 `:13`。SC-002 `:363` 两腿句与 C-17 `:18` 逐字同构；SC-002 Source `:377` 与 C-41 `:12` 语义同构。
- tasks（一致）：T009 `tasks.md:292`（threshold leg changes the verdict; cap leg changes the candidate disposition with the verdict unchanged）、Phase 9 IT `:391`（阈值腿判决改变；cap 腿候选 disposition 改变、判决不变）、T039 `:394`（`small` -> `bounded-max`, verdict change / disposition change, verdict unchanged）；T021 `:323` 仅字面量纪律，无变异期望句。
- `plan.md:121`（T-001 discriminating_evidence）限定「一处判定值（如阈值）…观察判决随之改变」，未宣称 cap 改动改判决；`plan.md:498`（SC-002 Acceptance Coverage 行）仅「变异演练捕获」。一致。
- `feature-ref.md:81`（SC-002 行）仅「变异演练捕获」。一致。
- `quickstart.md:165–168`（S-6）仅演示阈值腿（`bounded_max_at` 3→2 重跑 semantic-error → `bounded-max`；3→4 重跑 omitted-flag → `small`），无 cap 腿判决期望句。一致。
- `data-model.md:143`（I-10）「改变候选、或增删/重复一个同 key 的 user item 绝不改变判决或 degree」与 C-13 一致；`:145`（I-12）为字面量禁令范围，无变异期望句。`research.md:156`（D-3）仅字面量扫描范围。一致。
- `requirements.md:132`（US3 场景 3）/ `:283`（FR-025）/ `:285`（FR-027）的「变异演练」指种子红/守卫非空真，非 facts 单值判决期望。一致。
- 残留措辞扫描：`grep -n '改动条目中一个值\|改动条目一个值' requirements.md` → 0 命中（旧无条件措辞已清除）；`grep -rn '改变判决\|判决不变\|观察判决' requirements.md` → 仅 `:363`、`:377` 两腿口径；全制品 `grep -rn`（含 `判决变化`/`随之改变`/`改…值…判决`）无「改任何值都改变判决」残留读法。
- 宪法对齐：无冲突——Principle IV（种子红与守卫先于主体仍成立）、Principle XIV（值域仍只在 facts 条目，引擎无字面量副本）、Principle XXI（接口面未动）；无 CRITICAL。

### Carried finding dispositions（逐条）
| ID | Sev | Disposition | Reason / evidence |
|---|---|---|---|
| r3-a1-F001 | HIGH | **fixed** | `requirements.md:363`（SC-002）改为「改动条目声明值即改变声明的期望结局…阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变」；`:377`（SC-002 Source）同步为同口径两腿句；与 C-13/C-17/C-41/C-42、tasks T009/Phase 9 IT/T039 一致；旧无条件句 0 命中。 |
| r2-a3-F001 | HIGH | **fixed**（still） | 契约/tasks 哈希与 Round 3 相同；C-17 `:18`/C-41 `:12`/C-42 `:13`/T009 `:292`/Phase 9 IT `:391`/T039 `:394` 两腿口径在位，cap 腿仍为 disposition 改变而判决不变。 |
| r2-a3-F002 | MEDIUM | deferred | 12 行 `承载 FR` 与 green-claimed 条款 FR 并集漂移；未触碰，仍复现（域外 tasks 未改）。 |
| r2-a3-F003 | MEDIUM | deferred | T001 未捕获 `sync-mirrors.py --check` 基线，T016/T044/GATE-2 引用悬空；未触碰，仍复现。 |
| r2-a3-F004 | MEDIUM | deferred | GATE-4 只检查 final 路径 SC-001…SC-007 的 status 行，SC-008…SC-011 无门检查；未触碰，仍复现。 |
| r2-a3-F005 | MEDIUM | deferred | C-16 与 C-22 对越域 projection item `state` 降级理由归属冲突；未触碰，仍复现。 |
| r2-a3-F006 | LOW | deferred | `tasks.md:14` 称每相位有 Checkpoint，Phase 1/2/11 无；未触碰，仍复现。 |
| r2-a3-F007 | LOW | deferred | C-21/C-28 未定义非选项位置参数处理；未触碰，仍复现。 |
| r2-a3-F008 | LOW | deferred | Plan-Derived Coverage 行 10 的 owning `T001` 属多余；未触碰，仍复现。 |
| a3-F004 | MEDIUM | deferred | `small_step.per_run_cap` 取值界未在条款单列；C-13/C-16/C-42 未改动，仍复现。 |
| a3-F005 | MEDIUM | deferred | 候选 `class` 越出 `{correction, decision}` 仍无失败模式；相关句未改动，仍复现。 |
| a3-F007 | MEDIUM | deferred | 临时目录纪律/`.gitignore` 前置未写入 T010/T032/T039；三行未改动，仍复现。 |
| a3-F008 | MEDIUM | deferred | 新目录 directory-map 登记缺失；T001/T004–T007/C-46 未改动，仍复现。 |
| a3-F010 | LOW | deferred | T008/T016/T044 缺 `[blockedBy: T001]`；未改动，仍复现。 |
| a3-F011 | LOW | deferred | `explicit_decisions` 成员 schema 未定义；C-11/C-22 未改动，仍复现。 |
| r2-a1-F001…F011 | MEDIUM | deferred (×11) | a1 域复用（`requirements.md` 仅 SC-002 两 loci 被路由修复，其余内容哈希复核一致；各条对象不涉变异演练句，`F014` 引用的 SC-002 字面量扫描豁免句未改动）；Round 2 检测结论复用，保持开放。 |
| r2-a1-F012 | LOW | deferred | 同上（a1 域复用）。 |
| r2-a1-F013 | LOW | deferred | 同上（a1 域复用）。 |
| r2-a1-F014…F017 | MEDIUM | deferred (×4) | 同上（a1 域复用）；`F014` 的 REQ:363 对象为非变异句部分，未改动。 |
| r2-a1-F018 | LOW | deferred | 同上（a1 域复用）。 |
| r2-a2-F001…F004 | LOW | deferred (×4) | a2 域复用（哈希与 Round 2/3 逐字一致），检测结论复用；保持开放。 |

## New findings (round 4)

无 — 增量复检范围内（touched loci + 一跳邻居）无新发现；**无 open CRITICAL/HIGH**（CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 0）。r3-a1-F001 关闭后无开放 C/H，不触发「增量轮仍留开放 C/H → 全量重跑」升级判据。

## Deterministic gate readings（驱动已复跑；backstop 引用，不替代检测）
- `validate-requirements` ok 0 error / 0 warning；`validate-tasks` PASS 0/0；`pre-analyze-check` requirements|plan|tasks 均 pass（fr 29 / sc 11 / tasks 51 / clauses 35）；`decomposition-check` plan|tasks 均 proceed（fr 29 / task 51）；`validate-checklist` ok；`validate-decision-tensions` 0 error；`account-clause-coverage` ok（FR 29/29、claimed clauses 35）；`sync-mirrors.py --check` rc 0；`audit-plan-changes`（base 4bb76c5e1→a789286b3）touched=[] classification=none。

## Recompute confirmation（结构核验；无变化）
- 条款：35（owner C-01…C-08 = 8；declarations C-10…C-17 = 8；engine C-20…C-29 = 10；scenarios C-40…C-48 = 9）；35 行追溯行与 clause 尾部标注逐条相等（0 mismatch；C-48 尾部为 `(SC-009, SC-005)`，追溯行同）。
- 认领：35 个 `[green: contracts/<file>#C-NN]` 认领（唯一 35；每条款恰一次；每契约内序号递增；无不存在条款引用；无重复）；唯一其他 `[green:]` 为 Format 示例 `tasks.md:173`。
- 需求/任务：29 FR（FR-001…FR-029 连续）；11 SC（SC-001…SC-011 连续）；51 任务（T001…T051 连续，13 `[P]`，39 `[blockedBy:]`，51 未勾）；11 相位（Phase 1…Phase 11）；checklist 未勾 `[Gap]` = 0。
- 与 Round 3 结构计数一致，无变化需具名。
