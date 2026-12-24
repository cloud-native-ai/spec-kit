# Quickstart Run — 137-file-spacetime-coordinate (T057)

- Date: 2026-12-23
- Tasks: T057 (blockedBy T054,T056)
- Source: `.specify/specs/137-file-spacetime-coordinate/quickstart.md` (S-2…S-8 executed; S-9 teardown applied)
- Working directory: worktree 137-file-spacetime-coordinate (branch `137-file-spacetime-coordinate`)
- Contract clauses carried: C-01…C-04, C-05, C-06, C-08, C-09, C-10, C-12…C-16, C-18…C-20, C-22…C-25, C-27…C-29, C-30, C-35, C-38, C-39, C-40, C-42, C-45, C-46, C-47, C-51

## Gitignore gate verdict for first-written scratch paths (before first write)

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore --repo . -- \
    .specify/.tmp/qs-137-resolve .specify/.tmp/qs-137-resolve/repo \
    .specify/.tmp/qs-137-check .specify/.tmp/qs-137-check/repo
{"results":[{"path":".specify/.tmp/qs-137-resolve","verdict":"ignored"},{"path":".specify/.tmp/qs-137-resolve/repo","verdict":"ignored"},{"path":".specify/.tmp/qs-137-check","verdict":"ignored"},{"path":".specify/.tmp/qs-137-check/repo","verdict":"ignored"}]}
check_ignore_rc=0
```

All four fixture paths classify `ignored` (matched by `.specify/.gitignore` `.tmp/`), exit 0,
queried before the first write.

## Fixtures (real temporary Git repositories under `.specify/.tmp/`)

S-4 fixture `.specify/.tmp/qs-137-resolve/repo`:

```text
$ mkdir -p .specify/.tmp/qs-137-resolve && git init -q .specify/.tmp/qs-137-resolve/repo
$ git -C .specify/.tmp/qs-137-resolve/repo config user.email qs@example.invalid
$ git -C .specify/.tmp/qs-137-resolve/repo config user.name qs
$ mkdir -p .specify/.tmp/qs-137-resolve/repo/src && printf 'alpha\n' > .specify/.tmp/qs-137-resolve/repo/src/app.py
$ git -C .specify/.tmp/qs-137-resolve/repo add src/app.py
$ git -C .specify/.tmp/qs-137-resolve/repo commit -q -m init
$ FULL=$(git -C .specify/.tmp/qs-137-resolve/repo rev-parse HEAD)
FULL=3a387c102f6dd8f651f6a44abeb0c04e517121cf
BLOB=4a58007052a65fbc2fc3f910f2855f45a4058e74
```

S-5 fixture `.specify/.tmp/qs-137-check/repo` (same content/commit shape):

```text
$ mkdir -p .specify/.tmp/qs-137-check && git init -q .specify/.tmp/qs-137-check/repo
$ git -C .specify/.tmp/qs-137-check/repo config user.email qs@example.invalid
$ git -C .specify/.tmp/qs-137-check/repo config user.name qs
$ mkdir -p .specify/.tmp/qs-137-check/repo/src && printf 'alpha\n' > .specify/.tmp/qs-137-check/repo/src/app.py
$ git -C .specify/.tmp/qs-137-check/repo add src/app.py
$ git -C .specify/.tmp/qs-137-check/repo commit -q -m init
$ FULL=$(git -C .specify/.tmp/qs-137-check/repo rev-parse HEAD)
S5_FULL=35360100e2137ab36a22e904b18c0fc01f200bca
```

The S-4 fixture commit `3a387c102f6dd8f651f6a44abeb0c04e517121cf` supplies the real 40-char lowercase
hex `<full40>` used by S-2/S-3.

## S-2 — canonical parse/format with last-`@` and zero-escaping

```text
$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --format json
{"schema_version":1,"action":"parse","locator":"file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf","filepath":"src/app.py","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","input_category":"full-commit"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://user@host/file.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --format json
{"schema_version":1,"action":"parse","locator":"file://user@host/file.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf","filepath":"user@host/file.py","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","input_category":"full-commit"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://a#b%c.md@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --format json
{"schema_version":1,"action":"parse","locator":"file://a#b%c.md@3a387c102f6dd8f651f6a44abeb0c04e517121cf","filepath":"a#b%c.md","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","input_category":"full-commit"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"a#b%c.md","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf"}' --format json
{"schema_version":1,"action":"format","locator":"file://a#b%c.md@3a387c102f6dd8f651f6a44abeb0c04e517121cf"}
rc=0
```

Readings match quickstart expectations: `src/app.py` canonical JSON without `result`; last-`@` split on
`user@host/file.py`; `#` and `%` carried literal (no percent encode/decode); format round-trips.

## S-3 — selector / legacy / format rejection and structured partition

```text
$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf#line=3" --format json
{"schema_version":1,"action":"parse","locator":"file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf#line=3","result":"invalid-locator","message":"selector is not part of a file coordinate"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "3a387c102f6dd8f651f6a44abeb0c04e517121cf:src/app.py" --format json
{"schema_version":1,"action":"parse","locator":"3a387c102f6dd8f651f6a44abeb0c04e517121cf:src/app.py","result":"invalid-locator","message":"missing scheme prefix 'file://'"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf[#<selector>]" --format json
{"schema_version":1,"action":"parse","locator":"file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf[#<selector>]","result":"invalid-locator","message":"selector is not part of a file coordinate"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"src/app.py","hash":"HEAD"}' --format json
{"schema_version":1,"action":"format","result":"invalid-locator","message":"non-canonical temporal component"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"/abs/app.py","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf"}' --format json
{"schema_version":1,"action":"format","result":"unsafe-path","message":"absolute path"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"filepath":"src/app.py","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","content_identity":"3a387c102f6dd8f651f6a44abeb0c04e517121cf"}' --format json
stdout: <empty>
stderr: path-time-positioning: malformed structured input: unknown key 'content_identity'
rc=2

$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --repo . --format json
stdout: <empty>
stderr: path-time-positioning: option --repo is not allowed for action parse
rc=2
```

Readings match quickstart expectations: selector tail and `[#<selector>]` part rejected `invalid-locator`
(exit 1); legacy `<40hex>:<path>` rejected `missing scheme prefix 'file://'` (exit 1); `format` rejects
mutable ref (`non-canonical temporal component`) and absolute path (`unsafe-path`); unknown structured key
and disallowed `--repo` are exit 2 with empty stdout.

## S-4 — resolve normalization, blob, repository context and workspace observation

```text
$ python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@HEAD" --repo .specify/.tmp/qs-137-resolve/repo --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"file://src/app.py@HEAD","filepath":"src/app.py","hash":"HEAD","commit":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"clean","input_category":"mutable-ref"}
rc=0

$ printf 'changed\n' > .specify/.tmp/qs-137-resolve/repo/src/app.py
$ python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@HEAD" --repo .specify/.tmp/qs-137-resolve/repo --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"file://src/app.py@HEAD","filepath":"src/app.py","hash":"HEAD","commit":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"dirty","input_category":"mutable-ref"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --repo .specify/.tmp/qs-137-resolve/repo --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf","filepath":"src/app.py","hash":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","commit":"3a387c102f6dd8f651f6a44abeb0c04e517121cf","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"not-applicable","input_category":"full-commit"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --locator "file://src/app.py@3a387c102f6dd8f651f6a44abeb0c04e517121cf" --repo .specify/.tmp/qs-137-resolve/repo/src --format json
{"schema_version":1,"action":"resolve","result":"not-a-git-repo","message":"repository path is not a git repository"}
rc=2

$ rm -rf .specify/.tmp/qs-137-resolve
teardown_rc=0
resolve_fixture_removed=true
```

Readings match quickstart expectations: `@HEAD` normalized to full commit with `blob` and `clean`
observation; after worktree edit still reads the commit tree (same `commit`/`blob`) and reports `dirty`;
full-commit input yields `not-applicable`; subdirectory as `--repo` yields `not-a-git-repo` exit 2.

## S-5 — check batch, duplicates and empty input

```text
$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo \
  --locator "file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca" \
  --locator "35360100e2137ab36a22e904b18c0fc01f200bca:src/app.py" --format json
{"schema_version":1,"action":"check","results":[{"index":0,"locator":"file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca","result":"resolved","input_category":"full-commit","filepath":"src/app.py","hash":"35360100e2137ab36a22e904b18c0fc01f200bca","commit":"35360100e2137ab36a22e904b18c0fc01f200bca","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"not-applicable"},{"index":1,"locator":"35360100e2137ab36a22e904b18c0fc01f200bca:src/app.py","result":"invalid-locator","message":"missing scheme prefix 'file://'"}],"summary":{"total":2,"resolved":1,"failed":1}}
rc=1

$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo \
  --locator "file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca" \
  --locator "file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca" --format json
{"schema_version":1,"action":"check","results":[{"index":0,"locator":"file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca","result":"resolved","input_category":"full-commit","filepath":"src/app.py","hash":"35360100e2137ab36a22e904b18c0fc01f200bca","commit":"35360100e2137ab36a22e904b18c0fc01f200bca","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"not-applicable"},{"index":1,"locator":"file://src/app.py@35360100e2137ab36a22e904b18c0fc01f200bca","result":"resolved","input_category":"full-commit","filepath":"src/app.py","hash":"35360100e2137ab36a22e904b18c0fc01f200bca","commit":"35360100e2137ab36a22e904b18c0fc01f200bca","blob":"4a58007052a65fbc2fc3f910f2855f45a4058e74","workspace_observation":"not-applicable"}],"summary":{"total":2,"resolved":2,"failed":0}}
rc=0

$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/qs-137-check/repo --format json
stdout: <empty>
stderr: path-time-positioning: check requires at least one --locator
rc=2

$ rm -rf .specify/.tmp/qs-137-check
teardown_rc=0
check_fixture_removed=true
```

Readings match quickstart expectations: input-order 2 results with 0-based `index`, summary
`{total:2,resolved:1,failed:1}` and exit 1; duplicate locators resolved independently (no dedup) with
summary `{total:2,resolved:2,failed:0}` exit 0; empty input exit 2 with no `resolved`.

## S-6 — declaration fact and contract 122 lines

```text
$ python3 .specify/scripts/python/declaration_reader.py --action get \
  --fact path-time-positioning --repo .
{
  "body": {
    "consumers": [
      "scripts/python/path-time-positioning.py",
      "tests/contract/test_path_time_positioning_owner.py",
      "tests/contract/test_path_time_positioning_grammar.py",
      "tests/contract/test_path_time_positioning_engine.py",
      "tests/contract/test_path_time_positioning_declarations.py",
      "tests/contract/test_path_time_positioning_wiring.py",
      "tests/integration/test_path_time_positioning_init.py"
    ],
    "fact": "path-time-positioning",
    "former_carriers": [],
    "kind": "mapping",
    "statement": {
      "actions": [
        "parse",
        "format",
        "resolve",
        "check"
      ],
      "canonical_form_tokens": {
        "filepath_hash_separator": "@",
        "scheme_prefix": "file://"
      },
      "exit_codes": {
        "input-error": "2",
        "locator-failure": "1",
        "ok": "0"
      },
      "result_categories": [
        "resolved",
        "invalid-locator",
        "unsafe-path",
        "revision-unresolvable",
        "path-absent",
        "not-a-file",
        "object-missing",
        "not-a-git-repo",
        "unreadable"
      ],
      "time_input_categories": [
        "full-commit",
        "abbreviated-commit",
        "mutable-ref"
      ],
      "workspace_observations": [
        "not-applicable",
        "clean",
        "dirty",
        "absent"
      ]
    }
  },
  "path": "shared/declarations/facts/path-time-positioning.yaml",
  "stem": "path-time-positioning"
}
rc=0

$ wc -l shared/declarations/contract.yaml
122 shared/declarations/contract.yaml
rc=0
```

Shape readings: `statement` keys exactly `actions` (4), `canonical_form_tokens` (2 keys
`scheme_prefix: "file://"`, `filepath_hash_separator: "@"`), `exit_codes`, `result_categories` (9),
`time_input_categories` (3), `workspace_observations` (4); `anchor_kinds` absent; `contract.yaml` 122
lines unchanged.

## S-7 — wiring, glossary, framework-map and mirrors

```text
$ python3 scripts/python/sync-mirrors.py --check
... (6 trees byte-identical, 6 projections ok)
ok    shared/ == .specify/shared/ (152 files, byte-identical)
sync_rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
regen_rc=0

$ grep -n '文件时空坐标(File Space-Time Coordinate)' shared/definitions/path-time-positioning-definitions.md .specify/glossary.md
shared/definitions/path-time-positioning-definitions.md:1:# 文件时空坐标(File Space-Time Coordinate)
shared/definitions/path-time-positioning-definitions.md:7:本文件是「文件时空坐标(File Space-Time Coordinate)」概念的**单一真源(single source of truth)**：...
shared/definitions/path-time-positioning-definitions.md:28:**规范双语术语(canonical bilingual term)**：`文件时空坐标(File Space-Time Coordinate)`。...
shared/definitions/path-time-positioning-definitions.md:192:**语义 owner 指针(semantic owner pointer)**：本文件 `shared/definitions/path-time-positioning-definitions.md`...
.specify/glossary.md:216:| 文件时空坐标(File Space-Time Coordinate) | 文件的时空坐标, 时空坐标, coordinate, file spacetime coordinate, spacetime coordinate, file coordinate, Path-Time Positioning（历史名称）, 文件路径的时空定位（历史名称） | 文件时空坐标:以 file://...
grep_rc=0

$ grep -n 'path-time-positioning' shared/definitions/framework-map.md
77:| 文件时空坐标(File Space-Time Coordinate) definitions | `shared/definitions/path-time-positioning-definitions.md` | owner page for the file space-time coordinate ...
78:| 文件时空坐标(File Space-Time Coordinate) declaration fact | `shared/declarations/facts/path-time-positioning.yaml` | minimal declaration fact — machine closed value domains ...
79:| 文件时空坐标(File Space-Time Coordinate) engine | `scripts/python/path-time-positioning.py` | read-only deterministic engine — parse, format, resolve and check ...
fm_rc=0
```

Readings match quickstart expectations: owner + glossary both carry the literal term, glossary is the
single updated entry; framework-map 3 rows updated with resolvable paths; mirrors/copies rc 0.

## S-8 — plan gates recomputation

```text
$ python3 .specify/scripts/python/validate-requirements.py .specify/specs/137-file-spacetime-coordinate/requirements.md
file: .specify/specs/137-file-spacetime-coordinate/requirements.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 407 lines, 32 definition rows, 8 shared strings
0 error(s), 0 warning(s)
rc=0

$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/137-file-spacetime-coordinate --repo .
pre-analyze-check: stage=plan decision=pass errors=0 advisories=10 waived=0
summary: errors=0 advisories=10 waived=0 fr=22 sc=10 tasks=61 clauses=52 files=12
rc=0

$ python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate
status: ok
  [dtr-anchor] pass (0)
  [dtr-section-missing] pass (0)
  [dtr-record-incomplete] pass (0)
  [dtr-tension-id] pass (0)
  [dtr-rejected-form] pass (0)
  [expected-sacrifice-unmapped] pass (0)
scanned: 480 lines, 5 record(s)
channel: value_domain=HIGH-or-0, high=0
0 error(s), 0 warning(s)
rc=0

$ python3 .specify/scripts/python/clause_extract.py .specify/specs/137-file-spacetime-coordinate/contracts/*.contract.md
coordinate-grammar.contract.md	form=md-bold-closed	clauses=16   (C-01…C-16)
declaration-and-wiring.contract.md	form=md-bold-closed	clauses=15   (C-38…C-52)
engine-interface.contract.md	form=md-bold-closed	clauses=21   (C-17…C-37)
rc=0   (52 unique clauses)

$ python3 scripts/python/sync-mirrors.py --check
... ok    shared/ == .specify/shared/ (152 files, byte-identical)
rc=0

$ python3 skills/external/sdd-loop-driver/scripts/overlap-check.py \
    --spec-dir .specify/specs/137-file-spacetime-coordinate --repo . \
    --json-out .specify/specs/137-file-spacetime-coordinate/test-evidence/overlap-plan.json
{"decision": "overlap", "current_spec": "137-file-spacetime-coordinate", "checked_specs": [... 119 specs ...],
 "current_paths": ["scripts/python/path-time-positioning.py", "shared/declarations/facts/path-time-positioning.yaml",
 "shared/definitions/framework-map.md", "shared/definitions/path-time-positioning-definitions.md"],
 "overlaps": [ ... 35 entries ... ]}
overlap-check: current=137-file-spacetime-coordinate checked=118 overlaps=35 decision=overlap
rc=1

$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:137-file-spacetime-coordinate"
unit_id: spec:137-file-spacetime-coordinate
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
rc=0
```

S-8 readings match the plan-stage gates: validate-requirements ok 0/0; pre-analyze plan pass 0 error /
10 expected missing-path advisories; decision-tensions ok (5 records); 52 contiguous clauses
(16+15+21); mirrors rc 0; overlap decision=overlap with 35 adjudicated overlaps (feature-ref § 7);
flow-class `execution` / `-` / `source=declaration`. The overlap-check `--json-out` refresh wrote only
the `checked_at` timestamp into `test-evidence/overlap-plan.json` (adjudicated overlap set unchanged:
35 overlaps, 4 current paths).

## Teardown and temporary-artifact boundary

- `rm -rf .specify/.tmp/qs-137-resolve` -> rc 0; `test ! -e .specify/.tmp/qs-137-resolve` true.
- `rm -rf .specify/.tmp/qs-137-check` -> rc 0; `test ! -e .specify/.tmp/qs-137-check` true.
- Temporary stderr/stdout capture files `/tmp/qs137*` were removed after use.
- No first-written fixture path remains under `.specify/.tmp/`; no tracked file outside the
  spec-subtree evidence class was changed by this run (only `test-evidence/overlap-plan.json` timestamp
  refresh via S-8 `--json-out`, inside the spec-subtree evidence class).
