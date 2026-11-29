# Data Model — Driver Stability Hardening

| ID | Entity | Fields (semantics) | Owner surface |
|----|--------|--------------------|---------------|
| E-1 | Integration re-measure record | command, baseline_names_path, final_names_path, new_failures[], verdict(zero-new|blocked), at | integration record + U6 report |
| E-2 | Stage gate reading | stage, status_carriers{registry,detail}, consistent(bool), review_base, review_head | U4 reading in state spine |
| E-3 | Runtime root | path (`.specify/.tmp/sdd-loop/`), backups[], disposal(pointer) | dispatch-recipes |
| E-4 | Attribution envelope | line, run, stage, event | stage-runner.sh lines |
| E-5 | Host fallback reading | requested, effective, effective_reason, monitor_kind(host|once) | state spine |

## Invariants

- **I-1**: E-1's `at` MUST precede the status-flip commit for the line.
- **I-2**: E-1 with `verdict=blocked` implies no status flip and a named block reason.
- **I-3**: E-2's two carriers MUST be equal for U4 to pass; missing carrier = incomplete.
- **I-4**: E-2's review base/head MUST equal the implement record's closure fields when present.
- **I-5**: E-3 paths are always under the ignored root; no runtime path appears in `git status`.
- **I-6**: E-4's `run` is optional; absence never changes watcher verdicts.
- **I-7**: E-5 is recorded once per watch fallback; `effective_reason` is a closed token from the serial-reason vocabulary or `host-tool-timeout`.
- **I-8**: No entity introduces a new store; all fields live in existing records (integration record, state spine, envelope lines).
- **I-9**: E-1/E-2/E-5 are read-only projections for the report; they authorize no mutation beyond the named block/flip decisions.
- **I-10**: All entities are append-only or per-run files; no shared aggregate file is rewritten.
