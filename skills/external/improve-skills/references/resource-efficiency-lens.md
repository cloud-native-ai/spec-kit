# Resource Footprint & Efficiency Lens（执行环境资源视角）

> Owner of one standing dimension of the improvement loop: **what a target Skill consumes on
> the host when it runs, and what it leaves behind.** Workflow step 2 carries the survey
> pointer, step 4 the failure-mode group, step 8 the closing check; this file owns the detail.
>
> This is a *lens*, not a red line and not a new gate: it shapes research, candidate
> classification, remediation choice and validation. Evidence discipline (Hard Constraint 5)
> still rules — a resource problem is a defect only when a symptom or a user report exists.

## Why this lens exists

A Skill can execute exactly as its instructions say and still fail the caller: its logic is
right, every assertion passes, and the run exhausts something on the host — renderer
processes, tabs, temp files, background daemons, file descriptors, memory, disk, API quota,
or wall-clock time. Resource exhaustion is invisible to the Skill's own contract (no step is
"wrong"), so a loop that only audits instructions, shape, red lines and functional checks
will certify the Skill as improved right up to the OOM.

**Worked case (observed 2026-12-25, `profiles-browsers`).** That Skill opened browser tabs
through one focus-safe entry point; focus, red-line, shape and contract gates were all green,
and a loop had even slimmed its L1 to pass the shape gate. Nothing in the flow closed the
tabs it opened: there was no ledger of created tabs, no cap, no reclaim step, no resource
status. Repeated runs piled renderer processes onto the agent-profile Chrome until host
memory pressure hit the ceiling (user report: tabs accumulated, host OOM). The remediation
was a lifecycle, not a wording tweak — ledger on open, same-URL reuse, page-count budget
with an explicit refusal exit code, `close`/`sweep` reclaim, and a read-only `status`
snapshot (page count, Chrome RSS, macOS memory-pressure level). The loop's earlier passes
had asked "is the instruction correct?" but never "what does one run leave behind?".
**Ask that question in every loop.**

## Step-2 research questions

Answer all six in the research note.

1. **What does one run consume?** Processes/instances it starts, tabs/windows it opens,
   memory, disk/temp/log files, caches, locks, background daemons, network requests/retries,
   tokens and wall-clock time. Name the concrete commands/files each comes from.
2. **Who releases it?** For each consumed resource: the release call (close/kill/delete/
   expire), where it sits relative to failure paths (`finally`/trap/timeout), and what
   happens on abort or crash — is the resource leaked exactly when the run fails?
3. **Does anything accumulate across runs?** Distinguish *bounded per-run* consumption
   (open 3 tabs, close 3 tabs) from *unbounded accumulation* (never closed; one more per
   run until the host dies). The second class is the OOM class.
4. **What bounds it?** A cap, budget, timeout, batch size or concurrency limit; and what
   happens at the bound — silent hang, explicit refusal with an actionable exit code, or an
   override that requires a stated reason?
5. **Is it observable?** Can the caller (or the next run) see the consumption before it
   becomes a failure — counts, usage, a status command, a verdict? Unobserved buildup is
   what turns a leak into an outage.
6. **Is there a cheaper path to the same outcome?** Reuse an existing resource instead of
   creating one, request-level fetch instead of driving a UI, incremental/checkpointed pass
   instead of a full re-scan, one read instead of repeated whole-file loads, batching
   instead of per-item launches.

## Resource classes — what to inspect

| Class | Typical leak / waste | Signal to look for | Deterministic remedy shape |
|---|---|---|---|
| Process / instance | Spawned browser, daemon, worker, child process never stopped | Process count grows per run; leftover lock/singleton file | Stop in `finally`; reuse a running instance before spawning one; PID/lock ledger |
| Tab / window (GUI automation) | Tabs or windows opened per step, never closed | Tab count grows across runs; renderer RSS climbs | Ledger on open, close each on completion, sweep at run end, page budget |
| Memory / cache | Whole-file buffers, caches never pruned, unbounded maps | RSS grows linearly with input or run count | Streaming/incremental read, bounded cache, explicit prune |
| Disk / temp | Temp dirs, screenshots, logs, downloaded artifacts left behind | Growing temp dirs; disk full errors | Write under a run-scoped path, clean in `finally`, retention cap |
| Network / quota | Retry storms, no throttle, per-item calls where batch exists | 429/rate-limit errors, slow runs, repeated identical requests | Bounded retries with backoff, throttle table, batch endpoint, cache |
| Locks / singleton | Profile or file lock left held after a crash | "already in use" / handoff to an existing session | Release in `finally`; detect and report a held lock, never blindly delete it |
| Locks / concurrency | Parallel runs fighting one shared resource | Flaky "busy" failures | Concurrency cap, age-filtered reclaim (`--older-than`), per-run ownership |
| Time / tokens | Full re-scan per item, unbounded loops, no timeout | Run time grows superlinearly; context blow-up | Timeout, checkpoint/resume, summary-first reads, batch size |

## Evidence and judgment rules

- **Symptom first (HC5).** A resource issue becomes a defect only with an observed symptom or
  a user report: OOM/kill message, process/tab count growth, disk-full, 429, timeout, a
  user correction ("下轮别开这么多页"), a measured RSS trend. Record `Unobserved` risks as
  observations only.
- **User-raised counts as observed.** When the user states the resource consequence ("开了
  过多页面造成 OOM"), that is the symptom; then verify the mechanism in the implementation
  (is there a release path? a bound? a status?) and remediate that mechanism — do not argue
  about the symptom.
- **Mechanism over blame.** The finding is the missing lifecycle (no release, no bound, no
  observation, no reuse), not "the model should have closed tabs". If compliance depends on
  the executor remembering to clean up, the Skill is missing a deterministic mechanism.
- **Unbounded vs bounded.** Do not flag a bounded per-run cost as a leak; with no evidence
  of accumulation, record an efficiency observation, not a defect.
- **Efficiency claims need a measurement or a concrete structural fact** (same file read N
  times per run, full site re-crawl per item, per-item process launch). "Could be faster" is
  not a finding.
- **Supplementary evidence is admissible**: host measurements taken during the execution
  window (process/tab counts, RSS, disk usage, timing) belong to Step 3's
  "supplementary evidence from the execution window" and may be quoted as before/after
  numbers. The Spec Kit evidence lanes carry no resource signals — record the limitation
  rather than inventing a signal.

## Remediation patterns

Deterministic logic → code; judgment stays prose. Pick the smallest set that closes the
observed leak; land each as an executable mechanism in `./scripts/` (or the target's own
script surface), not as advice in `SKILL.md`.

1. **Acquire → release lifecycle with an ownership ledger.** Every created resource is
   recorded (id, owner, timestamp) by the one sanctioned creation entry point; release removes
   the entry; a reclaim command closes leftovers and garbage-collects stale entries. Release
   only what the ledger (or your own run) created — never the user's resources.
2. **Budget + explicit refusal + override.** A configurable cap (env var or parameter, with a
   documented default), checked before creation; at the cap the tool refuses with a distinct
   exit code and an actionable hint (how to reclaim). An override exists for genuine need
   and requires a stated reason in the run report.
3. **Reuse before create.** Same-key requests (same URL, same session, same instance) return
   the tracked live resource with a `reused` flag; a `--new`-style flag forces creation.
4. **Reclaim / sweep.** Bulk cleanup of tracked resources at task end, an age filter for
   concurrent runs, and stale-entry GC when a resource already disappeared.
5. **Observe (read-only status).** One command reporting counts plus coarse host signals
   (e.g. process RSS, memory-pressure level, free space) with a verdict
   (`ok`/`warning`/`critical`/channel-down); non-fatal when the channel is down; fast enough
   to run before and after heavy work.
6. **Cheaper path first.** Prefer request-level/API over UI automation, existing instance
   over a new launch, incremental/checkpointed pass over full re-scan, batch over per-item,
   summary over whole-file injection.
7. **Bound failure paths.** Timeout, bounded retries with backoff, `finally`/trap release,
   and cleanup of what this run started (temp files, fixture servers, markers) — the leak
   often lives only on the failure path.
8. **Wire the obligation into L1.** The Skill's own contract needs one obligation line plus
   an acceptance condition naming the lifecycle (e.g. "created pages are closed or swept;
   status reports no residue"), otherwise the next executor never learns the rule exists.

## Step-8 validation

- **Pressure re-test (RED-GREEN)**: exercise the resource-creating path past the bound and
  confirm the refusal fires with its exit code; exercise reclaim and confirm the count
  returns to baseline; run the status snapshot and quote its numbers.
- **Quote before/after counts** (tabs/pages, processes, RSS, disk) measured on the host; if
  the host or channel is unavailable, mark runtime validation deferred — never claim
  "fixed" without a measurement (Hard Constraint 9).
- **Reverse case for any new detector/guard**: a legitimately bounded flow must not be
  flagged as a leak.

## What NOT to do

- Do not promote a resource rule to a *red line* unless it passes every admission criterion
  in [`./red-lines.md`](./red-lines.md); resource discipline is a lens and a contract line,
  not a new red line.
- Do not add a blocking confirmation gate ahead of a reversible action (reclaiming a
  Skill-owned leftover is reversible; closing the user's document is not — that is why the
  ledger's ownership boundary matters).
- Do not "solve" pressure by closing user windows, killing the user's browser, deleting user
  files or uninstalling dependencies; stop and surface the choice to the user.
- Do not install tools to measure; use what the host already has (`ps`, `sysctl`,
  `memory_pressure`, `du`, timing) and report a gap when a probe is unavailable.
- Do not write speculative resource rewrites in a loop whose evidence shows no symptom — a
  user request for this lens is the trigger; otherwise it enters as a research question.

## Leave-check (one line, every loop)

> **If this Skill ran fifty times today, unattended, on this host — what would be left behind,
> and what would stop it?** If the answer is a growing pile with no bound, no release and no
> observable status, the loop has a resource candidate (raised before the freeze, never
> after).
