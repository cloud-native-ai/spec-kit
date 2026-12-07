---
id: "20261207T103418Z-run-determination-speckit-review-r20261207t103418z-117-revie"
scope: "session"
source: "/speckit.review"
feature: "117-plan-fact-impact"
tags: ["run-determination", "r20261207t103418z-117-review"]
title: "run-determination /speckit.review r20261207T103418Z-117-review"
created: "2026-12-07T10:34:18Z"
summary: "/speckit.review run=r20261207T103418Z-117-review token=not_evaluated elapsed=regressed artifact=not_evaluated satisfaction=not_evaluated"
---

/speckit.review run=r20261207T103418Z-117-review token=not_evaluated elapsed=regressed artifact=not_evaluated satisfaction=not_evaluated

```json
{
  "kind": "speckit.run-determination",
  "schema_version": 1,
  "unit_id": "/speckit.review",
  "unit_type": "command",
  "run_id": "r20261207T103418Z-117-review",
  "feature": "117-plan-fact-impact",
  "feature_id": "117",
  "determined_at": "2026-12-07T10:34:18Z",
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
        "note": "four detector subagents + one validator + orchestrator reads; no exact tool-session JSONL available to this stage"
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
        "ms": 900000,
        "note": "review stage wall clock, driver-measured"
      },
      "baseline": {
        "run_id": "r20261129T180300Z-114a",
        "source": "caller_declared_ms",
        "value": 561878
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
      "declared_checks": 1,
      "collected": 19,
      "failed_set_diff": {
        "status": "empty",
        "added": [],
        "added_count": 0,
        "truncated": false
      },
      "green_evidence": {
        "status": "absent",
        "uncovered": [
          "review-stage smoke re-run"
        ]
      },
      "evidence_refs": [
        ".specify/specs/117-plan-fact-impact/test-evidence/review-touched-failed-names.txt",
        ".specify/specs/117-plan-fact-impact/baseline-failed.txt",
        ".specify/specs/117-plan-fact-impact/notes/red-first-evidence.md"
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
      "tool",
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
    "red_state_input": "caller-declaration",
    "session_store": {
      "tool": "qoder",
      "supported": true,
      "note": "Qoder CLI JSONL session store.",
      "session_store": "/home/agent/.qoder/projects/-storage-project-cloud-native-ai-spec-kit--specify--tmp-sdd-loop-worktrees-117-plan-fact-impact"
    }
  },
  "change_point": {
    "id": "cp-r20261207T103418Z-117-review",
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
        "observation": "elapsed regressed via source=caller_declared_ms: current=900000 baseline=561878",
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
        "observation": "artifact_correctness not_evaluated: failed-set diff empty added=0, green evidence absent uncovered=1 declared_checks=1 collected=19 reason=green_unproven",
        "signal": {
          "key": "artifact_correctness",
          "direction": "improve"
        },
        "evidence_refs": [
          ".specify/specs/117-plan-fact-impact/test-evidence/review-touched-failed-names.txt",
          ".specify/specs/117-plan-fact-impact/baseline-failed.txt",
          ".specify/specs/117-plan-fact-impact/notes/red-first-evidence.md"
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
        "observation": "artifact_correctness not_evaluated: failed-set diff empty added=0, green evidence absent uncovered=1 declared_checks=1 collected=19 reason=green_unproven",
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
