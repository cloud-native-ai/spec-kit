# analyze-r3-a1 findings — contracts × tasks × constitution (round 3, incremental re-check, read-only)

- Line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / package `analyze-r3-a1` / date 2026-12-18
- Repair under review: commit `4bb76c5e1`（repair-r2：r2-a3-F001 确认 HIGH 的 cap 变异演练期望统一；`PLAN-EDIT` 2 条 minor）；`git show --stat` 触碰 `contracts/declarations-and-projections.contract.md`、`contracts/scenarios-and-guards.contract.md`、`tasks.md` + 域外记录 `test-evidence/repair-r2-gates.txt`、`test-evidence/repair-r2-notes.md`。
- Read domain (judgment basis): `.specify/specs/130-mieb-bounded-overdelivery/contracts/` (4 files), `.specify/specs/130-mieb-bounded-overdelivery/tasks.md`, `.specify/constitution.md`.
- One-hop neighbors (reference-only): `requirements.md`, `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md`.
- Method owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` § Rounds / § Incremental re-check protocol / § Domain and output budget + `references/detection-and-severity.md` + `references/validation-and-report.md`.
- Method: **incremental re-check** — scope = exactly (i) round-2 repaired loci + (ii) their one-hop neighbors; untouched domains reused with declared content hashes (below), detection not reopened.
- Validation layer: not applicable to this worker package (analysis package, not a validator); r3-a1-F001 (HIGH) requires a fresh-context, read-only validator before it is a gate input.
- Write surface: this file only; strict read-only; no existing file modified; no commit/push/journal; no branch action.
- Findings total (new in round 3): **1** — CRITICAL 0 / HIGH 1 / MEDIUM 0 / LOW 0.
- Anomalies: 未发现异常.

## Round record

### Touched-loci set (round 2 repair)
| Repaired locus | File:line | Disposition |
|---|---|---|
| C-17 clause（两腿演练句 + Red when） | `contracts/declarations-and-projections.contract.md:18` | fixed (see r2-a3-F001 row) |
| C-17 traceability row description | `contracts/declarations-and-projections.contract.md:31` | fixed（描述同步：阈值腿改判决、cap 腿改 disposition 而判决不变） |
| C-42 guard roster（`test_mieb_declarations.py` 变异演练主题） | `contracts/scenarios-and-guards.contract.md:13` | fixed（阈值腿改变判决、cap 腿改变候选 disposition 而判决不变） |
| T009 guard description（mutation drill helper） | `tasks.md:292` | fixed（threshold leg changes the verdict; cap leg changes the candidate disposition with the verdict unchanged） |
| Phase 9 Independent Test | `tasks.md:391` | fixed（声明的期望结局改变：阈值腿判决改变；cap 腿候选 disposition 改变、判决不变） |
| T039 facts mutation drills | `tasks.md:394` | fixed（`verdict change` / `disposition change, verdict unchanged`） |

### One-hop neighbors re-checked（修复条款引用面）
- Contracts in-domain: C-13 (`declarations-and-projections.contract.md:14`), C-16 (`:17`), C-41 (`scenarios-and-guards.contract.md:12`), C-43 (`:14`), C-48 (`:19`); traceability rows `:26`, `:27`, `:31`, `:33`; header `**FR 覆盖**` lines of all 4 contracts.
- Tasks in-domain: T021 (`tasks.md:323`), T039 (`:394`), T040 (`:395`), GATE-4 (`:32`), T001 (`:275`), T050 (`:425`), coverage row 10 (`:50`).
- Neighbors: `requirements.md:363` (SC-002) + `:377` (SC-002 Source); `plan.md:121` (T-001 discriminating_evidence) + `:498` (SC-002 Acceptance Coverage); `quickstart.md:161–168` (S-6); `data-model.md:145` (I-12); `research.md:152`, `:156` (D-2/D-3); `feature-ref.md:81` (SC-002 row).

### Reused domains（具名复用，内容哈希经 `sha256sum` 复核与 Round 2 申报值逐字一致；不重检）
a1 domain:
- `.specify/specs/130-mieb-bounded-overdelivery/requirements.md` sha256=`3a5ab7f9d9f1aa7d20ebdfcf4bb3685b4516b2b4730050ed6d2016a28e398702`
- `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements.md` sha256=`8227313c03963ef2f84343244ff63254d8de0d35556de41a6fb9153d16dd73a9`
- `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements-quality-2026-12-18.md` sha256=`b4db439ef857eedba8b1ce608c317700b52d34392f9dc7ae08acfa20f93d2bcc`
- `.specify/features.md` sha256=`248ff6eedf2b5218892a99dc52e5521e09dbff4899849a8555540c89300e7e7f`
- `.specify/features/130-mieb-bounded-overdelivery.md` sha256=`84fe690587f7a0667e59218e2cdf16f102a3aaee7a2b1e7712d78ef19de41f74`
a2 domain:
- `.specify/specs/130-mieb-bounded-overdelivery/plan.md` sha256=`6813a6f6bb79b60582a0aa7dce91561c521abc1946207c930c4e9b051beac5f2`
- `.specify/specs/130-mieb-bounded-overdelivery/data-model.md` sha256=`06ea3b322cb3a99b3228fb0d0591acdbaf584ed4ea676b8e6f1f25f025c2a83d`
- `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` sha256=`916b171dc12e5216bcdfb55f67450027a64d20861782f88b558b408d2f429765`
- `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md` sha256=`88f11d7583f0207087f373c46d64d48ada789ad24b027cf111efe6ecb2414f96`
- `.specify/specs/130-mieb-bounded-overdelivery/research.md` sha256=`1324fc3de327e73e203841f64c8ca8f2a7058b257450585537f281ca52af38d1`

### Current-tree hashes of the in-domain read files (round record)
- `contracts/declarations-and-projections.contract.md` sha256=`0d06a7212b91457d834d8973886347e370b40d7384ff48216dc544f87edb6e46`
- `contracts/engine-and-report.contract.md` sha256=`5638e898af83e459e5431903a365970a3b838ef3e83a952b4fc71d544dfcea0f`
- `contracts/owner-and-delta-policy.contract.md` sha256=`51f8e909d52f0d919d53b927f36b3a291de7f5626313e40a930edb64c9299bad`
- `contracts/scenarios-and-guards.contract.md` sha256=`b252b5819cf53fc22b83c8bbf9158a87f44022bf883c8fe4cf40f04aad36418d`
- `tasks.md` sha256=`19d65c0e10334fbe9cb44412623174f6f3a480d4f6e3c48dd4be96803ae3397b`
- `.specify/constitution.md` sha256=`9e54f7753441e69dc2b8f239b1f1c5809f9ed88174aaa20edaa1765978b821d0`

### Carried finding dispositions（逐条）
| ID | Sev | Disposition | Reason / evidence |
|---|---|---|---|
| r2-a3-F001 | HIGH | **fixed** | C-17 (`:18`) 两腿句与 Red when 已改为「阈值腿…改变判决（`small` → `bounded-max`），cap 腿…改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（见 C-13、C-41）」/「任一腿变异演练未改变该腿期望结局（阈值腿判决未变或 cap 腿候选 disposition 未变）」；追溯行 `:31`、C-42 (`:13`)、T009 (`:292`)、Phase 9 IT (`:391`)、T039 (`:394`) 同步。复算：`grep -rn '改变判决' contracts tasks.md` 仅命中 C-17 `:18` 与 C-42 `:13`（均只描述阈值腿）；`判决不变` 命中 C-17 `:18`/`:31`、C-41 `:12`、C-42 `:13`、tasks `:391`，`verdict unchanged` 命中 tasks `:292`/`:394`；无 cap 腿改变判决残留。 |
| r2-a3-F002 | MEDIUM | deferred | 12 行 `承载 FR` 与 green-claimed 条款 FR 并集漂移（T014/T016/T018/T019/T020/T023/T025/T027/T030/T032/T040/T048）；repair-r2 未触碰这些行，当前树仍复现。 |
| r2-a3-F003 | MEDIUM | deferred | T001 未捕获 `sync-mirrors.py --check` 基线，T016/T044/GATE-2 引用悬空；T001/T016/T044/GATE-2 均未改动，仍复现。 |
| r2-a3-F004 | MEDIUM | deferred | GATE-4 只检查 final 路径 SC-001…SC-007 的 status 行，SC-008…SC-011 无门检查；GATE-4/T050 未改动，仍复现。 |
| r2-a3-F005 | MEDIUM | deferred | C-16 与 C-22 对越域 projection item `state` 的降级理由归属冲突；C-16/C-22/C-11 未改动，仍复现。 |
| r2-a3-F006 | LOW | deferred | `tasks.md:14` 称每相位有 Checkpoint，Phase 1/2/11 无；该行未改动，仍复现。 |
| r2-a3-F007 | LOW | deferred | C-21/C-28 未定义非选项位置参数处理；未改动，仍复现。 |
| r2-a3-F008 | LOW | deferred | Plan-Derived Coverage 行 10 的 owning `T001` 属多余；行 10/T001/T051/GATE-3 未改动，仍复现。 |
| a3-F004 | MEDIUM | deferred | `small_step.per_run_cap` 取值界未在条款单列；C-13/C-16/C-42 未改动，仍复现。 |
| a3-F005 | MEDIUM | deferred | 候选 `class` 越出 `{correction, decision}` 仍无失败模式；C-04/C-22/C-23/C-17 相关句未改动，仍复现。 |
| a3-F007 | MEDIUM | deferred | 临时目录纪律/`.gitignore` 前置未写入 T010/T032/T039；三行未改动，仍复现。 |
| a3-F008 | MEDIUM | deferred | 新目录 directory-map 登记缺失；T001/T004–T007/C-46 未改动，仍复现。 |
| a3-F010 | LOW | deferred | T008/T016/T044 缺 `[blockedBy: T001]`；未改动，仍复现。 |
| a3-F011 | LOW | deferred | `explicit_decisions` 成员 schema 未定义；C-11/C-22/C-23 未改动，仍复现。 |
| r2-a1-F001 | MEDIUM | deferred | a1 域复用（哈希未变），repair-r2 未触碰其域文件，Round 2 检测结论复用；保持开放。 |
| r2-a1-F002 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F003 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F004 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F005 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F006 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F007 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F008 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F009 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F010 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F011 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F012 | LOW | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F013 | LOW | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F014 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F015 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F016 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F017 | MEDIUM | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a1-F018 | LOW | deferred | 同上（a1 域复用，哈希未变）。 |
| r2-a2-F001 | LOW | deferred | a2 域复用（哈希未变），repair-r2 未触碰其域文件，Round 2 检测结论复用；保持开放。 |
| r2-a2-F002 | LOW | deferred | 同上（a2 域复用，哈希未变）。 |
| r2-a2-F003 | LOW | deferred | 同上（a2 域复用，哈希未变）。 |
| r2-a2-F004 | LOW | deferred | 同上（a2 域复用，哈希未变）。 |

## New findings (round 3)

### r3-a1-F001
- **id**: r3-a1-F001
- **severity**: HIGH
- **category**: inconsistency (F cross-clause contradiction, shared object named)
- **artifact**: `requirements.md:363` (SC-002, **Path**: final), `requirements.md:377` (SC-002 Source); `contracts/declarations-and-projections.contract.md:14` (C-13), `:18` (C-17); `contracts/scenarios-and-guards.contract.md:12` (C-41)
- **statement**: Shared object = 单值 facts 条目变异演练的期望可观测结局。`requirements.md` SC-002 仍无条件宣称「改动条目中一个值即改变判决」，其 SC-002 Source 仍规定「改动条目一个值并观察判决变化的变异演练」；而修复后的 C-17/C-41（以 C-13 为锚）把演练钉为两腿——阈值腿改变判决（`small` → `bounded-max`），cap 腿只改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变。按 SC-002 字面，改 cap 值也必须改变判决；按 C-13（判决仅由 degree 经 `bounded_max_at` 导出）与 C-41（cap 腿判决不变），改 cap 值不改变判决。两处对同一对象施加互斥判据：契约侧已由 repair-r2 统一，需求侧 SC-002 残留同族矛盾（与已修复的 r2-a3-F001 同一共享对象，位于需求层）。
- **evidence**: SC-002 (`requirements.md:363`) 逐字：「…改动条目中一个值即改变判决且无需改引擎源码（变异演练；判据：条目结构断言 + 引擎源码扫描 + 变异前后读数；证据指针：守卫输出与 `test-evidence/`）」；SC-002 Source (`:377`)：「…改动条目一个值并观察判决变化的变异演练（命令行与输出捕获）。」；C-13 (`:14`)：「判决由 degree 经条目的整型阈值 `bounded_max_at`（MUST ≥ 2）导出：degree 0 → `off`；1 … `bounded_max_at - 1` → `small`；`degree >= bounded_max_at` → `bounded-max`。」；C-41 (`scenarios-and-guards.contract.md:12`)：「cap 腿跨过已接受 → `beyond-step-bound` 边界（对应候选 disposition 由 `accepted` 变为 `beyond-step-bound`，判决不变）」；C-17 (`:18`)：「阈值腿…改变判决（`small` → `bounded-max`），cap 腿…改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（见 C-13、C-41）」。repair-r2 已自行披露该延后：`test-evidence/repair-r2-notes.md:60`「`requirements.md:363/377` SC-002 同族措辞…未区分阈值/cap 腿 — … deferred…建议后续 requirements 修订时对齐阈值腿表述」。SC-002 句无「阈值」限定词（对比 `plan.md:121` 的同族句写作「一处判定值（如阈值）」已限定为判决决定值），故不存在与 C-41/C-13 一致的已限定读法。
- **propagation_surface**: SC-002 final-path acceptance criterion → `plan.md:498` SC-002 Acceptance Coverage / `tasks.md:292`（T009 守卫演练腿）、`tasks.md:394`（T039 演练期望）/ `tests/contract/test_mieb_declarations.py` 演练断言 / `test-evidence/us7-mutations.txt`

## One-hop check notes（一致性依据 / 未出 finding 的核对）
- **修复点两腿口径一致**：C-17 `:18`（含 Red when）与 `:31` 追溯行、C-41 `:12`、C-42 `:13`、T009 `:292`、Phase 9 IT `:391`、T039 `:394`、C-13 `:14` 六处描述同一两腿期望，逐项比对一致；`grep -rn '变异' contracts tasks.md` 无其它判决期望断言。
- **SC-002 同族核查结论**：`requirements.md:363` 与 `:377` 与 C-41/C-13 两腿语义**不一致** → 已作为新 finding `r3-a1-F001` 给出（见上）。
- **plan.md:121** 一致：「改事实条目中的一处判定值（如阈值）并重跑场景，观察判决随之改变」限定为判定值（如阈值），未宣称 cap 改动改变判决。
- **quickstart.md S-6（`:161–168`）** 一致：仅演示阈值腿（`bounded_max_at` 3→2 重跑 semantic-error → `bounded-max`；3→4 重跑 omitted-flag → `small`），未作 cap 腿期望句。
- **data-model.md:145（I-12）/ research.md:156（D-3）/ SC-002「上限值」字面量措辞**：相对 C-17「阈值 `bounded_max_at` 与 cap 的声明数值字面量」为子集表述，不构成互斥；属 R2 复用域 a1/a2 的既有检测范围（参见 r2-a1-F014），repair-r2 未改变该句，不复开。
- **C-16、C-43、C-48** 未改动，无变异判决措辞；其既有 residue（r2-a3-F005 等）维持 deferred。
- **宪法对齐**：repair-r2 未引入冲突——Principle IV（守卫先于主体、种子红与变异演练期望仍成立）、Principle XIV（值域仍只在 facts 条目，引擎无字面量副本；C-17 只要求编辑条目值改变期望结局）、Principle XXI（接口面未动）；无 CRITICAL 宪法冲突。

## Deterministic gate readings（驱动已复跑；backstop 记录，不替代检测）
来源：`test-evidence/repair-r2-gates.txt`（repair-r2 后复跑）。
- `validate-requirements.py`：status ok，0 error / 0 warning（461 lines, 40 definition rows, 7 shared strings）。
- `validate-tasks.py`：PASS，0 error / 0 warning。
- `pre-analyze-check.py --stage requirements|plan|tasks`：三阶段均 `decision=pass errors=0`（advisories=426，waived=0；fr 29 / sc 11 / tasks 51 / clauses 35）。
- `decomposition-check.py --mode tasks`：`decision=proceed`（fr_count 29 / task_count 51）。
- `account-clause-coverage.py --spec-dir`：status ok，claimed clauses 35，FR universe 29 / FR claimed 29 / FR uncovered 0，uncovered beyond baseline 0（`[clause-uncovered] pass`、`[fr-uncovered] pass`；1 warning 为既有 `[clause-unparsable]`，非本特性）。
- `sync-mirrors.py --check`：rc=0，全部 ok（无镜像漂移）。
- 门读数无一变红，未触发「修复点无法解释 → 全量重跑」升级判据；但本轮增量复检新发现 r3-a1-F001（HIGH，待独立验证）；若验证确认，按增量复检协议「增量轮仍留开放 HIGH → 下一轮须全量重跑」。

## Recompute confirmation（结构核验；无变化）
- 条款：35 条 clause bullet（owner C-01…C-08 = 8；declarations C-10…C-17 = 8；engine C-20…C-29 = 10；scenarios C-40…C-48 = 9）；35 行追溯行，逐条与 clause 尾部 `(FR…, SC…)` 标注相等（0 mismatch）；4 份契约 `**FR 覆盖**` 头 = 各自 inline FR 并集（0 drift）。
- 认领：35 个 `[green: contracts/<file>#C-NN]` 认领，35 个条款各恰一次；每契约内认领序递增（owner 8 / declarations 8 / engine 10 / scenarios 9）；全部契约路径存在；唯一其他 `[green:]` 为 Format 示例（`tasks.md:173`）。
- 需求/任务：29 FR（FR-001…FR-029）；11 SC（契约 SC 并集 SC-001…SC-010，SC-011 仅 requirements —— 既有 cross-domain 注记）；51 任务 T001–T051 连续；11 相位（Phase 1…Phase 11）；13 个 `[P]`；39 个 `[blockedBy:]`；任务 `承载 FR` 并集 29/29。
- 与 Round 2 结构计数一致，无变化需具名。
