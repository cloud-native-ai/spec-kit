# 两顶帽子与镜像同步读数（T010）

**Date (UTC)**: 2026-12-09
**Run id**: r20261209T035636Z-122a / implement / pkg1
**Task**: T010（US1；两顶帽子 FR-026，镜像一致 C-062 / SC-010 / DoD-6 / GATE-2）

## 两顶帽子声明

- **帽 1（框架源，可分发）**：本特性的改动落在框架源——`shared/definitions/superagent-definitions.md`（T008：新增 `## Communication Channel (通信通道)` 一节 + preamble 一句 + Terminology Boundaries 一行）与 `shared/definitions/subagent-definitions.md`（T009：恰一条指向通道节的指针行）。
- **帽 2（运行时副本）**：`.specify/shared/****` 由既有同步命令从已提交的框架源逐字节生成；**未手改任何镜像**。

## 同步命令与真实输出

```
$ python3 scripts/python/sync-mirrors.py --write --only shared
scope --only: shared
DIFF .specify/shared/definitions/subagent-definitions.md
DIFF .specify/shared/definitions/superagent-definitions.md
sync  shared/ -> .specify/shared/ (2 files)
```

## 镜像检查（相对 T002 基线，判据：无**新增**漂移）

```
$ python3 scripts/python/sync-mirrors.py --check
rc = 0
...
ok    shared/ == .specify/shared/ (138 files, byte-identical)
```

- **T002 基线失败对集合 = ∅**（`notes/baseline-mirror-check.txt`）。
- 本次 `--check` 失败对集合 = ∅ → **零 NEW drift**（GATE-2 / C-062 / SC-010 判据满足）。

## 两对逐对 `diff -q`（GATE-2 逐对佐证）

```
$ diff -q shared/definitions/superagent-definitions.md .specify/shared/definitions/superagent-definitions.md
(no output) ; exit 0
$ diff -q shared/definitions/subagent-definitions.md .specify/shared/definitions/subagent-definitions.md
(no output) ; exit 0
```

## 消费行

- GATE-2 / DoD-6 / SC-010：`notes/baseline-mirror-check.txt`（基线 ∅）↔ 本文件（检查 ∅）= 零新增漂移；plan.md § Mirror Obligations 所列两对逐对 `diff -q` exit 0。
- 后续 T042 将在本文件追加目录治理与命名读数（本文件是两顶帽子读数的单一落点）。
# US2 探测面镜像同步读数（T017）

**Date (UTC)**: 2026-12-09
**Run id**: r20261209T035636Z-122a / implement / pkg2
**Task**: T017（US2；镜像同步 pair scripts strict + pair skills/internal；C-062 / SC-010 / GATE-2）

## 两顶帽子声明

- **帽 1（框架源，可分发）**：`scripts/python/channel-probe.py`（T014 新建）；`skills/internal/run-agent/SKILL.md`（T016 派发前探测段）；`skills/internal/run-agent/references/dispatch-preflight.md`（T015 独立附加段）。
- **帽 2（运行时副本）**：`.specify/scripts/python/channel-probe.py`、`.specify/skills/internal/run-agent/SKILL.md`、`.specify/skills/internal/run-agent/references/dispatch-preflight.md` 由既有同步命令从已提交的框架源逐字节生成；**未手改任何镜像**。

## 同步命令与真实输出

```
$ python3 scripts/python/sync-mirrors.py --write --only scripts --only skills/internal
scope --only: scripts, skills/internal
DIFF .specify/skills/internal/run-agent/SKILL.md
DIFF .specify/skills/internal/run-agent/references/dispatch-preflight.md
sync  skills/internal/ -> .specify/skills/internal/ (2 files)
MISS  .specify/scripts/python/channel-probe.py
sync  scripts/ -> .specify/scripts/ (1 files)
```

## 镜像检查（相对 T002 基线，判据：无**新增**漂移）

```
$ python3 scripts/python/sync-mirrors.py --check
rc = 0
...
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    scripts/ == .specify/scripts/ (139 files, byte-identical)
ok    shared/ == .specify/shared/ (138 files, byte-identical)
```

- **T002 基线失败对集合 = ∅**（`notes/baseline-mirror-check.txt`）。
- 本次 `--check` 失败对集合 = ∅ → **零 NEW drift**（GATE-2 / C-062 / SC-010 判据满足）。

## 三对逐对 `diff -q`（GATE-2 逐对佐证）

```
$ diff -q scripts/python/channel-probe.py .specify/scripts/python/channel-probe.py
(no output) ; exit 0
$ diff -q skills/internal/run-agent/SKILL.md .specify/skills/internal/run-agent/SKILL.md
(no output) ; exit 0
$ diff -q skills/internal/run-agent/references/dispatch-preflight.md .specify/skills/internal/run-agent/references/dispatch-preflight.md
(no output) ; exit 0
```

## 消费行

- GATE-2 / DoD-6 / SC-010：`notes/baseline-mirror-check.txt`（基线 ∅）↔ 本节读数（检查 ∅）= 零新增漂移；三对逐对 `diff -q` exit 0。

# US3 派发面镜像同步读数（T025）

**Date (UTC)**: 2026-12-09
**Run id**: r20261209T035636Z-122a / implement / pkg3（a2 补读数）
**Task**: T025（US3；镜像同步 pair skills/internal + pair skills/external；C-062 / SC-010 / GATE-2）

## 两顶帽子声明

- **帽 1（框架源，可分发）**：`skills/internal/run-agent/SKILL.md`（T021 通道选择与具名回退段）；`skills/internal/create-team/scripts/dispatch.sh`（T022 通道附加字段）；`skills/external/sdd-loop-driver/scripts/stage-runner.sh`（T023 旁路合并）；`skills/external/sdd-loop-driver/references/dispatch-recipes.md`（T024 探测与记录配方）。
- **帽 2（运行时副本）**：`.specify/skills/internal/run-agent/SKILL.md`、`.specify/skills/internal/create-team/scripts/dispatch.sh`、`.specify/skills/sdd-loop-driver/scripts/stage-runner.sh`、`.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` 由既有同步命令从已提交的框架源逐字节生成；**未手改任何镜像**。

## 同步命令与真实输出

```
$ python3 scripts/python/sync-mirrors.py --write --only skills/internal --only skills/external
scope --only: skills/internal, skills/external
ok    skills/external/ == .specify/skills/ (475 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
write_rc=0
```

幂等复核：镜像在 T021–T024 提交序列中已同步，本次 `--write` 零 DIFF、零文件改动（`git status --porcelain` 复读为空）。

## 镜像检查（相对 T002 基线，判据：无**新增**漂移）

```
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (475 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (139 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (138 files, byte-identical)
check_rc=0
```

- **T002 基线失败对集合 = ∅**（`notes/baseline-mirror-check.txt`）。
- 本次 `--check` 失败对集合 = ∅ → **零 NEW drift**（GATE-2 / C-062 / SC-010 判据满足）。

## 四对逐对 `diff -q`（GATE-2 逐对佐证；external 镜像映射 `.specify/skills/<name>/…`）

```
$ diff -q skills/internal/run-agent/SKILL.md .specify/skills/internal/run-agent/SKILL.md
(no output) ; exit 0
$ diff -q skills/internal/create-team/scripts/dispatch.sh .specify/skills/internal/create-team/scripts/dispatch.sh
(no output) ; exit 0
$ diff -q skills/external/sdd-loop-driver/scripts/stage-runner.sh .specify/skills/sdd-loop-driver/scripts/stage-runner.sh
(no output) ; exit 0
$ diff -q skills/external/sdd-loop-driver/references/dispatch-recipes.md .specify/skills/sdd-loop-driver/references/dispatch-recipes.md
(no output) ; exit 0
```

- 四对均 exit 0、无输出（byte-identical）。

## 消费行

- GATE-2 / DoD-6 / SC-010：`notes/baseline-mirror-check.txt`（基线 ∅）↔ 本节读数（检查 ∅，`check_rc=0`）= 零新增漂移；四对逐对 `diff -q` exit 0。

# T042 — 两顶帽子逐副本分类、目录治理与命名读数

**Date (UTC)**: 2026-12-09
**Task**: T042（US5；FR-024、FR-025、FR-026；C-059、C-060、C-061；SC-010）
**对应关系约定**: 「对应框架源文件」按 `plan.md` § Mirror Obligations 与 `feature-ref.md` § 镜像映射认定（本文件不另立映射；运行期由 `test_channel_engineering.py::_mirror_map` 从 plan 表读回）。

## 1. 变更集内 `.specify/` 运行时副本逐副本分类（① / ②，无第三类）

判据（SC-010）：① 同一变更集内存在对应框架源文件的改动；② 该副本文件在 `HEAD` 上与对应框架源文件逐字节一致。读数：

| 运行时副本（`.specify/…`） | 对应框架源 | ① 源同变更集改动 | ② HEAD 逐字节相等 | 归类 |
|---|---|---|---|---|
| `shared/definitions/superagent-definitions.md` | `shared/definitions/superagent-definitions.md` | True | True | **①+②** |
| `shared/definitions/subagent-definitions.md` | `shared/definitions/subagent-definitions.md` | True | True | **①+②** |
| `scripts/python/channel-probe.py` | `scripts/python/channel-probe.py` | True | True | **①+②** |
| `skills/internal/run-agent/SKILL.md` | `skills/internal/run-agent/SKILL.md` | True | True | **①+②** |
| `skills/internal/run-agent/references/dispatch-preflight.md` | `skills/internal/run-agent/references/dispatch-preflight.md` | True | True | **①+②** |
| `skills/internal/create-team/scripts/dispatch.sh` | `skills/internal/create-team/scripts/dispatch.sh` | True | True | **①+②** |
| `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh` | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | True | True | **①+②** |
| `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | True | True | **①+②** |

- 8 个副本文件全部归入 ①+②；`unpaired`（第三类）计数 = **0**；违反清单为空。
- 反方向（帽 1 → 帽 2）：每个有镜像的已改源文件，其镜像在同一变更集内在位且逐字节相等（8/8）。
- 非盲校验：注入一个未配对副本路径后分类器检出 `unpaired`（T034 测试内种子）。

## 2. 目录治理（FR-024 / C-059）

新目录读数（相对 `BASELINE` 的目录集合）：

```
NEW DIRS (change set):
  .specify/specs/122-super-sub-channel/{,checklists,checkpoints,contracts,notes,test-evidence,test-evidence/analyze}
  tests/fixtures/channel{,/executables,/records}
```

- **新顶层目录 = 0**（全部新目录均非顶层）。
- **新运行时目录 = 0**：`.specify/` 下的新目录全部位于本特性的制品树 `.specify/specs/122-super-sub-channel/` 内（按特性目录约定登记）；`tests/fixtures/channel/` 属框架源测试夹具树，不是运行时可写目录。
- 探测记录落**既有**派发日志目录（逐件文件 `<label>.channel-probe.json`），临时数据只进受 `.gitignore` 覆盖的 `.specify/.tmp/`（本包全部临时读数目录在此）。
- 违规清单为空；非盲校验：种子路径 `.specify/agents/probe-store/…` 与顶层 `runtime/…` 均被检出。

## 3. 命名（FR-025 / C-060）

- **协议名官方写法**：owner 页通道节的协议标识符表恰为 `a2a` / `acp`（机器标识符，按 owner 页表一）；叙述用官方写法 `A2A` / `ACP`（research.md 全文）。自造变体扫描在变更集全部 156 个文件上的命中 = **0**——模式清单的唯一所在是 `tests/contract/test_channel_engineering.py::BANNED_PROTOCOL_VARIANTS`（连字符拆写、连字符长名、无空格长名、点分缩写等变体形态），本文件不复述其字形（One Source of Truth）。
- **单一命名源**：探测脚本不硬编码任何协议标识符（`"acp"` / `"a2a"` 字面量均不存在，运行期从 owner 页表一/表二解析）；两个 writer 不硬编码通道身份值或理由值（`"protocol"` / `"stdio"` 引号字面量均不存在），六个通道字段经声明的环境接口透传。
- **成员 / 读数 / 理由集未另起别名**：通道身份别名候选（`protocol_channel` / `stdio_channel` / `proto-channel` / `standard-io` / `stdin-stdout`）命中 = **0**；通道成员标识 `protocol` / `stdio`、读数三值与理由八值均按 owner 页通道节取值，派发面只按路径引用。
- **Grounded Naming**：新名字 `channel-probe.py`、`channel` / `channel_reason` / `channel_preference` / `capability_reading` / `capability_reason` / `capability_probe_ref` 均来自 owner 页通道节与 `data-model.md` E-1…E-4 的既有命名（模仿最近同族命名，无自创变体）。

## 4. 消费行

- SC-010（两顶帽子 + 镜像一致）：本节 §1 与 T010 / T017 的镜像读数、`notes/baseline-mirror-check.txt`（基线 ∅）合并成立；全量收口归 T048。
- FR-024 / FR-025 的读数为本节 §2 / §3（非盲种子见 T034 契约测试）。

# T048 — 全量镜像收口（GATE-2 / DoD-6 / FR-026 收口行）

**Date (UTC)**: 2026-12-09
**Task**: T048（Polish；GATE-2、DoD-6、FR-026、SC-010 的全量收口）
**命令与完整输出**: `test-evidence/t048-mirror-closure.txt`（写入、检查与逐对 diff 的单次全量捕获）

## 1. 全量写入

```
$ python3 scripts/python/sync-mirrors.py --write --only shared --only scripts --only skills/internal --only skills/external
scope --only: shared, scripts, skills/internal, skills/external
ok    skills/external/ == .specify/skills/ (475 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    scripts/ == .specify/scripts/ (139 files, byte-identical)
projected[bash-version-guard] … ok（3 行）
projected[python-version-bridge] … ok（3 行）
ok    shared/ == .specify/shared/ (138 files, byte-identical)
write_rc=0
```

全部 pair 已是 `byte-identical`，写入为零改动（本阶段前序镜像同步已落位）。

## 2. 全量检查（判据：相对 `notes/baseline-mirror-check.txt` 零 NEW drift）

```
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (475 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (139 files, byte-identical)
projected[…] … ok（6 行）
ok    shared/ == .specify/shared/ (138 files, byte-identical)
check_rc=0
```

- `HEAD` 失败对集合 = **∅**；`BASELINE`（`notes/baseline-mirror-check.txt`，T002 冻结）失败对集合 = **∅**；逐对相同 → **零 NEW drift**。
- `scripts/` 文件数 138 → 139 的唯一差异是本特性新增的 `scripts/python/channel-probe.py`（已同步）；文件数不是漂移判据，失败对集合是。

## 3. plan.md § Mirror Obligations 逐对 `diff -q`（8 对）

| # | 源 | 镜像 | `diff -q` |
|---|----|------|-----------|
| 1 | `shared/definitions/superagent-definitions.md` | `.specify/shared/definitions/superagent-definitions.md` | exit 0 |
| 2 | `shared/definitions/subagent-definitions.md` | `.specify/shared/definitions/subagent-definitions.md` | exit 0 |
| 3 | `scripts/python/channel-probe.py` | `.specify/scripts/python/channel-probe.py` | exit 0 |
| 4 | `skills/internal/run-agent/SKILL.md` | `.specify/skills/internal/run-agent/SKILL.md` | exit 0 |
| 5 | `skills/internal/run-agent/references/dispatch-preflight.md` | `.specify/skills/internal/run-agent/references/dispatch-preflight.md` | exit 0 |
| 6 | `skills/internal/create-team/scripts/dispatch.sh` | `.specify/skills/internal/create-team/scripts/dispatch.sh` | exit 0 |
| 7 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh` | exit 0 |
| 8 | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | exit 0 |

`docs/`、`tests/`、`test-evidence/` 无镜像义务（plan.md § Mirror Obligations 末段）；本行 T047 触及的 `docs/reference/agents/design.md` 不产生镜像对。

## 4. 消费行

- **GATE-2 / DoD-6 / SC-010**：§2 的零 NEW drift + §3 的 8/8 `diff -q` exit 0 即全量收口。
- 本行是两顶帽子（FR-026）的收官读数；前序分阶段读数见本文件 §T010 / §T017 / §T025 / §T042。
