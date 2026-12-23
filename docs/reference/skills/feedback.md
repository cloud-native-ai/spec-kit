# Feedback System (feedback-as-files)

**Readers**: developers and agents operating the local feedback-as-files store, its digest rules and threshold notice.
**Reading scenario**: when you need feedback store layout, `feedback-utils.py` actions, path A/B routing or post-consume retirement.

Spec Kit keeps a distributed, **local-scope** feedback layer alongside the memory layer
(`session/`, `knowledge/`). At the wrap-up of a *qualifying* flow — the same lifecycle
point where flows already prompt for a Git commit — the executing agent reflects on the
just-completed run against the unit's declared purpose and records concrete, unit-scoped
optimization points. Once enough accumulate, it raises a single consolidated prompt
inviting the user to submit the collected feedback to the Spec Kit developers.

The engine reuses the proven memory-as-files pattern (`memory-utils.py`): a stdlib-only
`feedback-utils.py` writes Markdown entries plus per-scalar `state/` files (req 055 —
no shared mutable index). There is **no
database and no vector store**.

## Feedback Trigger Policy

Feedback attaches only to long-running, qualifying flows — never to trivial ones:

- **Runtime-mode gate first**: every skill's `## Feedback` step begins with a
  runtime-mode gate (see `shared/workflow/runtime-mode.md`). Skills also ship to
  standalone agent applications (QoderWork, Wukong, OpenClaw, …) whose working
  directory has no `.specify/` — there the entire Feedback step is skipped (no
  engine, no store, no prompt). Commands only run inside Spec Kit projects, so the
  gate never fires for them.
- **All skills** carry a `## Feedback` step by default (a skill without it is
  non-conformant; `create-skills` validates it and `improve-skills` repairs it).
- **Complex commands only** carry the step. A command is *complex* iff it (a) invokes
  scripts/CLI tools, (b) produces an artifact consumed by another flow, or (c) consumes
  another flow's artifact. The current set of embed points is not restated here — read it
  from the probe registry (`probe-utils.py --action probes`, which also reconciles the
  registry against the live templates and skills).
- **Simple commands** — `agents`, `constitution`, `feature`, `team` — carry **no** step
  (they delegate authoring to skills, which already carry feedback).
- **Trivial/short flows never trigger it**, preserving execution efficiency.

The authoritative classification lives in the feature's
`contracts/command-classification.md`; the canonical step text lives at
`.specify/shared/workflow/feedback-step.md`. Embedding units **reference** that file —
each embedded `## Feedback` section is one of its two short pointer forms (command shape
or skill shape) carrying only that unit's id, never a copy of the rules.

| Command | Class | Command | Class |
|---------|-------|---------|-------|
| requirements | Complex | instructions | Complex |
| clarify | Complex | tools | Complex |
| plan | Complex | skills | Complex |
| tasks | Complex | todo | Complex |
| implement | Complex | agents | Simple |
| analyze | Complex | constitution | Simple |
| checklist | Complex | feature | Simple |
| review | Complex | team | Simple |
| research | Complex | session | Complex |
| history | Complex | docs | Complex |
| goal | Complex | interview | Complex |
| feedback | Complex | | |

## Layout

```
.specify/feedback/
  <YYYYMMDDTHHMMSSZ>-<unit-slug>.md   # one file per recorded run
  introspection/<report-id>.md        # introspection reports (req 047; subdir keeps them out of the root scan)
  backlog.md                          # single carrier for findings routed but NOT executed (read at inventory, written at A4)
  state/threshold.json                # {"threshold": N} — present only when explicitly set (req 055)
  state/submitted-at.json             # {"submitted_at": "..."} — written by mark-submitted
  state/upstream-repo.json            # {"upstream_repo": "..."} — written by upstream --set
  .gitkeep                            # keeps the store dir version-tracked
```

Each entry is Markdown with YAML frontmatter (`id, unit_id, unit_type, run_id, scope,
feature, partial, created, summary`) plus a body with `## Review` and
`## Optimization Points` (≥1 bullet, or the explicit no-op line). Every entry is
`scope: local`.

Conflict-free store discipline (req 055): information updated concurrently by
multiple flows never lives in one shared file. The entry list (and the
introspection roster) is **derived on demand** by scanning `*.md` frontmatter —
never persisted, so no two branches can conflict over it. The only mutable
store state is three scalars, each in its own tiny `state/` file whose absence
means the default; `record` writes nothing but the new entry file. A legacy
`index.json` is read as a read-only fallback and retired (deleted, with a
`migrated: true` disclosure) on the first mutating action or an explicit
`reindex`.

## Engine (`feedback-utils.py`)

```bash
python3 .specify/scripts/python/feedback-utils.py --action <action> [options]
```

| Action | Purpose |
|--------|---------|
| `record` | Write one entry; idempotent per `(unit_id, run_id)`; increments the count on a new entry. |
| `status` | Read counters; `should_prompt = prompt_count >= threshold`, where `prompt_count` is hat-aware: `open_count` (entries without a disposition) in a framework project, `count_since_submission` in a client project. |
| `list` | List recent entries (filters: `--unit-id`, `--unit-type`, `--since`, `--limit` — `0` = no limit; `--contains <text>` case-insensitive substring over entry summary + body, engine-side read, summary-level output; plus `--slice`, `--kind`, `--disposition`). `--format json` emits `{"count": N, "matches": [...]}`: `count` is the total number of filtered matches before `--limit`, `matches` is the returned page. |
| `dispose` | Mark one entry's disposition (`--id` + `--to processed|ignored`; optional `--reason`/`--ref` provenance); index and entry frontmatter both updated, body never rewritten. |
| `mark-submitted` | Reset `count_since_submission` to 0 and stamp `submitted_at` (written to `state/submitted-at.json`; entries are kept). Local bookkeeping only — NOT an upload. |
| `reindex` | Explicit reconciliation and migration entry point (req 055): derives entries from the entry files, materializes store scalars into `state/`, retires a legacy `index.json`, and reports `migrated`. Idempotent. |
| `package` | Zip pending entries into `packages/` for **manual** delivery; source files untouched; no network access. Only framework-owned units are packaged (`/speckit.*` commands; skills bundled with Spec Kit) — entries about user-project skills are excluded and stay local. `--include-introspection` additionally packs the introspection reports covering the selected entries (plus a `## Introspection Reports` MANIFEST section). |
| `cleanup` | After packaging, remove the entries contained in a given zip from the active store (`--package <zip|latest>`, `--dry-run` preview first); every removal is logged to `cleanup-log.md`. |
| `retention (via /speckit.sanitize --lane retention)` | After local consumption, `record-retention.py` writes a receipt for entries with a durable carrier (`disposition_reason`, `introspection_ref`, or a consume-log row) and retires them after the declared grace (owner:
`shared/declarations/facts/memory-retention-thresholds.yaml#/statement`). Open entries are never
retired. This is separate from package-scoped `cleanup`. |
| `ingest-exec-quant` | Receiving side of the exec-quant channel (068): unpack an inbound bundle's `exec-quant/` payload into the aggregated layer (`.specify/exec-quant/aggregated/<source-slug>/records/`) with package-level identity attribution; `--package <zip>` required. Idempotent via identity-key dedup (`duplicates_skipped`); never touches the feedback store; degradations (unreadable manifest/records, `unknown-project` identity, conflicts) exit 0 with counters, while a call that cannot run (missing/non-zip package, unwritable store) exits 2. |
| `probes` / `map` / `probe-inject` | Migrated to the shared probe engine (056): run them on `probe-utils.py` — see [probe.md](probe.md) for the probe-family CLI, the Handler/HandlerBinding model, and the read-only host boundary. |
| `migrate-legacy` | One-shot convergence of legacy entries per an approved plan file (`--plan-file`, one `<entry-id> -> delete|re-register` per line); every outcome lands in the migration log. |
| `upstream` | Show (or `--set`) the upstream repo URL used for manual delivery guidance. |
| `introspect-register` | Validate an introspection report (`--report-file`), link its member entries (`introspection_ref`), and flip `supersedes` targets; the report roster is derived by scanning `introspection/*.md` (req 055 — nothing to maintain in an index); `--confirm` (after user ratification) flips the report to `confirmed` and applies each finding's `建议处置` rows as batch dispositions. Validation failure exits 2 listing every violation. `dispose` also accepts optional `--reason`/`--ref` provenance fields. |

### Post-consume retirement

Path A's `dispose` marks an entry processed/ignored but leaves the raw entry in place. The
governed retirement path is `/speckit.sanitize --lane retention`: it writes a receipt that
names the durable carrier (the disposition reason, the introspection reference, or the
consume-log row) and deletes the raw entry only after the 30-day grace. Open entries are
never retired. Package-scoped `cleanup` remains the Path B closing step and is unchanged.

- `--unit-id` must match `^(?:/speckit\.[a-z0-9._-]+|skill:[a-z0-9._-]+)$` (else exit code 2).
- A `record` with an empty `--review` or empty `--points` exits with code 2.

### Token-efficiency self-assessment (Feature 040)

The canonical Reflect step (`.specify/shared/workflow/feedback-step.md`) includes a token-efficiency self-assessment: at wrap-up the agent checks for avoidable token spend (whole-file dumps of machine-managed data, LLM doing fixed-rule work, repeated reads). Findings are recorded as optimization points carrying the stable literal `token-efficiency`, retrievable in one query via `--action list --contains token-efficiency --limit 0` and consumed by the evidence feedback lane (recurrence signals) for improve-* flows. Discipline rules live in `.specify/shared/guidelines/token-efficiency.md` (single source; qualitative/proxy metrics only — no fabricated token counts).

## Threshold behavior

Entries accumulate across runs. The threshold's default value is owned by
`shared/declarations/facts/feedback-prompt-threshold.yaml#/statement` (this page states no number of its
own; the framework source form is the one to read), and it is overridable via
`--threshold` or `SPECKIT_FEEDBACK_THRESHOLD`. Only an **explicit** `--threshold`
that differs from the stored value is persisted — into `state/threshold.json`
(req 055; env/CLI resolution stays ephemeral).

Two derived counters are reported by `status` / `record`, and the engine chooses the
threshold basis from the repo's hat (`framework_hat`):

- `count_since_submission` — entries recorded after `submitted_at`; the **Path B
  packaging** counter. `mark-submitted` resets it. A client project uses this as
  `prompt_count`.
- `open_count` — entries without a disposition (the same set as
  `list --disposition open`). A framework project digests in place and never submits
  upstream, so its `prompt_count` is `open_count`; disposing entries (a completed
  Path A digest) clears it without `mark-submitted`.

`status` / `record` return `prompt_count`, `prompt_basis` (`open` | `submitted`),
`open_count` and `framework_hat` alongside `should_prompt`, which stays
`prompt_count >= threshold` (degraded to `false` with `threshold_label` when the
declaration layer is absent). When `should_prompt` is true, `record`/`status` return
`should_prompt: true`, and the agent surfaces a **single** consolidated prompt. Below
threshold, no prompt appears.

## Dedup & partial runs

- **Dedup**: `record` is keyed by `(unit_id, run_id)`; a repeat is a no-op returning
  `duplicate: true` without incrementing the count. Nested command→skill invocations each
  record their own scope but never double-count the same unit+run.
- **Partial runs**: an aborted/failed run either records nothing or records with
  `--partial`; the `## Review` then begins with `**Partial run** — `.

## Positioning & Red Lines

Four facts govern the whole mechanism (canonical statement in
`.specify/shared/workflow/feedback-step.md` § *Positioning & Red Lines*):

1. **Target = the Spec Kit framework itself** (templates, commands, skills, scripts, docs)
   — never the LLM, the agent CLI/harness, or the user's project code.
2. **User data, fully optional** — the user may ignore the prompt, leave entries
   unprocessed forever, or delete the store; nothing blocks or nags because of it.
3. **Zero automated transmission** — the engine performs no network operations; the only
   transmission paths are the user manually sending a packaged zip or the user committing
   feedback files to their own git repo. `mark-submitted` is local bookkeeping.
4. **Local workaround value** — before a Spec Kit update lands, past entries document how a
   recurring issue was worked around.

Between recording and packaging sits the optional **introspection(自省)** stage
(Path A step A3 of `/speckit.feedback`, req 047): scenario-grounded verification and
root-cause clustering in the client project, so upstream packages carry
facts + evidence + root causes + proposals instead of bare facts. It adds no
transmission path — red line 3 is unchanged.

### Authoring an introspection report (the schema is engine-enforced)

`--action introspect-register` validates structure and exits 2 listing every violation. The
command template deliberately does not restate the engine's rules, so three constraints are
recorded here — each cost a rejection round-trip in the run that first hit them:

- **A finding's field lines are a closed set**: `根因`, `证据锚点`, `成员条目`, `分流决定`,
  `优化方案`, `建议处置` (plus `用户覆盖` where the user overrode a routing). Any other
  `- **…**:` line inside a finding is rejected (C-7). Content with no field of its own — an
  escalation note, an already-fixed list, a decision the report surfaces — goes **inside**
  `优化方案`, not into an invented field.
- **`## Excluded` must be the last section.** Everything after it is parsed as excluded rows, so a
  trailing summary or coverage-sentinel section is reported as `malformed Excluded row (C-8)` —
  the error names the wrong thing. Put coverage accounting **above** `## Findings`.
- **An excluded row is `- <entry-id> — <reason>`** with the entry id **unbolded**; bolding it
  breaks id extraction.

Two adjacent operating facts:

- **A red `--action probes --reconcile` does not block a consume run.** It reports embed↔object
  drift in the probe registry (an embed with no object, or an object whose unit no longer exists).
  `kind`/`slice` were resolved at record time, so stored entries still route correctly. Treat it as
  a reportable finding for the registry owner (`.specify/shared/definitions/probe-definitions.md`,
  reached via `/speckit.instructions`), not as a reason to stop. `--validate` can pass while
  `--reconcile` fails — the two check different things.
- **`dispose --ref` accepts only `introspection-<ts>#F-<nn>`.** An entry listed under `## Excluded`
  therefore cannot reference its own report section; carry the report id in `--reason` instead.

**Routed ≠ done.** `backlog.md` exists because a routing recorded only in `consume-log.md` became a
dead letter once already — recorded, never executed, and independently rediscovered nine days later.
The recurrence test for closing a backlog row is that the named owner file actually changed, not that
the row exists: `docs/reference/history/00-cross-cutting-lessons.md` § 二十三.

## Processing side: package → manual send

When the engine's `should_prompt` is true, the consolidated prompt offers three choices:
**package** / **skip this time** / **stop prompting** (raise the threshold). The prompt
points the user at a user-facing path rather than an engine call — the wording rule that
requires it is defined once in `shared/guidelines/user-facing-comprehension.md`; under the hood, packaging runs:

```bash
python3 .specify/scripts/python/feedback-utils.py --action package
```

- Zips all pending entries (those recorded after the last `submitted_at`; `--all` for the
  full store) into `.specify/feedback/packages/feedback-<ts>.zip`, plus a
  `MANIFEST.md` (entry list, time range, spec-kit version, install source). **Source
  entry files are never modified.**
- **Framework-scope filter**: a package is feedback *to the Spec Kit developers*, so
  only framework-owned units are included — every `/speckit.*` command entry, plus
  `skill:<name>` entries whose skill ships in the Spec Kit bundle (resolved from the
  installed `specify-cli` package, or from `skills/` in a framework-repo checkout).
  Entries about user-project skills (e.g. a project's own `skill:aliyun-*`) are
  excluded from the zip, listed in the MANIFEST's `Excluded` line and the output's
  `excluded` field, and remain in the local store for their local workaround value.
  Recording stays inclusive — the filter applies only at packaging time. If the bundle
  cannot be resolved, only `/speckit.*` entries are packaged and the output says so.
- Prints the detected **upstream repo** and manual-send guidance. Detection priority:
  the user-configured `upstream_repo` in `state/upstream-repo.json` > PEP 610 install metadata
  (`direct_url.json`, i.e. the git URL this custom spec-kit build was installed from) >
  none (then run `--action upstream --set <repo-url>` once). GitHub → attach the zip to
  an issue; GitLab → issue attachment or an MR adding the zip to the upstream repo's
  feedback intake directory (`feedback/` at its root — see *Intake side* below).
- The agent **never sends the zip** — delivery is entirely the user's manual action.
- **Post-package cleanup is the default closing step**: once the zip exists it is the
  record, so the packaged entries leave the active store in the same session
  (`--action cleanup --package <zip|latest>`, `--dry-run` preview first; removes only
  entries inside that zip; `cleanup-log.md` records every removal). The zip itself
  stays in `packages/` as the delivery artifact; after the batch is dealt with (sent
  or deliberately discarded) and `mark-submitted` has reset the counter, remove the
  zip from `packages/` — store, outbox, and counter all return to zero.
- On the framework side, `/speckit.feedback` Path A likewise ends with a mandatory
  cleanup: once the routing report is confirmed, the batch's intake bundles are
  deleted and one `consume-log.md` row (routings + conflicts) is the durable record.

The `packages/` directory is not git-ignored: like the entries, a zip is user data, and
whether to commit it is the user's call.

## Intake side: the framework repo's `feedback/` directory

The Spec Kit repo receives those bundles into a single central store — the root-level
`feedback/` directory, one bundle per file:

```
feedback/
  feedback-<ts>.zip   # kept exactly as `--action package` produced it (MANIFEST.md inside)
  .gitignore          # `!feedback-*.zip` re-includes bundles against the root `*.zip` rule
```

Filenames are kept verbatim, which makes the store self-describing: the timestamp orders
the bundles, and each `MANIFEST.md` still carries its reporting project's entry list, time
range, spec-kit version, and install source. Because the root `.gitignore` ignores
`*.zip`, the negation in `feedback/.gitignore` is what keeps arriving bundles
version-tracked instead of silently uncommittable.

**Process the pending bundles as one consolidated batch — never one zip at a time.**
Reporters run different spec-kit versions in different environments, so entries from two
bundles can assert conflicting facts about the same unit. Reading the whole directory
before changing anything is what surfaces those conflicts, and it forces a single
mechanism that fits every reporting environment rather than a fix shaped by whichever
bundle happened to be opened first. The same rule is recorded for agents in the project
instructions (`.specify/instructions.md` → Key Directories).

**Exec-quant payload step (068, Path A § A2)**: for every pending bundle, Path A also
runs `--action ingest-exec-quant --package <zip>` once, unpacking the bundle's
quantified-data payload into the receiving repo's aggregated layer with per-counter
degradation reporting (`ingested` / `duplicates_skipped` / `skipped_unreadable` /
`identity_conflicts` / `manifest_unreadable`); this is what lets the mandatory post-digest
bundle cleanup stay safe for quantified data — the payload has already landed locally.
Bundles packaged before the channel carry no payload and stay zero-difference. Receiving
never triggers aggregation: the cross-project summary view is a separate explicit
`exec-quant.py --action aggregate` run, offered as a suggested follow-up step.

## Workaround lookup

Hit a recurring problem before a fix ships? Check whether an earlier run recorded a
workaround:

```bash
python3 .specify/scripts/python/feedback-utils.py --action list --unit-id "/speckit.plan"
```

Read-only; never gates execution.

## Distinction from `/speckit.review` and `/speckit.analyze`

The conceptual boundary is owned by `.specify/shared/workflow/feedback-step.md`
§ *Mechanism boundary — SDD-flow mechanisms vs framework feedback*; this section
summarizes it.

`/speckit.analyze` and `/speckit.review` are **SDD-flow mechanisms** whose input is the
current feature: analyze is the read-only pre-implementation artifact-consistency gate,
and review is the post-implementation critique of the SDD process that produced that
feature. Review's report is **feature-scoped** — its "global" reach is the whole SDD
process of that one feature, never a whole-framework assessment.

Feedback is **not an SDD stage**. It targets the Spec Kit framework itself, attaches to
the wrap-up of any qualifying unit, and accumulates across runs and units. Each entry
stays `scope: local` (one unit + one run); a framework-wide view is the **aggregation**
produced by Path A's introspection over recorded entries, not an independent zero-input
audit. Review and framework-targeted feedback both serve framework maintainers, but
their evidence bases differ: one feature's SDD execution history versus accumulated
unit-run observations re-verified against the framework source.

## Dogfooding: this system is Loop A

The feedback system is the carrier of the framework's **Dogfooding Loop A** (Constitution
Principle XI): every project using the framework feeds real-use friction back upstream
through the existing chain — record → threshold prompt → package → **manual** submission —
with zero automatic transmission. Downstream projects also reuse this same engine as part
of **Loop B** to run a use→feedback→iterate loop for their own product (see the
`## Dogfooding Practice` section delivered into each project's instructions file). No
Dogfooding-specific actions, steps, or storage exist — identification over invention.
