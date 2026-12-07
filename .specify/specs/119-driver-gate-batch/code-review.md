# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `119-driver-gate-batch` |
| **基准** | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` (`cc909e99c`) |
| **目标** | `be7a4177c3d221ffd65158d80fefa52ae9a86715` (`be7a4177c`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-07T11:12:54Z` |

## 变更概览

```
 .../records/20261207T100829365211Z-53f3f71a.json   |    1 +
 .../records/20261207T104111026836Z-fc1cb0cb.json   |    1 +
 .../records/20261207T104111325004Z-41f077cd.json   |    1 +
 .../records/20261207T104111621048Z-498dfbaa.json   |    1 +
 .../records/20261207T104111922001Z-92fb5af0.json   |    1 +
 .../records/20261207T105755135946Z-8ee5ed64.json   |    1 +
 .specify/features.md                               |    2 +-
 .specify/features/119-driver-gate-batch.md         |    8 +-
 .../20261207T100843Z-skill-implement-feature.md    |   21 +
 .../feedback/20261207T104123Z-speckit-review.md    |   21 +
 .../feedback/20261207T104135Z-skill-code-review.md |   21 +
 ...0261207T104135Z-skill-review-feature-quality.md |   21 +
 .../20261207T104135Z-skill-review-sdd-process.md   |   21 +
 .../feedback/20261207T105759Z-speckit-review.md    |   21 +
 ...0261207T104231Z-r20261207T103200Z-119-review.md |   38 +
 ...261207T105802Z-r20261207T105717Z-119-repair6.md |   46 +
 ...on-skill-implement-feature-r20261207t100809z.md |  218 +
 ...n-speckit-review-r20261207t103200z-119-revie.md |  195 +
 ...n-skill-code-review-r20261207t103200z-119-re.md |  195 +
 ...n-skill-review-feature-quality-r20261207t103.md |  195 +
 ...n-skill-review-sdd-process-r20261207t103200z.md |  195 +
 ...n-speckit-review-r20261207t105717z-119-repai.md |  205 +
 .../declarations/facts/driver-gate-roster.yaml     |    9 +-
 .../references/checkpoint-protocol.md              |   47 +
 .../sdd-loop-driver/references/dispatch-recipes.md |    1 +
 .../sdd-loop-driver/references/efficiency-model.md |   11 +-
 .../sdd-loop-driver/references/stage-prompts.md    |    4 +
 .../sdd-loop-driver/scripts/audit-test-budget.py   |  117 +-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   |  137 +-
 .../119-driver-gate-batch/baseline-failed.txt      |  226 +
 .../specs/119-driver-gate-batch/code-review.md     |  384 +
 .../119-driver-gate-batch/coverage-baseline.txt    |  787 ++
 .../specs/119-driver-gate-batch/final-failed.txt   |    1 +
 .../notes/baseline-full-suite.log                  | 7486 ++++++++++++++++++++
 .../notes/pre-change-measurements.md               |   65 +
 .../119-driver-gate-batch/notes/quickstart-run.md  |   36 +
 .../notes/red-first-evidence.md                    |  196 +
 .specify/specs/119-driver-gate-batch/review.md     |  649 ++
 .specify/specs/119-driver-gate-batch/tasks.md      |   80 +-
 .../test-evidence/containment-diff.txt             |  144 +
 .../test-evidence/containment-review.txt           |   56 +
 .../test-evidence/implement-containment.txt        |   53 +
 .../test-evidence/implement-us1-full-capture.txt   |   11 +
 .../test-evidence/implement-us1.txt                |   11 +
 .../test-evidence/implement-us2.txt                |    7 +
 .../test-evidence/implement-us3.txt                |   10 +
 .../test-evidence/implement-us4.txt                |    7 +
 .../test-evidence/implement-us5.txt                |   61 +
 .../test-evidence/review-smoke-rerun.log           |    7 +
 .../test-evidence/review-targeted-failed.txt       |  101 +
 .../test-evidence/review-targeted-run.log          | 3074 ++++++++
 .../test-evidence/review-targeted-set-command.txt  |   38 +
 .../test-evidence/review-targeted-set.txt          |  258 +
 .../test-evidence/review.jsonl                     |    1 +
 .../test-evidence/smoke-119.txt                    |    7 +
 .../specs/119-driver-gate-batch/verification.md    |  183 +
 shared/declarations/facts/driver-gate-roster.yaml  |    9 +-
 .../references/checkpoint-protocol.md              |   47 +
 .../sdd-loop-driver/references/dispatch-recipes.md |    1 +
 .../sdd-loop-driver/references/efficiency-model.md |   11 +-
 .../sdd-loop-driver/references/stage-prompts.md    |    4 +
 .../sdd-loop-driver/scripts/audit-test-budget.py   |  117 +-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   |  137 +-
 tests/contract/test_checkpoint_recurrence.py       |  160 +
 .../contract/test_dispatch_recipes_tdd_segment.py  |  153 +
 .../contract/test_driver_gate_batch_containment.py |  176 +
 tests/contract/test_verifier_dispatch_death.py     |  329 +
 tests/fixtures/budget-authorizations/README.md     |   13 +
 .../budget-authorizations/coexistence-no-marker.md |   12 +
 .../fixtures/budget-authorizations/legacy-only.md  |   11 +
 .../budget-authorizations/malformed-members.md     |   24 +
 .../budget-authorizations/outside-latest-grant.md  |   13 +
 tests/fixtures/budget-authorizations/two-grants.md |   13 +
 tests/fixtures/checkpoint-recurrence/README.md     |   13 +
 .../checkpoint-recurrence/checkpoint-01.md         |    8 +
 .../checkpoint-recurrence/checkpoint-02.md         |    8 +
 .../checkpoint-recurrence/legacy-free-text.md      |    4 +
 .../checkpoint-recurrence/malformed-entry.md       |    7 +
 .../violation-no-disposition.md                    |    8 +
 tests/fixtures/clause-form-gate/README.md          |   11 +
 tests/fixtures/clause-form-gate/clean.contract.md  |    4 +
 .../clause-form-gate/legacy-namespace.contract.md  |   10 +
 .../fixtures/clause-form-gate/md-none.contract.md  |    7 +
 tests/fixtures/verifier-dispatch/README.md         |   16 +
 .../verifier-dispatch/boundary-verdict.json        |   39 +
 tests/fixtures/verifier-dispatch/no-progress.json  |   56 +
 .../verifier-dispatch/wall-clock-exceeded.json     |   38 +
 .../verifier-dispatch/zero-dispatches.json         |    5 +
 .../integration/test_checkpoint_recurrence_flow.py |  162 +
 tests/unit/test_audit_budget_authorizations.py     |  215 +
 tests/unit/test_pre_analyze_check.py               |    7 +-
 tests/unit/test_pre_analyze_clause_form.py         |  281 +
 92 files changed, 17763 insertions(+), 60 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] tests/contract/test_driver_gate_batch_containment.py (Line 81)

> Re-verified at HEAD be7a4177c: _name_status defaults revision_range to BASELINE_COMMIT..HEAD, so the containment window upper bound is the moving HEAD rather than this feature last own commit. Leg (b) asserts every changed path under the six source roots is inside DECLARED_SURFACES, so after 119 merges any later feature editing skills/, shared/, scripts/, templates/, agents/ or src/ turns test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots red with zero drift by 119. tests/contract/test_client_guard_sweep.py:69-72 already pins the correct form (FEATURE_HEAD, diff-based checks stop at the feature last own commit instead of HEAD).

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] tests/contract/test_driver_gate_batch_containment.py (Line 131)

> Re-verified: dirty = _git(status --porcelain -- SOURCE_ROOTS).strip() with assert dirty == empty makes the guard non-hermetic — it fails on any uncommitted driver edit, including during the next feature implement stage. The property it protects (an uncommitted edit must not pass as no change) is already covered by the filecmp mirror-parity assertions in leg (b).

<sub>19:14:13</sub>


### 🟠 [IMPORTANT] tests/contract/test_checkpoint_recurrence.py (Line 66)

> Re-verified: _git_empty runs git diff --stat BASELINE_COMMIT -- <paths> with no upper revision, comparing the frozen baseline to the live working tree. Line 157 asserts _git_empty(SKILL.md) == empty, while C-508 of this feature own contract records that SKILL.md still carries the stale four-step wording whose fix is Out of Scope — so the first feature that fixes it turns this assertion red although 119 never drifted. tests/contract/test_dispatch_recipes_tdd_segment.py:138 has the same unbounded form.

<sub>19:14:13</sub>


### 🟠 [IMPORTANT] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 238)

> Re-verified: STRICT_EXEMPT falls back to an empty set when GATE_ROSTER strict_exempt is not a list/tuple, with no label, while declared_severity() keeps a labelled fallback. Under that degraded read the blocking predicate at :1451 (args.strict and severity == advisory and check not in STRICT_EXEMPT) blocks a clause-form advisory — the exact outcome C-104 forbids (MUST NOT block under --strict; the blocking predicate MUST read the roster strict exemption declaration). The severity side degrades safely; the strict side silently inverts the declared policy.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 619)

> Re-verified: clause_extract is imported at module load through CLAUSE_EXTRACT = clause_extract_entry() (line 628) while the header still says the declaration migration accounts for the two deviations (line 19). clause_extract.py imports script_interface_cli at module level, so a partial .specify/scripts/python/ copy raises ImportError out of module import — a traceback with exit 1 — instead of the labelled degradation / exit 2 the docstring promises.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 632)

> Re-verified: CLAUSE_DEF_LINE / CLAUSE_HEADING_LINE / CLAUSE_TABLE_LINE re-spell the clause marker patterns that already exist about 570 lines above as CLAUSE_DEF / CLAUSE_HEADING / CLAUSE_TABLE built from CLAUSE_ID, although the comment claims the probe never judges a form. Two literals of the syntax owner marker shape in one file means a change to the id shape desynchronizes the deterministic waiver line silently.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/audit-test-budget.py (Line 61)

> Re-verified by execution: DATE_PATTERN accepts any trailing junk and impossible dates — the strings 2026-13-45 and 2026-11-01 followed by arbitrary junk both match. A member whose date is garbage therefore never reaches the missing-date naming path at :126, so the C-403 per-member naming obligation is bypassed by exactly the input class it exists to catch.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] tests/unit/test_audit_budget_authorizations.py (Line 162)

> Re-verified: the C-405 compliant case has no positive control — every fixture exercises only the absence of the marker, so marked = (row.get(legacy) is True and as_int(row.get(derived_from_seq)) is not None) at audit-test-budget.py:193 is true in no test run. An implementation that wrongly rejected a correctly marked legacy row would keep this suite green.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] tests/unit/test_pre_analyze_clause_form.py (Line 281)

> Re-verified: assert hasattr(os, geteuid) and os.geteuid() != 0 restates the test own skipif predicate, so the test can never fail and never touches C-103; meanwhile the real C-103 case (test_unreadable_contract_exits_2, line 236) carries no skipif, so under a root interpreter the C-103 leg fails outright instead of skipping. The pair delivers neither the guarantee its docstring claims nor hermeticity.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] tests/contract/test_dispatch_recipes_tdd_segment.py (Line 89)

> Re-verified: the case-insensitive red-green regex cannot go red — the pinned bullet is Chinese-only, so no ASCII token can ever match. It is presented as the guard for C-202 while the only live constraint is the neighbouring arrow-not-in-line assertion.

<sub>19:14:13</sub>


### 🟢 [SUGGESTION] tests/integration/test_checkpoint_recurrence_flow.py (Line 22)

> Re-verified: the walkthrough reader parses a serialization the protocol never declares — FIELD requires YAML-shaped indented keys under a statement item, while the new Observations and recurrence (119) section only lists five field names. Nothing in the test touches checkpoint-protocol.md, so the walkthrough validates a test-local format against fixtures authored in the same commit; tests/fixtures/checkpoint-recurrence/README.md:3 compounds this by claiming consumption by tests/contract/test_checkpoint_recurrence.py, which imports no fixture at all.

<sub>19:14:13</sub>


### 👍 [PRAISE] tests/fixtures/budget-authorizations/outside-latest-grant.md (Line 1)

> Re-verified: the two-grants.md / outside-latest-grant.md pair pins C-401/C-402/C-406 in both directions — grant 1 narrow + grant 2 wide must pass, and the mirrored grant 1 wide + grant 2 narrow must name row 2 — so neither always-use-first nor always-use-last can pass, and test_the_scanner_catches_synthetic_signal_sending_samples is the negative control most token-presence guards lack.

<sub>19:14:13</sub>


---

## Round-2 provenance (为什么本记录的代码 delta 与 round 1 相同)

本记录是 `/speckit.review` round 2 的代码段记录，评审区间 `cc909e99c..be7a4177c`。

- **代码 delta 与 round 1 被判的 delta 逐字节相同。** 复核命令：`git diff --name-only a5a1a03ea..be7a4177c -- '*.py' 'scripts/' 'skills/' 'shared/' 'src/' 'templates/'` → 空输出。round 1 之后新增的五个提交（`271683c9a` / `fe4226801` / `f4d1ce0ff` / `371143087` / `be7a4177c`）只改记录类文件（`review.md`、notes、test-evidence、`verification.md`、`tasks.md`、session/exec-quant/feedback/retention 记录），未触及任何代码路径。
- 因此 round 1 的 12 条意见（0 blocking / 3 important / 8 suggestion / 1 praise）在 round 2 仍然成立，本轮**重新逐条读码复核**后重新落盘，而不是复制：三条 `important` 各自重读了代码与其契约条文（`C-104`、`C-508`），`audit-test-budget.py:61` 的日期正则由执行复验。
- 本轮**未发现新的代码缺陷**：新增的五个提交不含代码路径，故无新增可判对象。

## 对 important 意见的逐条回应（收敛要求）

| # | 意见 | 本轮处置 | 依据 |
|---|------|----------|------|
| 1 | `tests/contract/test_driver_gate_batch_containment.py:81` 收口窗口上界为移动的 HEAD | **确认成立，本轮不修（超出本轮写面）**。该测试在 119 合并后会对后续任何特性变红；修法已在意见正文给出（钉 `FEATURE_HEAD`，同 `tests/contract/test_client_guard_sweep.py:69-72` 的既有形态）。 | 本轮写面为 `review.md` + 本阶段证据 + Wrap-up 记账 + 状态迁移；实现与制品只读。 |
| 2 | `tests/contract/test_checkpoint_recurrence.py:66` `_git_empty` 无上界修订 | **确认成立，本轮不修（同上）**。`C-508` 明文把 `SKILL.md` 过时措辞的修复留在 Out of Scope，故该断言会在修 `SKILL.md` 的第一个特性上变红；`tests/contract/test_dispatch_recipes_tdd_segment.py:138` 同形。 | 同上；且修它需要改契约 `C-508` 的范围，属新需求。 |
| 3 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:238` `STRICT_EXEMPT` 降级为空集且无标签，在 `--strict` 下阻挡 clause-form advisory | **确认成立，本轮不修（同上）**。这是 `C-104` 的 MUST 被一条有文档的降级路径静默反转；严重度侧有标签降级，strict 侧没有。修法是让 `STRICT_EXEMPT` 与 `declared_severity()` 一样走带标签的降级并保留调用点回退。 | 同上。 |

三条 `important` 均**未被本轮修复**，且本轮不声称已修复；它们不阻断 `Implemented → Ready for Review` 的迁移（该迁移的第三个条件只读 `blocking` 计数），但作为已知残留记录在此。



> **未提交范围（未评审）**: 1 个未提交路径未计入本次评审对象（.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=cc909e99c24a176bb4a3fcb8b890bcad5983839d
head=be7a4177c3d221ffd65158d80fefa52ae9a86715
base_source=explicit
renderer=text
changed_files=92
judged_files=10
skipped_files=82
gap_files=0
lines_added=1732
lines_deleted=5
file.01.path=.specify/exec-quant/records/20261207T100829365211Z-53f3f71a.json
file.01.verdict=skipped
file.01.reason=non-code-file
file.02.path=.specify/exec-quant/records/20261207T104111026836Z-fc1cb0cb.json
file.02.verdict=skipped
file.02.reason=non-code-file
file.03.path=.specify/exec-quant/records/20261207T104111325004Z-41f077cd.json
file.03.verdict=skipped
file.03.reason=non-code-file
file.04.path=.specify/exec-quant/records/20261207T104111621048Z-498dfbaa.json
file.04.verdict=skipped
file.04.reason=non-code-file
file.05.path=.specify/exec-quant/records/20261207T104111922001Z-92fb5af0.json
file.05.verdict=skipped
file.05.reason=non-code-file
file.06.path=.specify/exec-quant/records/20261207T105755135946Z-8ee5ed64.json
file.06.verdict=skipped
file.06.reason=non-code-file
file.07.path=.specify/features.md
file.07.verdict=skipped
file.07.reason=non-code-file
file.08.path=.specify/features/119-driver-gate-batch.md
file.08.verdict=skipped
file.08.reason=non-code-file
file.09.path=.specify/feedback/20261207T100843Z-skill-implement-feature.md
file.09.verdict=skipped
file.09.reason=non-code-file
file.10.path=.specify/feedback/20261207T104123Z-speckit-review.md
file.10.verdict=skipped
file.10.reason=non-code-file
file.11.path=.specify/feedback/20261207T104135Z-skill-code-review.md
file.11.verdict=skipped
file.11.reason=non-code-file
file.12.path=.specify/feedback/20261207T104135Z-skill-review-feature-quality.md
file.12.verdict=skipped
file.12.reason=non-code-file
file.13.path=.specify/feedback/20261207T104135Z-skill-review-sdd-process.md
file.13.verdict=skipped
file.13.reason=non-code-file
file.14.path=.specify/feedback/20261207T105759Z-speckit-review.md
file.14.verdict=skipped
file.14.reason=non-code-file
file.15.path=.specify/retention/closeout/20261207T104231Z-r20261207T103200Z-119-review.md
file.15.verdict=skipped
file.15.reason=non-code-file
file.16.path=.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md
file.16.verdict=skipped
file.16.reason=non-code-file
file.17.path=.specify/session/20261207T100838Z-run-determination-skill-implement-feature-r20261207t100809z.md
file.17.verdict=skipped
file.17.reason=non-code-file
file.18.path=.specify/session/20261207T104102Z-run-determination-speckit-review-r20261207t103200z-119-revie.md
file.18.verdict=skipped
file.18.reason=non-code-file
file.19.path=.specify/session/20261207T104107Z-run-determination-skill-code-review-r20261207t103200z-119-re.md
file.19.verdict=skipped
file.19.reason=non-code-file
file.20.path=.specify/session/20261207T104107Z-run-determination-skill-review-feature-quality-r20261207t103.md
file.20.verdict=skipped
file.20.reason=non-code-file
file.21.path=.specify/session/20261207T104107Z-run-determination-skill-review-sdd-process-r20261207t103200z.md
file.21.verdict=skipped
file.21.reason=non-code-file
file.22.path=.specify/session/20261207T105734Z-run-determination-speckit-review-r20261207t105717z-119-repai.md
file.22.verdict=skipped
file.22.reason=non-code-file
file.23.path=.specify/shared/declarations/facts/driver-gate-roster.yaml
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/skills/sdd-loop-driver/references/checkpoint-protocol.md
file.24.verdict=skipped
file.24.reason=generated
file.25.path=.specify/skills/sdd-loop-driver/references/dispatch-recipes.md
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/skills/sdd-loop-driver/references/efficiency-model.md
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/119-driver-gate-batch/baseline-failed.txt
file.30.verdict=skipped
file.30.reason=non-code-file
file.31.path=.specify/specs/119-driver-gate-batch/code-review.md
file.31.verdict=skipped
file.31.reason=non-code-file
file.32.path=.specify/specs/119-driver-gate-batch/coverage-baseline.txt
file.32.verdict=skipped
file.32.reason=non-code-file
file.33.path=.specify/specs/119-driver-gate-batch/final-failed.txt
file.33.verdict=skipped
file.33.reason=non-code-file
file.34.path=.specify/specs/119-driver-gate-batch/notes/baseline-full-suite.log
file.34.verdict=skipped
file.34.reason=non-code-file
file.35.path=.specify/specs/119-driver-gate-batch/notes/pre-change-measurements.md
file.35.verdict=skipped
file.35.reason=non-code-file
file.36.path=.specify/specs/119-driver-gate-batch/notes/quickstart-run.md
file.36.verdict=skipped
file.36.reason=non-code-file
file.37.path=.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md
file.37.verdict=skipped
file.37.reason=non-code-file
file.38.path=.specify/specs/119-driver-gate-batch/review.md
file.38.verdict=skipped
file.38.reason=non-code-file
file.39.path=.specify/specs/119-driver-gate-batch/tasks.md
file.39.verdict=skipped
file.39.reason=non-code-file
file.40.path=.specify/specs/119-driver-gate-batch/test-evidence/containment-diff.txt
file.40.verdict=skipped
file.40.reason=non-code-file
file.41.path=.specify/specs/119-driver-gate-batch/test-evidence/containment-review.txt
file.41.verdict=skipped
file.41.reason=non-code-file
file.42.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-containment.txt
file.42.verdict=skipped
file.42.reason=non-code-file
file.43.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us1-full-capture.txt
file.43.verdict=skipped
file.43.reason=non-code-file
file.44.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt
file.44.verdict=skipped
file.44.reason=non-code-file
file.45.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us2.txt
file.45.verdict=skipped
file.45.reason=non-code-file
file.46.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us3.txt
file.46.verdict=skipped
file.46.reason=non-code-file
file.47.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us4.txt
file.47.verdict=skipped
file.47.reason=non-code-file
file.48.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us5.txt
file.48.verdict=skipped
file.48.reason=non-code-file
file.49.path=.specify/specs/119-driver-gate-batch/test-evidence/review-smoke-rerun.log
file.49.verdict=skipped
file.49.reason=non-code-file
file.50.path=.specify/specs/119-driver-gate-batch/test-evidence/review-targeted-failed.txt
file.50.verdict=skipped
file.50.reason=non-code-file
file.51.path=.specify/specs/119-driver-gate-batch/test-evidence/review-targeted-run.log
file.51.verdict=skipped
file.51.reason=non-code-file
file.52.path=.specify/specs/119-driver-gate-batch/test-evidence/review-targeted-set-command.txt
file.52.verdict=skipped
file.52.reason=non-code-file
file.53.path=.specify/specs/119-driver-gate-batch/test-evidence/review-targeted-set.txt
file.53.verdict=skipped
file.53.reason=non-code-file
file.54.path=.specify/specs/119-driver-gate-batch/test-evidence/review.jsonl
file.54.verdict=skipped
file.54.reason=non-code-file
file.55.path=.specify/specs/119-driver-gate-batch/test-evidence/smoke-119.txt
file.55.verdict=skipped
file.55.reason=non-code-file
file.56.path=.specify/specs/119-driver-gate-batch/verification.md
file.56.verdict=skipped
file.56.reason=non-code-file
file.57.path=shared/declarations/facts/driver-gate-roster.yaml
file.57.verdict=skipped
file.57.reason=non-code-file
file.58.path=skills/external/sdd-loop-driver/references/checkpoint-protocol.md
file.58.verdict=skipped
file.58.reason=non-code-file
file.59.path=skills/external/sdd-loop-driver/references/dispatch-recipes.md
file.59.verdict=skipped
file.59.reason=non-code-file
file.60.path=skills/external/sdd-loop-driver/references/efficiency-model.md
file.60.verdict=skipped
file.60.reason=non-code-file
file.61.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.61.verdict=skipped
file.61.reason=non-code-file
file.62.path=skills/external/sdd-loop-driver/scripts/audit-test-budget.py
file.62.verdict=reviewed
file.63.path=skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
file.63.verdict=reviewed
file.64.path=tests/contract/test_checkpoint_recurrence.py
file.64.verdict=reviewed
file.65.path=tests/contract/test_dispatch_recipes_tdd_segment.py
file.65.verdict=reviewed
file.66.path=tests/contract/test_driver_gate_batch_containment.py
file.66.verdict=reviewed
file.67.path=tests/contract/test_verifier_dispatch_death.py
file.67.verdict=reviewed
file.68.path=tests/fixtures/budget-authorizations/README.md
file.68.verdict=skipped
file.68.reason=non-code-file
file.69.path=tests/fixtures/budget-authorizations/coexistence-no-marker.md
file.69.verdict=skipped
file.69.reason=non-code-file
file.70.path=tests/fixtures/budget-authorizations/legacy-only.md
file.70.verdict=skipped
file.70.reason=non-code-file
file.71.path=tests/fixtures/budget-authorizations/malformed-members.md
file.71.verdict=skipped
file.71.reason=non-code-file
file.72.path=tests/fixtures/budget-authorizations/outside-latest-grant.md
file.72.verdict=skipped
file.72.reason=non-code-file
file.73.path=tests/fixtures/budget-authorizations/two-grants.md
file.73.verdict=skipped
file.73.reason=non-code-file
file.74.path=tests/fixtures/checkpoint-recurrence/README.md
file.74.verdict=skipped
file.74.reason=non-code-file
file.75.path=tests/fixtures/checkpoint-recurrence/checkpoint-01.md
file.75.verdict=skipped
file.75.reason=non-code-file
file.76.path=tests/fixtures/checkpoint-recurrence/checkpoint-02.md
file.76.verdict=skipped
file.76.reason=non-code-file
file.77.path=tests/fixtures/checkpoint-recurrence/legacy-free-text.md
file.77.verdict=skipped
file.77.reason=non-code-file
file.78.path=tests/fixtures/checkpoint-recurrence/malformed-entry.md
file.78.verdict=skipped
file.78.reason=non-code-file
file.79.path=tests/fixtures/checkpoint-recurrence/violation-no-disposition.md
file.79.verdict=skipped
file.79.reason=non-code-file
file.80.path=tests/fixtures/clause-form-gate/README.md
file.80.verdict=skipped
file.80.reason=non-code-file
file.81.path=tests/fixtures/clause-form-gate/clean.contract.md
file.81.verdict=skipped
file.81.reason=non-code-file
file.82.path=tests/fixtures/clause-form-gate/legacy-namespace.contract.md
file.82.verdict=skipped
file.82.reason=non-code-file
file.83.path=tests/fixtures/clause-form-gate/md-none.contract.md
file.83.verdict=skipped
file.83.reason=non-code-file
file.84.path=tests/fixtures/verifier-dispatch/README.md
file.84.verdict=skipped
file.84.reason=non-code-file
file.85.path=tests/fixtures/verifier-dispatch/boundary-verdict.json
file.85.verdict=skipped
file.85.reason=non-code-file
file.86.path=tests/fixtures/verifier-dispatch/no-progress.json
file.86.verdict=skipped
file.86.reason=non-code-file
file.87.path=tests/fixtures/verifier-dispatch/wall-clock-exceeded.json
file.87.verdict=skipped
file.87.reason=non-code-file
file.88.path=tests/fixtures/verifier-dispatch/zero-dispatches.json
file.88.verdict=skipped
file.88.reason=non-code-file
file.89.path=tests/integration/test_checkpoint_recurrence_flow.py
file.89.verdict=reviewed
file.90.path=tests/unit/test_audit_budget_authorizations.py
file.90.verdict=reviewed
file.91.path=tests/unit/test_pre_analyze_check.py
file.91.verdict=reviewed
file.92.path=tests/unit/test_pre_analyze_clause_form.py
file.92.verdict=reviewed
<!-- coverage-receipt:end -->
