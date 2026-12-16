# Bundle Digest — 2026-12-16 (framework hat, Path A)

- **Bundles (5)**: feedback-kangaroo-xuanji-20261214T211211.zip, feedback-xuanji-agent-20261214T211206.zip, feedback-xuanji-doc-20261214T211207.zip, feedback-xuanji-function-20261209T211812.zip, feedback-xuanji-jobs-20261209T211811.zip
- **Identity marks**: all 5 bundles are NEW — no filename match in consume-log, 0 entry-name/content-hash collisions with the local store, no cross-bundle duplicate entry (258/258 unique), no re-delivered copy, no second copy, no orphan; no preserve copy required.
- **Unique entries**: 258 (58 + 8 + 145 + 40 + 7); every bundle is a consolidated batch and was processed as ONE batch.
- **Optimization points judged**: 603 across 9 balanced read-only verifier groups (verifiers subdivided numbered sub-points; initial bullet count 589).
- **Exec-quant payload ingest** (`ingest-exec-quant`, once per bundle): 362 records total — 124 new, 238 duplicates skipped, 0 skipped unreadable, 0 identity conflicts; per bundle: kangaroo-xuanji 112 (5 new/107 dup), xuanji-agent 4 (4/0), xuanji-doc 88 (1/87), xuanji-function 102 (66/36), xuanji-jobs 56 (48/8). Aggregate is an explicit follow-up (`exec-quant.py --action aggregate`), not run here.
- **Verdicts (603)**: STILL-VALID 209 · PARTIAL 121 · ALREADY-FIXED 58 · NOT-OURS 215.
- **Routes (603)**: acknowledge-only 277 · improve-skills 146 · improve-tools 113 · improve-docs 31 · direct-fix 26 · speckit-requirements 10.
- **Conflicts**: 0 cross-reporter factual contradictions found. Degradations recorded: three entries carry a copied heading as an Optimization-Points bullet (20261029T180624Z review, 20261016T035308Z clarify, 20261018T085844Z tasks) and two carry a stray heading bullet; 8 review entries pack 4–7 numbered points per bullet (sub-points stated in the point/evidence cells); 2 analyze/tasks entries pack two points in one bullet; one implement entry's Review body is the literal path `/tmp/feedback-review.md` (optimization points present).
- **Reading backlog (at inventory)**: 332 rows — open 308, open-unverified 7, carried-by-spec 5, closed 9, other 3. Open-unverified rows are not to-dos; multi-run open rows remain a named backlog-health finding (existing B-12 row).

## Top recurring themes (STILL-VALID/PARTIAL)

1. **Analyze report persistence & finding→locus digest** — report only lives in the 296 KB stage log; skill references a "findings JSONL" with no carrier; 7+ entries ask for a finding→locus+after-text digest (g1 P-07/P-44, g2 P-41/P-47, g3 P-02/P-36…).
2. **Driver dispatch/accounting gaps** — stage prompts carry no run-determination session/token/elapsed sources (all four axes not_evaluated); read-only/implement Wrap-up accounting hard-gated via U4 with back-fill; GATE-1 hand-picked module list; U6 registry close order; two-carrier flip before closure reading.
3. **Review/closure deterministic engines** — `closure-acceptance-check.py` with `--spec-dir` only joins the registry by numeric prefix; `run-determination` has no allowed-name list and ignores feature identity in baseline; code-review base-source drift; legal skip conflated into `not-evaluated`; capture-hat treats any root `scripts/` as framework.
4. **Fact Impact Sweep + gate templates** — sweep only covers token/count/wording (no byte-pinned guards / closed wiring sets); GATE templates cannot express `baseline ∪ allowed`; review dispatch write surface misses `code-review.md` / Latest Review carrier; analyze deferred items have no downstream disposition check.
5. **sanitize-utils** — command/skill probe roots resolve source-tree paths absent in client projects (hundreds of false positives); `dismiss` writes `state=resolved`, `dismissed` unreachable.
6. **doc-consistency evidence face** — any line containing `证据：` is treated as an annotation (inline-code not stripped); untracked file → `not-evaluated` (gate-then-commit blocked); pointer-only commits reset the as-of baseline; `docs-utils validate` has no exemption list.
7. **tasks/checklist/pre-analyze gates** — no deterministic checklist validator; checklist template lacks Readers/Reading scenario (blocking gate fails first run); pre-analyze count-claim regex false positive (`Feature 017 task`), `--stage` lacks checklist, missing-path advisory noise; validate-tasks lacks producer/consumer & acceptance-dependency checks, SC→task coverage assertion, parallel-safe heuristic false positives.
8. **Hostless shell prerequisites** — create-new-requirements.sh forces `git checkout -b` and derives numbers from branch names (no `--no-branch`/pre-numbered mode); common.sh host helpers missing → `get_feature_paths` falls back to `/.specify`; CWS_LIB_BASH_HOME precheck failures can mask as exit 0 (partially fixed: `check-prerequisites.sh:57-96` fallback confirmed).
9. **Plan/requirements method** — expression-class Phase-1 artifacts still unconditional; SC acceptance-scenario plan gate missing; requirements template lacks Assumptions/Open Questions & architecture sections; post-remediation restatement sweep is one-hop only; constitution sync propagation list is fixed-template.

## Routing split (executed this run vs routed to backlog)

- **Executed this run**: none of the routed channels were run in this digest (no direct-fix applied in this run; all non-acknowledge-only findings are carried by the backlog rows appended with date 2026-12-16). ACKNOWLEDGE-ONLY / ALREADY-FIXED / NOT-OURS (550 points) need no backlog row.
- **Backlog rows appended**: 2026-12-16 batch (18 consolidated rows covering direct-fix 26 / improve-tools 113 / improve-skills 146 / improve-docs 31 / speckit-requirements 10).
- **Local open entries (21)**: `introspection-20261216T074125Z` — 7 Findings (19 members) + 2 Excluded; draft registered (linked 19); user confirmation pending before `--confirm` disposal.
- **Cleanup (A5)**: 5 NEW-marked bundles listed above; all deleted after user confirmation, consume-log row appended atomically as the last step of this batch.
- **Reading note**: verifier verdict files are under `.specify/.tmp/feedback-batch.OZeyNb/verdicts/` (scratch; transient) — the durable record is this frame + the verdict digest above + the backlog rows.
