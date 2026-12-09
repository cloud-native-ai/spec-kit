# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `122-super-sub-channel` |
| **基准** | `15beae857cb39f5b7f7ef4695e74940afee4b475` (`15beae857`) |
| **目标** | `2d30f1b415ae53a8f8a361e4cacf73d3dce53c51` (`2d30f1b41`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-09T15:37:48Z` |

## 变更概览

```
 .specify/features.md                               |    2 +-
 .specify/features/122-super-sub-channel.md         |   17 +-
 .specify/scripts/python/channel-probe.py           |  400 ++++++
 .../shared/definitions/subagent-definitions.md     |    2 +
 .../shared/definitions/superagent-definitions.md   |   64 +-
 .../internal/create-team/scripts/dispatch.sh       |   24 +
 .specify/skills/internal/run-agent/SKILL.md        |   51 +
 .../run-agent/references/dispatch-preflight.md     |    9 +
 .../sdd-loop-driver/references/dispatch-recipes.md |    9 +
 .../skills/sdd-loop-driver/scripts/stage-runner.sh |   52 +
 .../122-super-sub-channel/baseline-failed.txt      |  237 ++++
 .../122-super-sub-channel/coverage-baseline.txt    |  787 +++++++++++
 .../notes/additive-fields-engine.md                |  145 ++
 .../notes/baseline-mirror-check.txt                |   50 +
 .../notes/confirmation-gate-scan.md                |   44 +
 .../notes/instructions-untouched.md                |   32 +
 .../notes/judgement-discipline-diff.md             |   40 +
 .../notes/legacy-and-runner.md                     |  226 +++
 .../notes/no-adaptation-promise.md                 |   36 +
 .../notes/pre-change-measurements.md               |  138 ++
 .../122-super-sub-channel/notes/quickstart-run.md  |   76 +
 .../notes/script-interface-readings.md             |   40 +
 .../notes/two-channel-settlement.md                |  166 +++
 .../notes/two-hats-and-governance.md               |  274 ++++
 .../notes/two-writers-distinct-paths.md            |   55 +
 .../notes/zero-change-diff.md                      |   66 +
 .../notes/zero-new-machinery-audit.md              |  113 ++
 .specify/specs/122-super-sub-channel/tasks.md      |  186 +--
 .../test-evidence/closure-verdict.json             |   39 +
 .../test-evidence/implement.jsonl                  |    1 +
 .../test-evidence/interpreter-resolution.txt       |   47 +
 .../test-evidence/pkg6-targeted-green.txt          |   27 +
 .../test-evidence/pkg6-targeted.names.txt          |    0
 .../test-evidence/qs-probe-qodercli-1.json         |   19 +
 .../test-evidence/qs-probe-qodercli-2.json         |   19 +
 .../test-evidence/qs-probe-qodercli-3.json         |   19 +
 .../red-carrier-and-settlement-names.txt           |    7 +
 .../test-evidence/red-carrier-and-settlement.txt   |  189 +++
 .../test-evidence/red-channel-probe-names.txt      |   17 +
 .../test-evidence/red-channel-probe.txt            |  394 ++++++
 .../test-evidence/red-channel-selection-names.txt  |    9 +
 .../test-evidence/red-channel-selection.txt        |  288 ++++
 .../test-evidence/red-communication-channel.txt    |   10 +
 .../red-us5-channel-engineering-names.txt          |   15 +
 .../test-evidence/red-us5-channel-engineering.txt  |  423 ++++++
 .../red-us5-channel-fresh-init-names.txt           |    1 +
 .../test-evidence/red-us5-channel-fresh-init.txt   |   36 +
 .../red-us5-research-artifact-names.txt            |    9 +
 .../test-evidence/red-us5-research-artifact.txt    |  250 ++++
 .../test-evidence/smoke-channel-probe-compare.txt  |    8 +
 .../test-evidence/smoke-channel-probe.err          |    0
 .../test-evidence/smoke-channel-probe.json         |   19 +
 .../test-evidence/stage-evidence-index.md          |   39 +
 .../test-evidence/t033-green.names.txt             |    0
 .../test-evidence/t033-green.txt                   |   69 +
 .../test-evidence/t046-green.names.txt             |    0
 .../test-evidence/t046-green.txt                   |   14 +
 .../test-evidence/t048-mirror-closure.txt          |   49 +
 .../test-evidence/t050-quickstart-cli-readings.txt |   42 +
 .../test-evidence/t050-quickstart-git-after.txt    |    6 +
 .../test-evidence/t050-quickstart-git-before.txt   |    6 +
 .../t050-quickstart-matrix-settle.names.txt        |    0
 .../t050-quickstart-matrix-settle.txt              |   14 +
 .../test-evidence/t052-artifact-surface.txt        |   34 +
 .../test-evidence/t053-channel-owner-green.txt     |   26 +
 .../test-evidence/t053-channel-owner.names.txt     |    0
 .../test-evidence/t054-capability-probe-green.txt  |   26 +
 .../test-evidence/t054-capability-probe.names.txt  |    0
 .../test-evidence/t055-channel-selection-green.txt |   14 +
 .../test-evidence/t055-channel-selection.names.txt |    0
 .../t056-carrier-and-settlement-green.txt          |   14 +
 .../t056-carrier-and-settlement.names.txt          |    0
 .../t057-engineering-discipline-green.txt          |   14 +
 .../t057-engineering-discipline.names.txt          |    0
 .../test-evidence/t057-recompute.txt               |   56 +
 .../test-evidence/t058-research-green.txt          |   14 +
 .../test-evidence/t058-research.names.txt          |    0
 .../test-evidence/t063-disconnect.txt              |   20 +
 .../test-evidence/us2-channel-probe-green.txt      |   28 +
 .../test-evidence/us2-probe-determinism.txt        |  145 ++
 .../specs/122-super-sub-channel/verification.md    |  643 +++++++++
 docs/reference/agents/design.md                    |    6 +
 scripts/python/channel-probe.py                    |  400 ++++++
 shared/definitions/subagent-definitions.md         |    2 +
 shared/definitions/superagent-definitions.md       |   64 +-
 .../sdd-loop-driver/references/dispatch-recipes.md |    9 +
 .../sdd-loop-driver/scripts/stage-runner.sh        |   52 +
 skills/internal/create-team/scripts/dispatch.sh    |   24 +
 skills/internal/run-agent/SKILL.md                 |   51 +
 .../run-agent/references/dispatch-preflight.md     |    9 +
 tests/contract/test_carrier_and_settlement.py      | 1462 ++++++++++++++++++++
 tests/contract/test_channel_engineering.py         | 1313 ++++++++++++++++++
 tests/contract/test_channel_probe.py               |  995 +++++++++++++
 tests/contract/test_channel_selection.py           |  791 +++++++++++
 tests/contract/test_communication_channel.py       |  507 +++++++
 tests/contract/test_research_artifact.py           |  685 +++++++++
 tests/fixtures/channel/README.md                   |   42 +
 .../channel/executables/channel-fixture-a2a        |    8 +
 .../channel/executables/channel-fixture-acp        |    9 +
 .../channel-fixture-inadmissible-carrier           |   15 +
 .../executables/channel-fixture-misbehaving        |   26 +
 .../channel/executables/channel-fixture-no-markers |    6 +
 .../executables/channel-fixture-single-marker      |    7 +
 .../channel/executables/channel-fixture-timeout    |   16 +
 .../executables/channel-fixture-unmapped-shape     |   15 +
 .../channel/executables/channel-fixture-unreadable |   14 +
 .../channel/records/missing-channel-reason.json    |   13 +
 .../records/out-of-matrix-stdio-supported.json     |   14 +
 tests/fixtures/channel/selection-matrix.json       |  110 ++
 tests/integration/test_channel_fresh_init.py       |  176 +++
 110 files changed, 13171 insertions(+), 130 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] tests/contract/test_channel_selection.py (Line 744)

> C-036/C-037 的写入端承载仅做文本钉住（grep 六个字段名与禁止的通道根），没有一次把 DISPATCH_CHANNEL* 环境变量交给 dispatch.sh / stage-runner.sh 并读取真实产出的行为测试；字段名被保留而写入顺序或合并目标被破坏时该测试仍可绿。建议补一条 tmp_path 行为断言：以既有 attempt/sidecar 为输入跑一次写入，再解析产出的 JSON。

<sub>23:38:08</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/stage-runner.sh (Line 239)

> DISPATCH_CHANNEL 非空而 sidecar 缺失/不可读时，_channel_sidecar_merge 只在 runner log 写一行 channel-record-target-missing/unreadable 后返回 0——六个通道字段被静默丢弃而整个派发照常运行。这是『具名而非伪造』的有意设计，但调用方少写一个前置文件即可让通道证据整体缺失而无人失败；建议在 DISPATCH_CHANNEL 已设时把该情形升级为可被调用方读到的非零症状（或至少让派发配方把它列为前置检查项）。

<sub>23:38:08</sub>


### 👍 [PRAISE] scripts/python/channel-probe.py (Line 271)

> 探测脚本以只读字节扫描实现能力判定：不导入进程/套接字原语、不写任何路径、有界读取超时走具名分支、payload 键序稳定；两个行为测试真实起子进程并用『若被执行就会写盘/占端口』的逆样本夹具与 strace 审计证明零副作用，是本次交付里断言强度最高的部分。

<sub>23:38:08</sub>


> **未提交范围（未评审）**: 8 个未提交路径未计入本次评审对象（.specify/specs/122-super-sub-channel/test-evidence/review-closure-reading.err, .specify/specs/122-super-sub-channel/test-evidence/review-closure-reading.json, .specify/specs/122-super-sub-channel/test-evidence/review-hard-gate.names.txt, .specify/specs/122-super-sub-channel/test-evidence/review-hard-gate.txt, .specify/specs/122-super-sub-channel/test-evidence/review-smoke.err, .specify/specs/122-super-sub-channel/test-evidence/review-smoke.json, .specify/specs/122-super-sub-channel/test-evidence/review-targeted.names.txt, .specify/specs/122-super-sub-channel/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=15beae857cb39f5b7f7ef4695e74940afee4b475
head=2d30f1b415ae53a8f8a361e4cacf73d3dce53c51
base_source=explicit
renderer=text
changed_files=110
judged_files=19
skipped_files=91
gap_files=0
lines_added=908
lines_deleted=1
file.001.path=.specify/features.md
file.001.verdict=skipped
file.001.reason=non-code-file
file.002.path=.specify/features/122-super-sub-channel.md
file.002.verdict=skipped
file.002.reason=non-code-file
file.003.path=.specify/scripts/python/channel-probe.py
file.003.verdict=skipped
file.003.reason=generated
file.004.path=.specify/shared/definitions/subagent-definitions.md
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.specify/shared/definitions/superagent-definitions.md
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.specify/skills/internal/create-team/scripts/dispatch.sh
file.006.verdict=skipped
file.006.reason=generated
file.007.path=.specify/skills/internal/run-agent/SKILL.md
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.specify/skills/internal/run-agent/references/dispatch-preflight.md
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.specify/skills/sdd-loop-driver/references/dispatch-recipes.md
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.specify/skills/sdd-loop-driver/scripts/stage-runner.sh
file.010.verdict=skipped
file.010.reason=generated
file.011.path=.specify/specs/122-super-sub-channel/baseline-failed.txt
file.011.verdict=skipped
file.011.reason=non-code-file
file.012.path=.specify/specs/122-super-sub-channel/coverage-baseline.txt
file.012.verdict=skipped
file.012.reason=non-code-file
file.013.path=.specify/specs/122-super-sub-channel/notes/additive-fields-engine.md
file.013.verdict=skipped
file.013.reason=non-code-file
file.014.path=.specify/specs/122-super-sub-channel/notes/baseline-mirror-check.txt
file.014.verdict=skipped
file.014.reason=non-code-file
file.015.path=.specify/specs/122-super-sub-channel/notes/confirmation-gate-scan.md
file.015.verdict=skipped
file.015.reason=non-code-file
file.016.path=.specify/specs/122-super-sub-channel/notes/instructions-untouched.md
file.016.verdict=skipped
file.016.reason=non-code-file
file.017.path=.specify/specs/122-super-sub-channel/notes/judgement-discipline-diff.md
file.017.verdict=skipped
file.017.reason=non-code-file
file.018.path=.specify/specs/122-super-sub-channel/notes/legacy-and-runner.md
file.018.verdict=skipped
file.018.reason=non-code-file
file.019.path=.specify/specs/122-super-sub-channel/notes/no-adaptation-promise.md
file.019.verdict=skipped
file.019.reason=non-code-file
file.020.path=.specify/specs/122-super-sub-channel/notes/pre-change-measurements.md
file.020.verdict=skipped
file.020.reason=non-code-file
file.021.path=.specify/specs/122-super-sub-channel/notes/quickstart-run.md
file.021.verdict=skipped
file.021.reason=non-code-file
file.022.path=.specify/specs/122-super-sub-channel/notes/script-interface-readings.md
file.022.verdict=skipped
file.022.reason=non-code-file
file.023.path=.specify/specs/122-super-sub-channel/notes/two-channel-settlement.md
file.023.verdict=skipped
file.023.reason=non-code-file
file.024.path=.specify/specs/122-super-sub-channel/notes/two-hats-and-governance.md
file.024.verdict=skipped
file.024.reason=non-code-file
file.025.path=.specify/specs/122-super-sub-channel/notes/two-writers-distinct-paths.md
file.025.verdict=skipped
file.025.reason=non-code-file
file.026.path=.specify/specs/122-super-sub-channel/notes/zero-change-diff.md
file.026.verdict=skipped
file.026.reason=non-code-file
file.027.path=.specify/specs/122-super-sub-channel/notes/zero-new-machinery-audit.md
file.027.verdict=skipped
file.027.reason=non-code-file
file.028.path=.specify/specs/122-super-sub-channel/tasks.md
file.028.verdict=skipped
file.028.reason=non-code-file
file.029.path=.specify/specs/122-super-sub-channel/test-evidence/closure-verdict.json
file.029.verdict=skipped
file.029.reason=non-code-file
file.030.path=.specify/specs/122-super-sub-channel/test-evidence/implement.jsonl
file.030.verdict=skipped
file.030.reason=non-code-file
file.031.path=.specify/specs/122-super-sub-channel/test-evidence/interpreter-resolution.txt
file.031.verdict=skipped
file.031.reason=non-code-file
file.032.path=.specify/specs/122-super-sub-channel/test-evidence/pkg6-targeted-green.txt
file.032.verdict=skipped
file.032.reason=non-code-file
file.033.path=.specify/specs/122-super-sub-channel/test-evidence/pkg6-targeted.names.txt
file.033.verdict=skipped
file.033.reason=non-code-file
file.034.path=.specify/specs/122-super-sub-channel/test-evidence/qs-probe-qodercli-1.json
file.034.verdict=skipped
file.034.reason=non-code-file
file.035.path=.specify/specs/122-super-sub-channel/test-evidence/qs-probe-qodercli-2.json
file.035.verdict=skipped
file.035.reason=non-code-file
file.036.path=.specify/specs/122-super-sub-channel/test-evidence/qs-probe-qodercli-3.json
file.036.verdict=skipped
file.036.reason=non-code-file
file.037.path=.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement-names.txt
file.037.verdict=skipped
file.037.reason=non-code-file
file.038.path=.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement.txt
file.038.verdict=skipped
file.038.reason=non-code-file
file.039.path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-probe-names.txt
file.039.verdict=skipped
file.039.reason=non-code-file
file.040.path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-probe.txt
file.040.verdict=skipped
file.040.reason=non-code-file
file.041.path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-selection-names.txt
file.041.verdict=skipped
file.041.reason=non-code-file
file.042.path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-selection.txt
file.042.verdict=skipped
file.042.reason=non-code-file
file.043.path=.specify/specs/122-super-sub-channel/test-evidence/red-communication-channel.txt
file.043.verdict=skipped
file.043.reason=non-code-file
file.044.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering-names.txt
file.044.verdict=skipped
file.044.reason=non-code-file
file.045.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering.txt
file.045.verdict=skipped
file.045.reason=non-code-file
file.046.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init-names.txt
file.046.verdict=skipped
file.046.reason=non-code-file
file.047.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init.txt
file.047.verdict=skipped
file.047.reason=non-code-file
file.048.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact-names.txt
file.048.verdict=skipped
file.048.reason=non-code-file
file.049.path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact.txt
file.049.verdict=skipped
file.049.reason=non-code-file
file.050.path=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe-compare.txt
file.050.verdict=skipped
file.050.reason=non-code-file
file.051.path=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe.err
file.051.verdict=skipped
file.051.reason=non-code-file
file.052.path=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe.json
file.052.verdict=skipped
file.052.reason=non-code-file
file.053.path=.specify/specs/122-super-sub-channel/test-evidence/stage-evidence-index.md
file.053.verdict=skipped
file.053.reason=non-code-file
file.054.path=.specify/specs/122-super-sub-channel/test-evidence/t033-green.names.txt
file.054.verdict=skipped
file.054.reason=non-code-file
file.055.path=.specify/specs/122-super-sub-channel/test-evidence/t033-green.txt
file.055.verdict=skipped
file.055.reason=non-code-file
file.056.path=.specify/specs/122-super-sub-channel/test-evidence/t046-green.names.txt
file.056.verdict=skipped
file.056.reason=non-code-file
file.057.path=.specify/specs/122-super-sub-channel/test-evidence/t046-green.txt
file.057.verdict=skipped
file.057.reason=non-code-file
file.058.path=.specify/specs/122-super-sub-channel/test-evidence/t048-mirror-closure.txt
file.058.verdict=skipped
file.058.reason=non-code-file
file.059.path=.specify/specs/122-super-sub-channel/test-evidence/t050-quickstart-cli-readings.txt
file.059.verdict=skipped
file.059.reason=non-code-file
file.060.path=.specify/specs/122-super-sub-channel/test-evidence/t050-quickstart-git-after.txt
file.060.verdict=skipped
file.060.reason=non-code-file
file.061.path=.specify/specs/122-super-sub-channel/test-evidence/t050-quickstart-git-before.txt
file.061.verdict=skipped
file.061.reason=non-code-file
file.062.path=.specify/specs/122-super-sub-channel/test-evidence/t050-quickstart-matrix-settle.names.txt
file.062.verdict=skipped
file.062.reason=non-code-file
file.063.path=.specify/specs/122-super-sub-channel/test-evidence/t050-quickstart-matrix-settle.txt
file.063.verdict=skipped
file.063.reason=non-code-file
file.064.path=.specify/specs/122-super-sub-channel/test-evidence/t052-artifact-surface.txt
file.064.verdict=skipped
file.064.reason=non-code-file
file.065.path=.specify/specs/122-super-sub-channel/test-evidence/t053-channel-owner-green.txt
file.065.verdict=skipped
file.065.reason=non-code-file
file.066.path=.specify/specs/122-super-sub-channel/test-evidence/t053-channel-owner.names.txt
file.066.verdict=skipped
file.066.reason=non-code-file
file.067.path=.specify/specs/122-super-sub-channel/test-evidence/t054-capability-probe-green.txt
file.067.verdict=skipped
file.067.reason=non-code-file
file.068.path=.specify/specs/122-super-sub-channel/test-evidence/t054-capability-probe.names.txt
file.068.verdict=skipped
file.068.reason=non-code-file
file.069.path=.specify/specs/122-super-sub-channel/test-evidence/t055-channel-selection-green.txt
file.069.verdict=skipped
file.069.reason=non-code-file
file.070.path=.specify/specs/122-super-sub-channel/test-evidence/t055-channel-selection.names.txt
file.070.verdict=skipped
file.070.reason=non-code-file
file.071.path=.specify/specs/122-super-sub-channel/test-evidence/t056-carrier-and-settlement-green.txt
file.071.verdict=skipped
file.071.reason=non-code-file
file.072.path=.specify/specs/122-super-sub-channel/test-evidence/t056-carrier-and-settlement.names.txt
file.072.verdict=skipped
file.072.reason=non-code-file
file.073.path=.specify/specs/122-super-sub-channel/test-evidence/t057-engineering-discipline-green.txt
file.073.verdict=skipped
file.073.reason=non-code-file
file.074.path=.specify/specs/122-super-sub-channel/test-evidence/t057-engineering-discipline.names.txt
file.074.verdict=skipped
file.074.reason=non-code-file
file.075.path=.specify/specs/122-super-sub-channel/test-evidence/t057-recompute.txt
file.075.verdict=skipped
file.075.reason=non-code-file
file.076.path=.specify/specs/122-super-sub-channel/test-evidence/t058-research-green.txt
file.076.verdict=skipped
file.076.reason=non-code-file
file.077.path=.specify/specs/122-super-sub-channel/test-evidence/t058-research.names.txt
file.077.verdict=skipped
file.077.reason=non-code-file
file.078.path=.specify/specs/122-super-sub-channel/test-evidence/t063-disconnect.txt
file.078.verdict=skipped
file.078.reason=non-code-file
file.079.path=.specify/specs/122-super-sub-channel/test-evidence/us2-channel-probe-green.txt
file.079.verdict=skipped
file.079.reason=non-code-file
file.080.path=.specify/specs/122-super-sub-channel/test-evidence/us2-probe-determinism.txt
file.080.verdict=skipped
file.080.reason=non-code-file
file.081.path=.specify/specs/122-super-sub-channel/verification.md
file.081.verdict=skipped
file.081.reason=non-code-file
file.082.path=docs/reference/agents/design.md
file.082.verdict=reviewed
file.083.path=scripts/python/channel-probe.py
file.083.verdict=reviewed
file.084.path=shared/definitions/subagent-definitions.md
file.084.verdict=reviewed
file.085.path=shared/definitions/superagent-definitions.md
file.085.verdict=reviewed
file.086.path=skills/external/sdd-loop-driver/references/dispatch-recipes.md
file.086.verdict=reviewed
file.087.path=skills/external/sdd-loop-driver/scripts/stage-runner.sh
file.087.verdict=reviewed
file.088.path=skills/internal/create-team/scripts/dispatch.sh
file.088.verdict=reviewed
file.089.path=skills/internal/run-agent/SKILL.md
file.089.verdict=reviewed
file.090.path=skills/internal/run-agent/references/dispatch-preflight.md
file.090.verdict=reviewed
file.091.path=tests/contract/test_carrier_and_settlement.py
file.091.verdict=skipped
file.091.reason=size-guard-focus-not-reviewed
file.092.path=tests/contract/test_channel_engineering.py
file.092.verdict=skipped
file.092.reason=size-guard-focus-not-reviewed
file.093.path=tests/contract/test_channel_probe.py
file.093.verdict=skipped
file.093.reason=size-guard-focus-not-reviewed
file.094.path=tests/contract/test_channel_selection.py
file.094.verdict=skipped
file.094.reason=size-guard-focus-not-reviewed
file.095.path=tests/contract/test_communication_channel.py
file.095.verdict=skipped
file.095.reason=size-guard-focus-not-reviewed
file.096.path=tests/contract/test_research_artifact.py
file.096.verdict=skipped
file.096.reason=size-guard-focus-not-reviewed
file.097.path=tests/fixtures/channel/README.md
file.097.verdict=skipped
file.097.reason=non-code-file
file.098.path=tests/fixtures/channel/executables/channel-fixture-a2a
file.098.verdict=reviewed
file.099.path=tests/fixtures/channel/executables/channel-fixture-acp
file.099.verdict=reviewed
file.100.path=tests/fixtures/channel/executables/channel-fixture-inadmissible-carrier
file.100.verdict=reviewed
file.101.path=tests/fixtures/channel/executables/channel-fixture-misbehaving
file.101.verdict=reviewed
file.102.path=tests/fixtures/channel/executables/channel-fixture-no-markers
file.102.verdict=reviewed
file.103.path=tests/fixtures/channel/executables/channel-fixture-single-marker
file.103.verdict=reviewed
file.104.path=tests/fixtures/channel/executables/channel-fixture-timeout
file.104.verdict=reviewed
file.105.path=tests/fixtures/channel/executables/channel-fixture-unmapped-shape
file.105.verdict=reviewed
file.106.path=tests/fixtures/channel/executables/channel-fixture-unreadable
file.106.verdict=reviewed
file.107.path=tests/fixtures/channel/records/missing-channel-reason.json
file.107.verdict=skipped
file.107.reason=non-code-file
file.108.path=tests/fixtures/channel/records/out-of-matrix-stdio-supported.json
file.108.verdict=skipped
file.108.reason=non-code-file
file.109.path=tests/fixtures/channel/selection-matrix.json
file.109.verdict=skipped
file.109.reason=non-code-file
file.110.path=tests/integration/test_channel_fresh_init.py
file.110.verdict=reviewed
<!-- coverage-receipt:end -->
