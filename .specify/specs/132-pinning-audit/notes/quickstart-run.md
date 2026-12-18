# Quickstart run — 132-pinning-audit (T045)

Date: 2026-12-18 (UTC) · Worktree: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit` · Branch: `132-pinning-audit` · HEAD at run: `ca2b99ac7`

Scenarios executed: S-2 (read-only baseline commands), S-3a / S-3b / S-3c (audit-entry fixture runs through the engine guard module), S-4 (wiring and distribution checks). S-1 is a command-free authoring walkthrough (no execution); S-5 plan-stage gate readings are recorded in `test-evidence/plan-gates.txt` and not re-executed here.

## S-2 — read-only baseline commands

```bash
$ python3 scripts/python/sync-mirrors.py --check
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
ok    shared/ == .specify/shared/ (144 files, byte-identical)
rc=0
```

Reading: rc 0; six mirror pairs byte-identical (templates 23 / skills-external 540 / skills-internal 163 / agents 20 / scripts 142 / shared 144) and six projection checks ok — no drift after the implement edits.

```bash
$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
```

```bash
$ python3 .specify/scripts/python/validate-requirements.py .specify/specs/132-pinning-audit/requirements.md
file: .specify/specs/132-pinning-audit/requirements.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 369 lines, 30 definition rows, 8 shared strings
0 error(s), 0 warning(s)
rc=0
```

```bash
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:132-pinning-audit"
unit_id: spec:132-pinning-audit
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
rc=0
```

## S-3a — clean tree / defect tree (JSON keys, text sections, determinism, four-state exit)

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py::test_c14_json_top_level_keys_and_item_shapes tests/contract/test_pin_audit_engine.py::test_c14_text_sections_absence_statement_and_non_observable_list tests/contract/test_pin_audit_engine.py::test_c15_sorting_repo_relative_paths_and_two_runs_byte_identical tests/contract/test_pin_audit_engine.py::test_c16_exit_codes_closed_four_states
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_pin_audit_engine.py::test_c14_json_top_level_keys_and_item_shapes tests/contract/test_pin_audit_engine.py::test_c14_text_sections_absence_statement_and_non_observable_list tests/contract/test_pin_audit_engine.py::test_c15_sorting_repo_relative_paths_and_two_runs_byte_identical tests/contract/test_pin_audit_engine.py::test_c16_exit_codes_closed_four_states
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [4 items]

....                                                                     [100%]
============================== 4 passed in 7.00s ===============================
rc=0
```

Reading: 4/4 passed — JSON top-level key set and item shapes, text sections with the absence statement and five `not_observable` rows, `(path, line, label)` sorting with two-run byte identity, and the closed four-state exit code set (0/1/2/3).

## S-3b — unreadable carrier and absence semantics

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py::test_c03_unreadable_carrier_is_unreadable_carrier_line_one_exit_three tests/contract/test_pin_audit_engine.py::test_c16_exit_three_takes_precedence_over_exit_one tests/contract/test_pin_audit_engine.py::test_c19_empty_unpinned_workspace_zero_declarations_exit_zero
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_pin_audit_engine.py::test_c03_unreadable_carrier_is_unreadable_carrier_line_one_exit_three tests/contract/test_pin_audit_engine.py::test_c16_exit_three_takes_precedence_over_exit_one tests/contract/test_pin_audit_engine.py::test_c19_empty_unpinned_workspace_zero_declarations_exit_zero
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [3 items]

...                                                                      [100%]
============================== 3 passed in 6.35s ===============================
rc=0
```

Reading: 3/3 passed — unreadable carrier emits `unreadable-carrier` at line 1 with exit 3, exit 3 takes precedence over exit 1, and an empty unpinned workspace reads `declarations: 0` / `findings: 0` exit 0.

## S-3c — undeclared options / missing or corrupt facts (input errors)

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py::test_c11_undeclared_options_refused_exit_two tests/contract/test_pin_audit_engine.py::test_c04_c20_missing_fact_exits_two_without_reading tests/contract/test_pin_audit_engine.py::test_c04_c20_corrupt_fact_exits_two
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_pin_audit_engine.py::test_c11_undeclared_options_refused_exit_two tests/contract/test_pin_audit_engine.py::test_c04_c20_missing_fact_exits_two_without_reading tests/contract/test_pin_audit_engine.py::test_c04_c20_corrupt_fact_exits_two
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [12 items]

............                                                             [100%]
============================== 12 passed in 7.80s ===============================
rc=0
```

Reading: 12/12 passed — undeclared options (including after bare `--`) refused with exit 2 before any read; missing / corrupt facts exit 2 with no reading output.

## S-4 — wiring and distribution checks

```bash
$ python3 .specify/scripts/python/declaration_reader.py --action get --fact pinning-scan-surface --repo .
{
  "body": {
    "consumers": [
      "scripts/python/pin-audit.py"
    ],
    "fact": "pinning-scan-surface",
    "former_carriers": [],
    "kind": "mapping",
    "note": "New in Feature 132; tests, dated records and generated mirrors are outside the surface by construction.",
    "statement": {
      "exclusions": [
        "machine-regenerated mirror copies of a scanned source",
        "test carriers and fixtures",
        "dated records under the spec directories"
      ],
      "families": [
        {
          "name": "skills",
          "runtime": ".specify/skills",
          "source": "skills"
        },
        {
          "name": "templates",
          "runtime": ".specify/templates",
          "source": "templates"
        },
        {
          "name": "shared",
          "runtime": ".specify/shared",
          "source": "shared"
        }
      ],
      "instruction_surface": ".specify/instructions.md",
      "non_observable": [
        "whether a text should have been pinned",
        "whether a pin improved runtime adherence",
        "the runtime adherence reading itself (owned by the prompt-adherence engine)",
        "whether a pin's reason is valid",
        "whether emphasis improved attention"
      ],
      "rule": "source-shadows-runtime"
    }
  },
  "path": "shared/declarations/facts/pinning-scan-surface.yaml",
  "stem": "pinning-scan-surface"
}
rc=0
```

Reading: rc 0; `statement.rule` is `source-shadows-runtime`, 3 families, `instruction_surface` `.specify/instructions.md`, 3 exclusions, 5 `non_observable` rows.

```bash
$ python3 scripts/python/sync-mirrors.py --check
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
ok    shared/ == .specify/shared/ (144 files, byte-identical)
rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
```

Per-tool copies carry the new bullets (counts per copy):

```text
.claude/commands/speckit.plan.md                 author=1 consumer=0 pin_audit=0
.claude/commands/speckit.implement.md            author=0 consumer=1 pin_audit=1
.github/prompts/speckit.plan.prompt.md           author=1 consumer=0 pin_audit=0
.github/prompts/speckit.implement.prompt.md      author=0 consumer=1 pin_audit=1
.qoder/commands/speckit.plan.md                  author=1 consumer=0 pin_audit=0
.qoder/commands/speckit.implement.md             author=0 consumer=1 pin_audit=1
.opencode/command/speckit.plan.md                author=1 consumer=0 pin_audit=0
.opencode/command/speckit.implement.md           author=0 consumer=1 pin_audit=1
```

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [19 items]

...................                                                      [100%]
=============================== warnings summary ===============================
tests/integration/test_pinning_audit_init.py::test_fresh_init_installs_pin_audit_products
tests/integration/test_pinning_audit_init.py::test_clean_unpinned_tree_audit_exits_zero_with_absence_semantics
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_binary_stream as get_binary_stream

tests/integration/test_pinning_audit_init.py::test_fresh_init_installs_pin_audit_products
tests/integration/test_pinning_audit_init.py::test_clean_unpinned_tree_audit_exits_zero_with_absence_semantics
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_text_stream as get_text_stream

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 19 passed, 4 warnings in 8.03s ========================
rc=0
```

Reading: 19/19 passed — wiring bullets anchored in both templates and present in all 8 per-tool copies, framework-map rows resolve, fresh-init renders the engine / four facts / updated owner doc, and a clean unpinned tree audits exit 0.

## Teardown

none — S-2/S-4 commands are read-only; S-3 fixture workspaces live in pytest `tmp_path` and are removed by pytest; no repository file outside `notes/quickstart-run.md` was written by this run.
