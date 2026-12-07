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

### T009 — owner + execution-side groups turn green (C-101 … C-106) — 2026-12-07T12:28Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_owner_subsection_present_with_four_elements tests/contract/test_closure_hard_gate.py::test_owner_four_conditions_and_transitions_untouched tests/contract/test_closure_hard_gate.py::test_owner_states_not_a_fifth_condition tests/contract/test_closure_hard_gate.py::test_execution_side_obligations_present tests/contract/test_closure_hard_gate.py::test_block_forbids_flip_and_signal_clause
DATE=2026-12-07T12:28Z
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

### T013 — driver U4 group turns green (C-107, C-108, C-112) — 2026-12-07T12:33Z

```text
CMD=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present tests/contract/test_closure_hard_gate.py::test_u4_failure_modes_named tests/contract/test_closure_hard_gate.py::test_waiver_reproduction_clause
DATE=2026-12-07T12:33Z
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
DATE=2026-12-07T12:33Z
============================= 172 passed in 7.10s ==============================
EXIT=0
```

Zero failed names — the additive owner subsection and the additive U4 paragraph disturb no existing
guard.
