# Quickstart run — 127-deterministic-checklist-gate — T045 (PKG-4, Polish)
# date: 2026-12-16
# file: .specify/specs/127-deterministic-checklist-gate/quickstart.md (S-1 logical walkthrough; S-2 engine + guards; S-3 mirror/compile/copy baseline check; S-4 distribution check)
# sanctioned temp root: .specify/.tmp/127-pkg4-quickstart
# pre-write ignore check: python3 scripts/python/gitignore-gate.py check-ignore .specify/.tmp/127-pkg4-quickstart -> {"results":[{"path":".specify/.tmp/127-pkg4-quickstart","verdict":"ignored"}]} rc=0

## S-1 — checklist validation & overflow declaration logical walkthrough (no commands)

1. Generated a new checklist from templates/checklist-template.md preserving the header meta block with non-empty `**Readers**:` / `**Reading scenario**:` lines (fixture below; reader face pass recorded in template-reader-check.txt).
2. Structural validation (default mode) ran S-2 command 1: five checks chk-contiguous / traceability / forbidden-leading / file-line / soft-cap all `pass`, status `ok`, exit 0; `--json` payload shape recorded below (FR-018 payload path convention `test-evidence/checklist-validator-<stem>.json`).
3. Soft-cap adjudication: <= SOFT_CAP_ITEMS passes with no declaration; > cap requires `**Overflow**:` declaration in the header meta block; over-cap without declaration yields `soft-cap-overflow-undeclared` warning (soft-cap entry pass/count=1) — exercised by unit fixtures `test_soft_cap_*` in the 77-pass S-2 guard run below.
4. Mechanical lint ran S-2 command 2 (`--lint all`): findings carry rule-name labels; red fixture exits 1, green fixture exits 0 — exercised by unit lint fixtures and the red/green example pairs on the methodology owner page; on this spec's canonical requirements the lint run emitted rule-labelled findings (exit 1) as shown below.
5. Stage reading: checklist-stage boundary record exists (`test-evidence/boundary-record.txt`, T030): pre-analyze `--stage` roster stays requirements/plan/tasks; driver checklist U4 re-runs `validate-checklist.py ... --json` requiring exit 0 + status=ok.

## S-2 — new engine and guards (minimal checklist derived from template)

Fixture `.specify/.tmp/127-pkg4-quickstart/minimal-checklist.md`:

```markdown
# Requirements Quality Checklist: 127 Quickstart Fixture

**Purpose**: Minimal new checklist for quickstart S-2
**Created**: 2026-12-16
**Readers**: spec-kit maintainers
**Reading scenario**: quickstart S-2 validator run
**Feature (Requirement Scope)**: 127-deterministic-checklist-gate
**Requirements (What)**: .specify/specs/127-deterministic-checklist-gate/requirements.md
**Specifications (How, context only)**: -

## Requirements Coverage

- [ ] CHK001 Is the read-only deterministic engine defined at `scripts/python/validate-checklist.py:1` (FR-003)?
- [ ] CHK002 Does every requirement carry explicit verification criteria (FR-005)?
- [ ] CHK003 Are the three mechanical lint rules closed and named (FR-010)?
- [ ] CHK004 Is the scope of the template reader declarations traceable (FR-015)?
```

$ python3 scripts/python/validate-checklist.py .specify/.tmp/127-pkg4-quickstart/minimal-checklist.md --requirements .specify/specs/127-deterministic-checklist-gate/requirements.md --json
{
  "file": ".specify/.tmp/127-pkg4-quickstart/minimal-checklist.md",
  "status": "ok",
  "checks": [
    {
      "label": "chk-contiguous",
      "status": "pass",
      "count": 0
    },
    {
      "label": "traceability",
      "status": "pass",
      "count": 0
    },
    {
      "label": "forbidden-leading",
      "status": "pass",
      "count": 0
    },
    {
      "label": "file-line",
      "status": "pass",
      "count": 0
    },
    {
      "label": "soft-cap",
      "status": "pass",
      "count": 0
    }
  ],
  "errors": 0,
  "warnings": 0,
  "findings": [],
  "scanned": {
    "lines": 16,
    "items": 4,
    "traceable": 4,
    "traceability_ratio": 1.0
  }
}

rc=0

$ python3 scripts/python/validate-checklist.py .specify/.tmp/127-pkg4-quickstart/minimal-checklist.md --requirements .specify/specs/127-deterministic-checklist-gate/requirements.md --lint all --json
{
  "file": ".specify/.tmp/127-pkg4-quickstart/minimal-checklist.md",
  "status": "error",
  "checks": [
    {
      "label": "scope-predicate-drift",
      "status": "fail",
      "count": 14
    },
    {
      "label": "modal-verb-consistency",
      "status": "pass",
      "count": 0
    },
    {
      "label": "credential-channel-cross-reference",
      "status": "fail",
      "count": 3
    }
  ],
  "errors": 17,
  "warnings": 0,
  "findings": [
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 13,
      "message": "scope-predicate-drift: quantifier drift — FR-003 (line 215) vs checklist item (line 13): {仅} != {only}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 13,
      "message": "scope-predicate-drift: subject drift — FR-003 (line 215) vs checklist item (line 13): {新增一个只读、确定性的 checklist 校验器引擎，落在 scripts/python/ 下（路径 [[str-001]]，与 validate-requirements.py / validate-tasks.py 命名家族对齐；clarify 已裁定，不再作候选）} != {the read-only deterministic engine}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 14,
      "message": "scope-predicate-drift: subject drift — FR-005 (line 217) vs checklist item (line 14): {校验器} != {every requirement carry explicit verification criteria (fr-005)}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 15,
      "message": "scope-predicate-drift: subject drift — FR-010 (line 225) vs checklist item (line 15): {三条机械 lint} != {the three mechanical lint rules closed and named (fr-010)}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 16,
      "message": "scope-predicate-drift: subject drift — FR-015 (line 233) vs checklist item (line 16): {templates/checklist-template.md} != {the scope of the template reader declarations traceable (fr-015)}"
    },
    {
      "label": "credential-channel-cross-reference",
      "severity": "error",
      "line": 225,
      "message": "credential-channel-cross-reference: one-way pairing — line 348 (SC-002) references complementary trigger line 225 (FR-010) but the target does not cross-reference back"
    },
    {
      "label": "credential-channel-cross-reference",
      "severity": "error",
      "line": 228,
      "message": "credential-channel-cross-reference: one-way pairing — line 348 (SC-002) references complementary trigger line 228 (FR-013) but the target does not cross-reference back"
    },
    {
      "label": "credential-channel-cross-reference",
      "severity": "error",
      "line": 229,
      "message": "credential-channel-cross-reference: one-way pairing — line 348 (SC-002) references complementary trigger line 229 (FR-014) but the target does not cross-reference back"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 347,
      "message": "scope-predicate-drift: quantifier drift — FR-003 (line 215) vs SC-001 (line 347): {仅} != {全部}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 347,
      "message": "scope-predicate-drift: quantifier drift — FR-004 (line 216) vs SC-001 (line 347): {至少} != {全部}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 347,
      "message": "scope-predicate-drift: quantifier drift — FR-006 (line 218) vs SC-001 (line 347): {任一, 每个, 至少} != {全部}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 348,
      "message": "scope-predicate-drift: quantifier drift — FR-010 (line 225) vs SC-002 (line 348): {all, 仅} != {至少}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 348,
      "message": "scope-predicate-drift: quantifier drift — FR-011 (line 226) vs SC-002 (line 348): {all, always, any, at least, at most, both, each, every, exactly, never, no, none, only, 仅, 任一, 全部, 恰好, 所有, 每个, 至多, 至少} != {至少}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 348,
      "message": "scope-predicate-drift: quantifier drift — FR-012 (line 227) vs SC-002 (line 348): {仅} != {至少}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 348,
      "message": "scope-predicate-drift: quantifier drift — FR-013 (line 228) vs SC-002 (line 348): {所有, 每个} != {至少}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 349,
      "message": "scope-predicate-drift: quantifier drift — FR-014 (line 229) vs SC-003 (line 349): {至少} != {恰好}"
    },
    {
      "label": "scope-predicate-drift",
      "severity": "error",
      "line": 349,
      "message": "scope-predicate-drift: quantifier drift — FR-015 (line 233) vs SC-003 (line 349): {任一} != {恰好}"
    }
  ],
  "scanned": {
    "lines": 16,
    "items": 4,
    "traceable": 4,
    "traceability_ratio": 1.0
  }
}

rc=1 (rule-labelled lint findings on the canonical requirements content; each finding label carries one of the three closed rule names)

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [77 items]

........................................................................ [ 93%]
.....                                                                    [100%]
=============================== warnings summary ===============================
tests/unit/test_validate_checklist.py:35: 192 warnings
  /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate/tests/unit/test_validate_checklist.py:35: PytestUnknownMarkWarning: Unknown pytest.mark.unit - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = pytest.mark.unit

tests/contract/test_checklist_gate.py::test_fanout_enumeration_matches_banner_and_regen_dirs
tests/contract/test_checklist_gate.py::test_fresh_init_distribution_receives_updated_assets
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_binary_stream as get_binary_stream

tests/contract/test_checklist_gate.py::test_fanout_enumeration_matches_banner_and_regen_dirs
tests/contract/test_checklist_gate.py::test_fresh_init_distribution_receives_updated_assets
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_text_stream as get_text_stream

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================= 77 passed, 196 warnings in 7.66s =======================
rc=0 (77 passed)

## S-3 — mirror / compile / copy baseline check

$ python3 scripts/python/probe-utils.py --action compile-embeds --check
compile-embeds --check: 87 units, zero drift
rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0

$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (141 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0

## S-4 — distribution check (fresh specify init fixture via copy_tree_with_rewrite)

$ PYTHONPATH=src /usr/bin/python3 - <<'EOF'  # specify_cli.get_resource_path = lambda: repo_root; copy_local_templates(project, "claude", "sh")
S-4 fresh init fixture assets:
  templates/checklist-template.md: exists=True size=2030
  shared/guidelines/checklist-methodology.md: exists=True size=18900
  scripts/python/validate-checklist.py: exists=True size=45206
  template_reader_lines: True
  methodology_overlap_and_rules: True
  validator_nonempty: True
teardown: .specify/.tmp/127-pkg4-quickstart removed exists= False

## Teardown steps executed

- `.specify/.tmp/127-pkg4-quickstart` (fixture checklist + fresh init project) removed in the same operation (exists=False).
- Read-only checks wrote nothing to the measured tree.
- Scratch files under `.specify/.tmp/127-pkg4*` (captured run outputs / names-out lists) are cleaned at package end (ignored scratch root; not part of the change set).
