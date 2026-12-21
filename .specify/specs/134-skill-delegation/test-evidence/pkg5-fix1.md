# pkg5-fix1 evidence — repair two pkg5-reported ANOMALY test-fixture defects

- captured_at: 2026-12-21T09:36:55Z
- cwd / worktree: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation`
- base HEAD: `b1171dd702b3665af7570eaf5acd6e5902994aad`
- scope: `tests/contract/test_skill_delegation_validator_contract.py`,
  `tests/contract/test_skill_delegation_surfaces_contract.py`, this evidence file only

## Fix 1 — `test_self_and_static_cycle_findings` acyclic fixture (`nxt` NameError)

`tests/contract/test_skill_delegation_validator_contract.py:568-573`

Before: the fixture interpolated an undefined local `nxt` in the acyclic branch.
After: construct the intended chain alpha→beta→gamma (gamma terminal) from an explicit
handoff mapping `{"alpha": "beta", "beta": "gamma"}`:

```python
acyclic_tree = _make_tree(tmp_path / "acyclic")
handoff = {"alpha": "beta", "beta": "gamma"}
for target in ("alpha", "beta", "gamma"):
    _write_skill(acyclic_tree, target, body=(
        _decl(target, [f"- `{handoff[target]}` \u2014 when handing off to {handoff[target]}"])
        if target in handoff else "Terminal skill.\n"
    ))
```

All assertions unchanged (self-cycle finding, cycle len >= 2 with both skills, acyclic
exit 0 and `findings == []`).

## Fix 2 — `test_mirrors_and_contract_registration` client-neutrality scan range

`tests/contract/test_skill_delegation_surfaces_contract.py:402-423`

Before: `BANNED_CLIENT_NEUTRALITY` scanned the whole `shared/definitions/framework-map.md`,
hitting the pre-existing baseline row `Best-practices module ... owner: Feature 111`
(kept intact per C-11/T040).
After: compute the three registration rows that reference this feature's three paths
(`shared/definitions/skill-delegation-definitions.md`, `shared/declarations/facts/skill-delegation.yaml`,
`scripts/python/skill-delegation-check.py`), assert there are exactly three parseable
registration rows, and run `BANNED_CLIENT_NEUTRALITY` over those three rows only.

Preserved unchanged: registry mirror byte-identity, parseable-row checks, mirror pair
byte-identity loop, fact/checker/owner existence, `contract.yaml` 121 lines and last-line
assertions, `framework-map.md` >= 81 lines check.

## Targeted test run (unique entry)

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py

```text
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [16 items]

.FFF........F...                                                         [100%]
=================================== FAILURES ===================================
_________________ test_eight_skill_declaration_sections_exact __________________
[gw12] linux -- Python 3.11.11 /usr/bin/python3

    def test_eight_skill_declaration_sections_exact():
        for rel, expected in EXPECTED_DECLARATIONS.items():
            text = _read(rel)
            masked = _masked_lines(text)
            h2_indices = [
                i for i, line in enumerate(masked)
                if line.strip().startswith("## ") and not line.strip().startswith("### ")
            ]
            decl_indices = [
                i for i in h2_indices if masked[i].rstrip() == "## Delegation Declaration"
            ]
>           assert len(decl_indices) == 1, (
                f"{rel}: expected exactly one ## Delegation Declaration, found {len(decl_indices)}"
            )
E           AssertionError: skills/internal/manage-instructions/SKILL.md: expected exactly one ## Delegation Declaration, found 0
E           assert 0 == 1
E            +  where 0 = len([])

tests/contract/test_skill_delegation_surfaces_contract.py:214: AssertionError
_______________ test_authoring_and_runtime_integration_pointers ________________
[gw14] linux -- Python 3.11.11 /usr/bin/python3

    def test_authoring_and_runtime_integration_pointers():
        create_skills = _read("skills/external/create-skills/SKILL.md")
        checklist = _read("skills/external/create-skills/references/skill-creation-quality-checklist.md")
        improve = _read("skills/external/improve-skills/SKILL.md")
        run_skills = _read("skills/internal/run-skills/SKILL.md")
        run_agent = _read("skills/internal/run-agent/SKILL.md")
        guide = _read(GUIDE_REL)
        doc_spec = _read(DOC_SPEC_REL)
    
        for rel, text in (
            ("skills/external/create-skills/SKILL.md", create_skills),
            ("skills/external/create-skills/references/skill-creation-quality-checklist.md", checklist),
            ("skills/external/improve-skills/SKILL.md", improve),
            ("skills/internal/run-skills/SKILL.md", run_skills),
            ("skills/internal/run-agent/SKILL.md", run_agent),
            (GUIDE_REL, guide),
        ):
>           assert OWNER_INSTALL_PATH in text, (
                f"{rel}: shipped pointer must use the install-state owner path {OWNER_INSTALL_PATH}"
            )
E           AssertionError: skills/external/create-skills/SKILL.md: shipped pointer must use the install-state owner path .specify/shared/definitions/skill-delegation-definitions.md
E           assert '.specify/shared/definitions/skill-delegation-definitions.md' in '---\nname: create-skills\ndescription: This skill can create new Spec Kit Skills from user input or conversation hist...ate Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"\n'

tests/contract/test_skill_delegation_surfaces_contract.py:313: AssertionError
____________________ test_backfilled_tree_has_zero_findings ____________________
[gw11] linux -- Python 3.11.11 /usr/bin/python3

    def test_backfilled_tree_has_zero_findings():
        _require_checker()
        for rel in BACKFILL_SKILLS:
            path = REPO_ROOT / rel
            assert path.is_file(), f"missing skill: {rel}"
            active = [
                line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            ]
>           assert "## Delegation Declaration" in active, (
                f"backfilled skill missing ## Delegation Declaration: {rel}"
            )
E           AssertionError: backfilled skill missing ## Delegation Declaration: skills/internal/manage-instructions/SKILL.md
E           assert '## Delegation Declaration' in ['---', 'name: manage-instructions', 'description: Generate or update the project-wide AI instruction file `.specify/i...', 'classification: internal', 'skill_id: "<SKILL:.specify/skills/internal/manage-instructions/SKILL.md>"', '---', ...]

tests/contract/test_skill_delegation_validator_contract.py:733: AssertionError
__________________ test_checker_repo_tree_pass_and_exit_zero ___________________
[gw1] linux -- Python 3.11.11 /usr/bin/python3

tmp_path = PosixPath('/tmp/pytest-of-agent/pytest-34116/popen-gw1/test_checker_repo_tree_pass_an0')

    def test_checker_repo_tree_pass_and_exit_zero(tmp_path: Path):
        _require_checker()
        proc = _run_checker(
            ["--action", "check", "--repo", str(REPO_ROOT), "--format", "json"]
        )
>       assert proc.returncode == 0, f"repo tree must pass:\n{proc.stdout}\n{proc.stderr}"
E       AssertionError: repo tree must pass:
E         {"schema_version": 1, "action": "check", "tree_mode": "framework-source", "verdict": "fail", "skills_checked": 61, "findings": [{"code": "undeclared-delegation-target", "skill": "coaching-skills", "path": "skills/external/coaching-skills/SKILL.md", "line": 247, "detail": "execution reference 'improve-skills' resolves to improve-skills which is not declared by this skill"}, {"code": "undeclared-delegation-target", "skill": "sdd-house-keeping", "path": "skills/external/sdd-house-keeping/SKILL.md", "line": 92, "detail": "execution reference 'run-agent' resolves to run-agent which is not declared by this skill"}, {"code": "undeclared-delegation-target", "skill": "sdd-loop-driver", "path": "skills/external/sdd-loop-driver/SKILL.md", "line": 233, "detail": "execution reference 'create-agent' resolves to create-agent which is not declared by this skill"}, {"code": "undeclared-delegation-target", "skill": "sdd-loop-driver", "path": "skills/external/sdd-loop-driver/SKILL.md", "line": 254, "detail": "execution reference 'run-agent' resolves to run-agent which is not declared by this skill"}, {"code": "undeclared-delegation-target", "skill": "manage-todo", "path": "skills/internal/manage-todo/SKILL.md", "line": 306, "detail": "execution reference 'memory-record' resolves to memory-record which is not declared by this skill"}], "fact": "skill-delegation"}
E         
E         
E       assert 1 == 0
E        +  where 1 = CompletedProcess(args=['/usr/bin/python3', '/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees...y-record\' resolves to memory-record which is not declared by this skill"}], "fact": "skill-delegation"}\n', stderr='').returncode

tests/contract/test_skill_delegation_validator_contract.py:317: AssertionError
=========================== short test summary info ============================
FAILED tests/contract/test_skill_delegation_surfaces_contract.py::test_eight_skill_declaration_sections_exact
FAILED tests/contract/test_skill_delegation_surfaces_contract.py::test_authoring_and_runtime_integration_pointers
FAILED tests/contract/test_skill_delegation_validator_contract.py::test_backfilled_tree_has_zero_findings
FAILED tests/contract/test_skill_delegation_validator_contract.py::test_checker_repo_tree_pass_and_exit_zero
========================= 4 failed, 12 passed in 6.45s =========================
RC=1
```

Readings:
- rc: 1
- passed: 12 / failed: 4 (16 total)
- `test_skill_delegation_validator_contract.py::test_self_and_static_cycle_findings`: PASS
- `test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration`: PASS
- No new failures: the 4 failures are the pre-implementation expected-red guards listed in
  `test-evidence/baseline-failed-implement.txt`, each caused by later-package tasks not yet
  executed (T051–T058 8-skill backfill → `test_eight_skill_declaration_sections_exact`,
  `test_backfilled_tree_has_zero_findings`, `test_checker_repo_tree_pass_and_exit_zero`;
  T060–T063 integration pointers → `test_authoring_and_runtime_integration_pointers`).
  They are outside this fix's write surface (only the two test files + this evidence file).
