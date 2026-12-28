# Push-Down Optimization（下推优化）

> Owner of the **下推优化 pass** — the dedicated flow inside workflow step 5 that pushes a
> target Skill's content down the progressive-disclosure（逐层披露）ladder so L1 stays a
> contract. This file owns the *procedure*; the tier model and the content taxonomy stay
> with [skill-slimming-principles.md](./skill-slimming-principles.md), and the
> deterministic-logic extraction criteria stay with
> [loop-playbook.md](./loop-playbook.md) `## Step 5`. Link to those owners; never restate
> their rules here or in `SKILL.md`.

## When this pass runs

Every loop that writes to the target's `SKILL.md`, `references/`, or `.specify/scripts/` runs this
pass before the step-8 gates. Treat it as mandatory — not opportunistic — when any holds:

- `skill-shape.py` exits `10`, or reports `oversized-section`, long fences, or example
  sections;
- this loop added or changed any L1 content (the budget binds additions, not only removals);
- the step-2 survey found orphan references (files the resource index never lists), dead
  links, or deterministic prose the workflow keeps re-deriving per run.

Skip only when the loop touched no skill-content file at all — and say so in the report.

## The ladder — one question per content chunk

The disclosure ladder is owned by skill-slimming-principles § *Why this matters*
(L0 frontmatter → L1 `SKILL.md` → L2 `references/` documents → L3 `.specify/scripts/` executables).
For each chunk in `SKILL.md`, decide in this order and stop at the first match:

1. **Contract content?** — the four shapes of Principle 1 (frontmatter, resource index,
   step skeleton with a one-sentence goal, non-negotiable rules and decision branches) →
   keep in L1.
2. **Contract-mandated inline?** — a feature spec or `tests/contract/**` requires that
   heading or literal to stay in `SKILL.md` (grep the governing spec tree and
   `tests/contract/**` before moving any named heading) → keep, and record the mandating
   file so step 8 can prove the case.
3. **Documentary detail?** — a move-out shape from Principle 1's table → push to
   `references/` (the skill's document layer); static templates or samples go to
   `assets/` when the skill ships one.
4. **Deterministic logic?** — one correct result for a given input (path derivation,
   validation, counting, transforms, decision trees) → push to `.specify/scripts/` per
   loop-playbook `## Step 5`; L1 keeps only the invocation line and the branch on its
   output.

A chunk that is none of these is a missing contract line, not a detail — write the rule
that makes it decidable.

## Pass 1 — L1 → L2 (the push)

- **Delete-and-absorb in one edit** (Principle 3): move the substance into its topic
  reference, then replace it in `SKILL.md` with a one-sentence pointer naming the file and
  its anchor. Never delete first and relocate later.
- **Route by scope** (Principle 2): cross-domain conventions go to a shared reference,
  domain specifics to the domain's own reference.
- **Update the resource index in the same edit** — a reference the index does not list is
  an orphan the next executor never reads.
- **A pointer is not a summary**: it names where the rule lives; it does not restate it
  (Principle 4 — one source of truth per piece of guidance).

## Pass 2 — L2 internal structure（L2 结构）

L2 is read on demand, so its shape decides whether one read is enough:

- **One topic per file.** When a reference serves two unrelated tasks, or its top-level
  headings form two independent themes, split it into sibling references and leave a short
  index at the top of the parent (a `README.md` once there are three or more children).
- **Stable anchors.** Headings are the address surface — `SKILL.md` and sibling references
  cite `path § heading`. Renaming a cited heading means updating every citing pointer in
  the same edit.
- **Link, don't repeat.** A rule shared by two references lives in exactly one of them;
  the other links to it. Duplicated tables drift apart silently (Principle 4).
- **Self-contained.** Each reference must read correctly without the prose that used to
  live in `SKILL.md` — assume the reader arrived from a search, not from the top.
- **No orphan, no empty scaffold.** Every file is reachable from the resource index; never
  create empty `references/`, `.specify/scripts/`, or `assets/` directories "for later".

## Pass 3 — L2 → L3 (codify)

When the same deterministic prose recurs across executions, extract it into a
self-describing script under `${SKILL_HOME}/scripts/` — structured input, structured
output, `--help` — and replace the prose with the invocation plus the branch on its
output. Judgment (trade-offs, ambiguity, review) stays prose. Complexity signals and the
payoff gate: loop-playbook `## Step 5`. A script added or changed here obeys Hard
Constraints 6–7 (capability read from its real surface; executed, not eyeballed).

## Exit gates

1. **Shape** — `python3 ${SKILL_HOME}/scripts/skill-shape.py <SKILL.md>` exits `0`. On a
   pre-existing over-budget baseline, `est_tokens_controllable` must not grow beyond the
   step-2 number; the Hard-Constraint-3 recorded exception carries both numbers and the
   delta.
2. **Pointers resolve** — every moved section has a pointer, and every pointer's file and
   anchor exist.
3. **Index matches inventory** — the resource index lists exactly the files present; no
   orphan, no phantom row.
4. **Contracts hold** — structural edits run the affected contract tests (step 8). A moved
   section that a spec or contract test mandates inline is moved back and recorded in
   gate 2's case list.

## Anti-patterns

| Symptom | Why it fails | Correct move |
|---------|--------------|--------------|
| A slimming pass deletes a section "to re-add later" | Detail loss; the next run cannot recover it | Delete-and-absorb in the same edit |
| Detail split into many micro-references with no index | The L2 reader now needs a search pass to find anything | Split only by topic; index the children |
| Judgment prose rewritten as a script | A script cannot weigh trade-offs; wrong input yields a confident wrong answer | Only one-correct-result logic goes to L3 |
| A contract-mandated heading moved to L2 | Contract/regression tests go red and the mandate is silently dropped | Keep it inline; record the mandating file |
| New detail written in L1 "because it is short and works" | The budget binds additions, not only removals | New detail defaults down (Hard Constraint 4) |
| Push-down skipped because the gate was already red before the loop | The debt compounds and the loop adds to it | Run the pass; on an over-budget baseline, push down at least this loop's delta |