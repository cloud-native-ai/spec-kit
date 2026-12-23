# repair-r1 notes — 129-docs-evidence-gate

- line: `129-docs-evidence-gate` · run: `r20261216T075246Z-129a` · stage: `repair-r1` · date: 2026-12-16
- scope: analyze round 1 joint repair — 3 confirmed HIGH (`a1-F003`, `a2-F001`, `a3-F001`); gate readings in `test-evidence/repair-r1-gates.txt`.

## Confirmed HIGH dispositions

| ID | Disposition | Files touched |
|----|-------------|---------------|
| `a1-F003` | `engine-invocations.md` § Validate is explicitly the owner authoring surface allowed to add/update baseline schema & flag sections; "necessary pointer additions only" is scoped to the remaining existing owner pages (e.g. `SKILL.md` and other reference docs). Synced FR-014, 显式排除项, A-04, A-06, A-10, Q5 (requirements.md); C-09 / C-22 (contracts). | `requirements.md` (FR-014, 显式排除项, A-04, A-06, A-10, Q5), `contracts/expression-gates-wiring.contract.md` (C-22), `contracts/validate-baseline.contract.md` (C-09) |
| `a2-F001` | "Empty string" closed-schema error scoped to `kind`/`path`/`detail`; `note` explicitly allows empty string across E-6, E-7, E-9, V-07, V-10; C-09 traceability row aligned. | `data-model.md` (E-6 `schema_closed`, V-07), `contracts/validate-baseline.contract.md` (C-09 traceability row) |
| `a3-F001` | "Same day" day-axis referent defined: new content commit `%cs` equals the pre-commit as-of baseline date (untracked: HEAD commit date; tracked content change: file's latest content commit `%cs`; equivalently baseline unchanged). Same-day commits MUST keep the four readings identical; cross-day commits advance the baseline and `as-of` in `[old baseline, commit date)` flips to `as-of-stale` per existing as-of semantics (allowed, deterministic); parity otherwise holds when `as-of` is on the same side of both baselines (`< min(...)` or `≥ max(...)`). Pointer-only commits never advance the baseline. Synced C-03/C-04/C-05/C-19, C-17(b), data-model E-10 `same_day`, and minimal requirements wording (a1-F002 same-source). | `contracts/evidence-face.contract.md` (C-03, C-04, C-05, traceability), `contracts/expression-gates-wiring.contract.md` (C-17(b), C-19), `data-model.md` (E-10 `same_day`), `requirements.md` (FR-004, FR-012 Q4, A-05, Q4, SC-005, Edge Case 跨日, Q1), `quickstart.md` (S-1 step 4) |

## Checklist note

- `checklists/requirements-quality-2026-12-16.md` CHK025 is a dated checklist whose unchecked lines are preserved append-only (per its own `Checklist history` note); it was NOT edited in place. Normative wording was fixed in `requirements.md` / `contracts/` as listed above.

## Deferred (unverified MEDIUM/LOW; not blocking this repair)

- `a1-F001` (MEDIUM after downgrade), `a1-F004`, `a1-F005`, `a1-F006`, `a1-F007`, `a1-F008`, `a1-F009`, `a1-F010`, `a1-F011`, `a1-F012`, `a1-F013`, `a1-F014`, `a1-F015`
- `a2-F002`, `a2-F003`, `a2-F004`, `a2-F005`, `a2-F006`, `a2-F007`, `a2-F008`, `a2-F009`
- `a3-F002`, `a3-F003`, `a3-F004`, `a3-F005`, `a3-F006`, `a3-F007`, `a3-F008`, `a3-F009`, `a3-F010`, `a3-F011`
- `a1-F002` (downgraded MEDIUM): core day-axis wording aligned in FR-004 / FR-012 Q4 / A-05 / Q4 / SC-005 / Edge Cases / Q1 / quickstart; SC-002 carries no post-commit parity claim and was left unchanged.
