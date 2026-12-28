# `/speckit.sanitize` — Sanitize Command

**Readers**: developers and agents invoking `/speckit.sanitize` — 框架资料卫生治理：检测过期残留并按两级判据清理；含记录消费回收、序号重排与布局收敛 lane；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.sanitize` 的用途（框架资料卫生治理：检测过期残留并按两级判据清理；含记录消费回收、序号重排与布局收敛 lane）、语法、执行流程、产物与退出行为时。

Framework material hygiene: detects stale/residual and redundant materials (semantic claims vs repository evidence), runs deterministic correctness checks (dead references, index↔store consistency, compat symlink health, mirror drift, legacy configuration cleanup and repair), persists findings with a `pending` lifecycle state, and executes confirmation-gated cleanup (delete/archive destructive; reversible repairs automatic).

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/sanitize.md` 的 `classification` 标记。

## Execution Flow

```text
/speckit.sanitize [check] [--lane materials|retention|renumber|layout|all] [--roots <csv>] [--auto-reversible]
```

**Materials lane (default)** — seven stages: Preflight → Collect → Judge → Present → Confirm → Apply → Wrap-up. Its deterministic checks include **legacy-config cleanup and repair**: accumulated `.migration-backups/`, `.specify/skills/.migration-backups/`, `.specify/agents/.backups/` are `archive` findings; root `.gitignore`, `.specify/.gitignore`, `.codexignore` and active instruction carriers (`.specify/instructions.md`, `.qoder/rules/instructions.md`, `AGENTS.md`, `QODER.md`, `HERMES.md`) carrying retired 退役 memory 容器 references or old ignore rules are deterministic `repair` findings — repair apply archives the original under `.specify/archive/legacy-config/` before rewriting. Default runs the full flow; `check` stops after Present (no cleanup prompt); `--roots` restricts the scan to a subset of material roots (partial scans never auto-resolve findings). `--auto-reversible` (orthogonal to `check` / `cleanup`) executes the reversible `repair` / `dismiss` / `archive` items without confirmation — archives land under `.specify/archive/` with a recovery path — and leaves only true `delete` items in the single front-loaded batch.

**Retention lane (`--lane retention`)** — consume → receipt → retire for the per-run record stores. Five steps: Preflight → Scan → Distill/Promote → Plan/Present → Confirm/Apply. `--lane all` runs materials first, then retention, then renumber, then layout. `check` stops after Scan/Present.

**Renumber lane (`--lane renumber`)** — sequence-number collision repair for concurrent/parallel lines: Preflight → Scan → Plan/Present → Confirm → Apply. Four families: spec directory numbers (`.specify/specs/NNN-slug`), register IDs (`REC-<prefix>-NN`, `OI-<prefix>-NN`, `OI-N`, `T-NNN`), REC/OI prefix-follow for a renamed spec, and feature-local `T`/`CHK` duplicates. Repair is **duplicate-only**: a freed number is never reused and gaps are never compacted.

**Layout lane (`--lane layout`)** — anchor-layout convergence for projects initialized under an older generation: Preflight → Detect → Present → Apply → Verify. The legacy anchors (`{features,constitution,glossary,register,tools}.md` kept inside the retired store container — see the framework-map tombstone row) converge to the `.specify/` root, and the container's `features/<NNN>.md` details become `.specify/features/<NNN>-<slug>.md`. The engine is archive-first: a placeholder target is replaced by the legacy real content; two real contents are merged (feature-registry table union or append marker) with both originals archived; a duplicate is archived. Only an unmergeable structural target (non-empty directory, broken link, unreadable content) is refused and left in place. The engine never rewrites the project's documents — it prints the reference paths the caller must update. Decision gate: functional × autonomous → repair and disclose, not stop-and-ask.

### Engine Calls

```bash
python3 .specify/scripts/python/sanitize-utils.py --action collect --workspace-root . --format json
python3 .specify/scripts/python/sanitize-utils.py --action record --file <verdicts.json> --workspace-root . --format json
python3 .specify/scripts/python/sanitize-utils.py --action status --workspace-root . --format json
python3 .specify/scripts/python/sanitize-utils.py --action apply --plan .specify/sanitize/cleanup-plan.json --workspace-root . --format json
```

### Retention Engine Calls

```bash
python3 .specify/scripts/python/record-retention.py --action scan --workspace-root . --format json
python3 .specify/scripts/python/record-retention.py --action distill --workspace-root . --promotions <promotions.json> --format json
python3 .specify/scripts/python/record-retention.py --action plan --workspace-root . --format json
python3 .specify/scripts/python/record-retention.py --action apply --plan <plan.json> --workspace-root . --format json
```

The lane's store roster and its default grace are machine facts owned by `shared/declarations/facts/memory-retention-thresholds.yaml#/statement` and read by `scripts/python/record-retention.py`; this page states the lane's judgement, not the values. A raw record is deleted only when a retention receipt covers it and the declared grace has elapsed. Never retired: open feedback, unsettled run-determination records, unreadable exec-quant records, and session notes without a promotion/ephemeral decision.

Retention artifacts are durable evidence under `.specify/retention/`:

| Path | Content |
|------|---------|
| `summaries/<store>/` | append-only monthly rollups (counts/projections; no aggregate score) |
| `receipts/` | one per consumed raw record: carrier path + digest |
| `plans/` | one per scan, `confirmed: false` until the user releases it |
| `ledger/` | one per apply batch: removed entries, counts, conservation check |

`apply` requires `confirmed: true`, re-checks every receipt / grace / entry state, and refuses dirty git paths. A non-git workspace needs the explicit `--allow-unversioned` override. The lane never writes the materials findings ledger.

### Renumber Engine Calls

```bash
python3 .specify/scripts/python/renumber-utils.py --action scan --workspace-root . --format json
python3 .specify/scripts/python/renumber-utils.py --action plan --workspace-root . --format json
python3 .specify/scripts/python/renumber-utils.py --action apply --plan <plan.json> [--groups <csv>] --workspace-root . --format json
python3 .specify/scripts/python/renumber-utils.py --action dismiss --group <id> --reason <path> --workspace-root . --format json
python3 .specify/scripts/python/renumber-utils.py --action status --workspace-root . --format json
```

Stage semantics:

- **Scan** is read-only and reports per-family counts, the collision groups, and informational notes (non-conforming spec prefixes such as `065a-`, register codes with no machine allocation rule).
- **Plan** writes `confirmed: false` under `.specify/renumber/plans/`. Each group names the kept owner with its evidence, the old → new token, the full reference inventory (file × hit count), branch-name guards, ambiguous-reference counts and cross-group dependencies. Next-free allocation counts archived spec numbers and never reuses a freed number.
- **Confirm** is the same single front-loaded destructive batch as the cleanup plan — no second gate — unless `--auto-confirm` proves the plan reversible: duplicate-only, no ambiguous references, every mapping still valid, and every target path git-clean. The engine then writes `confirmed: true` itself and reports `autoConfirmed: true`; otherwise the plan stays `confirmed: false` for the batch. A group with ambiguous references is `needs-decision` and is never guessed: a duplicated identifier cannot say which definition a mention means. `--adopt-ambiguous-refs` exists only for the user-stated reading that every mention refers to the kept definition.
- **Apply** requires `confirmed: true` and a git workspace (a directory rename outside git loses its history). It re-checks the mapping, the git-clean state of every target and the branch guard, executes renames plus rewrites, re-scans, and writes one ledger per batch. Rewrites cover framework-owned materials; `.specify/history/`, archives, `test-evidence/` logs and date-named files keep the old identity and are reported as `excluded_hits` (not a failure). Branch renames are printed as `git branch -m` commands, never executed.

Renumber artifacts under `.specify/renumber/` are durable evidence, one file per entry (concurrent writers never share a path):

| Path | Content |
|------|---------|
| `plans/` | one per plan, `confirmed: false` until the user releases it |
| `dismissals/` | one per adjudicated overlap: group id, reason path, timestamp |
| `ledger/` | one per apply batch: groups applied, unresolved groups, excluded hits |

## Findings Store

`.specify/sanitize/findings.json` — a cumulative ledger keyed by stable IDs (`sha1(category|target)[:12]`). Lifecycle: `pending` → `resolved` (disposition executed) or `dismissed` (user rejects); findings not re-detected on a full scan auto-resolve (external fixes converge naturally); re-detection after resolution reopens the finding (regression signal).

## Detection Categories

| Category | Detection | Default disposition |
|----------|-----------|---------------------|
| stale-residue | semantic (agent judges engine-gathered evidence pack: git log since claim date + path existence); programmatic legacy-config archive residue and deterministic repairs | delete (destructive, gated); legacy-config: archive / repair (reversible) |
| redundant | semantic (content fully absorbed by a live carrier) | archive (destructive, gated) |
| dead-reference | programmatic (links / repo paths / `speckit.*` commands / skill dirs; docs tree reuses docs-utils) | repair (automatic) |
| index-inconsistency | programmatic (features / feedback / evidence index ↔ store, bidirectional) | repair (automatic) |
| broken-symlink | programmatic (compat links: broken / replaced / missing-when-tool-surface-exists) | delegate → `/speckit.instructions` |
| mirror-drift | programmatic (sync-mirrors --check + orphan mirror dirs + obsolete-registry cross-check) | delegate → sync-mirrors; unregistered orphans → delete (gated) |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | success (including "no findings", "nothing applicable") |
| 1 | CLI error (unknown action, unreadable file, malformed JSON) |
| 2 | verification failure (unconfirmed plan, schema violation, out-of-whitelist target) |

## Scope

Checks and cleanup target **framework-owned materials only** (memory layer, specs, history, mirrors, compat symlinks, docs tree). The retention lane additionally treats the framework-owned record stores (`exec-quant`, `feedback`, `session`) as **data**; it consumes and retires them under the receipt gate. The renumber lane rewrites references inside framework-owned materials but never touches git refs, dated records, or evidence logs. User source code, product scripts, and test cases are never assessed or modified. The layout lane moves framework-owned anchors and feature-detail files under `.specify/` and, when both the legacy and current anchor exist, merges them archive-first; it edits content only through that merge. Non-git environments degrade semantic detection (deterministic checks unaffected); retention deletion in a non-git workspace requires an explicit override, while renumber apply refuses a non-git workspace outright.

## See Also

- [Feedback Command](feedback.md) — wrap-up self-reflection entries
- [Docs Command](docs.md) — delegated docs content reconciliation
- [Memory System](../skills/memory.md) — session/knowledge layout and retention lane
- [Feedback System](../skills/feedback.md) — feedback store lifecycle and retirement
- Tool record: `.specify/tools/sanitize-utils.py.md`
