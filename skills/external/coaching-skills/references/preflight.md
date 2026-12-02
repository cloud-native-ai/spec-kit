# Run Preflight

Owner of reference: `SKILL.md` § Preflight (pointer). This file carries the run-start
checklist and the fail-closed ordering rule; the rules the checks restate are owned by
the sections each check names.

## Run Preflight

Run these checks in order before writing any artifact:

1. the Trainee parameter is present and resolves to exactly one executor — a command
   template or a skill hit — with valid frontmatter and a target other than this skill;
   the Trainee's own declared carrier is honored (the coach does not choose or impose
   one);
2. `<work>` is optional: an empty value is legal (no-argument execution) and is never
   treated as a missing parameter;
3. when the Trainee is a meta-skill, `<work>` names an identifiable subject to operate
   on; if it is empty, ask one targeted clarification and stop (never pick the subject);
4. the run directory does not already exist (see `SKILL.md` § Run Identity).

Any failure stops the run before the expectation phase and names what failed and
where it was searched. A run that passes preflight proceeds to write the expectation;
nothing else is a precondition.