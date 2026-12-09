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