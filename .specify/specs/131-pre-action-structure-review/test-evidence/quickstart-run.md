# Quickstart rehearsal — 131-pre-action-structure-review (T031)
date: 2026-12-18
head=5ea3541fe91756463aa899890766bbd4d5a93971
implement_entry_baseline=c2e22442c1e101251231015d59c2580d1536c52e

## S-2 E-1 — scenario suite through the sole test entry
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_structure_review_scenarios.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/131-pre-action-structure-review
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [24 items]

........................                                                 [100%]
=============================== warnings summary ===============================
../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:24: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_binary_stream as get_binary_stream

../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:25: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_text_stream as get_text_stream

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================= 24 passed, 384 warnings in 6.65s =======================
exit_code=0

## S-3 E-2 — machine face JSON judgement
$ python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --repo . --json
{
  "class": "decomposable",
  "class_evidence": "two independent artifacts with disjoint write domains and distinct verifiers",
  "concurrency": {
    "effective": "2",
    "effective_reason": "concurrent",
    "requested": "2"
  },
  "decision": "pass",
  "degree": {
    "rationale": 2,
    "refusals": 0
  },
  "findings": [],
  "graph_digest": {
    "match": true,
    "recomputed": "5011f1b8b874df850d049a27bcd7ef0499813f42e76e72a053fa41638060e3c1",
    "recorded": "5011f1b8b874df850d049a27bcd7ef0499813f42e76e72a053fa41638060e3c1"
  },
  "reason": null,
  "record": "tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml",
  "units": 2
}
exit_code=0

## S-3 E-3 — human face + determinism
$ python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --repo .
record: tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml
decision: pass
reason: null
class: decomposable
class_evidence: two independent artifacts with disjoint write domains and distinct verifiers
units: 2
graph_digest: 5011f1b8b874df850d049a27bcd7ef0499813f42e76e72a053fa41638060e3c1
graph_digest_recomputed: 5011f1b8b874df850d049a27bcd7ef0499813f42e76e72a053fa41638060e3c1
graph_digest_match: true
requested: 2
effective: 2
effective_reason: concurrent
degree_rationale: 2
refusals: 0
findings: 0
exit_code=0
$ <same E-3 command run 2> sha256 comparison
two invocations byte-identical: yes
sha256=faeb54a26fe612b35a3582deabb3ec2b387fe2cd6c23ea5362e78babba2787b6

## S-3 E-4 — input error: missing-block record
$ python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/missing-block.reading.yaml --repo . --json
error: structure block path missing at: structure
{
  "class": null,
  "class_evidence": null,
  "concurrency": {
    "effective": null,
    "effective_reason": null,
    "requested": null
  },
  "decision": "input-error",
  "degree": {
    "rationale": 0,
    "refusals": 0
  },
  "findings": [
    {
      "code": "input-error",
      "detail": "structure block path missing at: structure"
    }
  ],
  "graph_digest": null,
  "reason": "block-missing",
  "record": "tests/fixtures/structure-review/records/missing-block.reading.yaml",
  "units": 0
}
exit_code=2

## S-3 E-5 — CLI contract answers
$ python3 scripts/python/structure-review-check.py --version
structure-review-check.py 0.0.22
exit_code=0
$ python3 scripts/python/structure-review-check.py --help
usage: structure-review-check.py [-h] [--version] --record RECORD
                                 [--repo REPO] [--json]

Read-only deterministic judgement of the structure block inside one concurrency reading record.

options:
  -h, --help       show this help message and exit
  --version        print the script name and the framework version, then exit
  --record RECORD  the reading record to judge
  --repo REPO      repository root whose declaration layer is read (default:
                   resolved from this script's own location)
  --json           render the machine face; the default is the human face

side-effects: none; reads the record and the declared facts; writes nothing (stdout and stderr only)
exit-codes: 0 judgement passed; 1 a documented check failed; 2 an input error
exit_code=0
$ python3 scripts/python/structure-review-check.py --bogus
error: unrecognized option: --bogus
exit_code=2

## S-3 E-6 — existing reading judgement zero awareness
$ python3 scripts/python/concurrency-check.py reading --repo . --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --json-out .specify/.tmp/reading-out.json
reading: decision=fail findings=1 -> .specify/.tmp/reading-out.json
exit_code=1
json_out_exists_after_run=yes
json_out_decision=fail findings=1
teardown: removed .specify/.tmp/reading-out.json -> exists=no

## S-4 E-7 — mirror zero drift
$ python3 .specify/scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (142 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (142 files, byte-identical)
exit_code=0

## S-4 E-8 — integration owners byte-identical vs implement-entry baseline
$ git diff --exit-code c2e22442c1e101251231015d59c2580d1536c52e -- shared/definitions/subagent-definitions.md shared/declarations/facts/concurrency-class.yaml shared/declarations/facts/serial-reason.yaml shared/declarations/facts/effective-concurrency.yaml shared/declarations/facts/concurrency-slot-and-reserve.yaml shared/declarations/facts/concurrency-contract.yaml shared/guidelines/task-complexity-rubric.md shared/guidelines/confirmation-gates.md shared/definitions/flow-class-definitions.md
exit_code=0

## S-4 E-9 — change-set containment
$ git diff --name-only c2e22442c1e101251231015d59c2580d1536c52e..HEAD
.specify/scripts/python/structure-review-check.py
.specify/shared/declarations/contract.yaml
.specify/shared/declarations/facts/pre-action-structure-review.yaml
.specify/shared/definitions/pre-action-structure-review-definitions.md
.specify/specs/131-pre-action-structure-review/baseline-failed.txt
.specify/specs/131-pre-action-structure-review/tasks.md
.specify/specs/131-pre-action-structure-review/test-evidence/e2-baseline-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/foundational-collect-only.txt
.specify/specs/131-pre-action-structure-review/test-evidence/implement.jsonl
.specify/specs/131-pre-action-structure-review/test-evidence/mirror-parity-final.txt
.specify/specs/131-pre-action-structure-review/test-evidence/pkg2-support-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/pre-change-measurements.md
.specify/specs/131-pre-action-structure-review/test-evidence/red-first-2026-12-18.txt
.specify/specs/131-pre-action-structure-review/test-evidence/red-first-evidence.md
.specify/specs/131-pre-action-structure-review/test-evidence/scope-closure.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us1-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us2-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us3-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us4-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us5-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us6-boundary-guard-run.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us6-flip-mutation.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us6-mieb-instructions.txt
.specify/specs/131-pre-action-structure-review/test-evidence/us6-mirror-write.txt
.specify/specs/131-pre-action-structure-review/test-evidence/verbatim-check-implement.txt
.specify/specs/131-pre-action-structure-review/verification.md
scripts/python/structure-review-check.py
shared/declarations/contract.yaml
shared/declarations/facts/pre-action-structure-review.yaml
shared/definitions/pre-action-structure-review-definitions.md
tests/contract/test_declaration_facts.py
tests/contract/test_structure_review_declarations.py
tests/contract/test_structure_review_judgement.py
tests/contract/test_structure_review_owner.py
tests/contract/test_structure_review_readonly.py
tests/contract/test_structure_review_scenarios.py
tests/fixtures/structure-review/mutations/facts-ceiling-below-two.yaml
tests/fixtures/structure-review/mutations/facts-ceiling-non-integer.yaml
tests/fixtures/structure-review/mutations/facts-ceiling-two.yaml
tests/fixtures/structure-review/mutations/facts-margin-half.yaml
tests/fixtures/structure-review/mutations/facts-margin-out-of-domain.yaml
tests/fixtures/structure-review/records/block-unreadable.reading.yaml
tests/fixtures/structure-review/records/class-evidence-missing.reading.yaml
tests/fixtures/structure-review/records/class-shape-contradiction.reading.yaml
tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml
tests/fixtures/structure-review/records/degraded-not-evaluated.reading.yaml
tests/fixtures/structure-review/records/digest-mismatch.reading.yaml
tests/fixtures/structure-review/records/duplicate-unit-id.reading.yaml
tests/fixtures/structure-review/records/edge-consumption-mismatch.reading.yaml
tests/fixtures/structure-review/records/forward-edge.reading.yaml
tests/fixtures/structure-review/records/missing-block.reading.yaml
tests/fixtures/structure-review/records/must-not-decompose-single-unit.reading.yaml
tests/fixtures/structure-review/records/must-not-decompose-wrong-code.reading.yaml
tests/fixtures/structure-review/records/rebaseline-supersession.reading.yaml
tests/fixtures/structure-review/records/refusal-missing-evidence.reading.yaml
tests/fixtures/structure-review/records/top-level-unit-divergence.reading.yaml
tests/fixtures/structure-review/records/unexpected-field.reading.yaml
tests/fixtures/structure-review/records/zero-unit-trivial.reading.yaml
tests/fixtures/structure-review/scenarios/atomic-acceptance/atomic-acceptance.reading.yaml
tests/fixtures/structure-review/scenarios/atomic-acceptance/expected.json
tests/fixtures/structure-review/scenarios/bot-request/bot-request.reading.yaml
tests/fixtures/structure-review/scenarios/bot-request/expected.json
tests/fixtures/structure-review/scenarios/degraded-facts/degraded-facts.reading.yaml
tests/fixtures/structure-review/scenarios/degraded-facts/expected.json
tests/fixtures/structure-review/scenarios/fixed-order/expected.json
tests/fixtures/structure-review/scenarios/fixed-order/fixed-order.reading.yaml
tests/fixtures/structure-review/scenarios/missing-block/expected.json
tests/fixtures/structure-review/scenarios/missing-block/missing-block.reading.yaml
tests/fixtures/structure-review/scenarios/multi-artifact/expected.json
tests/fixtures/structure-review/scenarios/multi-artifact/multi-artifact.reading.yaml
tests/fixtures/structure-review/scenarios/no-carrier/expected.json
tests/fixtures/structure-review/scenarios/no-carrier/no-carrier.reading.yaml
tests/fixtures/structure-review/scenarios/over-split/ceiling-two.expected.json
tests/fixtures/structure-review/scenarios/over-split/ceiling-two.reading.yaml
tests/fixtures/structure-review/scenarios/over-split/expected.json
tests/fixtures/structure-review/scenarios/over-split/over-split.reading.yaml
tests/fixtures/structure-review/scenarios/over-split/reordered.expected.json
tests/fixtures/structure-review/scenarios/over-split/reordered.reading.yaml
tests/fixtures/structure-review/scenarios/reentry/expected.json
tests/fixtures/structure-review/scenarios/reentry/reentry.reading.yaml
tests/fixtures/structure-review/scenarios/single-writer/expected.json
tests/fixtures/structure-review/scenarios/single-writer/single-writer.reading.yaml
tests/fixtures/structure-review/scenarios/typo-fix/expected.json
tests/fixtures/structure-review/scenarios/typo-fix/typo-fix.reading.yaml
exit_code=0
change_set_count=84

## teardown
all .specify/.tmp scratch files created by this rehearsal removed: reading-out.json, e3a.out, e3b.out
git status --porcelain (excluding this evidence file before commit):

## S-3 E-6 reconciliation (real reading recorded above)
The exact E-6 command above exits 1 with decision=fail and one finding effective-mismatch
(the record declares top-level effective=2 but carries no top-level interval units; the
structure block lives under evidence.structure). The additive structure block is inert to
the existing reading judge — C-19's zero-awareness invariant is proven by the paired
with/without-block guard below (both decision=pass, findings=[]).
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_readonly.py -k "concurrency_check_reading_verdict_unchanged or actions_stays_five"
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_structure_review_readonly.py -k concurrency_check_reading_verdict_unchanged or actions_stays_five
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/131-pre-action-structure-review
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [1 item]

.                                                                        [100%]
=============================== warnings summary ===============================
../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:24: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_binary_stream as get_binary_stream

../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:25: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_text_stream as get_text_stream

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================= 1 passed, 384 warnings in 6.62s ========================
exit_code=0
