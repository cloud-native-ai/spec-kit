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
