---
id: "20261204T144616Z-run-determination-skill-review-feature-quality-r20261204t042"
scope: "session"
source: "skill:review-feature-quality"
feature: "121-stateful-skills"
tags: ["run-determination", "r20261204t042000z-121a-review"]
title: "run-determination skill:review-feature-quality r20261204T042000Z-121a-review"
created: "2026-12-04T14:46:16Z"
summary: "skill:review-feature-quality run=r20261204T042000Z-121a-review token=not_evaluated elapsed=not_evaluated artifact=regressed satisfaction=not_evaluated"
---

skill:review-feature-quality run=r20261204T042000Z-121a-review token=not_evaluated elapsed=not_evaluated artifact=regressed satisfaction=not_evaluated

```json
{
  "kind": "speckit.run-determination",
  "schema_version": 1,
  "unit_id": "skill:review-feature-quality",
  "unit_type": "skill",
  "run_id": "r20261204T042000Z-121a-review",
  "feature": "121-stateful-skills",
  "feature_id": "121",
  "determined_at": "2026-12-04T14:46:16Z",
  "settled_at": null,
  "complexity": "complex",
  "qualification": "qualified",
  "axes": {
    "token_consumption": {
      "verdict": "not_evaluated",
      "reason": "source_unavailable",
      "signal": {
        "key": "token_consumption",
        "direction": "reduce"
      },
      "measurement": {
        "source": "unavailable",
        "input_tokens": null,
        "output_tokens": null,
        "cache_read_input_tokens": null,
        "cache_creation_input_tokens": null,
        "total_tokens": null,
        "proxy_lines": null,
        "proxy_bytes": null,
        "note": null
      },
      "baseline": null,
      "evidence_refs": []
    },
    "elapsed": {
      "verdict": "not_evaluated",
      "reason": "not_comparable",
      "signal": {
        "key": "elapsed",
        "direction": "reduce"
      },
      "measurement": {
        "source": "caller_declared_ms",
        "ms": 2475881,
        "note": "stage start 2026-12-04T14:05:00Z to wrap-up (shared review-stage wall clock; segment method work only)"
      },
      "baseline": {
        "run_id": "r20261129T183000Z-116b-review",
        "source": "unavailable",
        "value": null
      },
      "evidence_refs": []
    },
    "artifact_correctness": {
      "verdict": "regressed",
      "reason": null,
      "signal": {
        "key": "artifact_correctness",
        "direction": "improve"
      },
      "declared_checks": 5,
      "collected": 81,
      "failed_set_diff": {
        "status": "non_empty",
        "added": [
          "tests/contract/test_script_interface_contract.py::test_t078_no_command_gate_or_second_checker_was_added",
          "tests/contract/test_script_interface_contract.py::test_t078_the_new_executable_artifacts_are_exactly_what_c32_names",
          "tests/contract/test_settlement_preservation.py::test_test_budget_keeps_one_baseline_and_at_most_one_closure_slot"
        ],
        "added_count": 3,
        "truncated": false
      },
      "green_evidence": {
        "status": "complete",
        "uncovered": []
      },
      "evidence_refs": [
        ".specify/specs/121-stateful-skills/test-evidence/review-targeted-failed.txt",
        ".specify/specs/121-stateful-skills/baseline-failed.txt",
        ".specify/specs/121-stateful-skills/notes/red-first-evidence.md"
      ]
    },
    "satisfaction": {
      "verdict": "not_evaluated",
      "reason": "pending_next_turn",
      "user_turn_class": "no_user_input",
      "unresolved_red": {
        "present": "false",
        "source": "none"
      },
      "adjacent": false,
      "signal": {
        "key": "satisfaction",
        "direction": "improve"
      }
    }
  },
  "provenance": {
    "engine": "scripts/python/run-determination.py",
    "declared_by_caller": [
      "complexity",
      "user_turn_class",
      "unresolved_red",
      "qualification",
      "elapsed_ms",
      "names_current",
      "names_baseline",
      "declared_check",
      "green_check",
      "red_first_refs",
      "collected",
      "feature"
    ],
    "lanes_read": {
      "session": "available",
      "user_input": "in_context",
      "evidence": "unavailable"
    },
    "evidence_digests": [],
    "honesty_boundary": [
      "the unresolved-red state is declared by the caller, never derived (§ 5.4)",
      "a wrap-up that never called determine leaves no trace: absence of a record is not evidence of a clean run (§ 4)"
    ],
    "red_state_input": "caller-declaration"
  },
  "change_point": {
    "id": "cp-r20261204T042000Z-121a-review",
    "clean": false,
    "findings": [
      {
        "axis": "token_consumption",
        "verdict": "not_evaluated",
        "reason": "source_unavailable",
        "observation": "token_consumption not_evaluated via source=unavailable: current=None baseline=None reason=source_unavailable",
        "signal": {
          "key": "token_consumption",
          "direction": "reduce"
        },
        "evidence_refs": [],
        "status": "observed"
      },
      {
        "axis": "elapsed",
        "verdict": "not_evaluated",
        "reason": "not_comparable",
        "observation": "elapsed not_evaluated via source=caller_declared_ms: current=2475881 baseline=None reason=not_comparable",
        "signal": {
          "key": "elapsed",
          "direction": "reduce"
        },
        "evidence_refs": [],
        "status": "observed"
      },
      {
        "axis": "artifact_correctness",
        "verdict": "regressed",
        "reason": null,
        "observation": "artifact_correctness regressed: failed-set diff non_empty added=3, green evidence complete uncovered=0 declared_checks=5 collected=81",
        "signal": {
          "key": "artifact_correctness",
          "direction": "improve"
        },
        "evidence_refs": [
          ".specify/specs/121-stateful-skills/test-evidence/review-targeted-failed.txt",
          ".specify/specs/121-stateful-skills/baseline-failed.txt",
          ".specify/specs/121-stateful-skills/notes/red-first-evidence.md"
        ],
        "status": "observed"
      },
      {
        "axis": "satisfaction",
        "verdict": "not_evaluated",
        "reason": "pending_next_turn",
        "observation": "satisfaction not_evaluated: user_turn_class=no_user_input unresolved_red=false adjacent=False reason=pending_next_turn",
        "signal": {
          "key": "satisfaction",
          "direction": "improve"
        },
        "evidence_refs": [],
        "status": "observed"
      }
    ]
  },
  "passive_trigger": {
    "trigger_feedback": true,
    "composes_with_should_prompt": true,
    "out_of_scope": [
      {
        "observation": "token_consumption not_evaluated via source=unavailable: current=None baseline=None reason=source_unavailable",
        "parked_via": "none",
        "ref": null
      },
      {
        "observation": "elapsed not_evaluated via source=caller_declared_ms: current=2475881 baseline=None reason=not_comparable",
        "parked_via": "none",
        "ref": null
      },
      {
        "observation": "satisfaction not_evaluated: user_turn_class=no_user_input unresolved_red=false adjacent=False reason=pending_next_turn",
        "parked_via": "none",
        "ref": null
      }
    ]
  }
}
```
