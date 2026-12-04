# Implementation Plan: Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）

**Branch**: `120-pinning-methodology` | **Date**: 2026-12-02 | **Spec**: `.specify/specs/120-pinning-methodology/requirements.md`
**Requirement → Feature**: `120-pinning-methodology` → Feature 120 Pinning Methodology（钉住方法论）
**Input**: Specification from `.specify/specs/120-pinning-methodology/requirements.md`（21 FR / 8 SC / 4 STR；A-01…A-10；clarify rulings 2026-12-02），the project constitution v1.21.0，and the Phase 0 measurements below.

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

Make 「钉住（Pinning）」 a decidable authoring methodology with one owner page, executable guidance, a reusable pattern set, and pointer wiring through the framework's existing distribution surfaces. The owner page (`shared/definitions/pinning-definitions.md`) defines the fact faces of FR-001 / SC-001's eleven-face roster（the roster is owned there and not re-counted here）— the pinned object (a normative statement owned by an existing owner page), a closed layer-token set composed from four existing mechanism families (skill L0–L3 / instructions ambient / owner pages / command templates), a closed pin-form set (pointer / contract-line / executable-pin / regenerated-copy — content-copy excluded), disclosure and priority semantics, the emphasis boundary (problem-time restatement, never content duplication), a closed five-entry anti-pattern list, the pattern-set membership（五个模式名 + 模式文件指针；FR-020 / C-20）, a read-only observability criterion composed from Feature 109's readings and existing deterministic gates, the boundaries with 109 / XIV / XXII, five terminological disambiguations, and the definition-vs-mention counting unit（A-10 / C-08）. Guidance (`shared/guidelines/pinning-guidelines.md`) turns the definitions into decision branches; the pattern set (`shared/patterns/pinning-pattern.md`) gives five reusable placement formulas with real in-repo examples. Distribution rides the existing surfaces only: one summary+pointer section in the instructions template and the generated live file, one entry pointer each on two skill surfaces and two command templates (regenerated per-tool copies), three framework-map rows, mirrors, and init. Feature 109 receives exactly one cross-reference pointer line (containment-decidable byte diff). Deterministic guards under `tests/` cover every face of that roster with inverse samples; a container audit holds FR-019's closed member set to an empty allowed delta over the frozen lists of `guards.contract.md` C-41. Zero new machinery over that member set.

## Technical Context

**Language/Version**: Markdown for the three methodology documents and all wiring edits; Python `>=3.8` standard library only for the new structural guard modules (no new third-party import; `pyproject.toml` `requires-python` unchanged).
**Primary Dependencies**: none new — reuses `scripts/python/sync-mirrors.py` (mirror parity), `scripts/python/regen-command-copies.py` (per-tool command copies), `scripts/bash/generate-instructions.sh` (additive whole-section reconcile of the live instructions file), `scripts/python/surface-interface-check.py --action inventory` (container-audit comparand), `skills/external/improve-skills/scripts/skill-shape.py` (L1 shape gate), `scripts/python/validate-decision-tensions.py` and `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` (stage gates), `scripts/bash/run-tests.sh` (the only test entry).
**Storage**: no store, no runtime directory, no new `.gitignore` rule. Read-only frozen baselines under `test-evidence/` (mirror/copy readings, the 109 containment baseline captured at implementation entry, and the container-audit baseline captured at implementation entry).
**Testing**: `bash scripts/bash/run-tests.sh` (pytest; default parallel form `-n <effective> --dist load`; targeted selections forwarded). This stage is a documentation stage: `targeted-set-v1` selects no executable-surface test, and the only pytest run is the auxiliary targeted set guarding the two edited feature-registry carriers — `test_spec_feature_binding_integrity.py` + `test_registry_completeness.py`, 6 passed, rc 0, zero new failures against the clarify baseline (`test-evidence/plan-registry-guards.txt`; E3 row `status=executed-pytest`). Read-only baseline probes executed at plan time: mirror check rc 0, command-copy check rc 0, inventory derived, `skill-shape.py` on the touched `SKILL.md` exit 0 (`test-evidence/plan-measurements.txt`). No full-suite run was made.
**Target Platform**: the framework repository (framework sources plus `.specify/` client-runtime mirrors); downstream projects receive the methodology through the existing publish → install → `specify init` / refresh flow.
**Project Type**: documentation / prompt framework — no application runtime, no service load, no UI.
**Performance Goals**: N/A for service load; each guard is a structural assertion over small files plus read-only subprocess checks; no network.
**Constraints**: the deliverable is additive methodology + pointer wiring — 109's reading semantics, catalog, blind-spot register and red lines keep their content except exactly one added pointer line (FR-009); the layer model MUST compose existing mechanism owners and carry no threshold literal (A-03 / A-04); every new pointer MUST resolve at landing time (FR-021); zero new members of FR-019's closed member set (the enumeration is owned by FR-019 and is not restated here); all edits land in framework sources, `.specify/` copies are generated mirrors (A-07).
**Scale/Scope**: 3 new `shared/` documents, 1 new ambient section on each of the template and live instruction surfaces, 1 pointer line on each of 4 existing surfaces + regenerated per-tool command copies, 3 framework-map rows, exactly 1 cross-reference line in Feature 109's owner page, 3 new test modules, 2 section-count guard literals updated (template 41→42 / live 42→43), mirrors byte-identical for every touched source.

**Execution record (concurrency)**: `requested=2`; `effective=not_evaluated`; `effective_reason=dependency-edge`. The stage's representable units were enumerated before the shape was chosen: U1 research（two read-only exploration delegations dispatched concurrently）, U2 `research.md`, U3 `plan.md`, U4 `data-model.md`, U5 the six contracts, U6 `quickstart.md` + `feature-ref.md`, U7 stage gates and evidence, U8 the delegated same-author audit, U9 Feature Integration and commits. The two research delegations ran concurrently, but both are host-internal in-process delegations — not a legal concurrency carrier — and no dispatch/settle intervals were recorded, so `effective` is the literal `not_evaluated`（`shared/declarations/facts/effective-concurrency.yaml` missing-interval rule）. Each written successor consumes its predecessor's landed output (contracts reference the data model; the quickstart exercises the contracts; the audit follows the landed artifacts; the registry edit follows the design set), so the write chain is serial under the condition-bound code `dependency-edge` from `shared/declarations/facts/serial-reason.yaml`; the evidence form is the predecessor unit id plus its completion pointer (files written and `test-evidence/plan-audit.md`).

## Plan Assumptions

Plan-stage adjudications under the unattended assignment (recorded, not asked):

- **PA1 — Same-author scoring is delegated**: the Constitution Check and the Post-Generation Quality Gate score artifacts this run authored in a `requirements → plan` chain without a break, so detection is delegated to fresh-context read-only subagents in two disjoint scopes（Constitution Check against the landed design set / plan-integrity, traceability and decision-tension semantics）per `.specify/shared/workflow/objective-analysis-gate.md`; both dispatches carry the fast-fail injection clause and require an explicit anomaly line on return. Findings and dispositions land in `test-evidence/plan-audit.md`, which also discloses that the two earlier research dispatches omitted the injection clause（read-only, no state change）. The audit is detection only; this author validates and fixes.
- **PA2 — One pattern file, sibling-named**: the pattern set is `shared/patterns/pinning-pattern.md` — one file, sections A–E — imitating the closest siblings (`reconcile-pattern.md`, …: `<topic>-pattern.md`) and yielding exactly one framework-map row（FR-017 "模式集各一行"）.
- **PA3 — Ambient section placement and its guard literals**: `## Pinning (钉住)` lands immediately after `## One Source Of Truth` in `templates/instructions-template.md`; the live file gains it through the existing additive whole-section reconcile of `generate-instructions.sh` (never hand-authored). The section-count literals `TPL_EXPECTED=41` / `LIVE_EXPECTED=42` in `tests/contract/test_fast_fail_discipline.py:781-782` move to 42 / 43 in the same change (guard copy, not a second source).
- **PA4 — 109 cross-reference containment**: exactly one added line, placed as the last line of `shared/definitions/prompt-adherence-definitions.md` `## Entry(入口)`, carrying one path pointer to `shared/definitions/pinning-definitions.md`. The baseline is that file frozen at the implementation-entry commit (`test-evidence/prompt-adherence-baseline.txt`); the guard asserts current-minus-that-line is byte-identical to the baseline, and the line resolves. The `.specify` copy derives from mirror projection only.
- **PA5 — Container-audit baseline frozen at implementation entry**: `test-evidence/container-baseline/` captures the frozen lists declared in `guards.contract.md` C-41 (one file each), covering FR-019's member set（成员集归 FR-019；清单集、派生规则与比较单元归 C-41，此处不复述）. Allowed delta = empty set on each; the guard re-derives and compares, with an inverse sample.
- **PA6 — Measurement unit declared by the owner page**: the "second functional definition" scan uses the counting unit owned by `owner-page.contract.md` C-08（its table mode and key sets are owned there and are not re-enumerated here）; that unit is deliberately narrower than FR-020's four closed sets — a copied pattern-set roster is not counted by this scan, which is why C-20's owner-page membership leg guards it（and the face roster itself is FR-001 / SC-001's eleven faces）. The unit covers the three closed-set tables only; the bilingual concept line `Pinning（钉住）` is the owner page's naming declaration and is not counted（C-08; user adjudication 2026-12-03T12:22Z）. The guard parses those keys from the owner page itself and scans `shared/`, `skills/`, `templates/`. Prose mentions and pointer lines do not count（A-10）.
- **PA7 — Guards live in three modules with mutation-based inverse samples**: `tests/contract/test_pinning_owner_page.py`, `tests/contract/test_pinning_distribution.py`, `tests/integration/test_pinning_fresh_init.py`. Inverse samples copy the real file into `tmp_path`, delete/replace one face, assert red, restore, assert green; the fresh-init leg follows `tests/integration/test_context_management_init.py`（`copy_local_templates` + `run_generate_instructions`；init alone does not generate instructions）.
- **PA8 — Test-First is Partial (justified, template-only)**: the deliverables are Markdown methodology documents and pointer edits; the executable output is the structural guard modules that verify template content, canonical paths and structure — the constitution § VII template-only clause; Complexity Tracking records the justified partial. Guards are still authored with their inverse samples（红腿）as first-class legs.
- **PA9 — No `docs/` change; no glossary re-proposal**: no FR requires a `docs/` change（FR-019 places `docs/` outside the delivery surface; docs-sync evaluation only）；the `Pinning (钉住)` glossary row already exists（`auto` / `proposed`, `.specify/glossary.md:212`）and implementation verifies it instead of creating a duplicate.

## Phase 0: Research Review

Standalone `research.md` produced（exceeds 50 lines; resolves the layer-token / pin-form / measurement-unit / baseline designs）. Measurements executed this stage and saved in `test-evidence/plan-measurements.txt`:

| ID | Measurement | Result | Consequence |
|----|-------------|--------|-------------|
| M-01 | `flow-class-check.py --action lookup` | `flow_class: execution`, source `declaration`, exit 0 | Execution-class gate set unchanged; `## Document Structure` omitted（template class condition） |
| M-02 | `ls shared/{definitions,guidelines,patterns} \| grep -i pin` | no match（grep exit 1） | The concept is new; no second owner page exists |
| M-03 | `grep -n "Pinning" .specify/glossary.md` | one row, L212, `auto` / `proposed` | Verify, do not re-propose（PA9） |
| M-04 | Instructions section counts + heading diff | template 41 / live 42; live-only `## Recurring Operational Lessons` | New counts 42 / 43; guard literals move same-batch（PA3） |
| M-05 | `sync-mirrors.py --check` | rc 0; templates 23 / skills-external 456 / skills-internal 140 / agents 20 / scripts 137 / shared 134 files byte-identical | Mirror criterion is "no NEW drift" |
| M-06 | `regen-command-copies.py --check` | rc 0 | Command-copy criterion is "stays rc 0" |
| M-07 | `surface-interface-check.py --action inventory` | `surfaces=94 commands=33 skills=61 external=51 internal=43`; one `generated_at` line | Container-audit baseline excludes only `generated_at`（PA5） |
| M-08 | `skill-shape.py skills/external/create-skills/SKILL.md --quiet` | exit 0 | The touched `SKILL.md` starts shape-green; one pointer line must keep it exit 0 |
| M-09 | Touchpoint sizes（109 owner / command templates / `SKILL.md` / `constraint-placement.md` / framework map） | all small files; one-line edits fit every budget | No restructuring is owed |

Full decisions and codebase findings（F-01…F-09）: [`research.md`](./research.md).

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.21.0 — one row per principle in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | Every design surface traces to an FR: owner page ← FR-001/002/005/006/007/008/011 + FR-020 counting unit / A-10 (`owner-page.contract.md`); pin-layer tokens + pin forms ← FR-003/004/005/020 (`layer-model.contract.md`); guidance/patterns ← FR-012/013/021 (`guidance-patterns.contract.md`); 109/XIV/XXII/Anchor/Seal boundaries ← FR-009/010/011 (`boundaries.contract.md`); distribution ← FR-014–FR-017/FR-019 (`distribution.contract.md`); guards ← FR-018/FR-021 (`guards.contract.md`) |
| II | Feature-Centric Development | ✅ Pass | Feature 120 advances Draft → Planned on both carriers (registry row + detail); no other feature status changes; the standalone binding was registered at clarify |
| III | Intent-Driven Development | ✅ Pass | What/why precede how: 21 FR / 8 SC / A-01…A-10 drive the design; PA1…PA9 disclose every plan-stage adjudication; two tension records name the rejected alternatives |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial — see Complexity Tracking | Template-only feature: deliverables are Markdown methodology documents and pointer edits; the executable output is structural guard modules verifying content/paths/structure — the § VII template-only clause; every guard carries a mutation leg（删一面 → 红；复原 → 绿） |
| V | AI Agent Integration Standards | ✅ Pass | No provider, config, tier, command family or instruction symlink change; the edited skills keep their declared surfaces and markers |
| VI | Continuous Quality & Observability | ✅ Pass | Guards are designed to go red on mutated copies; the fix lands on producing mechanisms (owner page, template section, wiring surfaces) rather than one artifact instance; no `.bak` copies |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | Standalone binding decided at clarify (reuse-first honoured); the status ceiling is `Planned` (never `Implemented`); the plan set is produced from the validated spec; index + detail updated |
| VIII | Code as the Single Source of Truth | ✅ Pass | Measurements come from code and executed engines: section counts, guard sites, mirror/copy state, inventory, shape gate (M-01…M-09; F-01…F-09) |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | Three documents, one ambient section, four pointer lines, three framework-map rows, one cross-reference line, three guard modules; no new mechanism over FR-019's closed member set |
| X | Documentation Naming & Location Conventions | ✅ Pass | New documents follow the sibling names `pinning-definitions.md` / `pinning-guidelines.md` / `pinning-pattern.md`; no reserved filename is used; tool names untouched |
| XI | Dogfooding (Self-Application) | ✅ Pass | Two hats named: edits land in framework sources and mirror into `.specify/`; the feature itself instantiates pattern B — the four linked surfaces of SC-008 (owner page → ambient summary+pointer section → decision-point entry pointers → guard); the producing mechanisms are fixed, not one instance |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses the mirror engine, the copy regenerator, the instructions generator, the inventory checker, the shape gate, the stage validators and the single test entry; no new script |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | Named against `shared/guidelines/better-harness.md`: strengthens Task Understanding (when/where to pin) and Change Validation (guarded placement); claims rest on measured evidence; no scoring or tracking surface |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | The owner page is the single definition point; every other surface carries path pointers only; the measurement-unit scan asserts zero second definitions; no fourth legitimate-duplicate form is invented（T-001）。Name collision repaired by design: the existing prompt-adherence layer tokens stay owned by `shared/declarations/facts/prompt-adherence-layers.yaml`, and this feature's set is qualified as **pin-layer tokens（钉住层令牌）** with a fifth disambiguation（`owner-page.contract.md` C-09; `layer-model.contract.md` C-12） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | The ambient section and guidance read as plain language with the owner path; no new human-facing command surface is introduced |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | Plan-stage corrections are disclosed; the audit dispatches carry the injection clause and require an anomaly line; no anomaly is silently repaired |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | No new delivery/runtime directory（`shared/patterns/` exists; evidence lands under the existing per-spec `notes/` + `test-evidence/` conventions — not delivery surfaces）; no store root, `.gitignore` rule or temp root added（FR-017） |
| XVIII | Grounded Naming | ✅ Pass | File and token names imitate the closest siblings and the spec's Shared Strings (`STR-001`…`STR-004`); the bilingual form `Pinning（钉住）` is carried at the definition site |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | A reader reaching the instructions ambient section sees what pinning is and where the owner is; the framework map registers all three documents |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | New guards run through the single entry with the runner's default parallel form and targeted selections; they are small structural assertions |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | No script is added or modified; reused engines keep their `--help` / `--version` and exit contracts |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | The stage anchor and rules were reloaded before core steps; direction verdicts are recorded in `test-evidence/plan-audit.md` § Direction audit（`on-track` / `correction-applied` entries）；the methodology keeps the runtime re-read loop owned by `re-anchoring-definitions.md`（FR-010） |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | The change is AI-written; review follows the merged-history AI review flow; no review ledger or approval gate is added |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | No command or skill is added; the container audit holds the surface inventory to an empty allowed delta; edited skills keep their `classification` markers |

**Gates Status**: ⚠ 1 partial — Principle IV is `Partial (justified)` under § VII's template-only clause; see Complexity Tracking. No Fail row.

**Re-check after Phase 1**: 2026-12-02 — refreshed against the landed design artifacts (`data-model.md`, six contract files, `quickstart.md`, `feature-ref.md`, § Phase 1 summary) and the delegated audit (`test-evidence/plan-audit.md`). No row changed status; row IV stays `⚠ Partial (justified)`; no Fail row exists.

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root; a plan artifact lives under `.specify/specs/<key>/`, so a plan-directory-relative link would resolve to a path that does not exist. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 强调是问题时刻的契约语句重述，不是多处内容复制

- **decision**: 「强调」只以问题时刻（problem-time）重述规则的具体契约语句实现；同一内容块的多处复制不是强调，而是被禁止的反模式。
- **antithesis**: 「多处内容复制」方案——把同一段规则原文复制到 L1、instructions 常驻节与命令模板等多个位置，以出现次数提高模型注意力；当决策点由外部宿主控制、框架无法在决策点插入文本，且维护复制比维护指针解析更便宜时，它更优——不依赖消费者打开 owner，也不依赖指针解析器。
- **binding_constraints**:
  - pole_a: 注意力目标——一条被反复忽略的高风险规则，必须在行动者做该决策的时刻看到具体契约语句，而不是泛化提醒。
  - pole_b: 单一事实源——同一规则的内容只能有一个定义点；其余位置必须按 FR-004 的钉形态集承接（成员与准入判据归该 FR，本行不复述），dated 记录除外。
- **discriminating_evidence**: 打开 `skills/external/improve-skills/references/constraint-placement.md` § Evidence basis，读取「同一内容块复制到两处」条件的实测遵从度并与「单一位置贴近生成点」条件比较；结果二值：复制条件的遵从度低于单一位置条件（则复制方案被证伪、本决策成立）或不低于（则本决策被证伪）。
- **expected_sacrifice**: SC-002 Source ↓ 强调不允许复制原文，每次强调都要回到 owner 抄写具体契约句并维护指针解析——比复制粘贴更慢、更依赖作者打开 owner；代价在该源的逐次扫描读数与逆样本运行上计收。
- **revision_trigger**: 连续两个迭代出现 ≥2 次「问题时刻重述无法插入（外部宿主控制决策点）」且 review/analyze 点名该规则被忽略 → 重开，评估受控副本的机器再生成形态；或新的放置实验推翻「复制可降低遵从度」的测得结论 → 立即重开。

### T-002 — 层模型由四个既有机制 owner 组合，而不是新造一套阶梯

- **decision**: 钉住层模型由四个既有机制 owner 组合而成并声明为封闭层令牌集；钉住 owner 只声明层令牌与语义，以路径引用各层机制，不新造阶梯。
- **antithesis**: 单一钉住阶梯方案——由钉住 owner 页面自建一个统一的层级阶梯（自有层号、预算与升降规则），读者只需学一套阶梯；当一个消费面不属于四个既有 family、或既有 owner 的层语义与钉住语义持续冲突时它更优——无需跨四份 owner 交叉阅读。
- **binding_constraints**:
  - pole_a: 层语义必须由最了解该机制的 owner 拥有——预算、形状门与披露时刻的规则不能出现第二定义点。
  - pole_b: 读者判定「钉在哪一层」必须在一次阅读内可完成——层令牌集合必须封闭、可判定。
- **discriminating_evidence**: 逐个打开 FR-003 点名的四个机制 owner（`skills/external/improve-skills/references/skill-slimming-principles.md`、`shared/workflow/symlink-model.md` + `skills/internal/manage-instructions/`、owner 页自身、`scripts/python/regen-command-copies.py`），核对每个 family 的层语义是否已在该 owner 中存在且可被路径引用；结果二值：四族全部已有 owner（组合方案成立）或任一族没有 owner（组合方案被证伪，须自建阶梯）。
- **expected_sacrifice**: SC-001 Source ↓ 层模型不携带自有机制，读者须在四份 owner 间跳转才能看到各层预算与披露规则；代价在该源的逐面断言与变异腿读数上计收。
- **revision_trigger**: 连续两个迭代出现 ≥2 次「某层令牌的含义在既有 owner 中不可解析或与钉住页冲突」的 review/analyze 记录 → 重开，评估为无主办家族补 owner 或收敛层模型；或某 family 的机制 owner 被移除/重命名 → 立即重开。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/120-pinning-methodology/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — decisions R-01…R-11, measurements M-01…M-09, findings F-01…F-09
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (6 contracts)
├── feature-ref.md       # Phase 1 output
├── test-evidence/       # Stage evidence (measurements, gates, audit, stage-status rows, frozen baselines)
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/pinning-definitions.md                 # NEW owner page: object/definition, layer tokens, pin forms, disclosure/priority, emphasis, anti-patterns, observability, boundaries, disambiguation, counting unit
shared/guidelines/pinning-guidelines.md                   # NEW guidance: when (not) to pin, layer selection, repetition form, verification, L1 budget coexistence, switch to L3
shared/patterns/pinning-pattern.md                        # NEW pattern set A–E: applicability criteria, real in-repo example, owner pointer
shared/definitions/framework-map.md                       # register the three new documents (three rows)
shared/definitions/prompt-adherence-definitions.md        # exactly one added cross-reference pointer line in § Entry（FR-009）
templates/instructions-template.md                        # NEW `## Pinning (钉住)` ambient section (summary + pointers)
.specify/instructions.md                                  # generated live section via generate-instructions.sh (additive whole-section reconcile; never hand-authored)
skills/external/create-skills/SKILL.md                    # one entry pointer bullet (design principles)
skills/external/improve-skills/references/constraint-placement.md  # one trailing entry pointer
templates/commands/skills.md                              # one entry pointer bullet
templates/commands/instructions.md                        # one entry pointer bullet
# per-tool command copies (regenerated by scripts/python/regen-command-copies.py; no .specify/templates/commands/ mirror — retired)
tests/contract/test_pinning_owner_page.py                 # NEW guard: owner faces, closed sets, counting-unit scan, mutation legs
tests/contract/test_pinning_distribution.py               # NEW guard: ambient both sides, wiring pointers, resolver, framework-map rows + no-mirror registrations, 109 containment, mirrors, command copies, container audit
tests/integration/test_pinning_fresh_init.py              # NEW guard: fresh init installs the three docs; generator emits the ambient section
tests/contract/test_fast_fail_discipline.py               # section-count literals 41/42 → 42/43 (guard copy, same batch)
```

**Structure Decision**: extends the existing "owner page → ambient summary+pointer → writer surfaces → deterministic guard" house pattern (owner: `shared/guidelines/ask-record-repeat.md`) rather than creating a new layer. The methodology documents land in the existing `shared/definitions|guidelines|patterns` trees; distribution reuses the existing mirror, copy-regeneration, instructions-generation and init mechanisms. No new top-level directory, runtime directory, store or script is added.

### Mirror Obligations

Baseline measured before the edit (2026-12-02, M-05/M-06): `sync-mirrors.py --check` rc 0 — `templates/` 23, `skills/external/` 456, `skills/internal/` 140, `agents/` 20, `scripts/` 137, `shared/` 134 files byte-identical; `regen-command-copies.py --check` rc 0. The criterion below is **no NEW drift on the pairs this spec touches**, never a pre-written absolute verdict.

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/pinning-definitions.md`, `shared/guidelines/pinning-guidelines.md`, `shared/patterns/pinning-pattern.md`, `shared/definitions/framework-map.md`, `shared/definitions/prompt-adherence-definitions.md` | `.specify/shared/definitions/…`, `.specify/shared/guidelines/…`, `.specify/shared/patterns/…`（pair `shared → .specify/shared`） | `python3 scripts/python/sync-mirrors.py --check --only shared` — no NEW drift vs baseline; `cmp` on each pair |
| `templates/instructions-template.md` | `.specify/templates/instructions-template.md`（pair `templates → .specify/templates`） | same check `--only templates` — no NEW drift; `cmp` on the pair |
| `skills/external/create-skills/SKILL.md`, `skills/external/improve-skills/references/constraint-placement.md` | `.specify/skills/create-skills/SKILL.md`, `.specify/skills/improve-skills/references/constraint-placement.md`（pair `skills/external → .specify/skills`） | same check `--only skills/external` — no NEW drift; `cmp` on each pair |
| `templates/commands/skills.md`, `templates/commands/instructions.md` | per-tool copies（`.claude/commands/`, `.qoder/commands/`, `.github/prompts/`, `.opencode/command/`, … — via `regen-command-copies.py`; NO `.specify/templates/commands/` mirror — retired） | `python3 scripts/python/regen-command-copies.py --check` — stays rc 0; regenerated copies contain the pointer line |
| `.specify/instructions.md`（generated, not a mirror pair） | regenerated by `scripts/bash/generate-instructions.sh`（additive whole-section reconcile） | `grep -c '^## Pinning (钉住)$'` = 1 in both template and live; section-count guard (`TPL_EXPECTED` / `LIVE_EXPECTED`) green; `test_instructions_section_propagation.py` green |
| `tests/`, `test-evidence/`, `notes/` | none — no mirror / no distribution duty（SC-004(d)） | no mirror duty — registered as no-mirror surfaces |

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | No existing owner page covers pinning, so the three new `shared/` documents are additive and cannot become a second definition of an existing page | M-02（no name match in `shared/{definitions,guidelines,patterns}`） | verified | — |
| EP-002 | The four wiring surfaces exist at the named paths with the anchors this plan edits, and each is mirror-identical at baseline | R-06（anchor lines read at plan time）/ M-09（touchpoint sizes）/ M-05（zero-drift baseline） | verified | — |
| EP-003 | The instructions section-count literals live in `tests/contract/test_fast_fail_discipline.py:781-782` (`TPL_EXPECTED` / `LIVE_EXPECTED`) and the propagation guard requires template headings in live | F-02 | verified | — |
| EP-004 | The live instructions section lands through the existing additive whole-section generator; init alone does not generate `.specify/instructions.md` | F-03 / F-08 | verified | — |
| EP-005 | Baseline mirror and command-copy state is zero-drift, so "no NEW drift" is measurable | M-05 / M-06 | verified | — |
| EP-006 | The touched `SKILL.md` starts shape-green and one added pointer line keeps `skill-shape.py` exit 0 | M-08；edit is one line（~120 B against a 5,000-token budget） | verified | — |
| EP-007 | The inventory member list is stable; only the `generated_at` line varies between runs | M-07 | verified | — |
| EP-008 | The fresh-init route（`copy_local_templates` + `run_generate_instructions`）reproduces init and generator behavior in a temp tree | F-08；precedent `tests/integration/test_context_management_init.py` | verified | — |
| EP-009 | Feature 109's owner page is a 186-line file whose `## Entry(入口)` section is the natural single cross-reference site | M-09；file read at plan time | verified | — |
| EP-010 | CPython `>=3.8` stdlib plus the existing pytest suffice for the new structural guards with zero new dependencies; the only test entry is `scripts/bash/run-tests.sh` | `pyproject.toml` `requires-python`（`>=3.8`）；the planned guards import only the stdlib and pytest；`scripts/bash/run-tests.sh` is the declared single entry | verified | — |

## Inherited Blockers

Dependency set: none.

Basis: this feature's obligations are defined by its own requirements. Feature 109 is cited as the owner of the adherence-reading capability and receives exactly one pointer line, but no verification row, deferred task, premise or `## Deferred` item of 109 is consumed as a dependency artifact — the plan reads 109's owner page as a code fact (EP-009), not as an inherited record set.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| IV. Test-First & Contract-Driven Implementation — `⚠ Partial (justified)` (template-only) | The feature ships no executable runtime code: the deliverables are three Markdown methodology documents, one ambient section, four pointer lines and three framework-map rows; the only executable output is the structural guard modules, which verify template content, canonical paths and structure — the exact class constitution § VII's NON-NEGOTIABLE **Template-only features** clause names. | A `✅ Pass` verdict is rejected: the clause mandates `Partial (justified)` for template-only features, and sibling template-only plans（116 and predecessors）record the same route. Declaring runtime Test-First would posit an application this feature does not ship. |

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts read from the written files, 2026-12-02):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 8 entities（E-1…E-8）, 16 invariants（I-01…I-16）, 20 validation rules（V-01…V-20） |
| Contracts | [`contracts/`](./contracts/) | 6 files, 44 clauses: `owner-page.contract.md`（C-01…C-11）, `layer-model.contract.md`（C-12…C-17）, `guidance-patterns.contract.md`（C-18…C-22）, `boundaries.contract.md`（C-23…C-28）, `distribution.contract.md`（C-29…C-36）, `guards.contract.md`（C-37…C-44） |
| Quickstart | [`quickstart.md`](./quickstart.md) | 8 scenarios（S-1…S-8: S-1–S-4 executed with captures; S-5–S-8 disclaimed per example with premises and pinning guards） |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | Feature 120 binding, delivery surfaces, mirror map, FR-001…FR-021 → clause map, SC-001…SC-008 → evidence map |
| Research | [`research.md`](./research.md) | R-01…R-11 decisions, M-01…M-09 measurements, F-01…F-09 findings |