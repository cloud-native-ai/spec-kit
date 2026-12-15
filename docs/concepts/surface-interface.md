# Surface Interface Classification（表面接口分类）

**Readers**: command and skill authors classifying a surface as external or internal.
**Reading scenario**: when deciding how a human-facing or machine-facing surface must respond.

Every command and every skill in this framework is a **surface**, and every surface has
exactly one facing. The facing decides the supported default experience; the other path may
remain available, but it is never the first and only answer.

- **Human-facing (`external`)** — a person expresses intent in natural language at a chat
  entry. The default response is human-readable: a grounded summary, a status, or one
  concrete clarifying question. A bare usage/flag matrix is never the default.
- **Machine-facing (`internal`)** — a command, skill, script or agent reaches it through a
  declared programmatic contract: an explicit invocation form, declared inputs, declared
  outputs and fail-closed failure semantics. It is never registered as a human entry.

Both faces appear in one declaration: the `classification` marker in a surface's YAML
frontmatter, carrying one of the two closed values and meaning only the facing. When a person
addresses a machine-facing surface by name from a chat entry, the carrier fails closed and
names the surface's declared human entry — or states `none` honestly — without performing any
part of the action.

The single authoritative statement — the principle, the closed vocabulary and the
`external` = `human-facing` / `internal` = `machine-facing` equivalence, the
declared-never-inferred criterion, the human response contract, the programmatic contract,
the rename/dangling rules and the boundaries — lives in one owner page:
`shared/definitions/surface-interface-definitions.md` (runtime path
`.specify/shared/definitions/surface-interface-definitions.md`). This page is a pointer; it
declares no rule of its own.

Enforcement is the read-only checker `scripts/python/surface-interface-check.py`
(runtime `.specify/scripts/python/surface-interface-check.py`): `--action check` reports the
eight closed finding kinds by name, `--action inventory` emits the derived single view, and
`--action lookup --unit-id <id>` returns one surface record with its declared `human_entry`.
The marker's key and grammar stay owned by
`shared/definitions/script-interface-definitions.md`; provenance is signalled by the
distribution-layer path alone and never inferred from the facing value.

See also: the constitution principle “Surface Interface Classification（表面接口分类）” (a
pointer), the ambient `.specify/instructions.md` section, and the per-surface declarations
(`## Default Response` for human-facing surfaces, `## Programmatic Contract` for
machine-facing ones).
