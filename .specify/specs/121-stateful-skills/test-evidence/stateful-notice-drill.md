# T026 runtime drill (quickstart S-9) @ 2026-12-04T12:52:09Z
# S-9 four-quadrant state-sync notice drill (T026)

- owner predicate: `shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End (conjuncts (a) attribute + (b) executed write point)
- literal (STR-002): `STATE-SYNC: 当前技能有状态修改，需要进行同步`
- fixtures: `tests/fixtures/stateful-skills/`

| # | Quadrant | Fixture | Executed sections | Attribute | Declared write points | Carrier form(s) | Observed notice lines |
|---|----------|---------|-------------------|-----------|-----------------------|-----------------|-----------------------|
| 1 | stateful × hit | `tests/fixtures/stateful-skills/stateful-skill/SKILL.md` | Prepare, Record Attempt, Report | true | `learned-knowledge` → § Record Attempt | standalone in-body block (reverse runtime-mode gate); template-style ## Feedback pointer chain (uncompiled project mode) | 1 (OK) |

  agent-context observation (quadrant 1): `STATE-SYNC: 当前技能有状态修改，需要进行同步` × 1
| 2 | stateful × miss | `tests/fixtures/stateful-skills/stateful-skill/SKILL.md` | Prepare, Fallback (miss path), Report | true | `learned-knowledge` → § Record Attempt | standalone in-body block (reverse runtime-mode gate); template-style ## Feedback pointer chain (uncompiled project mode) | 0 (OK) |
| 3 | stateless × state-like write | `tests/fixtures/stateful-skills/stateless-skill/SKILL.md` | Prepare, State-like write path | absent | — | none required (stateless: no notice obligation; plain ## Feedback only) | 0 (OK) |
| 4 | stateless × no-write | `tests/fixtures/stateful-skills/stateless-skill/SKILL.md` | Prepare, No-write path | absent | — | none required (stateless: no notice obligation; plain ## Feedback only) | 0 (OK) |

## Project-mode compiled carrier (independent of the fixtures)

- `skills/external/create-skills/SKILL.md` § Wrap-up renders: `7. State Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"`
- form check: pure pointer (owner path + section anchor), zero literal, zero trigger detail — OK

## Verdict

PASS — exactly one notice line in the stateful × hit quadrant; zero lines in the other three; the compiled carrier is a pure pointer.
drill_rc=0

## static re-checks
# test runner: /usr/local/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_stateful_skill_notice.py tests/contract/test_feedback_step_reference_form.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /home/agent/tmp/spec-kit/121-stateful-skills
configfile: pyproject.toml
plugins: anyio-4.13.0, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [291 items]

........................................................................ [ 24%]
........................................................................ [ 49%]
........................................................................ [ 74%]
........................................................................ [ 98%]
...                                                                      [100%]
============================= 291 passed in 6.44s ==============================
recheck_rc=0
Handler binding valid: 13 handlers, 60 bindings
handlers_rc=0
