# Plan-stage same-author audit — 129-docs-evidence-gate (2026-12-16)

Condition: same-author (requirements → clarify → plan chain run by one agent without a break); detection delegated to
two fresh-context read-only subagents with disjoint scopes per `.specify/shared/workflow/objective-analysis-gate.md`:

- **Audit A — Constitution compliance & scope closure**: constitution v1.23.0 (26 principles), plan.md § Constitution
  Check / Decision Tensions / Expected Artifact Set / Mirror Obligations / Execution Premises / Inherited Blockers /
  fidelity ledger, contracts scope-closure & value-domain boundaries.
- **Audit B — Post-generation quality & internal consistency**: research.md, data-model.md, four contract files,
  quickstart.md, feature-ref.md, plan template integrity & Phase 1 summary counts, clause→FR/SC coverage, OSOT split,
  quickstart S-2 executed-claim verification.

Both agents were instructed to assume defects exist and to derive severity from the propagation surface (first field).

## Audit B — findings and disposition

| Propagation | Severity | Location | Issue | Disposition |
|---|---|---|---|---|
| `tasks.md` (clause→task derivation) | major | `feature-ref.md:44,77`; `contracts/dual-identity-and-guards.contract.md` C-28 | FR-001 and SC-009 mapped only to C-28 whose body did not carry the verbatim-`**Input**`/SC-009 substring obligation | **Fixed**: C-28 body extended with the verbatim `**Input**` + SC-009 substring obligation (Commission Fidelity XXV) |
| `shared/workflow/expression-gates.md` (owner text to be authored) | major | `contracts/expression-gates-wiring.contract.md` C-18 vs C-05 / data-model E-4 | C-18 said frame-word set "至少覆盖" the words and punct set authored "by the section", while C-05/E-4 fixed exact closed sets — closedness/authorship drift | **Fixed**: C-18 now states the exact closed word set and closed punctuation set identical to C-05 / E-4 |
| none | minor | `contracts/validate-baseline.contract.md` C-09/C-14; `data-model.md` E-9 | C-09 pointed at C-14 for entry order but C-14 defined no ordering; E-9 "按新文件顺序" circular | **Fixed**: C-14 now defines the deterministic write order (violations first-occurrence grouping; retained old entries first in old order, then added); E-9 points to C-14; `idempotent` row removed from E-9 fields (it is a property, already in V-10) |
| none | minor | `contracts/validate-baseline.contract.md` header | "存储形态/旗标/身份/生命周期归引擎与本契约成文" contradicted "not a second owner" / single definition point | **Fixed**: header now says owned by the engine + shipped reference doc (`--help` flag vocabulary owner); contract is a design projection only |
| none | minor | contract `**FR 覆盖**` headers | Coverage headers drifted from clause tags (evidence-face missing FR-019; validate-baseline listed FR-016/dropped FR-014; expression-gates-wiring missing FR-002/004/005/007) | **Fixed**: all four headers regenerated from clause tags; mechanical check confirms header set == clause-tag set per file |
| none | minor | `expression-gates-wiring.contract.md` C-19, `data-model.md` E-10, `quickstart.md` S-1 | "读数三元组" followed by four readings | **Fixed**: phrased as four-reading equality ("四项读数全部相同", E-10 "Reading Set"); notes that requirements FR-012 Q4's "读数三元组" refers to those four items |
| none | minor | `plan.md` Phase 1 summary | "4 mirror mapping rows" vs 5 data rows in feature-ref / Mirror Obligations | **Fixed**: "5 mirror mapping rows（4 source→mirror + 1 no-mirror）" |
| none | minor | `plan.md` Phase 1 summary evidence row | plan-gates/plan-audit/plan.jsonl not yet on disk at audit time | **Resolved at close-out**: all three landed in `test-evidence/` before the artifact commit |
| none | minor | `feature-ref.md` FR-008 row | Mapped C-10, C-11 only; C-13 carries the "new non-empty → exit 1" obligation | **Fixed**: FR-008 row now maps C-10, C-11, C-13 |
| none | minor | `feature-ref.md` FR-006/007/015 file cells | "同上"/"四份契约" shorthand | **Fixed**: expanded to explicit contract file names |

Audit B independently re-verified S-2 claims (`sync-mirrors.py --check` rc 0 with 23/540/163/20/140/140 + 6 projections;
`docs-utils.py --action validate --root .` rc 0 `{"violations": []}`), plan template integrity (one H1, stamp, zero
placeholders, template Note removed, Document Structure absent for execution class), and all design-artifact counts
(data-model 11/10/14; contracts 4 files 28 clauses 8+8+6+6; quickstart 4 scenarios; FR/SC rows 20/10; cross-feature
5 rows; shared roots 5 rows). Deliberation-marker scan clean; C-20/C-23/S-3/S-4 examples carry per-example premise and
pinning-test disclaimers.

## Audit A — findings and disposition

| Propagation | Severity | Location | Issue | Disposition |
|---|---|---|---|---|
| none | minor | `requirements.md:165,305` (also `:56`) | "三份触达文件" wording vs FR-016's fourth surface (`skills/external/create-docs/references/engine-invocations.md`) | **Accepted-with-note (no upstream rewrite)**: `requirements.md` stays the clarify-fixed upstream authority; FR-016 already names the fourth surface ("及随技能/共享分发的引用文档") and the three mirror pairs cover four files. Clarified in `feature-ref.md` § 镜像映射 (three pairs carry four files; "三份" refers to the Input-named measured files). Plan carries 4 source + 4 mirror rows. |
| none | minor | `plan.md` T-001/T-002/T-003 | Decision Tension admissibility criterion 3: pole_b was satisfied by the chosen option in T-002/T-003; T-001/T-002 antitheses named two schemes joined by 「或」 | **Fixed**: T-001 antithesis is a single named scheme (commit-message keyword heuristic) with pole_b = O(1) git subprocess queries (sacrificed by per-commit blob walk); T-002 antithesis is `detail` normalization with pole_b = low baseline-refresh burden (sacrificed by exact identity); T-003 antithesis is delete-span + existing `parse_annotation`, pole_b = zero per-line scan/offset plumbing (sacrificed by mask). Validator re-run: ok 0 error / 0 warning / 3 records. |
| none | minor | `plan.md` Constitution Check rows XVI / XXII | Cited `test-evidence/plan-audit.md` before it existed; XXII's direction-audit verdict belongs to `checkpoints/03-plan.md` § Direction audit | **Fixed**: XVI cites `plan-audit.md` as this stage's close-out record (now on disk); XXII points to `checkpoints/03-plan.md` § Direction audit per the owner protocol and keeps `plan-audit.md` for audit findings only. |
| none | minor | `plan.md:79` | Typo 「既有机床区」 | **Fixed**: 「既有机器区」 |

Audit A readings verified: Constitution Check 26/26 rows verbatim-identical to live headings in order, no Fail/Partial; `validate-decision-tensions.py` ok 0/0 (3 records); `pre-analyze-check --stage plan` decision=pass (0 errors / 24 expected advisories); Expected Artifact Set standard form 22 members covering 4 sources + 4 mirrors + guard test, lifecycle target present; Mirror Obligations 4 source + 4 mirror + 1 no-mirror row, `sync-mirrors.py --check` rc 0; Execution Premises EP-001…EP-006 all present, statuses in domain, no falsified row; Inherited Blockers declared set 037/069/077/124/125 with 11 status rows + zero-row disposition; no FR-015/FR-019 weakening found; no load-bearing anomaly.

## Post-fix re-verification

- `pre-analyze-check.py --spec-dir .specify/specs/129-docs-evidence-gate --stage plan --repo .` → decision=pass, 0 errors / 24 expected missing-path advisory.
- `validate-decision-tensions.py --spec .specify/specs/129-docs-evidence-gate` → status ok, 0 error / 0 warning, 3 records.
- Clause forms: 4 contract files, 28 clauses (C-01…C-28), all `md-bold-closed`; FR coverage headers == clause-tag sets.
- Downgrade rate: 0 findings downgraded at validation — Audit B reported 1 major + 9 minor and Audit A 4 minor; all confirmed findings were fixed by the author (2 majors: C-28 verbatim-Input body + C-18 exact closed sets) and deterministic gates were rerun after each batch. Validation pass was not separately staffed (single detection wave per scope + author fixes + deterministic gates; same shape as the 125 precedent). Both auditors returned explicit completion lines: Audit B raised a load-bearing anomaly line (the two majors) which was triaged as correction and repaired in passing; Audit A ended `AUDIT-A-DONE` with no load-bearing anomaly.
