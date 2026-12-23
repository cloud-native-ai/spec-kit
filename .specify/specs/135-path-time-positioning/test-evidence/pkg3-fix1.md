# pkg3-fix1 — repair new guard test fixtures (135-path-time-positioning)

## Trigger

pkg3 executor returned `ANOMALY`; driver reproduced it. Four defects in the new
contract-guard test fixtures/helpers caused correct engine behavior to be
misjudged as failing:

1. `_make_repo` ran `git mv old/name.txt new/name.txt` without creating the
   `new/` directory (rc=128).
2. `_parse` / `_format` helpers in the engine test omitted `--format json`
   while callers read stdout via `_json(...)`.
3. The `unreadable` assertion in the repository-discovery test ran after the
   fixture directory permissions had already been restored to `0755`.
4. The second commit of the engine fixture dropped the index-only `160000`
   gitlink `submod`, so `c2` no longer contained that path for the
   `not-a-file` assertion.

## Fixes

- `tests/contract/test_path_time_positioning_grammar.py:188`
  Added `(repo / "new").mkdir()` before `git mv` in `_make_repo`.
- `tests/contract/test_path_time_positioning_engine.py:104-115`
  Added `--format json` to the `_parse` and `_format` helpers. Default-text
  output assertions (C-35/C-36) remain unchanged and continue to invoke `_run`
  directly.
- `tests/contract/test_path_time_positioning_engine.py:218,222`
  Added `(repo / "new").mkdir()` before `git mv`, and re-added the `submod`
  gitlink via `git update-index --add --cacheinfo 160000,<sub_sha>,submod`
  after the second `git add -A`, before the second commit.
- `tests/contract/test_path_time_positioning_engine.py:1290-1310`
  Moved the `_check(..., unread)` assertion inside the `chmod 0` window so it
  exercises `unreadable` (exit 2) before permissions are restored in `finally`.

No assertions were weakened or removed; the engine implementation and all
owner/fact/contracts/plan-owned artifacts were untouched.

## Verification

Command:

```
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_grammar.py tests/contract/test_path_time_positioning_engine.py
```

Result (raw output saved to `test-evidence/pkg3-fix1.txt`):

```
31 passed in 8.42s
```

12 grammar tests + 19 engine tests passed.
