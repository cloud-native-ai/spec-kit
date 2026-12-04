---
id: "20261204T031602Z-run-determination-skill-review-sdd-process-r20261202t111000z"
scope: "session"
source: "skill:review-sdd-process"
feature: "120-pinning-methodology"
tags: ["run-determination", "r20261202t111000z-120a-repair8"]
title: "run-determination skill:review-sdd-process r20261202T111000Z-120a-repair8"
created: "2026-12-04T03:16:02Z"
summary: "skill:review-sdd-process run=r20261202T111000Z-120a-repair8 token=not_evaluated elapsed=regressed artifact=not_evaluated satisfaction=not_evaluated"
---

skill:review-sdd-process run=r20261202T111000Z-120a-repair8 token=not_evaluated elapsed=regressed artifact=not_evaluated satisfaction=not_evaluated

```json
{
  "kind": "speckit.run-determination",
  "schema_version": 1,
  "unit_id": "skill:review-sdd-process",
  "unit_type": "skill",
  "run_id": "r20261202T111000Z-120a-repair8",
  "feature": "120-pinning-methodology",
  "feature_id": "120",
  "determined_at": "2026-12-04T03:16:02Z",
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
      "verdict": "regressed",
      "reason": null,
      "signal": {
        "key": "elapsed",
        "direction": "reduce"
      },
      "measurement": {
        "source": "caller_declared_ms",
        "ms": 660000,
        "note": "measured from the review driver-verification spine mark 2026-12-04T03:06Z to this wrap-up (same-host clock; includes the dispatch gap)"
      },
      "baseline": {
        "run_id": "r20261202T111000Z-120a-review",
        "source": "caller_declared_ms",
        "value": 623000
      },
      "evidence_refs": []
    },
    "artifact_correctness": {
      "verdict": "not_evaluated",
      "reason": "green_unproven",
      "signal": {
        "key": "artifact_correctness",
        "direction": "improve"
      },
      "declared_checks": 2,
      "collected": 1828,
      "failed_set_diff": {
        "status": "empty",
        "added": [],
        "added_count": 0,
        "truncated": false
      },
      "green_evidence": {
        "status": "absent",
        "uncovered": [
          "closure-acceptance-check.py --spec-dir .specify/specs/120-pinning-methodology --repo . --feature-detail .specify/features/120-pinning-methodology.md --feature-registry .specify/features.md -> verdict accept (exit 0)",
          "validate-tasks.py .specify/specs/120-pinning-methodology/tasks.md -> exit 0 (0 error / 3 pre-adjudicated WARN)"
        ]
      },
      "evidence_refs": [
        ".specify/specs/120-pinning-methodology/test-evidence/repair8-current-failed.txt",
        ".specify/specs/120-pinning-methodology/baseline-failed.txt",
        ".specify/specs/120-pinning-methodology/test-evidence/closure-acceptance.txt"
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
    "id": "cp-r20261202T111000Z-120a-repair8",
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
        "verdict": "regressed",
        "reason": null,
        "observation": "elapsed regressed via source=caller_declared_ms: current=660000 baseline=623000",
        "signal": {
          "key": "elapsed",
          "direction": "reduce"
        },
        "evidence_refs": [],
        "status": "observed"
      },
      {
        "axis": "artifact_correctness",
        "verdict": "not_evaluated",
        "reason": "green_unproven",
        "observation": "artifact_correctness not_evaluated: failed-set diff empty added=0, green evidence absent uncovered=2 declared_checks=2 collected=1828 reason=green_unproven",
        "signal": {
          "key": "artifact_correctness",
          "direction": "improve"
        },
        "evidence_refs": [
          ".specify/specs/120-pinning-methodology/test-evidence/repair8-current-failed.txt",
          ".specify/specs/120-pinning-methodology/baseline-failed.txt",
          ".specify/specs/120-pinning-methodology/test-evidence/closure-acceptance.txt"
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
    "trigger_feedback": false,
    "composes_with_should_prompt": true,
    "out_of_scope": [
      {
        "observation": "token_consumption not_evaluated via source=unavailable: current=None baseline=None reason=source_unavailable",
        "parked_via": "none",
        "ref": null
      },
      {
        "observation": "artifact_correctness not_evaluated: failed-set diff empty added=0, green evidence absent uncovered=2 declared_checks=2 collected=1828 reason=green_unproven",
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
