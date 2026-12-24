# T036 — independence, fast-fail and assumptions audit — Feature 139 (US2)

**Date**: 2026-12-24
**Run**: `r20261224T151500Z-139a`
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/139-efficiency-retrospective`
**Scope**: all 74 mechanism records (`retrospective/records/`), `retrospective/evidence-gaps.json`, `retrospective/clue-reverification-2026-12-24.json`, and their pointer targets (258 pointer objects, 26 in-scope specs). Reviewed-spec claims and the historical clue were treated as hypotheses, never as self-testimony.

## Delegation and same-author condition

- **Same-author condition**: held — the 74 records, evidence gaps and clue record were authored in this same line/session before this audit. Detection was therefore delegated to a fresh-context read-only subagent.
- **Dispatch**: first subagent dispatch failed with `Model 'auto' is unavailable` (no execution occurred); the retry with a fresh-context read-only subagent (`Explore`) succeeded and performed the full audit read-only. No direct-read fallback was used; the delegated path is the evidence path.
- **Detection split**: one disjoint artifact scope (`retrospective/records/` + `evidence-gaps.json` + `clue-reverification-2026-12-24.json`); all 74/74 records, all 258 pointer objects, the 24-gap equality and the clue record were checked.
- **Validation pass**: none separate (single detection pass); downgrade rate: N/A — zero findings were downgraded (no second validator; count 0 observations, not claimed as clean by silence).
- **Read-only**: subagent created/modified/deleted no file; worktree changes remained within the pkg4 spec subtree.

## Machine-derived premises given to the detector

- 74 records covering 26 IN specs; verdict effective 44 / partially_effective 5 / not_effective 1 / not_evaluated 24; mismatch none 44 / activated-no-effect 5 / unwired 1 / paper-only 24; repairability not_applicable 68 / repairable 5 / non_repairable 1.
- `retrospective/evidence-gaps.json` lists 24 gaps; `clue-reverification-2026-12-24.json` has outcome `refuted` and four subclaims (unwired=refuted, default-off=refuted, no-measurement=refuted, repair-or-reexamine-suggestion=supported).
- Owners: `requirements.md` § 回顾范围与分类体系 / § 分类取值与谓词 / § 判定细则; `data-model.md` E-02/E-03/E-04/E-06, I-17; `contracts/scope-and-records.contract.md` C-04…C-13.

## Detection findings (propagation surface first; severity derived from it)

| propagation_surface | severity | location | issue | evidence |
|---|---|---|---|---|
| none | medium | `retrospective/clue-reverification-2026-12-24.json` (original 3 of 4 `conclusion_pointer`s) | Circular citation: 3 subclaim `conclusion_pointer`s cited the retrospective's own derived records directory as "independent measured evidence"; C-12/FR-010 require independent measured evidence (plan T-006 gives wiring grep / storage distribution as examples). | Original JSON sources pointed to `retrospective/records/`; only `no-measurement` pointed to a primary store (`.specify/exec-quant/records`). |
| none | medium | `retrospective/clue-reverification-2026-12-24.json` (`default-off` reading) | Reading contradicted by the record set: said "no default-off mechanism record found", but `075-sdd-loop-efficiency#M-01` records an explicit opt-in / default-off fast-lane mechanism (fast_lane off, 0 fast-lane decisions). Overall "most" refutation still stands. | `075-sdd-loop-efficiency__M-01.json`; `/storage/project/cloud-native-ai/spec-kit/.specify/state/125-gitignore-discipline.md:195`; 20 state spines carry `fast_lane: off`. |
| none | medium | `requirements.md:275`; `clue-reverification-2026-12-24.json:10` | `clue_outcome` predicate overlap (decision-needed): with 1 supported + 3 refuted subclaims both「部分成立 → partially_confirmed」and「有子主张被反证 → refuted」fire; no precedence in owner; matches open analyze finding A-01. | Owner table `requirements.md:275`; analyze `round-02/report.md:16` and `findings.jsonl` A-01 `status: carried`; no prior ruling found. |
| none | low | `retrospective/records/075-sdd-loop-efficiency__M-03.json` | Runtime reading said "14 PLAN-EDIT declarations", cited file has 15 (all `分类=minor`); verdict unaffected. | `grep -c '^PLAN-EDIT' .specify/specs/136-sdd-loop-efficiency/test-evidence/repair-r1-plan-edits.txt` = 15; `分类=minor` = 15. |
| none | low | `retrospective/records/035-token-efficiency__M-03.json`; `055-conflict-free-stores__M-01.json` | Feedback denominators conflated `*.md` files (1022) with engine entries (1014). | `feedback-utils.py --action status` → `total_entries: 1014`; `--action list --contains token-efficiency --limit 0` → count 334; `ls .specify/feedback/*.md` = 1022; 8 bookkeeping `.md` not entries. |
| none | low | `retrospective/records/069-execution-expression-sdd__M-01.json` | Runtime summary overstated beyond its cited pointer (claimed ledger/default/invalid-unit-id exit-2 evidence; pointer file only records one lookup, no rc line). | `test-evidence/flow-class-lookup.txt` has 7 lines: unit_id / flow_class / flow_type / source / marker / basis / neutral; no rc or ledger/default capture. |
| none | low | `retrospective/records/061-subagent-cli-config__M-01.json` | Reading attributed `qodercli 1.1.113` to the feedback locator that contains no version string; alias/Ambiguous-model fact is in the feedback. | Feedback line 21 has no version string; `qodercli 1.1.113` lives in `.specify/exec-quant/records/20261216T114153614275Z-7771471b.json` measured capability snapshot. |
| none | low | `retrospective/records/058-sdd-loop-driver__M-05.json`; `075-sdd-loop-efficiency__M-04.json` | Record dimensions (`D1`; `D2,D6`) fall outside the spec's E-01 scope-row dimension sets (`D2,D3,D6`; `D2,D4`); no explicit subset invariant in E-02. | `scope-decision-2026-12-24.md` rows 058 / 075 vs record `dimension` arrays. |

## Corrections applied by executor (disclosed)

1. **Clue conclusion pointers (circular citation)** — updated `unwired`, `default-off` and `repair-or-reexamine-suggestion` `conclusion_pointer` sources to primary measured evidence: `.specify/exec-quant/records` (execution coverage / unit_type distribution), authorized read-only state spine `/storage/project/cloud-native-ai/spec-kit/.specify/state/125-gitignore-discipline.md` line 195 + state-dir scan (fast_lane off), and `.specify/feedback` (1014 entries with concrete defect reports). `no-measurement` remains `.specify/exec-quant/records`. 0/4 pointers cite the retrospective records directory or the clue itself now.
2. **Default-off reading** — corrected to acknowledge `075-sdd-loop-efficiency#M-01` as the one explicit opt-in default-off mechanism (1/74; 20 state spines `fast_lane: off`, 0 fast-lane decisions) while `wired-not-activated=0/74` still refutes "most default-off".
3. **075#M-03 reading** — `14 PLAN-EDIT declarations` → `15 PLAN-EDIT declarations` (all `分类=minor`).
4. **035#M-03 and 055#M-01 readings** — feedback denominators corrected to 1014 engine entries (1022 `*.md` files including 8 bookkeeping files); token-efficiency count 334 of 1014 entries.
5. **069#M-01 summary/reading** — trimmed to the cited lookup output (unit_id / flow_class=execution / source=declaration / marker=null / basis=null / neutral=false); removed unsupported ledger/default/invalid-unit-id exit-2 and rc claims.
6. **061#M-01 reading** — removed the `qodercli 1.1.113` version string not present at the cited feedback locator (alias/Ambiguous-model fact retained).

Post-correction verification: closure checker re-run → `gap-list-mismatch=absent`, `clue-record-invalid=absent`; record counts/domains/pairings unchanged (the corrections were reading text only; no verdict/mismatch/repairability/gap changed). The T028–T034 audits remain valid for the post-correction record set (same 74 keys, field/domain counts, pointer shape/source categories and gap set).

## Escalated decision-needed anomaly and recorded assumptions

- **ANOMALY: clue_outcome predicate overlap (decision-needed)** — `requirements.md:275` fires both `partially_confirmed` ("部分成立") and `refuted` ("有子主张被反证") for the 1-supported/3-refuted subclaim mix. No prior owner ruling exists; analyze finding A-01 is open/carried. The clue record sets `outcome: "refuted"` using the specific refutation clause, with the alternative reading disclosed in `test-evidence/clue-audit.txt`; an owner ruling that prefers `partially_confirmed` should be recorded as a new dated ruling rather than silently rewriting this record.
- **Assumption — record-set aggregate as supplementary measurement**: clue readings quote aggregate tallies alongside the primary-source observations; pointers themselves now resolve to primary stores/state spine, not the retrospective records directory.
- **Assumption — dimension scope**: E-01 dimension is a spec-level dimension set; E-02 `dimension` tags a mechanism within the closed D1–D8 domain. `058#M-05` (D1) and `075#M-04` (D2,D6) are semantically defensible mechanism-level tags; no explicit subset invariant exists in data-model/E-02, so records and the dated scope snapshot were left unchanged and the cross-artifact gap is disclosed.
- **Assumption — 067#M-04 provenance**: its runtime pointer is a consolidation-ledger document inside the allowed `test-evidence/` root; structurally legal under E-03 but weaker than an execution capture — accepted with this disclosure, verdict unchanged.
- **Assumption — "most" threshold**: the clue wording "多" (most) was not converted to a numeric threshold; the subclaims were refuted on the recorded tally (1/74 unwired, 0/74 wired-not-activated, 1 explicit default-off opt-in mechanism).
- **Counting boundary**: counts reflect the worktree as-of 2026-12-24 (895 exec-quant records include 6 produced by this run; state-spine counts read from the authorized read-only path).

## Verdict

- Source independence: 74/74 records use independent runtime/counter evidence; 49/49 positive verdicts carry runtime pointers under allowed roots; 30/30 non-none mismatches carry paired pointers; 0 static commands used as positive runtime evidence; 0 circular citations after correction.
- Clue record: four fixed subclaim ids exactly once; 4/4 independent primary-source conclusion pointers; no clue self-citation; outcome assumption disclosed.
- Evidence gaps: exact equality with not_evaluated record gaps (0 missing / 0 extra / 0 payload diffs).
- 6 factual reading corrections applied and disclosed; 1 decision-needed anomaly surfaced (not silently resolved in place); residual observations recorded as assumptions.
