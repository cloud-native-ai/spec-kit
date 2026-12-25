# Quickstart Rehearsal — Feature 140 (T051, pkg6)

- **Date**: 2026-12-25 (UTC 2026-12-25T12:35Z–12:37Z)
- **Stage**: implement (pkg6, T051) | Run: `r20261225T072425Z-140a`
- **Quickstart**: `.specify/specs/140-legacy-cleanup-boundaries/quickstart.md` (S-1…S-10)
- **Sanctioned temp root**: `.specify/.tmp/qs-140-*`
- **Pre-write ignore check** (`python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/.tmp/qs-140-rehearsal`): `{"results":[{"path":".specify/.tmp/qs-140-rehearsal","verdict":"ignored"}]}`, rc 0 (`.specify/.gitignore` `.tmp/` rule); first scratch write followed the check.
- **Workspace**: `.specify/.tmp/sdd-loop/worktrees/140-legacy-cleanup-boundaries` (sole write area).
- **Test entry**: `PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh ... --serial` (unique entry; no `--full`).

## S-1 — Plan-stage read-only baseline (route (a)): re-confirmed on current tree

Commands executed (verbatim from quickstart S-1):

1. `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:140-legacy-cleanup-boundaries"`
   → `unit_id: spec:140-legacy-cleanup-boundaries`, `flow_class: execution`, `flow_type: -`, `source: declaration`, `marker: null`; rc 0. (matches expected)
2. `python3 .specify/scripts/python/validate-requirements.py .specify/specs/140-legacy-cleanup-boundaries/requirements.md`
   → `status: ok`, 7 checks pass, `scanned: 414 lines, 34 definition rows, 0 shared strings`, `0 error(s), 0 warning(s)`; rc 0. (matches expected)
3. `python3 .specify/scripts/python/sync-mirrors.py --check`
   → rc 0: `OK: all per-tool command copies match the source templates.`; `templates/` 22, `skills/external/` 540, `skills/internal/` 163, `agents/` 20, `scripts/` 148, `shared/` 153 byte-identical; 6 projections (`bash-version-guard` ×3, `python-version-bridge` ×3) ok. (matches expected)

**Teardown**: none (read-only).

## S-2 — Three new candidate predicates and priority matrix (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "agent_dir_symlink_lexical_and_no_descent or manifest_priority_and_hash_gate or unregistered_agent_render_roster_and_patterns" --serial
```

Observed: `rc=0`; `3 passed, 9 deselected in 0.20s` — covering directory-symlink lexical/no-descent + ancestor-symlink zero-touch, manifest priority/hash gate (incl. dual valid+illegal key fixture and directory/FIFO wrong-type retention), and unregistered roster-slug render patterns with `(path, kind)`/`(path, reason)` ordering and mutual exclusion. Fixtures built under pytest `tmp_path`.
**Teardown**: pytest `tmp_path` auto-cleaned (S-10 no residue).

## S-3 — `.claudeignore` / `.copilotignore` digest families (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "ignore_digest_families" --serial
```

Observed: `rc=0`; `1 passed, 11 deselected in 0.14s` — two-family four digests classified `removed-ignore-file`, modified content retained `digest-mismatch`, cross-family no match, symlink/dir retained `wrong-type`, digest literals pinned inside `OBSOLETE-ASSET-REGISTRY` (single-source guard cross-check in S-9).
**Teardown**: pytest `tmp_path` auto-cleaned.

## S-4 — Plain-file instruction aliases and skills alias boundary (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "plain_file_instruction_alias_byte_gate or skills_alias_non_symlink_preserved" --serial
```

Observed: `rc=0`; `2 passed, 10 deselected in 0.17s` — byte-equal instruction alias `removed-compat-alias-file`; byte mismatch / invalid or unusable reference `digest-mismatch`; directory form `wrong-type`; seven exact-target symlink gates unchanged; three skills alias non-symlink forms preserved with content hash unchanged.
**Teardown**: pytest `tmp_path` auto-cleaned.

## S-5 — Empty-ancestor prune to removed product root with failure stop (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "empty_ancestor_prune_to_product_root or product_root_prune_boundaries_and_failure_stop" --serial
```

Observed: `rc=0`; `2 passed, 10 deselected in 0.15s` — fixture A prunes empty ancestors incl. shared product root `.claude` bottom-up and root-level candidates do not prune project root; unrelated pre-existing empty dir retained; fixture B retains non-empty product roots/user settings/user files/`.qoder/`/`.dsh/`/archive dir; fixture C injected `os.rmdir` `OSError` skips only that ancestor while other dirs in D succeed; ancestor-symlink dirs never enter D; write-path manifest cleanup runs before prune.
**Teardown**: pytest `tmp_path` auto-cleaned.

## S-6 — migrate dry-run zero write and apply archive-first (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "migrate_dry_run_zero_write_and_apply_prunes" --serial
```

Observed: `rc=0`; `1 passed, 11 deselected in 6.14s` — dry-run `outcome=planned`/exit 1 with zero tree diff and no receipt; apply exit 0/`applied`, legacy item `status=done` with `archiveTo` under `.specify/archive/migrate/<run-id>/`, original removed, empty ancestors/product roots `.github`/`.opencode` pruned while `.claude`/`.claude/agents` preserved by user content and hand-edited agent, `legacy-preserved: <path> (<reason>)` notes present.
**Teardown**: pytest `tmp_path` auto-cleaned (S-10 no residue).

## S-7 — Preserved reasons, closed-set reasons and ordering (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "preserved_reasons_and_reporting" --serial
```

Observed: `rc=0`; `1 passed, 11 deselected in 5.91s` — init `summary.preserved` and terminal output `"<path> (<reason>)"`, migrate plan/receipt notes `"legacy-preserved: <path> (<reason>)"`, five-value reason closed set, `(path, reason)` sort, at most one per path; preserved-only dry-run `clean`/exit 0; preserved+candidates `planned`/exit 1; illegal manifest key on `rejected:`/`refuse` channel (not counted as preserved; lexically targeted child protected unless valid manifest hit; retained illegal key keeps apply `blocked`/exit 3 idempotent reading).
**Teardown**: pytest `tmp_path` auto-cleaned.

## S-8 — Same-source decision, dedup and idempotence (route (b))

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "init_migrate_same_source_and_surface_union or init_and_migrate_idempotence" --serial
```

Observed: `rc=0`; `2 passed, 10 deselected in 15.39s` — init cleanup and migrate planner candidate `{path, kind}` sets equal; multi-surface deduped/sorted; apply then dry-run shows no legacy candidates (retained illegal-key refuse stable); second init/migrate no candidates/zero tree change; converged workspace exits success; retained illegal manifest key keeps `blocked`/exit 3 with stable refuse/preserved sets and zero changes.
**Teardown**: pytest `tmp_path` auto-cleaned.

## S-9 — Single-source guard, mutation drill and historical read-only (route (a) + (b))

Route (a) read-only command:

```bash
python3 - <<'PY'
import subprocess
out = subprocess.run(
    ["git", "diff", "--name-only", "4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c", "--",
     ".specify/specs/138-agent-support-rebalance/requirements.md"],
    capture_output=True, text=True, check=True)
print("138_diff_lines=%d" % len(out.stdout.strip().splitlines()))
PY
```

Observed: `138_diff_lines=0`. (matches expected; read-only)

Route (b) guard:

```bash
PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_single_source_guard_contract.py --serial
```

Observed: `rc=0`; `3 passed, 2 warnings in 4.21s` — `test_registry_region_constants_and_source_pins`, `test_no_second_registry_literal_in_production_surface`, `test_mutation_drill_flips_red_and_restores_green` (mutation drill on a temporary copy restored green; real source tree untouched; drill evidence recorded in `test-evidence/mutation-drill.txt`).
**Teardown**: none (read-only; mutation in temp copy cleaned by the test/pkg5 teardown).

## S-10 — Unified teardown (route (a) only)

Pre-teardown probe while the rehearsal scratch root existed: `ls -d .specify/.tmp/qs-140-* 2>/dev/null | wc -l` → `1` (the sanctioned `.specify/.tmp/qs-140-rehearsal` created after the pre-write ignore check).

Teardown executed:

```bash
rm -rf .specify/.tmp/qs-140-*
ls -d .specify/.tmp/qs-140-* 2>/dev/null | wc -l
```

Observed: `residual_count=0` (the quickstart S-10 route (a) readout); `git status --short` 0 lines after teardown; no residual `.specify/.tmp/qs-140-*` path and no cleanup-produced change.

**Route (b) verdict**: S-2…S-9 all observed as expected (all guard nodes green; S-9 single-source guard 3/3 pass incl. mutation drill; 138 requirements diff 0).
