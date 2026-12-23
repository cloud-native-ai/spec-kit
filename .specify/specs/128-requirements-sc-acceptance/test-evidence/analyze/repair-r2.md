# analyze repair round 2 — 128-requirements-sc-acceptance

- Line: `128-requirements-sc-acceptance` · stage: repair (analyze gate 回环 2) · date: 2026-12-16
- Scope: only the 1 independently confirmed HIGH finding `r2-a1-F001`; no other M/L finding, approved FR/SC scope or architecture direction changed.
- Inputs (read-only): `test-evidence/analyze/r2-a1-findings.md`; the verdict JSON `128-requirements-sc-acceptance-analyze-r2-a1-r2-a1-f001.verdict.json` (`confirm`, `severity_after=HIGH`, both `evidence_supported` / `evidence_not_supported` boundaries); authoritative `requirements.md`, `plan.md`, `contracts/`, `tasks.md`, `.specify/constitution.md`, dispatch brief.
- Boundary discipline: the fix stays inside the `evidence_supported` side of the verdict — it binds the frozen-baseline referent (stage, artifact, capturer) and points to the measured existing owners; it does not treat the feature-base commit as a test-baseline referent, does not assert a runtime reading that has not been taken (EP-006 stays `unverified`), and does not claim plan-side work that the verifier did not check.
- Write surface: `requirements.md`, `plan.md` and `contracts/scope-and-containment.contract.md` (plan-owned, declared `PLAN-EDIT` minor), `test-evidence/`. `**Input**`, `## Clarifications` history, checklists, `journal.md`, spine and other lines were not touched.
- Fast-fail: `未发现异常`.

## r2-a1-F001 — 「冻结基线」缺基线参照物与既有 owner 指针（SC-005 / FR-019）

- Verdict boundary used: confirmed that requirements.md:156/216/249/271/287 and SC-005 Source (:300) use 「冻结基线」 with no referent (which commit/artifact, frozen at which stage, captured by whom) and no pointer to an existing owner; the verifier measured `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (:201-209) as an existing owner defining `--names-out <spec-dir>/baseline-failed.txt` and `comm -13 baseline current`, and noted EP-006 already carried a local stage hint 「待 plan/implement 实测收集与基线冻结」 (unverified). Also measured read-only at repair time: `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点 (same selection / same command / same environment / name-level comparison) and § 测量的取舍：一次执行，一份证据 (baseline is one real same-caliber run and MUST NOT be re-taken after capture).
- Binding adopted (single definition at FR-019, referenced by the other clauses): 冻结基线 = 失败名基线清单 `baseline-failed.txt`（规格目录下），由 implement 阶段执行者在 **implement 阶段入口（首次实现编辑前）** 经唯一测试入口 `scripts/bash/run-tests.sh` 按定向相关套件的同一选择（same selection）实测捕获并落盘；参照状态 = implement 阶段入口的未编辑树；捕获后 MUST NOT 重取；捕获旗标/制品路径/比较形态 owner = `.specify/skills/internal/implement-feature/SKILL.md` § Test runs（`--names-out` / `comm -13 baseline current`）；同口径四锚点 owner = `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点。
- Before → after:
  - `requirements.md:216` (FR-019): added **冻结基线绑定** paragraph before the 可复算判据; the 可复算判据 now states the `comm -13` failure-name set difference is taken against that frozen baseline (`baseline-failed.txt`).
  - `requirements.md:150` (US5 Independent Test): 「比较失败名基线」 now points to FR-019.
  - `requirements.md:156` (US5 #3): frozen-baseline referent + owner pointer appended in-line.
  - `requirements.md:249` (RS-001 Joint acceptance): frozen-baseline referent + owner pointer appended in-line (points to FR-019).
  - `requirements.md:271` (EP-006 Evidence): 「待 plan/implement 实测收集与基线冻结」 → 「待 implement 阶段入口按 FR-019 绑定的基线参照物（`baseline-failed.txt`，owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs）实测收集与基线冻结」 (status stays `unverified`).
  - `requirements.md:287` (SC-005): frozen-baseline referent + owner pointer bound into the criterion and its 判据.
  - `requirements.md:300` (SC-005 Source): frozen-baseline referent, capturer, capture/comparison owner and same-caliber owner added to the `comm -13` reading.
  - `plan.md:35` (Technical Context / Testing): 「按冻结基线做失败名差」 now cites the FR-019 binding and `implement-feature` § Test runs owner.
  - `plan.md:414` (EP-006 Evidence): aligned to the FR-019-bound referent (`baseline-failed.txt`; owner `implement-feature` § Test runs).
  - `contracts/scope-and-containment.contract.md:15` (C-405): 「相对冻结基线失败名差 `comm -13` MUST 为空」 now points to FR-019's referent/owner (`baseline-failed.txt`, `implement-feature` § Test runs).
- Why within boundary: uses only mechanisms measured in-repo (`implement-feature` § Test runs `--names-out <spec-dir>/baseline-failed.txt` + `comm -13 baseline current`; `test-execution-efficiency` four anchors and no-re-take rule) and the stage already hinted by EP-006/tasks (`implement 阶段入口` / `implement-entry frozen baseline`, already present in tasks.md GATE-1/T001/T042 with the same owner pointer); no new mechanism, command, script, or path family was invented; no clause scope was widened; no baseline reading was claimed as taken (EP-006 remains `unverified`).

## Gate readings

See `test-evidence/repair-r2-gates.txt` (validate-requirements 0 error; pre-analyze-check requirements/plan/tasks pass 0 error; validate-tasks PASS; account-clause-coverage status ok, 34/34 clauses, FR 22/22, uncovered-beyond-baseline 0).
