# Quickstart Run Record — 121-stateful-skills

**Stage**: implement | **Skeleton created**: 2026-12-04 (T001) | **Executed by**: T034 (`quickstart.md` S-1…S-10)

Each scenario records command, output, exit code and teardown reading. S-9 points at the drill record `test-evidence/stateful-notice-drill.md`; S-10 closes with `git status --porcelain` and permits only versioned fixture additions beyond the known external dirty entries.

## Scenario readings

Full transcript: `test-evidence/quickstart-transcript.txt` (command / output / exit per scenario).

| Scenario | Command | Output (summary) | Exit | At |
|----------|---------|------------------|------|----|
| S-1 | `python3 scripts/python/sync-mirrors.py --check` | six pairs byte-identical (138 shared files after the new owner page) | 0 | 2026-12-04T13:52Z |
| S-2 | `python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check` | `87 units, zero drift`; notice step renders after closeout on the 60 skill faces | 0 | 2026-12-04T13:52Z |
| S-3 | `probe-utils.py --action probes --validate` / `--action handlers --validate` | `11 classes, 131 internal + 0 external objects`; `13 handlers, 60 bindings`; `h-state-sync-notice` present | 0 / 0 | 2026-12-04T13:52Z |
| S-4 | attribute guard via the single entry | 15 passed (122-file scan unit, pair legs, illegal-value inverse samples, pointer legs) | 0 | 2026-12-04T13:52Z |
| S-5 | definition guard | 28 passed (all owner faces + three-role decision + mutation legs) | 0 | 2026-12-04T13:52Z |
| S-6 | notice guard | 18 passed (STR pins, registry rows, 60 faces, carriers, inverse samples) | 0 | 2026-12-04T13:52Z |
| S-7 | surfaces guard (`--serial`) | 16 passed (roster pointers, second-definition count, container audit) | 0 | 2026-12-04T13:52Z |
| S-8 | `regen-command-copies.py --check` + fresh-init guard | copies match; 4 passed (installed page + pointer wiring + inverse legs) | 0 / 0 | 2026-12-04T13:52Z |
| S-9 | drill record pointer | `test-evidence/stateful-notice-drill.md` — four quadrants, only stateful × hit emits one line | 0 | 2026-12-04T13:52Z |
| S-10 | `git status --porcelain` | only feature-121 artifacts + the two known external dirty entries (`.specify/trigger/index.json`, 081 smoke) and foreign 12x spec dirs; no new scratch dirs | 0 | 2026-12-04T13:52Z |

The S-10 reading also carries the versioned fixture additions `tests/fixtures/stateful-skills/` (explicitly permitted by quickstart S-10).
