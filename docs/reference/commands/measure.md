# `/speckit.measure`

Answer "what did this window cost, per unit?" from the exec-quant store — a read-only measurement report over a declared half-open window and selection. A thin entry that delegates every read, every figure and every exclusion count to one deterministic script and carries no rendering logic of its own.

- **Source of truth**: `templates/commands/measure.md`
- **Engine**: `scripts/python/measure.py` (stdlib only; writes nothing, spawns nothing, reads the store only through the engine's own read path)
- **Store engine**: `scripts/python/exec-quant.py`
- **Contract**: `.specify/specs/088-speckit-visualization/contracts/measure-report.contract.md` (C-53…C-62)

**Readers**: developers and agents invoking `/speckit.measure` — 测量入口：委托 measure.py 只读统计 exec-quant 每单元耗时/令牌/调用；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.measure` 的用途（测量入口：委托 measure.py 只读统计 exec-quant 每单元耗时/令牌/调用）、语法、执行流程、产物与退出行为时。

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/measure.md` 的 `classification` 标记。

## Syntax

```text
/speckit.measure [summary|json] [--since <start> --window <span>] [--unit <id>/<type>]… [--cap <n>]
```

`--since`/`--window` must be given together or neither; an unbounded run measures all records.

## Actions (closed set)

| Action | Command form | Returns |
|--------|--------------|---------|
| `summary` | `python3 scripts/python/measure.py --action summary [--since <start> --window <span>] [--unit <id>/<type>]… [--cap <n>]` | the human-readable report — resolved window, selection, printed cap, per-unit figures with provenance, the exclusion counts |
| `json` | `python3 scripts/python/measure.py --action json …` | the same computed result under the exact top-level key set the contract owns |

## What the script resolves on its own

The store location under the workspace (the current directory unless `--workspace` says otherwise), the per-unit record cap (its declared default, printed on every run), the newest-record selection and the exclusion classification. This command passes none of them.

## Exit statuses (closed four-value set)

| `0` | `1` | `2` | `3` |
|-----|-----|-----|-----|
| a report was rendered (including `0 figures measurable` when every quantity is not-evaluated) | any other failure | input error — the offending value echoed | nothing to analyse — the explicit `no measurements` rendering |

Run the action the input selects, print the script's output verbatim, and report its exit status. Do **not** paraphrase a figure, re-render a row, or soften `no measurements` into an empty result: a store with no matching record answers explicitly with status `3`. The `summary` output is echo-class; the `json` action is a machine channel and is not a user-facing block. Never delegate this command to a subagent.

## Related pages

- Source template: `templates/commands/measure.md`
- Store reader: `scripts/python/exec-quant.py`
- Status digest companion: [`status.md`](status.md)
