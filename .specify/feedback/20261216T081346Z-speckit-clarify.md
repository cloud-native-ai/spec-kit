---
id: "20261216T081346Z-speckit-clarify"
unit_id: "/speckit.clarify"
unit_type: "command"
run_id: "r20261216T075246Z-129a"
scope: "local"
probe: "speckit-clarify-wrapup"
kind: "internal"
slice: "commands"
feature: "129-docs-evidence-gate"
feature_id: "129"
partial: false
created: "2026-12-16T08:13:46Z"
summary: "Clarify stage for line 129-docs-evidence-gate (Mode A, unattended self-adjudication, no user questions): seven adjudication rows appended to Clarifications (append-only 0 -> 7) and integrated — untrac"
---

## Review
Clarify stage for line 129-docs-evidence-gate (Mode A, unattended self-adjudication, no user questions): seven adjudication rows appended to Clarifications (append-only 0 -> 7) and integrated — untracked baseline = HEAD commit date via git log -1 --format=%cs HEAD (no-HEAD / non-git stays not-evaluated); token-normalized pointer-only criterion (pointer tokens plus closed pointer-frame vocabulary; mixed/initial/whitespace-only count as content commits); docs-utils validate baseline at docs/.speckit/validate-baseline.json with --baseline <FILE> read flag, --action update-baseline explicit update entry, exact (kind, path, detail) multiset identity, baseline output object (path/known/new/stale/counts), exit 1 only on new violations, exit 2 on missing/malformed; gate-then-commit order and reading-equality tuple; OSOT split keeping the four rule sentences in shared/workflow/expression-gates.md; reuse-first re-scan keeping binding to Feature 129; existing test-pin boundary (only outside-git not-evaluated pins exist, unchanged). Gates: validate-requirements status ok (0 error / 0 warning; 352 lines / 30 definition rows / 0 shared strings, doc-order pass); pre-analyze --stage requirements decision=pass (0 error / 5 expected missing-path advisories for the client runtime baseline path); overlap-check decision=clear; E3 not-run-docs-only (stage_base=8c1b096a9).

## Optimization Points
- clarify-artifact SKILL question cap says Never exceed 5 total questions, but a clarify dispatch brief can carry seven explicit clarification focus points (line 129 brief) and unattended self-adjudication records one Q/A row per focus point (seven rows; 124/125 precedent had six). State explicitly whether dispatch-brief focus points and Feature Linkage re-scan rows are exempt from the five-question cap, or raise the cap for unattended mode.
- Driver-dispatched stage prompts carry no session-file/token/elapsed source args, so run-determination reports all four axes not_evaluated for the clarify stage run (same as requirements); the dispatch recipe could pass the run identity and session sources it already holds.
- pre-analyze-check.py --stage requirements emits missing-path advisories for a backticked per-project runtime data path fixed by the clarification (docs/.speckit/validate-baseline.json, 5 advisories in requirements.md and checklists/requirements.md) even though that file must not exist in this repo; the path check could distinguish declared runtime data paths or the spec could mark them. Advisory only (decision=pass).
