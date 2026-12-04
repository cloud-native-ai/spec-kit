# Quickstart Run — 120-pinning-methodology

**Stage**: implement · **Executed**: 2026-12-04T02:44:50Z · **Repository root**: `/storage/project/cloud-native-ai/spec-kit`
**Form**: the eight scenarios of `quickstart.md` executed exactly as written; every CLI scenario records command, output, exit code and teardown. Teardown for all scenarios: **none — no scenario writes tracked repository state** (S-6/S-8 write pytest temp trees only; the scratch capture directory `.specify/.tmp/qrun-BGp3` was removed after the run).

## S-1 — The distribution baseline is zero-drift ✅

```bash
python3 scripts/python/sync-mirrors.py --check
```
- output (tail): six pair lines all `ok`, including `scripts/ == .specify/scripts/ (137 files, byte-identical)` and `shared/ == .specify/shared/ (137 files, byte-identical)`; the six projected rows `ok`
- **exit: 0**

```bash
python3 scripts/python/regen-command-copies.py --check
```
- output: `OK: all per-tool command copies match the source templates.`; **exit: 0**

## S-2 — The instructions surfaces now count 42/43 ✅

```bash
grep -c '^## ' templates/instructions-template.md   # 42
grep -c '^## ' .specify/instructions.md             # 43
diff <(grep '^## ' templates/instructions-template.md) <(grep '^## ' .specify/instructions.md)
```
- output: `39a40` / `> ## Recurring Operational Lessons` — the one live-only heading remains the only delta; the new `## Pinning (钉住)` section exists on both sides
- diff exit: 1 (differences exist — the live-only project section; expected, not a failure)

## S-3 — The container inventory is stable apart from its timestamp ✅

```bash
python3 scripts/python/surface-interface-check.py --action inventory | head -4
```
- output: `mode: framework-source` · `roots: templates/commands, skills/external, skills/internal` · `generated_at: 2026-12-04T02:44:50Z` · `coverage: surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0 by_kind=command:33,skill:61 by_layer=commands:33,skills-external:18,skills-internal:43`
- **exit: 0**; the coverage line is unchanged from the implement-entry reading (M-07 baseline)

## S-4 — The plan-stage gates read clean ✅

```bash
python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/120-pinning-methodology --stage plan --repo .
```
- output: `pre-analyze-check: stage=plan decision=pass errors=0 advisories=32 waived=0` (advisory set: external-clause AP-ID prose + the retired `.specify/templates/commands/` mentions; the advisory count is not frozen); **exit: 0**

```bash
python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/120-pinning-methodology
```
- output: `scanned: 216 lines, 2 record(s)` · `channel: value_domain=HIGH-or-0, high=0` · `0 error(s), 0 warning(s)`; **exit: 0**

```bash
python3 .specify/skills/sdd-loop-driver/scripts/decomposition-check.py --mode plan --requirements .specify/specs/120-pinning-methodology/requirements.md
```
- output: `{"mode": "plan", "decision": "proceed", "measured": {"fr_count": 21, "fr_task_count": null, "fr_ceiling": 120, "task_ceiling": 160}, "reasons": []}`; **exit: 0**

## S-5 — An author walks a rule through the guidance ✅ (walkthrough form — no CLI)

- **Fixture 1 (high-risk rule repeatedly ignored at a difficult decision point)**: apply `shared/guidelines/pinning-guidelines.md` branches (a) → (b) → (c) → (d). Verdict: land **a problem-time restatement of the concrete contract sentence plus an owner pointer** at the decision point — not a generalized reminder and not copies. Resolution pointers: branch (a) `### (a) When to pin(何时该钉)`; pattern support `shared/patterns/pinning-pattern.md` Pattern C; definition support `shared/definitions/pinning-definitions.md` § Emphasis(强调边界).
- **Fixture 2 (a fully mechanical rule: enumeration/format/count)**: branch (f) routes it to an **L3 executable pin**, leaving one contract line and a pointer in prose. Verdict: the repaired state is not the 「散文钉」 FR-007(5) defines (prose as the sole pin); resolution pointers: branch (f) `### (f) Switch to an L3 executable pin(何时改判为 L3 可执行钉)`; pattern `shared/patterns/pinning-pattern.md` Pattern A / D; definition `shared/definitions/pinning-definitions.md` § Pin Forms(钉形态).
- Both walkthrough conclusions are exercised by `test_guidance_decision_branches` and `test_pattern_set_five_patterns` (green in the S-6 run).

## S-6 — The new guards run through the single test entry ✅

```bash
bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q
```
- output: `81 passed in 13.20s`; **exit: 0**

## S-7 — The Feature 109 containment diff is exactly one line ✅

```bash
diff <(sed '/pinning-definitions\.md/d' shared/definitions/prompt-adherence-definitions.md) .specify/specs/120-pinning-methodology/test-evidence/prompt-adherence-baseline.txt
```
- output: **empty** (deleting the single added line reproduces the implementation-entry baseline byte-for-byte); pointer-line count: 1; **exit: 0**

## S-8 — Fresh init carries the methodology ✅

```bash
bash scripts/bash/run-tests.sh tests/integration/test_pinning_fresh_init.py -q
```
- output: `2 passed in 13.27s` (install leg carries the three documents; generator leg emits the ambient section); **exit: 0**