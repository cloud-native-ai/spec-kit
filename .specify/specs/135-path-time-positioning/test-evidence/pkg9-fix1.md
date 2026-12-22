# pkg9-fix1 — 135-path-time-positioning fix record (2026-12-22)

Bounded correction for `verify-implement-pkg9` verdict=fail, sole failure item `t085-quickstart-run`.

## Trigger items

1. **S-8 overlap-check rc contradiction** — `test-evidence/quickstart-run-raw.txt` captured overlap-check output JSON `"decision": "overlap"`, stderr `overlap-check: current=135-path-time-positioning checked=116 overlaps=203 decision=overlap`, and `rc=1` (then raw line 254). Engine `skills/external/sdd-loop-driver/scripts/overlap-check.py:222` returns `1` when `decision == "overlap"` (normal contract exit, not a command failure); plan baseline `test-evidence/plan-gates.txt` has the same `decision=overlap` with `rc=1`. `notes/quickstart-run.md` S-8 block instead wrote `rc=0` and its closing `Readings:` claimed "all five S-8 gate commands recomputed green".
2. **clause_extract raw rc line missing** — `test-evidence/quickstart-run-raw.txt` `=== S-8 clause_extract ===` section (starting line 182) ended at `C-14` with no `rc=` line, while `notes/quickstart-run.md:239` recorded `rc=0   # 14+15+19+14 = 62 clauses`. Verifier re-ran clause_extract and confirmed actual rc=0 (minor omitted line in raw capture).

## Correction locations

| File | Location | Before | After |
|------|----------|--------|-------|
| `.specify/specs/135-path-time-positioning/notes/quickstart-run.md` | line 245 (S-8 overlap-check block) | `rc=0` | `rc=1   # overlap-check contract exit code for decision=overlap (matches plan baseline plan-gates.txt rc=1; script ran normally)` |
| `.specify/specs/135-path-time-positioning/notes/quickstart-run.md` | lines 266–269 (`Readings:`) | `all five S-8 gate commands recomputed green (...)` | four gate commands `rc=0` green; `overlap-check` exited `rc=1` by contract with `decision=overlap`, same decision and overlap readings as plan baseline (21 current paths / 203 overlaps; JSON identical apart from `checked_at`) |
| `.specify/specs/135-path-time-positioning/test-evidence/quickstart-run-raw.txt` | inserted line 249 | (absent) | `rc=0` after the 66-line clause_extract output (`C-14` at line 248), before the blank line prior to `## S-8 overlap-check ...` |

All other bytes of `quickstart-run-raw.txt` unchanged (55465 → 55470 bytes; only `rc=0\n` inserted). No other lines of `quickstart-run.md` changed.

## clause_extract re-run (read-only)

- Command: `python3 scripts/python/clause_extract.py .specify/specs/135-path-time-positioning/contracts/*.contract.md`
- Output: 66 lines = 4 summary lines + 62 clause lines; summary `declaration-and-wiring=14`, `engine-interface=15`, `grammar-and-anchors=19`, `positioning-semantics=14` (14+15+19+14 = 62 clauses).
- Exit code: actual `rc=0`.

## Verification grep readings (post-fix)

- `grep -n 'rc=1' .specify/specs/135-path-time-positioning/notes/quickstart-run.md` → line 245 (overlap-check block, contract rc for `decision=overlap`) among pre-existing rc=1 lines (70, 91, 97, 154, 279) and line 268 (`Readings:` mention).
- `test-evidence/quickstart-run-raw.txt`: `=== S-8 clause_extract ===` at line 182; output lines 183–248; inserted `rc=0` at line 249; `=== S-8 overlap-check ===` at line 252; overlap-check `rc=1` now at line 255 (was line 254 before the insertion shifted subsequent lines by +1); `=== S-8 validate-requirements ===` at line 256.
- `awk 'NR>=164 && NR<=260 && /^rc=/'` on raw: `168:rc=0`, `181:rc=0`, `249:rc=0`, `255:rc=1` — clause_extract section now carries its real `rc=0`, overlap-check carries contract `rc=1`, consistent with `plan-gates.txt` (`decision=overlap`, `rc=1`).
- `git diff --stat`: `notes/quickstart-run.md` (9 lines modified: 2 blocks), `test-evidence/quickstart-run-raw.txt` (1 insertion); plus this new file `test-evidence/pkg9-fix1.md`. No changes to `tasks.md`, plan-owned artifacts, `verification.md`, implementation/test files, `journal.md`, or state spine.

PLAN-EDIT: none
