# Verification Input — 120-pinning-methodology

**Stage**: implement · **Assembled**: 2026-12-04 · **Authority**: `verification.md` carries the machine-checked SC rows (this file is the assembly input; statuses mirror it).

deferred_tasks=

| SC | Path | Status | Command | Evidence |
|----|------|--------|---------|----------|
| SC-001 owner page single definition with mutation legs | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py -k "(not guidance and not pattern) or anti_pattern"` → 49 passed | `test-evidence/us1-green.txt`; mutation drill `test-evidence/sc001-sc002-mutation-drill.txt` (6 face mutations: red → exact reverse substitution → `git diff` empty → green) |
| SC-002 no second functional definition + inverse sample | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py -k "second_definition_scan or second-definition-scan"` → 2 passed | `test-evidence/sc002-scan.txt` (zero anchored duplicates; planted-duplicate inverse leg red, restored green) |
| SC-003 guidance + patterns usable | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py -k "guidance"` → 4 passed; `-k "pattern and not anti_pattern"` → 5 passed | `test-evidence/us2-green.txt`; `test-evidence/us3-green.txt`; `test-evidence/sc003-example-pointers.txt` (0 unresolved) |
| SC-004 distribution landed | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py -k "not containment and not second_evaluation"` → 76 passed; `bash scripts/bash/run-tests.sh tests/integration/test_pinning_fresh_init.py` → 2 passed | `test-evidence/us4-green.txt`; `test-evidence/us4-instructions.txt` (42/43, 1/1 headings); `test-evidence/us4-mirror-parity.txt` (8 cmp pairs + regen rc 0); `test-evidence/sc006-container-audit.txt` |
| SC-005 boundary mutual reference | supporting | pass | `bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py -k "boundary or disambiguation or glossary_senses or containment or second_evaluation"` → 14 passed; 109 suites → 77 passed, 0 failed names, zero new vs baseline | `test-evidence/us5-green.txt`; `test-evidence/us5-109-failed.txt` |
| SC-006 zero new machinery | supporting | pass | container audit: seven frozen lists, delta 0/0 on every list; `skill-shape.py` exit 0; section-count/propagation guards green | `test-evidence/sc006-container-audit.txt`; `test-evidence/us4-shape.txt`; `test-evidence/polish-existing-gates.txt` |
| SC-007 pointers resolvable | supporting | pass | resolver tests + dead-pointer inverse leg green: `-k "not containment and not second_evaluation"` → 76 passed | `test-evidence/us4-green.txt` (all-new-pointers resolution list: 0 unresolved); `test-evidence/sc003-example-pointers.txt` |
| SC-008 dogfooding self-proof | supporting | pass | four linked surfaces recorded; self-scan zero duplicates (see SC-002 command) | `test-evidence/sc008-dogfooding.txt`; `test-evidence/sc002-scan.txt` |

## Smoke (final path)

- smoke_command=`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q`
- smoke_exit_code=0
- smoke_evidence_path=`.specify/specs/120-pinning-methodology/test-evidence/smoke.txt` (81 passed)

## Red-first support

- GATE-5 blocks: `verification.md` § Red-run record — 2026-12-04T02:26:31Z (five-key owner schema; 73/81 red before any story implementation; capture `test-evidence/red-first-guard-run.txt`; labels `rf-owner-guards` / `rf-guidance-guards` / `rf-pattern-guards` / `rf-distribution-guards` / `rf-109-containment-guards` / `rf-fresh-init-guards` defined in `notes/red-first-evidence.md`).