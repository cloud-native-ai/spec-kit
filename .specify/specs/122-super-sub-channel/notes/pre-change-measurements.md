# T001 — 改前侧读数冻结（pre-change measurements）

**Date (UTC)**: 2026-12-09（采集窗口 11:56Z – 12:02Z；全部读数在**任何框架源编辑之前**采集）
**Run id**: r20261209T035636Z-122a / implement / pkg1
**Task**: T001（tasks.md § Phase 1 Setup；DoD-8 / GATE-7 / GATE-9 / GATE-1 的比较基线；承载 FR-015 / FR-016 / FR-026 / FR-028 / FR-031）
**Tree**: 分支 `122-super-sub-channel`，HEAD `15beae857`（本包开始时的提交）

## (a) owner 页 § Carrier Evidence 与 § Termination 两段的字节读数（DoD-8 / GATE-7 成员级基线）

抽取命令（可复算；两个锚点均为逐字标题行，抽取区间 [标题行, 下一个同级标题) ）：

```
$ awk '/^## Termination \(终止与结算\)$/{f=1; print; next} f && /^## /{exit} f{print}' \
    shared/definitions/superagent-definitions.md > termination.txt
$ awk 'index($0,"### Carrier Evidence")==1{f=1; print; next} f && /^### /{exit} f{print}' \
    shared/definitions/superagent-definitions.md > carrier-evidence.txt
```

读数（改前；头部锚点现状：`## Termination (终止与结算)` 位于第 62 行，`### Carrier Evidence (C1…C6, closed)` 位于第 114 行）：

| 段 | 行数 | 字节数 | sha256 | git hash-object |
|----|------|--------|--------|-----------------|
| § Termination（`## Termination` → 下一 `## ` 前） | 79 | 13784 | `76aa65c6b5f06196fcf343be19a56dbde2a7e435a9b68e456334945aed8a2467` | `fb61741baf0f6402fdcd2fcc1d0cdad1b64b4551` |
| § Carrier Evidence（`### Carrier Evidence` → 下一 `### ` 前） | 15 | 2044 | `fd2a09e3b0448f63d13136d9c2c776768105dfad6e09f5d856d39c075f03956d` | `7e76fed028839f10b174d213be5bec4cfc556a50` |

比较规则（GATE-7 ②）：改后用**同一抽取命令**重抽，逐段 `sha256sum` 与上表相同即差异为空；**MUST NOT 以整文件 diff 代替**（本特性将使该文件整体 diff 非空——只新增通道节、preamble 一句与 Terminology Boundaries 一行）。

## (b) 三个文件级零改动对象的 sha256（C-048 / C-029 / DoD-8 ①）

```
$ sha256sum scripts/python/role-edge-check.py tests/contract/test_role_edge_engine.py scripts/python/execution-config.py
7a65358e4061bb39666402512681bd095e69a9e9fcbd7d1c3bb9e352791e0aa7  scripts/python/role-edge-check.py
70fc42345cb2642bfb137ca73eaa818dfbe6cd8d31828e2433ef70a2278f79c5  tests/contract/test_role_edge_engine.py
f0124afe1d9806b010de2013b6a67b3893d9025b5ab11f4de4121023922c6952  scripts/python/execution-config.py
```

## (c) 确认门扫描的逐文件命中数基线（GATE-9 / C-070，承载 FR-026 / FR-028）

```
$ python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json
# 逐文件计数（对 JSON 的 gates[].file 聚合）：
shared/definitions/superagent-definitions.md: 0
shared/definitions/subagent-definitions.md: 0
skills/internal/run-agent/SKILL.md: 0
skills/internal/run-agent/references/dispatch-preflight.md: 0
skills/external/sdd-loop-driver/references/dispatch-recipes.md: 2
# 全仓 total = 30
```

判据（GATE-9）：实现后这五个文件逐文件命中数 **≤** 上表（不增）。

## (d) 阻断门总数（--summary）与 GATE_TOTAL 既有漂移读数

```
$ python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0

$ grep -n "^GATE_TOTAL" tests/contract/test_clause_coverage.py
87:GATE_TOTAL = 27  # stale-pin update (067 T025, 2026-10-22): owner fact = scan-confirmation-gates.py
```

**既有漂移读数**：实测总数 30 ≠ 固定值 27，因此 `tests/contract/test_clause_coverage.py::test_c5_gate_budget_is_unchanged_by_the_owner_document` **在本 commit 已经红**（与本特性无关）。该失败名已出现在 (g) 的冻结名单中（1 处命中）。**判据因此写成「命中数不增」而非「总数等于某值」**（GATE-9 / C-070 的原文即按「不增」表述）。

## (e) 命令模板目录在位读数

```
$ ls templates/commands | wc -l
33            # templates/commands 在位（33 个条目）
$ ls .specify/templates/commands
ls: cannot access '.specify/templates/commands': No such file or directory   # 已 RETIRED，不在位
```

## (f) git status 读数（采集时点）

```
$ git status --porcelain
?? .specify/specs/122-super-sub-channel/test-evidence/interpreter-resolution.txt
```

唯一未跟踪行是本包 T059 自产的解释器解析证据文件；其余工作树干净（无已修改的跟踪文件）。
**披露**：(g) 的全量基线运行会把 `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` 重写为其 smoke 测试的自动刷新（`memory` → `knowledge`+`session` 的既有失真修正，与本特性无关）；该副作用已在运行后立即 `git checkout --` 复原，不进入本线任何提交。

## (g) 失败测试基线名单冻结（E2 baseline；FR-031 / GATE-1 / DoD-5）

命令（**implement 内唯一一次全量槽位**；本包与后续包 MUST NOT 再跑第二次全量）：

```
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full \
    --names-out .specify/specs/122-super-sub-channel/baseline-failed.txt
```

runner 模式行（stderr，逐字）：

```
# test runner exceptions: 17 declared serial test(s)
# test runner: /usr/bin/python3 -m pytest -n auto --dist load  
# test runner: mode=parallel workers=auto dist=load passes=2 tier=full excluded_slow=0
# failed-name list written: .specify/specs/122-super-sub-channel/baseline-failed.txt (237 entries) passes=2
```

汇总读数：

| 量 | 读数 |
|----|------|
| 开始 / 结束（UTC） | 2026-12-09T11:59:20Z / 2026-12-09T12:01:09Z（约 109 s） |
| rc | **1**（既有失败导致；非运行错误） |
| 主 pass（parallel） | **236 failed, 10882 passed, 4 skipped**（80.04 s） |
| serial pass（17 个声明 serial 例外） | **1 failed, 16 passed** |
| 合计 passed | 10882 + 16 = **10898** |
| 合计 failed | 236 + 1 = **237** |
| 名单文件 | `.specify/specs/122-super-sub-channel/baseline-failed.txt`（237 行；sha256 `7479ba92646ea9866142cada64caf3b80b403c41109944d6822c5839cd39580b`） |

E2 baseline 传输字段（同一读数，供驱动写入状态脊；本包不写状态脊）：

```
command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/122-super-sub-channel/baseline-failed.txt
rc=1
passed=10898
failed=237
failed_names_path=.specify/specs/122-super-sub-channel/baseline-failed.txt
```

名字级比较形态（GATE-1 / DoD-5 的唯一 owner：`.specify/skills/internal/implement-feature/SKILL.md` § Test runs）：改后经同一 runner `--names-out` 采集当前名单，与 `baseline-failed.txt` 做 `comm -13 baseline current`，输出为空即零新增失败；既有失败不计数、基线不放宽、不改写。

## 覆盖基线（T003，同批落盘）

```
$ python3 scripts/python/account-clause-coverage.py .specify/specs/122-super-sub-channel --freeze \
    > .specify/specs/122-super-sub-channel/coverage-baseline.txt
# freeze_rc=0；787 行；sha256 b4ead61522fd815fdae468ee46b916d82ad1e7758322173156a6e5c88355a79a
# 头部读数：base-sha 15beae857cb3；files: 396 (parsed 285 + named 111)
```

该文件是 GATE-6 / DoD-3 的冻结基线（引擎缺省路径即该文件；本行是首次全树核算时冻结，非首次全绿）。