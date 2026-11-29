# Pre-change readings — Feature 114 (2026-11-29)

| # | Reading | Command / path | Result |
|---|---------|----------------|--------|
| 1 | runner pid/status lines lack `run=` | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` (pid/heartbeat/status atomic_write) | confirmed absent before change |
| 2 | watcher requires line+run for ownership | `scripts/watch-target.sh` `classify_pair` (line 395-410) | requires both; missing run → unattributed |
| 3 | runtime ignore covers `.tmp/` | `.specify/.gitignore:30`, `templates/gitignore-specify-template:30` | covered; no backup-specific rule needed |
| 4 | review base fails closed | `skills/internal/code-review/scripts/git-delta-review.sh base --spec` | exit 2 when no record resolves |
| 5 | full-suite instability background | 2026-11-28 three runs (113 spec evidence) | 229/236/220 failed names; name-level comparison required |

Premise drift: none (all readings taken on this branch's base commit `f06b23ac4`).
