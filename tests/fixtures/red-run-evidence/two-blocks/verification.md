# Verification Log — fixture two-blocks

## Red-run record — tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_a
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/fixtures/red-run-evidence/two-blocks/test_sample.py -q -k test_a
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_a
red_run_evidence_path=tests/fixtures/red-run-evidence/two-blocks/capture-a.txt

## Red-run record — tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_b, tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_c
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/fixtures/red-run-evidence/two-blocks/test_sample.py -q -k test_b
red_run_exit_code=1
red_run_failing_count=2
red_run_failing_names=tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_b, tests/fixtures/red-run-evidence/two-blocks/test_sample.py::test_c
red_run_evidence_path=tests/fixtures/red-run-evidence/two-blocks/capture-b.txt
