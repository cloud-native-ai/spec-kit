# Degraded fixtures — MIEB activation

Sixteen fixture trees instantiating the closed `not_evaluated` reasons of the
MIEB assessment engine (`reason` in the facts entry's `not_evaluated_reasons`).

| Tree | Defect | Expected reason |
|------|--------|-----------------|
| `facts-missing` | `repo/` carries no declaration layer (`shared/declarations` absent) | `facts-missing` |
| `facts-unreadable` | `repo/shared/declarations/facts/mieb-activation.yaml` is a directory, so reading the entry raises an I/O error | `facts-unreadable` |
| `facts-incomplete` | entry omits the required `statement` key | `facts-incomplete` |
| `facts-invalid-unknown-member` | entry's `degree.metric` holds an unknown identifier (`unknown-metric`) | `facts-invalid` |
| `facts-invalid-non-integer` | entry's `degree.bounded_max_at` is not an integer (`three`) | `facts-invalid` |
| `facts-invalid-threshold-range` | entry's `degree.bounded_max_at` is below 2 (`1`) | `facts-invalid` |
| `facts-invalid-cap-range` | entry's `small_step.per_run_cap` is below 1 (`0`) | `facts-invalid` |
| `user-missing` | no `user.json` besides `agent.json` and `candidates.json` | `user-projection-missing` |
| `user-unreadable` | `user.json` is malformed JSON | `user-projection-unreadable` |
| `user-incomplete` | `user.json` has `items` of the wrong type | `user-projection-incomplete` |
| `agent-missing` | no `agent.json` besides `user.json` and `candidates.json` | `agent-projection-missing` |
| `agent-unreadable` | `agent.json` is malformed JSON | `agent-projection-unreadable` |
| `agent-incomplete` | `agent.json` omits the required `items` key | `agent-projection-incomplete` |
| `candidate-missing` | no `candidates.json` besides `user.json` and `agent.json` | `candidate-input-missing` |
| `candidate-unreadable` | `candidates.json` is malformed JSON | `candidate-input-unreadable` |
| `candidate-incomplete` | `candidates.json` candidate omits the required `bearing` field | `candidate-input-incomplete` |

Usage: for a `facts-*` tree pass `--repo tests/fixtures/mieb/degraded/<tree>/repo`; for the other trees pass
`--repo tests/fixtures/mieb/layer` (the valid declaration layer) with the tree's input files. Every degraded
reading carries `evaluation_state: not_evaluated`, `verdict: null`, `degree: null`, empty `grounding_evidence`
and `candidates`, empty `disclosure.applied_deltas`, `disclosure.no_over_delivery: null`, and exits 2.
