# Verification Log — fixture two-blocks-missing-key

## Red-run record — tests/fixtures/red-run-evidence/two-blocks-missing-key/test_sample.py::test_a
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/fixtures/red-run-evidence/two-blocks-missing-key/test_sample.py -q
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/fixtures/red-run-evidence/two-blocks-missing-key/test_sample.py::test_a
red_run_evidence_path=tests/fixtures/red-run-evidence/two-blocks-missing-key/capture-a.txt

## Red-run record — tests/fixtures/red-run-evidence/two-blocks-missing-key/test_sample.py::test_b
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/fixtures/red-run-evidence/two-blocks-missing-key/test_sample.py -q -k test_b
red_run_exit_code=1
red_run_failing_count=1
red_run_evidence_path=tests/fixtures/red-run-evidence/two-blocks-missing-key/capture-b.txt
