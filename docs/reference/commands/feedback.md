# `/speckit.feedback` — Feedback Command

**Readers**: developers and agents invoking `/speckit.feedback` — 反馈统一入口：按指向自动分流为就地消化或打包上送；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.feedback` 的用途（反馈统一入口：按指向自动分流为就地消化或打包上送）、语法、执行流程、产物与退出行为时。

Single entry point for every operation on the local feedback store (`.specify/feedback/`) and the probe truth source (`.specify/shared/definitions/probe-definitions.md`). The command does not ask the caller to pick a mode by keyword: it reads the store, judges **where each item points**, and routes itself to one of **two execution paths**. An explicit `package` request short-circuits to Path B; probe injection stays an explicitly-requested capability because a target unit id cannot be inferred from repo state.

**Which hat the repo wears decides first; the stored `kind` decides second.** "Points at this project" is a relation between an entry and the repo you are standing in, not a property of the entry. In the **framework project** this repo *is* the upstream, so every entry points here and all of them are digested in place — packaging would produce a zip addressed to the repository that produced it. In a **client project** the `kind` field does the splitting: `kind: external` (recorded against a `custom:<owner>/<name>` unit, `slice: host-custom`) is about that project's own units, while `kind: internal` is about the framework and is what a package carries upstream. The engine resolves `kind` from the probe registry at record time and enforces the split at three layers. Content analysis may refine an `internal` entry toward this project, but never an `external` entry toward upstream — the engine's report validation rejects that outright.

```text
/speckit.feedback                    # judge and route
/speckit.feedback package            # go straight to Path B (the only way to reach it in the framework project)
```

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/feedback.md` 的 `classification` 标记。

## Routing

| Repo hat | Feedback | Path | What happens |
|---|---|---|---|
| **Framework project** | every entry, whatever its `kind` | **Path A — digest in place** | inventory → introspection → route to this project's own improvement channels → dispose → cleanup |
| **Framework project** | inbound bundles in the `feedback/` intake directory | **Path A** | same, starting from the intake step |
| **Client project** | `kind: external` (its own custom units) | **Path A** | same |
| **Client project** | `kind: internal` (about the framework) | **Path B — package for manual delivery** | status → package → print the zip and the delivery guidance → `mark-submitted` → post-package cleanup |
| either | injecting a probe for a custom unit | *(outside the automatic router)* | see [Probe Injection](#probe-injection-explicit-request-only) |

Path B is reached automatically only from a client project; in the framework project it stays available on an explicit `package` request and the run says plainly that it was taken on request rather than by judgment. Both sides non-empty → Path A runs first, then Path B, in the same session. Nothing in scope → the empty inventory is reported and the run ends normally without writing a report file.

The hat test is mechanical: the repository root owns the canonical framework **source** directories `templates`, `skills`, `shared`, `scripts` and `src/specify_cli`. It is deliberately **not** gated on a `feedback/` directory existing, because a client project could have one for unrelated purposes.

The **inventory** step is where the old probe overview lives — a step the judgment needs, not a destination of its own. It prints every probe placed in the current project as a vertical tree: kind (internal/external) → class (target slice, collection, processing) → objects (unit @ lifecycle point), rendered from the merged truth source and never a hand-maintained list.

```bash
python3 .specify/scripts/python/probe-utils.py --action probes           # tree (text)
python3 .specify/scripts/python/probe-utils.py --action probes --format json
python3 .specify/scripts/python/probe-utils.py --action probes --validate    # schema
python3 .specify/scripts/python/probe-utils.py --action probes --reconcile   # objects↔embeds audit
python3 .specify/scripts/python/probe-utils.py --action map              # rebuild probe-map.md
python3 .specify/scripts/python/feedback-utils.py --action status
python3 .specify/scripts/python/feedback-utils.py --action list --disposition open --limit 0 --format json
```

## Path A — Digest In This Project

**A1 Intake** (framework hat only, per the hat test in [Routing](#routing) — the hat scopes this sub-step, and a client project skips A1/A2 and starts at A3): enumerate `feedback/feedback-*.zip`, process ALL bundles as ONE consolidated batch, and cross-check every filename against `consume-log.md` so a re-delivered copy is named as such instead of being re-routed.

**A2 Read**: small batches inline via `unzip -p`; larger batches extract to a temp dir and dispatch balanced parallel read-only verifiers returning a compact verdict table. Bundle identity comes from the MANIFEST (`Install source`, `Generated`, entry-file set), which catches a re-delivery the filename check cannot.

**A2 Exec-quant payload ingest** (068, one call per bundle alongside the read):

```bash
python3 .specify/scripts/python/feedback-utils.py --action ingest-exec-quant --package <zip>
```

Unpacks the bundle's `exec-quant/` payload into the aggregated layer `.specify/exec-quant/aggregated/<source-slug>/records/`, attributed by the package-level identity — and never touches the feedback store. The report is the degradation surface — `record_count` / `ingested` / `duplicates_skipped` / `skipped_unreadable` / `identity_conflicts` / `groups_touched` / `manifest_unreadable` — and those counters land in the digest report. Degradation semantics: unreadable payload manifest, unreadable member records, `unknown-project` identity, same-key-different-content conflicts (kept first, counted), and re-delivered duplicates are all **non-blocking and exit 0**; exit 2 is reserved for a call that cannot run at all (missing `--package`, not a readable zip, unwritable aggregated store). A bundle without an `exec-quant/` payload is a zero-count no-op with zero writes, so pre-068 bundles stay zero-difference; re-ingesting the same bundle is idempotent (`ingested: 0`, `duplicates_skipped` full). **Receiving never aggregates** — the cross-project summary view is a separate explicit action, `exec-quant.py --action aggregate` (append-only summaries under `aggregated/summaries/`), offered as a suggested follow-up, not run inside the receive flow.

**A3 Introspection(自省)** — scenario-grounded deep processing, five steps: (1) 范围快照 via `list --disposition open --format json` (summary-first; narrow with `--slice/--kind/--since`); (2) 场景化分析 — agent-side verification of each entry against the live scenario (unit source, referenced files) with a verdict per entry, clustering same-root-cause entries into findings of five elements (statement / root cause / evidence anchors / routing decision / optimization proposal); (3) 报告产出 — draft persisted to `.specify/feedback/introspection/<report-id>.md`, validated and linked via `introspect-register`; (4) 用户确认 — per-finding routing overrides are recorded, then `introspect-register --confirm` applies the report's `建议处置` rows as batch dispositions; (5) 路由建议 — advisory only, nothing auto-applied or auto-transmitted.

```bash
python3 .specify/scripts/python/feedback-utils.py --action introspect-register --report-file <path>
python3 .specify/scripts/python/feedback-utils.py --action introspect-register --report-file <path> --confirm
```

Reports live under `introspection/` (never the store root — `reindex` globs root `*.md`); lifecycle `draft → confirmed → superseded`, superseded reports retained. Findings with `external` members are always `local-sink` — never upstream-bound, and the engine enforces it.

**A4 Route** each finding to the channel that owns it: direct fix, `/speckit.requirements`, `improve-skills` / `improve-agent` / `improve-team`, `improve-tools`, `improve-docs`, or acknowledge-only.

**A5 Cleanup** (mandatory closing step): the user confirms the routing decisions in the digest report, then the processed bundles are removed — named marks never a silent uniform delete, orphans copied to a preserve path first, and one row appended to `consume-log.md` (`| Date | Bundles | Entries | Findings Routed | Conflicts | Cleanup |`). The `feedback/` directory itself remains as the permanent intake point.

**A6 Dispose** local entries:

```bash
python3 .specify/scripts/python/feedback-utils.py --action dispose --id <entry-id> --to processed \
  [--reason "<provenance text>"] [--ref "introspection-<ts>#F-<nn>"]
```

**Client entries — carriers and the digest report** (client hat only; contracts: `.specify/specs/072-client-self-improvement/contracts/digest-and-carriers.md`). A digested client entry (`kind: external`) receives **exactly one follow-up carrier** from a closed set of three existing mechanisms — no fourth carrier, never two carriers per entry:

1. **todo Park mode** — the named default for free-floating improvement ideas (owner: `shared/guidelines/todo-in-context.md`);
2. **a new requirements specification** — when the finding constrains what this project's own source must implement (owner: `templates/commands/requirements.md`);
3. **one subject loop of the improvement command** — when the finding lands on a client artifact meeting the Execution Subject criteria (owner: `shared/workflow/self-improvement-workflow.md`).

Each digested external entry writes exactly one row in `.specify/feedback/backlog.md` naming its unique carrier, and the row is listed in the digest report; an entry whose carrier cannot be decided is reported `undecided` and kept for the next digest, never silently dropped. The digest report carries three facts: this run's hat and armed state plus how the armed state was resolved; the entry count and disposition of each side (with every refinement move named); and the readings of the four loop metrics from the read-only engine action `feedback-utils.py --action client-metrics` — advisory context only, never a gate. When a client unit vanishes from the probe registry, its entries stay readable (never rewritten, deleted, or re-attributed) and the resolution failure is reported as a named finding. Packaging and introspection above are unchanged: the engine still excludes `external` entries from the zip, reported only as the `excluded_external` count.

**Client loop metrics** (client hat only; contracts: `.specify/specs/072-client-self-improvement/contracts/cadence-and-metrics.md`; owner for the four metrics' definitions). The digest report presents the readings of the four loop metrics and recomputes nothing itself — the engine's read-only action is the sole derivation (program-first):

```bash
python3 .specify/scripts/python/feedback-utils.py --action client-metrics [--unit custom:<owner>/<name>] --format json
```

- **"Continuous" is defined, not scheduled**: capture on every qualifying run plus the existing non-blocking threshold notice plus explicit user triggering of the digest and improvement loops. There is no scheduler, resident process, timer, or self-starting periodic task anywhere in this feature.
- **Coverage boundary**: the metrics cover only runs from the channel's arming onward — the boundary is the creation stamp of the unit's first external entry (of all external entries without `--unit`). Earlier code-segment records are excluded by rule, the exclusion is disclosed in the output, and they are **never backfilled**.
- **Threshold protocol unchanged**: the existing combination rule of the threshold protocol and run determination still holds — the notice appears only when **both hold** (the count reached the threshold **and** the run-determination verdict calls for submission); it stays **non-blocking** (no response reads as skipped, no repeated urging, no wrap-up blocking). The metric readings never feed its trigger condition, its placement, or its blocking behavior.
- **The four metrics** (each with explicit numerator, denominator, and source, all derived from existing records — the store, the routing backlog, and the code-segment records):

  | Metric | Numerator | Denominator |
  |---|---|---|
  | capture coverage | record run stamps with a corresponding external entry | record run stamps at/after the arming boundary |
  | into-loop ratio | entries with a `carried-by-*` backlog row | total client entries |
  | closure ratio | entries whose backlog row names an owner file that exists and changed (mtime) after the entry's `created` | total client entries |
  | repeat-finding rate | entries repeating any (file, severity) pair of an earlier same-unit entry's record | total client entries minus unreadable-record exclusions |

- **Closure is evidence, not routing**: a `carried-by-*` backlog row means carried, not completed; the engine's `dispose` processed/ignored values are local metadata and are never closure evidence; an `open-unverified` row must be re-measured before anyone acts on it. An entry counts as closed only on owner-file change evidence — routing is not completion.
- **Repeat-finding rate is a coarse proxy**: pairs are extracted deterministically from the pointed-to record's note headings; the reading is labeled a **coarse proxy** and is **never a defect recurrence rate**. An entry whose pointed-to record is unreadable is excluded from the numerator and denominator together, with the exclusion counted and reasoned in the output; the other three metrics are unaffected.
- **Honesty rules**: any zero or missing denominator renders that metric `not-evaluated` with its reason — never `0`, never `100%`, and the row is never omitted. No scoring, weights, total, or cross-metric conversion exists; the four metrics never compose into a single number.
- **The readings influence nothing**: they are read-only presentation for the digest report — never merged into cleanup, **never a gate**, **never a status-transition condition**, and **never a threshold input**.

### Post-consume retirement

Path A's post-consume retirement rule — the `/speckit.sanitize --lane retention` path, its receipt and the 30-day grace — is owned by [skills/feedback.md](../skills/feedback.md#post-consume-retirement); this page does not copy it.

## Path B — Package For The Framework Upstream

Reached automatically only from a **client project**. In the framework project the router never selects this path — there is no upstream to deliver to — and it runs only on an explicit `package` request.

Status → summary → dispose → package → post-package cleanup → `mark-submitted`:

```bash
python3 .specify/scripts/python/feedback-utils.py --action status
python3 .specify/scripts/python/feedback-utils.py --action list --limit 0 --slice commands
python3 .specify/scripts/python/feedback-utils.py --action list --limit 0 --kind internal
python3 .specify/scripts/python/feedback-utils.py --action dispose --id <entry-id> --to processed
python3 .specify/scripts/python/feedback-utils.py --action package [--include-introspection]
python3 .specify/scripts/python/feedback-utils.py --action cleanup --package latest --dry-run
python3 .specify/scripts/python/feedback-utils.py --action cleanup --package latest
python3 .specify/scripts/python/feedback-utils.py --action mark-submitted
```

Filters: `--slice`, `--kind <internal|external>`, `--disposition <processed|ignored|open>`, plus `--unit-id/--since/--contains`. `list --format json` emits `{"count": N, "matches": [...]}`, not a bare array: `count` is the total filtered match count before `--limit`, `matches` is the returned page. Cleanup removes only entries actually inside the named zip and logs every removal to `cleanup-log.md`; the zip remains the archive of record. **The agent never sends the zip** — zero automated transmission; delivery is manual. When the batch contains entries carrying an `introspection_ref`, the flow offers `--include-introspection` by default so the covering reports ride along under `introspection/` with a `## Introspection Reports` MANIFEST section; declining never blocks packaging. `external` entries are excluded by the engine and reported only as an `excluded_external` count — they belong to Path A.

Running Path A's introspection before packaging is advised, not required: skipping it affects nothing downstream.

**Exec-quant payload face (068)**: the same `--action package` call also sweeps the workspace's exec-quant store read-only and carries its records under `exec-quant/` as a first-class payload — full inclusion independent of the entry time filter (no watermark), under engine-enforced caps (1,000 records / 16 MiB) that truncate and report the remainder. Every payload degradation (unreadable record, truncation, missing project identity) is non-blocking and surfaces as counters in both report faces (text and `--format json`) and in the zip's `MANIFEST.md` § Exec-Quant Payload section, which is rendered even for an empty payload and then declares no quant data. Feedback-empty + payload-non-empty still produces a package, with `Entries: 0` explicit. The receiving side unpacks this payload per bundle — see the A2 ingest step above.

## Probe Injection (explicit request only)

For client-project custom Skills/Agents/Commands (framework probes never cover them). Outside the automatic router because the target unit id cannot be inferred:

```bash
python3 .specify/scripts/python/feedback-utils.py --action probe-inject \
  --unit custom:myteam/deploy-skill --notes-file notes.md
```

Writes `.specify/feedback/probes/ext-<slug>.md` (`ext-` prefix enforces the internal/external namespace split); verify via `--action probes` and `--action map`. External feedback is client-project-local (Dogfooding Loop B): filter it via `list --kind external`, use it to optimize your own custom units, and it is **never** included in upstream packages.

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | success |
| 2 | validation verdict (unknown unit/probe, schema violation, reconcile gap, bad disposition, missing package; `ingest-exec-quant`: missing `--package`, not a readable zip, unwritable aggregated store) |
| 3 | IO/storage error |

Payload/intake degradations are deliberately **not** exit 2: for `ingest-exec-quant` (and for the `package` payload sweep), an unreadable manifest or record, an `unknown-project` identity, an identity conflict, duplicates, or truncation completes with exit 0 and is reported as a counter — only a call that cannot run at all is a verdict.

## See Also

- Mechanism reference: [Feedback System](../skills/feedback.md)
- Probe registry contract: `.specify/specs/041-refactor-feedback-probe/contracts/probe-registry.md`
- Introspection contracts: `.specify/specs/047-feedback-introspection/contracts/`(introspection-report / engine-cli / command-mode — the last of these is a dated record of the five-mode design this command replaced)
