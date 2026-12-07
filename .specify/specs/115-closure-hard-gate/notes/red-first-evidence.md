# Red-first evidence — Closure Hard Gate（闭合硬门）

**Scope**: every row in this file records one execution of the guard module
`tests/contract/test_closure_hard_gate.py` through the single test entry
`scripts/bash/run-tests.sh` — the red leg (C-206, before any source edit) and every green leg the
user-story and polish tasks take.

**Capture rule**: each row carries the command, the real output (verbatim, not summarised), the exit
status and the ISO date (UTC) of the run. A row that cannot name its command and exit status is not
a row. The failing-test **name list** of a suite run is not duplicated here — its path, capture flag
and comparison form are owned by `skills/internal/implement-feature/SKILL.md` § **Test runs**.

## Rows

<!-- rows appended below, oldest first -->
### T006 — the red leg (C-206), before any source edit — 2026-12-07T12:24:28Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py
DATE=2026-12-07T12:24:28Z
========================= 14 failed, 2 passed in 6.27s =========================
EXIT=1
```

No collection error, no import error (`ERROR` lines: 0) — every one of the 14 failures is a content
assertion on its missing subject.

The two existing-behaviour guards are green from authoring, as expected:

- `test_engine_and_sentinel_byte_identity` — the C-201 SHA-256 pins hold on the unchanged tree
- `test_owner_four_conditions_and_transitions_untouched` — the four conditions and the four
  `Blocked` transitions are byte-identical to their pinned text

Per-test red causes (verbatim assertion lines from the transcript):

| Test | Red cause |
|------|-----------|
| `test_owner_subsection_present_with_four_elements` | `shared/workflow/acceptance-hardening.md § Feature Status must carry exactly one `### The record-based hard gate at implement close-out` heading; found 0` — owner subsection absent |
| `test_owner_states_not_a_fifth_condition` | `the subsection must state that the gate is a reading/evidence obligation and not a fifth condition, a second verdict, a new status value or a second counter (C-101)` — owner subsection absent |
| `test_execution_side_obligations_present` | `the owner subsection must carry the execution-side obligations (C-103 / C-105 / C-106)` — owner subsection absent |
| `test_block_forbids_flip_and_signal_clause` | `the owner subsection must carry the C-104 block clause in full` — owner subsection absent |
| `test_payload_fixed_name_at_declared_sites` | `the fixed file name must appear at exactly its two declared sites (C-110); hits: []` — neither site exists yet |
| `test_u4_additive_readings_present` | `stage-prompts.md § Independent Verification must carry a `**阶段增补读数（115）**` paragraph (C-107)` — driver paragraph absent |
| `test_u4_failure_modes_named` | `every refusal branch of C-108 must be named in the driver paragraph` — driver paragraph absent |
| `test_waiver_reproduction_clause` | `the driver paragraph must carry the C-112 waiver-reproduction clause; missing tokens: ['waived', '--waive', 'CODE:TARGET', '相同豁免集', '无法复现']` — driver paragraph absent |
| `test_pointer_lines_reach_owner_anchor` | `templates/commands/implement.md must carry exactly one pointer line reaching the owner subsection (C-109); found 0` — pointer lines absent |
| `test_fixed_name_site_census` | `the fixed file name must occur exactly twice across the framework-source scan domain (C-110 / C-203)` — census is 0 |
| `test_single_definition_scan` | `the obligation is defined once: the heading must appear as a heading line exactly once, in the owner page (C-203); found []` — owner subsection absent |
| `test_zero_change_boundary_names` | `verification.md must carry both recorded bounds — HARD_GATE_BASE_SHA=<40-hex> and HARD_GATE_END_SHA=<40-hex>` — the SHA rows do not exist yet |
| `test_declared_fanout_containment` | same — `verification.md` SHA rows absent |
| `test_in_set_structural_invariants` | same — `verification.md` SHA rows absent |

The four red-cause classes are exactly those T006 names: owner subsection absent, driver paragraph
absent, pointer lines absent, `verification.md` SHA rows absent.

### T006 (in-passing correction) — the second-definition probe re-pinned, red leg re-run — 2026-12-07T12:25:29Z

The first authored `test_single_definition_scan` probed the four-condition **preamble**
(`All four MUST hold. Three of four is `Blocked`.`) as its second-definition signal. That string
is owned by the conditions themselves and is legitimately projected into
`templates/feature-details-template.md` (line 86), so the probe could never pass — a guard that
cannot go green is not a guard. The probe was re-pinned to the owner's **four-condition block**
(`FOUR_CONDITIONS`), which carries the heading line and is therefore owner-only by construction; a
projection that restates the conditions in its own words stays legal, a copy of the owner's block
does not.

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py
DATE=2026-12-07T12:25:29Z
========================= 14 failed, 2 passed in 6.27s =========================
EXIT=1
```

`ERROR` lines: 0. The same 14 content assertions fail on the same four missing subjects
(owner subsection, driver paragraph, pointer lines, `verification.md` SHA rows); the same two
existing-behaviour guards are green. No source edit had been made at either reading, so the
red-before-implementation obligation of C-206 holds for both. Full transcript:
`test-evidence/red-leg-run.txt` (this second reading is the file's current content).

### T009 — owner + execution-side groups turn green (C-101 … C-106) — 2026-12-07T12:27Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_owner_subsection_present_with_four_elements tests/contract/test_closure_hard_gate.py::test_owner_four_conditions_and_transitions_untouched tests/contract/test_closure_hard_gate.py::test_owner_states_not_a_fifth_condition tests/contract/test_closure_hard_gate.py::test_execution_side_obligations_present tests/contract/test_closure_hard_gate.py::test_block_forbids_flip_and_signal_clause
DATE=2026-12-07T12:27Z
============================== 5 passed in 6.27s ===============================
EXIT=0
```

Green points claimed by this row: C-101, C-102, C-103, C-104, C-105, C-106.

Two in-passing module corrections landed between the red leg and this reading, both disclosed:

1. The owner-group token assertions were written against Chinese tokens; the owner page
   `shared/workflow/acceptance-hardening.md` is an English document, so the assertions were
   re-expressed in the surface's own language. The element set and its strength are unchanged —
   the same four C-101 elements, the same four C-104 clause parts, the same six execution-side
   obligations.
2. Token checks now read a whitespace-normalised body (`_flat`), because an authored paragraph
   hard-wraps and a sentence such as "not a fifth condition" may straddle a line break. No
   assertion was weakened or dropped.

`test_payload_fixed_name_at_declared_sites` stays red at this point by design — its second declared
site is the driver paragraph, which T011 lands (green point T017).

### T013 — driver U4 group turns green (C-107, C-108, C-112) — 2026-12-07T12:29Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present tests/contract/test_closure_hard_gate.py::test_u4_failure_modes_named tests/contract/test_closure_hard_gate.py::test_waiver_reproduction_clause
DATE=2026-12-07T12:29Z
============================== 3 passed in 6.25s ===============================
EXIT=0
```

Green points claimed by this row: C-107, C-108 (and C-112's clause text, whose whole-module
attestation row is T023).

One in-passing module correction landed and is disclosed: two `test_u4_failure_modes_named` tokens
were re-pinned to the paragraph's literal spelling (`` `verdict` 不一致 `` and `MUST NOT 派发`).
Both branches remain asserted; no refusal branch was dropped.

Neighbouring guards over the two edited documents, run as a targeted set through the single entry:

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_sdd_loop_driver_wrapup_accounting.py tests/contract/test_status_gate_owner.py tests/contract/test_harness_triple_structure.py tests/contract/test_review_code_composition.py tests/contract/test_acceptance_review_composition.py --names-out .specify/.tmp/implement-115-driver-neighbours.txt
DATE=2026-12-07T12:29Z
============================= 172 passed in 7.10s ==============================
EXIT=0
```

Zero failed names — the additive owner subsection and the additive U4 paragraph disturb no existing
guard.

### T017 — pointer, fixed-name census and single-definition guards turn green (C-109, C-110, C-203) — 2026-12-07T12:30Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_pointer_lines_reach_owner_anchor tests/contract/test_closure_hard_gate.py::test_fixed_name_site_census tests/contract/test_closure_hard_gate.py::test_payload_fixed_name_at_declared_sites tests/contract/test_closure_hard_gate.py::test_single_definition_scan
DATE=2026-12-07T12:30Z
============================== 4 passed in 6.25s ===============================
EXIT=0
```

Hit paths and counts, captured with `--serial … -s` (full transcript
`test-evidence/scan-readings-t017.txt`):

```text
pointer lines carrying the owner anchor in templates/commands/implement.md: 1 hit(s) in 1 file(s)
  templates/commands/implement.md: 1
pointer lines carrying the owner anchor in skills/internal/implement-feature/SKILL.md: 1 hit(s) in 1 file(s)
  skills/internal/implement-feature/SKILL.md: 1
fixed payload file name census (shared/, skills/, templates/): 2 hit(s) in 2 file(s)
  shared/workflow/acceptance-hardening.md: 1
  skills/external/sdd-loop-driver/references/stage-prompts.md: 1
occurrences inside the owner subsection: 1
occurrences inside the driver U4 paragraph: 1
owner subsection heading lines in the scan domain: 1 hit(s) in 1 file(s)
  shared/workflow/acceptance-hardening.md: 1
second-definition probe (the owner's four-condition block): 1 hit(s) in 1 file(s)
  shared/workflow/acceptance-hardening.md: 1
```

The fixed-name census moved from the recorded baseline of **0** to exactly **2**, at the two
declared sites and nowhere else. Green points claimed by this row: C-109, C-110, C-203.

One in-passing module correction, disclosed: the pointer line's forbidden-token list carried the
bare words `accept` / `block`, and `accept` is a substring of the owner path itself
(`acceptance-hardening.md`) — the check forbade the very path a pointer must carry. The two value
tokens are now pinned in their backticked spelling (`` `accept` `` / `` `block` ``); the other
forbidden tokens (fixed file name, condition table, reason set, threshold, exit-code value) are
unchanged.

### T018 — the zero-change guards (C-111) — 2026-12-07T12:31Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_engine_and_sentinel_byte_identity tests/contract/test_closure_hard_gate.py::test_owner_four_conditions_and_transitions_untouched tests/contract/test_closure_hard_gate.py::test_zero_change_boundary_names
DATE=2026-12-07T12:31Z
========================= 1 failed, 2 passed in 6.26s =========================
EXIT=1
```

- `test_engine_and_sentinel_byte_identity` — **green**: both C-201 SHA-256 pins hold.
- `test_owner_four_conditions_and_transitions_untouched` — **green**: the four conditions and the
  four `Blocked` transitions are byte-identical to their pinned text after the owner edit.
- `test_zero_change_boundary_names` — **red**, cause: `verification.md must carry both recorded
  bounds — HARD_GATE_BASE_SHA=<40-hex> and HARD_GATE_END_SHA=<40-hex>`. This is the guard's
  declared loud failure for an absent bound, not a boundary violation.

**Ordering transient, attributed** (owner: `skills/internal/implement-feature/SKILL.md` §
Commit discipline › Legitimate-transient exception): `test_zero_change_boundary_names` judges the
recorded range `base..end`, and both SHA rows are deliverables of T020 (base) and T021 (end). The
guard cannot be green at T018 under any ordering that keeps the tasks file's own phase sequence —
T005 already declares "`verification.md` SHA rows absent" as one of the four red causes of the red
leg. The C-111 boundary reading therefore lands green in the full-module run of T023; this row
records the two guards that are green at T018 and the transient of the third, and no claim of a
green C-111 is made here.

### Timestamp correction (disclosed) — 2026-12-07T12:33Z

The `DATE=` values of the T009 / T013 / T017 / T018 rows above, the T010 row of
`notes/quickstart-run.md` and the T008 / T012 / T016 headings of `test-evidence/mirror-parity.txt`
were first written as estimates. They have been corrected to **measured** values taken from the
mtime of the artifact each row produced (the run transcript, the payload file, or the synced
mirror/copy), per the framework's "measured, not invented" discipline. The commands, outputs, exit
codes and counts in those rows are unchanged; only the timestamps were wrong.

### T022 — pre-flight declared fan-out containment + in-set invariants (C-204, C-205) — 2026-12-07T12:41Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_closure_hard_gate.py::test_declared_fanout_containment tests/contract/test_closure_hard_gate.py::test_in_set_structural_invariants -s
DATE=2026-12-07T12:41Z
============================== 2 passed in 0.91s ===============================
EXIT=0
```

Transcript: `test-evidence/fanout-guard-run.txt`. Readings:

```text
judged range 6a8757bea6fc619dc914fc9fcb9267b554b23198..bfeac954bfa0ef2b3288cf6726071f66f2822792 — 140 entry/entries
declared classes and judged member counts: {'generated-copy': 7, 'stage-accounting': 54, 'status-carrier': 2, 'spec-dir': 72, 'edited-source': 4, 'new-test': 1}
paths outside the declared fan-out: 0 hit(s) in 0 file(s)
declared copies 7 / derived copies 7
declared accounting roots 15 / derived accounting roots 15
closure reading identity rows are absent — this is the pre-flight reading; the end-binding conjunct is not applied
mirror shared/workflow/acceptance-hardening.md == .specify/shared/workflow/acceptance-hardening.md: True
mirror skills/external/sdd-loop-driver/references/stage-prompts.md == .specify/skills/sdd-loop-driver/references/stage-prompts.md: True
mirror skills/internal/implement-feature/SKILL.md == .specify/skills/internal/implement-feature/SKILL.md: True
sync-mirrors --check rc=0
regen-command-copies --check rc=0
driver added lines 2 / removed 0 / stray 0
templates/commands/implement.md added 1 (pointer 1) / removed 0
skills/internal/implement-feature/SKILL.md added 2 (pointer 1) / removed 0
test-class paths: ['tests/contract/test_closure_hard_gate.py']
declared guard-test names 16 / module test names 16
registry rows changed: ['115']
registry row 115 differing columns: ['Status', 'Last Updated']
detail status 'Planned' in domain ['Blocked', 'Completed', 'Draft', 'Implemented', 'Planned', 'Ready for Review', 'Sealed']
canonical projection block identical: True
H2 sections removed: []
detail implement-slice changed lines 0 / illegal 0
spec-directory entries 72 / undeclared 0
implement-slice spec entries 19 / illegal 0
tasks.md slice lines changed 20 / rewritten 0
stage-accounting entries 54 of 140 judged entries (added entries in range 122)
declared copies 7 / accounting roots 15 / judged entries 140
```

**The `end` this reading used**: `bfeac954bfa0ef2b3288cf6726071f66f2822792` (T021's pre-close-out
record). This is a **pre-flight self-check**, not SC-005's judged range; the authoritative reading is
the driver U4's over the close-out commit, after it rewrites the `HARD_GATE_END_SHA` row (C-107
element 6). The end-binding conjunct (N-02) is not applied in this reading because the closure
reading identity rows do not exist yet.

Three in-passing module corrections landed before this reading, all disclosed:

1. `_contract_test_names` matched the module path's stem (`test_closure_hard_gate.py`) as a test
   function, making the name-set equality impossible; it now reads backtick-delimited names only.
2. `_status_domain` admitted the projection block's own `From` / `To` header cells as statuses; the
   header row is now skipped, so the domain is exactly the seven declared status values.
3. The stage-accounting reading printed "added 122", which counted every added entry in the range
   rather than the accounting subset; the label now names both numbers and what they count.

### T023 — full guard module (C-112, C-207, C-208) — 2026-12-07T12:42Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_closure_hard_gate.py -s
DATE=2026-12-07T12:42Z
# test runner: mode=serial reason=explicit tier=fast excluded_slow=0
============================== 16 passed in 1.07s ==============================
EXIT=0
```

Transcript: `test-evidence/guard-full-run.txt`. All 16 declared tests pass; `FAILED` / `ERROR` lines: 0.

Green points claimed by this row: C-112 (the waiver-reproduction clause, attested over the whole
module), C-207 (every judgement in the module is a deterministic program — path comparison, counting,
SHA-256 and `git diff` name lists), C-208 (the module requires no change to any existing test or
fixture; the containment and new-test-class invariants prove it over the judged range).

The two range tests read the pre-close-out `end` in this in-stage run; the authoritative full reading
over the close-out range is the driver U4's.
