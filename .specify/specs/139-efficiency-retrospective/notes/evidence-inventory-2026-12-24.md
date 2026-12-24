# Evidence-Source Inventory — Feature 139 (implement pkg3, T017)

**Date**: 2026-12-24
**Stage**: implement (pkg3, T017) — as-of baseline for US2 mechanism records
**Run ID**: r20261224T151500Z-139a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/139-efficiency-retrospective`
**HEAD at capture**: `00afb50990651e00dcb6fd52f1bfdbe8769e130e`
**Base commit**: `feae9889b6979aa201ec8d11babca171a2beb425`
**Boundary**: read-only reuse of existing stores; no new measurement infrastructure created; no writes outside this worktree; main repo referenced only via the authorized read-only state-spine path.

## 1. Runtime evidence stores (path, locator, as-of reading)

| Store root | Locator | Reading (2026-12-24) |
|---|---|---|
| `.specify/exec-quant/` | `records/*.json` | `895` record files (`schema_version=2`, per-entry); `.specify/exec-quant/` total `2451` files |
| `.specify/exec-quant/` | `scores/*.json` | `2` score files |
| `.specify/exec-quant/` | `aggregated/` | `23` aggregate subdirectories (derived/read-only fallback) |
| `.specify/session/` | `*.md` | `988` files; `969` match `*run-determination*` |
| `.specify/feedback/` | `*.md` | `1022` feedback entries; `introspection/` `21`; total `1046` files |
| `.specify/retention/` | `closeout/` | `333` closeout receipts; `plans/` `1`; total `334` files |
| `.specify/evidence/` | recursive files | `161` files |
| Spec evidence dirs | `.specify/specs/*/test-evidence`, `.specify/archive/specs/*/test-evidence` | `74` active spec dirs + `2` archive spec dirs carry `test-evidence/` |

## 2. In-scope spec `test-evidence/` presence (26 = 24 active + 2 archive)

| spec_dir | location | test-evidence | files |
|---|---|---|---|
| `035-token-efficiency` | active | absent | 0 |
| `044-reduce-confirmation-flows` | active | absent | 0 |
| `055-conflict-free-stores` | active | absent | 0 |
| `058-sdd-loop-driver` | active | absent | 0 |
| `059-exec-quant-recording` | active | absent | 0 |
| `061-subagent-cli-config` | active | absent | 0 |
| `064-subagent-concurrency` | active | absent | 0 |
| `065-loop-interruption-recovery` | active | absent | 0 |
| `065a-state-awareness` | active | present | 40 |
| `066-loop-state-awareness-a` | archive | present | 9 |
| `067-loop-efficiency-hardening` | active | present | 46 |
| `068-exec-quant-feedback-channel` | active | present | 16 |
| `069-execution-expression-sdd` | active | present | 1 |
| `069b-isomorphism-migration-metrics` | archive | absent | 0 |
| `070-subagent-task-teams` | active | present | 52 |
| `075-sdd-loop-efficiency` | active | present | 7 |
| `085-sdd-temporary-goal-team` | active | present | 9 |
| `086-efficient-test-execution` | active | present | 28 |
| `088-speckit-visualization` | active | present | 115 |
| `093-concurrency-by-default` | active | present | 117 |
| `094-goal-team-parallel` | active | present | 273 |
| `098-suite-speed-optimizations` | active | present | 117 |
| `110-context-management` | active | present | 123 |
| `119-driver-gate-batch` | active | present | 47 |
| `133-loop-state-recovery` | active | present | 89 |
| `136-sdd-loop-efficiency` | active | present | 150 |

**Reading**: 16 active + 1 archive in-scope specs carry `test-evidence/`; 8 active (`035`, `044`, `055`, `058`, `059`, `061`, `064`, `065`) and 1 archive (`069b`) have none. Per FR-007/FR-008 this is an expected evidence gap, not a defect: missing runtime evidence is recorded as `not_evaluated` with a gap three-piece, never estimated.

## 3. Git history (read-only locators)

- `git rev-parse HEAD` = `00afb50990651e00dcb6fd52f1bfdbe8769e130e` (branch `139-efficiency-retrospective`).
- `git rev-list --count HEAD` = `4784` commits; first commit `2025-08-21 15:54:32 -0700`; latest `2026-12-25 01:27:01 +0800`.
- Base commit `feae9889b6979aa201ec8d11babca171a2beb425` resolves; per-spec commit history and diffs are available via `git log -- <path>` / `git show`.

## 4. Authorized read-only main-repo state spine

- Path: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md` (381 lines; main-repo state-spine count `249`).
- Line 380 (read-only quote, historical clue / hypothesis, not a conclusion):
  `- **framework feedback candidates**（已落 feedback \`20261224T093909Z-skill-sdd-loop-driver.md\`）：...；效率专题结论（历史效率手段多未接线/默认未启/无测量，建议做效率维修/流程再审视）`
- Independent re-verification of the four subclaims is out of scope for this package (owned by T035); this inventory only records its locator.

## 5. As-of and reuse rule

- Every mechanism record written in T018–T027 carries `as_of: "2026-12-24"` and pointers whose `source` is an existing repo-relative path, a recomputable `git `/`python3 ` command, or the authorized read-only state-spine path; `reading` values are measured from the stores above or from code/template/default-switch inspection.
- Positive verdicts (`effective`, `partially_effective`) require a runtime-evidence pointer whose source lies in the positive runtime evidence roots; static code/template/config/spec reads are used only as landed-location pointers or static counter-evidence (never as positive runtime evidence).
