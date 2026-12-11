---
id: "20261202T080136Z-skill-improve-skills"
unit_id: "skill:improve-skills"
unit_type: "skill"
run_id: "20261202T0810Z-skills-external-pushdown-batch"
scope: "local"
probe: "skill-improve-skills-wrapup"
kind: "internal"
slice: "skills"
disposition: "processed"
partial: false
created: "2026-12-02T08:01:36Z"
summary: "Batch push-down over all 18 skills/external: 8 of 12 over-budget skills converted to pass (create-skills, draw-diagram, git-utils, humanize-conclusion, improve-docs, merge-skills, sdd-house-keeping, s"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Batch push-down over all 18 skills/external: 8 of 12 over-budget skills converted to pass (create-skills, draw-diagram, git-utils, humanize-conclusion, improve-docs, merge-skills, sdd-house-keeping, sdd-project-setup); the 6 pass skills stayed pass with further reductions; total controllable body 106,739 -> 88,883 (-17,856, -16.7%). Four remain over budget with recorded HC3 exceptions and negative deltas (coaching-skills 5541->5207, create-docs 8397->8209, improve-skills 6971->5654, sdd-loop-driver 13218->12270), each blocked by named contract-mandated inline sections. Mirrors byte-identical (456 files); red-line gates 18/18 pass; full tests/contract+tests/unit vs a clean HEAD worktree: 0 new failures, 4 baseline reds now pass (incl. humanize WC-07 budget). The orchestrator itself caught and repaired one contract regression (improve-skills origin=self literal moved into a reference; test_c8 pinned it inline).

## Optimization Points
- Batch push-down regression guard: one seat (improve-skills) moved the
- contract-pinned literal `origin=`self`` from SKILL.md into a reference; the
- orchestrator's clean-HEAD failure-set diff caught it and the literal was restored.
- Next batch should require every seat to run the contract test files that pin its
- target's SKILL.md literals (not only the skill-specific suites) before returning.
- Expected signal: zero orchestrator-caught contract regressions in the next batch.
- token-efficiency: the 18 batch seats each loaded the full improve-skills SKILL.md
- and its push-down references (~5.6K tokens + L2 files) before starting. The batch
- brief could carry the push-down pass rules once and have seats load only the target
- skill, keeping "invoke the latest skill" for single-target runs. Proxy estimate only;
- no exact token counts were fabricated.
