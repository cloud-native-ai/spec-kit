# Skill anatomy — layout, disclosure ladder, exclusions, frontmatter surface

The physical shape a created Skill takes. `SKILL.md` keeps the pointer; this file
carries the detail.

## Resource Directory Layout

```
${SKILL_HOME}/
├── SKILL.md            # Required, Skill main body
├── .specify/scripts/            # Executable scripts (optional)
├── references/         # Reference materials loaded on demand (optional)
└── assets/             # Static assets for outputs (optional)
```

The project creation script may create standard empty resource directories during
scaffolding. Treat those as acceptable generated structure; only fail validation for
unrelated documentation files, broken links, or resource directories whose
checked-in contents are not needed by the Skill.

## Progressive Disclosure

1. Discovery: Read `name` + `description`
2. After match: Read `SKILL.md` body
3. When needed: Read `.specify/scripts/`, `references/`, `assets/`

Constraints:
- `SKILL.md` recommended < 500 lines
- Reference chain at most one level (from `SKILL.md` directly to resource)
- Use relative paths uniformly (prefer `./references/...`)

## Content NOT to include

Do not add unrelated documents: `README.md`, `INSTALLATION_GUIDE.md`,
`QUICK_REFERENCE.md`, `CHANGELOG.md`, process logs, or full retrospectives.

## Degrees of Freedom

- **High freedom**: Text strategies for multi-path problems
- **Medium freedom**: Pseudocode / parameterized scripts for configurable primary paths
- **Low freedom**: Fixed scripts / steps for high-risk error-prone operations

## Optional Frontmatter

Optional frontmatter (on demand):
- `argument-hint`
- `user-invocable`
- `disable-model-invocation`
- `skill_id`: deterministic identifier for discoverability
- `stateful`: optional statefulness marker. Its value domain, default reading, illegal-value handling and the separate state-declaration form are owned by `.specify/shared/definitions/stateful-skill-definitions.md` — this list only registers the key's existence.

## Feedback Section

The `## Feedback` section is the final workflow section (mandatory). In Spec Kit project
mode, copy the **skill reference form** from `.specify/shared/workflow/feedback-step.md`
§ *Embedded reference forms* **when those shared docs are present** (it begins with the
runtime-mode gate), substituting only `skill:<name>`. That form is a pointer plus the unit
id, so the section MUST NOT restate the owner's reflection rules, submission-prompt
semantics or red lines — a restated copy is what drifts. In standalone mode, write a
self-contained variant — keep the runtime-mode gate and the reflection steps, drop the
`feedback-utils.py` invocation and threshold prompt. A new Skill lacking a `## Feedback`
section is **non-conformant** and MUST fail validation.

## Slash Behavior Notes

Skill behavior in the `/` menu is controlled by frontmatter:
- Default: Manually invocable + auto-triggerable
- `user-invocable: false`: Not manually invocable
- `disable-model-invocation: true`: Not auto-triggerable
- Both set: Both disabled