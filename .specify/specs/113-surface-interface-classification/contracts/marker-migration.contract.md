# Contract: 标记语义迁移与零回归（marker-migration）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-002, FR-012
**载体**: `shared/definitions/script-interface-definitions.md` §1.5 与 `## Declared Exceptions`；`scripts/python/script-interface-check.py`；新所有者页的等价声明。

本契约规定 `classification` 标记如何从旧的来源/分发读法迁移到单一「面向」语义，旧消费者如何处置，以及这次迁移如何被证明为零回归。它不规定分类的日常声明（归 `surface-classification.contract.md`）。

## 条款

- **C-501** (single meaning): `classification` MUST carry exactly one meaning — the surface's facing — and the old provenance/distribution reading MUST be retired; no surface, consumer or document may read the marker as "third-party/upstream" after this change. (FR-002)
- **C-502** (provenance test replacement): `script-interface-definitions.md` §1.5's third-party test MUST become the distribution-layer path alone (the script sits under `skills/external/<name>/`); the marker limb MUST be removed, and any skill in that tree declaring `internal` becomes an illegal `layer-conflict` handled by the classifier. (FR-002)
- **C-503** (old consumer migration): `script-interface-check.py` MUST drop `_skill_declares_external()` from the `## Declared Exceptions` recompute and MUST update `EXCEPTION_LIMBS` and the `--emit-rule` body so the rule no longer names the marker; the owner page's marker bullet is removed from the recompute list and the remaining three recompute conditions stay unchanged. (FR-002)
- **C-504** (equivalence declared once): the equivalence `external` = `human-facing` and `internal` = `machine-facing` MUST be declared exactly once on the new owner page; `script-interface-definitions.md` keeps only the key and grammar and points at that meaning. (FR-002)
- **C-505** (zero-regression equivalence): the migration MUST be measured over the full skill surface set (the provenance test applies to skills; commands carry no provenance role) by comparing the old test (path ∧ marker `external`) with the new test (path) and MUST record every divergent row; the measured divergence on the current tree MUST be zero, and any future divergence MUST be an explicit recorded decision, not a silent reclassification. (FR-012)
- **C-506** (substitution record): the migration MUST be recorded as an intentional substitution under FR-012 with its affected tests (`test_script_interface_contract.py` marker-limb / `--emit-rule`, any fixture that declared the marker limb), and the record MUST state what was replaced, why, and the evidence that no machine contract changed. (FR-012)
- **C-507** (no second attribute): the migration MUST NOT add a provenance field, a second classification attribute, a second data file or a parallel marker; the only signal available for provenance is the distribution layer path. (FR-002)
- **C-508** (downstream semantics): a downstream installation MUST NOT silently inherit the old provenance meaning; after refresh, a client tree without a classification token is a `missing-classification` finding until the generated copies carry it, and the documentation of the substitution MUST name re-initialization as the path to the new semantics. (FR-002, FR-012)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-501 | FR-002 | `test_surface_interface_contract.py::test_marker_single_meaning` |
| C-502 | FR-002 | `test_script_interface_contract.py::test_1_5_path_only` |
| C-503 | FR-002 | `test_script_interface_contract.py::test_emit_rule_without_marker_limb` |
| C-504 | FR-002 | `test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once` |
| C-505 | FR-012 | `test_marker_migration_equivalence.py::test_zero_divergence_on_current_tree` (batch evidence) |
| C-506 | FR-012 | batch evidence: substitution record in `feature-ref.md` and the rollout evidence file |
| C-507 | FR-002 | `test_surface_interface_contract.py::test_no_second_attribute_or_file` |
| C-508 | FR-002, FR-012 | `test_surface_interface_check.py::test_client_missing_token_is_finding` |

## 守卫义务

- The equivalence measurement is a read-only run over the inventoried tree, emitted in the batch evidence with the old and new verdicts side by side; it MUST NOT be a hand-written table.
- The §1.5 edit and the checker edit land in the same batch (B0) so no intermediate state reads the marker as provenance.
- The substitution record names the old behavior, the new behavior, the tests updated and the zero-regression measurement; it is referenced from the batch evidence and the Feature detail.