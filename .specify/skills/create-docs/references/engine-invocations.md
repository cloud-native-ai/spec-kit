# Engine invocations — command forms and payload shapes

Scope: the invocation faces this skill's flows run against `.specify/scripts/docs-utils.py`, and the payload
shapes they hand it. Which step runs which action stays in `SKILL.md` § Workflow, and the engine's
`--help` is authoritative for every argument. This page relocates detail; it states no rule of its own.

## Notes lifecycle

Run from the project root (`--root .`):

```bash
python3 ${SKILL_HOME}/scripts/docs-utils.py --action scan --root .           # 分组报告 + invalid 修复建议
python3 ${SKILL_HOME}/scripts/docs-utils.py --action expire --root .         # 超期 draft → expired（绝不删除）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action clean --root .          # dry-run 候选清单
python3 ${SKILL_HOME}/scripts/docs-utils.py --action clean --yes --root .    # 人工确认后的真删除（仅 notes 区）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action archive-check --root .  # 归档完整性（target 必须存在）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action stats --root .          # 统计
```

## Validate — the finding kinds and the baseline store

`--action validate` reports reserved-name case / misuse / misplacement, the one-screen root-entry
threshold, broken links, ADR numbering and notes frontmatter. Default behavior is unchanged: output
`{"violations": [...]}`, exit 1 when violations are non-empty, exit 0 when empty; no baseline file is
loaded or probed unless `--baseline` is given explicitly.

### Baseline store

The optional baseline/exemption list is one deterministic, machine-readable JSON declaration file at
`<root>/docs/.speckit/validate-baseline.json` by default. Its schema is closed:

- top level is a JSON object with the single key `entries` (array);
- each `entries` item is a JSON object with exactly four keys: `kind`, `path`, `detail` (non-empty
  strings) and `note` (string, may be empty);
- canonical serialization is `json.dumps(..., ensure_ascii=False, indent=2)` plus a trailing newline.

A missing, unreadable, non-JSON, or schema-malformed baseline is an input error: the engine prints a
line prefixed `docs-utils: input error:` on stderr, emits no success JSON on stdout, and exits 2.
It is never treated as an empty baseline.

### Flags

- `--action validate [--baseline <FILE>]` — opt-in and read-only. Without `--baseline` the default
  output and exit stay byte-identical (`{"violations": [...]}`). With `--baseline`, the baseline path
  resolves against the caller's current working directory and the run writes nothing. Violations are
  matched to `entries` by exact identity key `(kind, path, detail)` as a one-to-one multiset:
  `known = min(violations, entries)`, `new = violations - known`, `stale = entries - known`; there is
  no normalization, prefix or fuzzy matching, and identity changes count as new. `--allow-special`
  extensions flow through the same classification.
- `--action update-baseline [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>...]` — the
  only entry that creates or updates the baseline (`validate` never writes). `--note` is accepted
  only by `update-baseline`; `--baseline` only by `validate` / `update-baseline` (other actions are
  input errors, exit 2).

### Lifecycle and payloads

- With `--baseline`, validate output keeps the full `violations` list (elements `kind` / `path` /
  `detail`, order unchanged) and adds a `baseline` object: `path` (POSIX path relative to `--root`
  when inside it, else absolute POSIX), `known` and `new` (elements `kind` / `path` / `detail`, in
  violations order), `stale` (unmatched entries with `kind` / `path` / `detail` / `note`, in file
  order), and `counts` (integers `violations` / `known` / `new` / `stale`). Exit code: `new`
  non-empty → 1, `new` empty → 0 (`known` / `stale` stay visible and non-blocking).
- `update-baseline` requires `--root` to be an existing directory (else input error, exit 2),
  validates an existing baseline strictly before writing (malformed → exit 2, no overwrite), and
  computes current violations with the same engine logic including `--allow-special`. Output JSON
  keys: `path`, `added`, `removed`, `retained` (elements `kind` / `path` / `detail` / `note`).
  Retained entries keep their existing `note` verbatim; resolved old entries are listed in `removed`;
  new or excess entries are listed in `added` with `note` from `--note` (or `""`). Written order:
  violation identity groups in first-seen order, retained before added within a group; removed entries
  are not written. The file is written canonically with auto-created parent directories, exit 0, and
  an unchanged tree is idempotent (`added` / `removed` empty, `retained` is every entry, bytes equal).

## Audit — the `--items-file` payload

`--items-file <json>` takes a **flat JSON list** of objects:

```json
[{"action": "...", "source": "...", "target": "...", "result": "..."}, ...]
```

Do NOT pass a grouped/nested object: the engine iterates the list directly and a grouped shape
crashes with a raw `AttributeError`.