# Pre-change measurements — 2026-12-16 (implement PKG-1, T001)
# Worktree: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate
# HEAD: ad7785b3d7415c0151057b8d2281424996248c27

## 1. Four source line counts
$ wc -l scripts/python/doc-consistency-check.py skills/external/create-docs/scripts/docs-utils.py shared/workflow/expression-gates.md skills/external/create-docs/references/engine-invocations.md
  1756 scripts/python/doc-consistency-check.py
  1008 skills/external/create-docs/scripts/docs-utils.py
   190 shared/workflow/expression-gates.md
    33 skills/external/create-docs/references/engine-invocations.md
  2987 total

## 2. Six existing guard module counts
$ for f in tests/contract/test_doc_consistency_checker.py tests/contract/test_docs_utils_cli.py tests/unit/test_doc_consistency_rules.py tests/contract/test_expression_gates_doc.py tests/contract/test_expression_gate_wiring.py tests/integration/test_expression_line_pilot.py; do printf "%-62s %s lines %s def_test\n" "$f" "$(wc -l < $f)" "$(grep -c "^def test_" $f)"; done
tests/contract/test_doc_consistency_checker.py                 704 lines 28 def_test
tests/contract/test_docs_utils_cli.py                          210 lines 11 def_test
tests/unit/test_doc_consistency_rules.py                       323 lines 14 def_test
tests/contract/test_expression_gates_doc.py                    793 lines 21 def_test
tests/contract/test_expression_gate_wiring.py                  618 lines 16 def_test
tests/integration/test_expression_line_pilot.py                601 lines 12 def_test

## 3. Mirror check
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0

## 4. Default docs-utils validate
$ python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .
{
  "violations": []
}
rc=0

## 5. Baseline file absence at implement entry
$ test -e docs/.speckit/validate-baseline.json && echo baseline-exists || echo baseline-absent
baseline-absent

## 6. Design inputs re-verified read-only
$ test -f ... + sha256sum + git status --porcelain -- design-inputs
present: .specify/specs/129-docs-evidence-gate/plan.md
present: .specify/specs/129-docs-evidence-gate/research.md
present: .specify/specs/129-docs-evidence-gate/data-model.md
present: .specify/specs/129-docs-evidence-gate/feature-ref.md
63778bd1f6d4a950b420701a1b37cf4ffae73d77b087818a97055e3040a039ed  .specify/specs/129-docs-evidence-gate/plan.md
a4b11fba6b2f0d9b0532bef83c7cd004ddf039962cf8ba932d52fcf7fa081502  .specify/specs/129-docs-evidence-gate/research.md
d77e42861b9e5ed250e8a75f3cae345e5d799ebf53120b78baaf5efa97a49563  .specify/specs/129-docs-evidence-gate/data-model.md
daa5772543fc390f19ca43c6b2c218176144c412a63e99ab8379323d34e0de1a  .specify/specs/129-docs-evidence-gate/feature-ref.md
read-only status rc=0

## 7. Failure-name baseline contract (pointer)
Path: .specify/specs/129-docs-evidence-gate/baseline-failed.txt (captured by E2 --names-out at implement entry)
Capture flag: --names-out
Comparison form: comm -13 <baseline> <current> (empty = zero new failures)
Owner (pointer, not restated): .specify/skills/internal/implement-feature/SKILL.md § Test runs
