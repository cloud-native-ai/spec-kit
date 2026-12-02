# Standalone mode — adaptations when no `.specify/` exists

`${SKILL_WORKDIR}/.specify/` **does not exist** → **standalone mode** (first-class, not a
degraded path): the target is a plain skills directory owned by the host application —
e.g. QoderWork, Wukong, OpenClaw global skill directories — or a generic project's own
`skills/` root. The detection rule and the full behavior matrix are owned by
`.specify/shared/workflow/runtime-mode.md` when it is present; this file carries the
adaptations the create workflow applies.

## Standalone-mode adaptations

- `SKILL_HOME` is a sibling directory in the host skills directory; **align the new Skill's format with the existing skills there** (inspect one or two siblings first).
- **Skip** Step 7 (propagation to built-in role agents) — that surface does not exist. Step 5 (identity finalization) applies in both modes; use the host skills directory paths, not `.specify/**`.
- In Step 3, emit a **self-contained** `## Feedback` section (gated reflection, no `feedback-utils.py` invocation) instead of the engine-backed reference form.
- Do not scaffold or reference any `.specify/**` path in the generated Skill.

## Host-directory ownership

The host skills directory may be root-owned in some environments (container-created
leftovers); report an unwritable target up front with the `sudo chown -R $USER <dir>`
remedy instead of discovering it at the first write.