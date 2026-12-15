# `/speckit.status`

Answer "what is running right now?" from state artifacts that already exist — a bounded current-state digest, the reporting-obligation guard's verdicts, or one attributed status line. A thin entry that delegates every read, every bound and every verdict to one deterministic script and carries no rendering logic of its own.

- **Source of truth**: `templates/commands/status.md`
- **Engine**: `scripts/python/status-digest.py` (stdlib only; three actions)
- **Owner**: `shared/guidelines/reporting-obligations.md` § 九 · 当前态摘要契约 (Digest contract)
- **Contract**: `.specify/specs/088-speckit-visualization/contracts/status-digest.contract.md` (C-41)

**Readers**: developers and agents invoking `/speckit.status` — 现状摘要入口：委托 status-digest.py 读取既有状态，输出有界摘要/守卫判定/单行状态；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.status` 的用途（现状摘要入口：委托 status-digest.py 读取既有状态，输出有界摘要/守卫判定/单行状态）、语法、执行流程、产物与退出行为时。

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/status.md` 的 `classification` 标记。

## Syntax

```text
/speckit.status [digest|guard|report] [options]
```

## Actions (closed set)

| Action | Invocation | What it answers |
|--------|------------|-----------------|
| `digest` | `python3 scripts/python/status-digest.py --action digest [--cap <n>]` | the bounded current-state summary — what is running, how old each entry's last activity is, what was omitted |
| `guard` | `python3 scripts/python/status-digest.py --action guard [--line-set <path>] [--roster <path>]… [--carrier <value>]` | the mechanically decidable propositions of the reporting obligation, each with a named status |
| `report` | `python3 scripts/python/status-digest.py --action report --structure <slug> --run-stamp <stamp> --position … --delta … --remainder …` | one attributed, single-line status report in the owner's four content elements plus the profile in force |

## Inputs the script resolves for itself

The registry directory — resolved in the order `$SPECIFY_LINE_REGISTRY_DIR` → `$XDG_STATE_HOME/spec-kit/lines` → `~/.local/state/spec-kit/lines` — the workspace whose entries are listed (the current directory unless `--workspace` says otherwise), and the registry entries' declared triplet paths. `--cap` overrides the script's declared cap for one invocation; `--help` lists the guard and report inputs.

## Exit statuses (closed set)

| Action | `0` | `1` | `2` | `3` |
|--------|-----|-----|-----|-----|
| `digest` | a digest was rendered | — | input error | nothing active — the explicit `nothing-running` rendering |
| `guard` | zero findings | at least one finding | input error | — |
| `report` | one status line was rendered | — | input error | — |

Run the action the input selects, print the script's output verbatim, and report its exit status. Do **not** paraphrase a digest, re-render a line, re-judge a proposition, or soften `nothing-running` into an empty result: an idle repository answers explicitly with status `3`. The `digest` and `guard` outputs are echo-class; `report` is a reporting line owned by `shared/guidelines/reporting-obligations.md`. Never delegate this command to a subagent.

## Single source

Line visibility comes solely from the Line Registry — the digest's liveness probe is limited to PIDs already recorded on a registry entry and never discovers an unregistered process; the obligation itself is owned by `shared/guidelines/reporting-obligations.md` § 九.

## Related

- Command template: `templates/commands/status.md`
- Status engine: `scripts/python/status-digest.py`
- Measurement report: [`measure.md`](measure.md)
