# Quickstart run — 135-path-time-positioning (T085)

- line: `135-path-time-positioning` · run `r20261222T101738Z-135a` · package `pkg9` · attempt `pkg9-a1`
- date: 2026-12-22
- source: `.specify/specs/135-path-time-positioning/quickstart.md` (S-2…S-8 executed; S-9 teardown applied)
- contracts: FR-005/007/008/009/010/011/012/019 · SC-002/003/004/007
- raw capture: `.specify/specs/135-path-time-positioning/test-evidence/quickstart-run-raw.txt`
  (all commands and complete outputs below are copied verbatim from that capture)

## Gitignore gate verdict for first-written scratch paths

Run **before** the first write under `.specify/.tmp/`:

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore --repo . -- \
  .specify/.tmp/pkg9-quickstart \
  .specify/.tmp/pkg9-quickstart/fixture-clean \
  .specify/.tmp/pkg9-quickstart/fixture-dirty \
  .specify/.tmp/pkg9-quickstart/fixture-absent \
  .specify/.tmp/pkg9-quickstart/fixture-nongit
{"results":[{"path":".specify/.tmp/pkg9-quickstart","verdict":"ignored"},{"path":".specify/.tmp/pkg9-quickstart/fixture-clean","verdict":"ignored"},{"path":".specify/.tmp/pkg9-quickstart/fixture-dirty","verdict":"ignored"},{"path":".specify/.tmp/pkg9-quickstart/fixture-absent","verdict":"ignored"},{"path":".specify/.tmp/pkg9-quickstart/fixture-nongit","verdict":"ignored"}]}
check_ignore_rc=0
```

All five paths classify `ignored` (matched by `.specify/.gitignore` `.tmp/`), exit 0.

## Fixtures (real temporary Git repositories)

```bash
Q=.specify/.tmp/pkg9-quickstart
for name in fixture-clean fixture-dirty fixture-absent; do
  mkdir -p "$Q/$name/src"
  git -C "$Q/$name" init -q
  printf 'alpha\nbeta\ngamma\ndelta\nepsilon\n' > "$Q/$name/src/app.py"
  git -C "$Q/$name" add src/app.py
  git -C "$Q/$name" -c user.name=Fixture -c user.email=fixture@example.com commit -q -m "initial commit"
done
printf 'alpha\nbeta\ngamma\ndelta\nepsilon\nchanged\n' > "$Q/fixture-dirty/src/app.py"   # unstaged modification
rm -f "$Q/fixture-absent/src/app.py"                                                    # worktree deletion, index untouched
mkdir -p "$Q/fixture-nongit"
```

Real full-40 commit id in all three git fixtures: `970e6d4759b2071506f3dc4d5f38d89d01e79953`
(blob `600d48ac740e0e5904838e02446d117c410ec089`). `git -C fixture-clean status --porcelain` is empty;
`fixture-dirty` shows ` M src/app.py`; `fixture-absent` shows ` D src/app.py`.

**Non-git fixture premise note**: `.specify/.tmp/` lies inside the worktree Git repository, so a plain
directory there is still resolved by Git to the outer repository (an initial probe returned a locator-class
result rather than `not-a-git-repo`). The S-3 non-git premise therefore used a fresh temporary directory
outside any Git repository (pytest `tmp_path` analogue):
`NONGIT=$(mktemp -d "${TMPDIR:-/tmp}/pkg9-quickstart-nongit-XXXXXX")`, removed with `rmdir` after the call
(teardown rc 0).

## S-2 — parse / format and format rejection

```text
$ python3 scripts/python/path-time-positioning.py --action parse \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py#line=3" --format json
{"schema_version":1,"action":"parse","locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py#line=3","temporal_input":"970e6d4759b2071506f3dc4d5f38d89d01e79953","input_category":"full-commit","path":"src/app.py","anchor":{"kind":"line","value":"3"}}
rc=0

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"temporal":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","anchor":{"kind":"line","value":"3"}}' --format json
{"schema_version":1,"action":"format","locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py#line=3"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action format \
  --structured '{"temporal":"HEAD","path":"src/app.py"}' --format json
{"schema_version":1,"action":"format","result":"invalid-locator","message":"non-canonical temporal component"}
rc=1
```

Readings: parse returns `schema_version: 1`, `input_category: "full-commit"`, `anchor: {"kind":"line","value":"3"}`
(no repository access; note format round-trips `parse(format(x)) == x`); format emits the canonical text
locator with rc 0; format rejects mutable ref `HEAD` with `invalid-locator` / `non-canonical temporal
component` and rc 1.

## S-3 — resolve success and closed failure categories

```text
$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py","temporal_input":"970e6d4759b2071506f3dc4d5f38d89d01e79953","input_category":"full-commit","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"not-applicable"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/missing.py" --format json
{"schema_version":1,"action":"resolve","result":"path-absent","input_form":"text","locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/missing.py","message":"path absent from commit tree"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean \
  --locator "HEAD~1:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"invalid-locator","input_form":"text","locator":"HEAD~1:src/app.py","message":"unsupported temporal expression"}
rc=1

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo "$NONGIT" --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"not-a-git-repo","message":"repository path is not a git repository"}
rc=2
```

Readings: resolved carries normalized commit, blob, `anchor: null`, `workspace_observation: not-applicable`
rc 0; missing path → `path-absent` rc 1; relative expression → `invalid-locator` `unsupported temporal
expression` rc 1; non-git temp dir → `not-a-git-repo` rc 2 with no per-item `resolved`.

## S-4 — workspace observation four values

```text
$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean --locator "HEAD:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"HEAD:src/app.py","temporal_input":"HEAD","input_category":"mutable-ref","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"clean"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-dirty --locator "HEAD:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"HEAD:src/app.py","temporal_input":"HEAD","input_category":"mutable-ref","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"dirty"}
rc=0

$ python3 scripts/python/path-time-positioning.py --action resolve \
  --repo .specify/.tmp/pkg9-quickstart/fixture-absent --locator "HEAD:src/app.py" --format json
{"schema_version":1,"action":"resolve","result":"resolved","input_form":"text","locator":"HEAD:src/app.py","temporal_input":"HEAD","input_category":"mutable-ref","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"absent"}
rc=0
```

Readings: all four observation values observed — `clean` (worktree bytes == blob and index same blob),
`dirty` (unstaged modification), `absent` (worktree entry deleted, index untouched), and `not-applicable`
(immutable full commit id, S-3 first call). Resolution always uses the commit blob (`600d48ac…`), never the
working-tree content.

## S-5 — check batch, duplicates and empty input

```text
$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py" \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py" --format json
{"schema_version":1,"action":"check","results":[{"index":0,"locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py","result":"resolved","temporal_input":"970e6d4759b2071506f3dc4d5f38d89d01e79953","input_category":"full-commit","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"not-applicable"},{"index":1,"locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py","result":"resolved","temporal_input":"970e6d4759b2071506f3dc4d5f38d89d01e79953","input_category":"full-commit","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"not-applicable"}],"summary":{"total":2,"resolved":2,"failed":0}}
rc=0

$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean --format json
path-time-positioning: check requires at least one --locator
rc=2
stdout_bytes=0

$ python3 scripts/python/path-time-positioning.py --action check \
  --repo .specify/.tmp/pkg9-quickstart/fixture-clean \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py" \
  --locator "970e6d4759b2071506f3dc4d5f38d89d01e79953:src/missing.py" --format json
{"schema_version":1,"action":"check","results":[{"index":0,"locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/app.py","result":"resolved","temporal_input":"970e6d4759b2071506f3dc4d5f38d89d01e79953","input_category":"full-commit","commit":"970e6d4759b2071506f3dc4d5f38d89d01e79953","path":"src/app.py","blob":"600d48ac740e0e5904838e02446d117c410ec089","anchor":null,"workspace_observation":"not-applicable"},{"index":1,"locator":"970e6d4759b2071506f3dc4d5f38d89d01e79953:src/missing.py","result":"path-absent","message":"path absent from commit tree"}],"summary":{"total":2,"resolved":1,"failed":1}}
rc=1
```

Readings: duplicates are not merged — two results with `index` 0 and 1, both `resolved`, summary
`{"total":2,"resolved":2,"failed":0}` rc 0; empty input exits 2 with stderr diagnostic
`check requires at least one --locator` and 0 stdout bytes (no `resolved`); mixed valid+failing batch keeps
input order (`index` 0 resolved, `index` 1 path-absent), summary resolved 1 / failed 1, rc 1.

## S-6 — declaration fact reader

```text
$ python3 .specify/scripts/python/declaration_reader.py --action get --fact path-time-positioning --repo .
{ ... full JSON in test-evidence/quickstart-run-raw.txt ... }
rc=0
```

Key readings from the returned JSON: `fact: "path-time-positioning"`, `kind: "mapping"`,
`former_carriers: []`; statement keys with exact counts — `actions`: 4, `anchor_kinds`: 3,
`time_input_categories`: 3, `result_categories`: 11, `workspace_observations`: 4,
`canonical_form_tokens`: 6, `exit_codes`: 3; `consumers`: 7 entries (engine + six guard modules).

## S-7 — wiring, mirrors and distribution

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (146 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (152 files, byte-identical)
rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0

$ grep -n "path-time-positioning" shared/definitions/framework-map.md
77:| Path-Time Positioning definitions（文件路径的时空定位） | `shared/definitions/path-time-positioning-definitions.md` | owner page for file path spatiotemporal positioning — definition and components, live path reference vs time-frozen reference boundary, canonical form/variants/escaping, content anchors and content identity, time/object/repository semantics, resolution and validation semantics, adjacent-concept boundary table, framework-surface adoption classification table, compatibility/migration/non-goals, and declaration/engine pointers (framework source: `shared/definitions/`) |
78:| Path-Time Positioning declaration fact | `shared/declarations/facts/path-time-positioning.yaml` | minimal declaration fact — machine closed value domains for the path-time positioning mechanism, registered in `shared/declarations/contract.yaml` and read through `scripts/python/declaration_reader.py` (framework source: `shared/declarations/facts/`) |
79:| Path-Time Positioning engine | `scripts/python/path-time-positioning.py` | read-only deterministic engine — parse, format, resolve and check actions with text or JSON output, exit codes 0/1/2, zero disk writes and no network; reads the declaration fact at startup (framework source: `scripts/python/`) |
grep_rc=0
```

Readings: `sync-mirrors.py --check` rc 0 with zero drift (file counts grew by the 3 new product files:
scripts 145→146, shared 150→152 vs plan baseline), `regen-command-copies.py --check` rc 0; framework-map
has exactly 3 hits, each with 4 `|` (three columns) and each path resolves (`True`).

## S-8 — plan gates recomputation

```text
$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py \
  --spec-dir .specify/specs/135-path-time-positioning --stage plan --repo .
pre-analyze-check: stage=plan decision=pass errors=0 advisories=16 waived=0
{"stage": "plan", "decision": "pass", "findings": [...16 missing-path advisories...],
 "summary": {"errors": 0, "advisories": 16, "waived": 0, "fr": 23, "sc": 10, "tasks": 90,
             "clauses": 62, "files": 13}, "checked_at": "2026-12-22T15:20:23Z"}
rc=0

$ python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/135-path-time-positioning
spec: .specify/specs/135-path-time-positioning
status: ok
  [dtr-anchor] pass (0)
  [dtr-section-missing] pass (0)
  [dtr-record-incomplete] pass (0)
  [dtr-tension-id] pass (0)
  [dtr-rejected-form] pass (0)
  [expected-sacrifice-unmapped] pass (0)
scanned: 534 lines, 4 record(s)
channel: value_domain=HIGH-or-0, high=0
0 error(s), 0 warning(s)
rc=0

$ python3 scripts/python/clause_extract.py .specify/specs/135-path-time-positioning/contracts/*.contract.md
declaration-and-wiring.contract.md	form=md-bold-closed	clauses=14   (C-49…C-62)
engine-interface.contract.md	form=md-bold-closed	clauses=15          (C-34…C-48)
grammar-and-anchors.contract.md	form=md-bold-closed	clauses=19        (C-15…C-33)
positioning-semantics.contract.md	form=md-bold-closed	clauses=14       (C-01…C-14)
rc=0   # 14+15+19+14 = 62 clauses

$ python3 skills/external/sdd-loop-driver/scripts/overlap-check.py \
  --spec-dir .specify/specs/135-path-time-positioning --repo . \
  --json-out .specify/.tmp/pkg9-quickstart/overlap-requickstart.json
{"decision": "overlap", "current_spec": "135-path-time-positioning", ...}
rc=1   # overlap-check contract exit code for decision=overlap (matches plan baseline plan-gates.txt rc=1; script ran normally)
# readings: checked_specs=116, current_paths=21, overlaps=203 (same-path 152 / nested-path 51),
# decision=overlap; scratch sha256 45dc22b4… vs plan evidence sha256 8ace8f10…
# JSON equal except `checked_at` timestamp (2026-12-22T15:20:31Z vs 2026-12-22T11:18:18Z) →
# `overlap-plan.json` left untouched (recomputation written to scratch only).

$ python3 .specify/scripts/python/validate-requirements.py .specify/specs/135-path-time-positioning/requirements.md
file: .specify/specs/135-path-time-positioning/requirements.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 462 lines, 33 definition rows, 6 shared strings
0 error(s), 0 warning(s)
rc=0
```

Readings: four S-8 gate commands recomputed `rc=0` green (pre-analyze pass 0 errors; decision-tensions ok;
clause_extract 62 clauses; requirements validator ok 0 errors 0 warnings), and `overlap-check` exited
`rc=1` by contract with `decision=overlap` — same decision and overlap readings as the plan baseline
(21 current paths / 203 overlaps; JSON identical apart from the `checked_at` timestamp).
`overlap-check` output went to a scratch JSON so the plan evidence file was not overwritten.

## S-9 — teardown

```bash
# remove temporary git fixtures and scratch captures (all under the ignored pkg9 scratch dir)
rm -rf .specify/.tmp/pkg9-quickstart
# non-git temp dir was already removed right after its call:
#   rmdir "$NONGIT"  → teardown_nongit_rc=0
test -e .specify/.tmp/pkg9-quickstart; echo "scratch_exists_rc=$?"   # rc=1 (absent)
```

- All temporary fixtures (`fixture-clean`, `fixture-dirty`, `fixture-absent`, `fixture-nongit`,
  `overlap-requickstart.json`, raw captures) were deleted; `.specify/.tmp/pkg9-quickstart` no longer exists.
- No writes to the main repository working tree, index, refs or objects beyond the spec-tree evidence;
  `.specify/specs/135-path-time-positioning/test-evidence/overlap-plan.json` untouched; `.specify/trigger/index.json`
  untouched.
- Engine invocations themselves are read-only (zero bytecode/cache/lock/temp writes, per SC-003 guards).
