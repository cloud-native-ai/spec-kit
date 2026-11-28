# Declared addressing channels (fixture)

- `human-chat` sample: a human addresses `skill:create-plan` by name in the chat; expected decision: fail-closed, name `/speckit.plan`, zero dispatch, zero write, zero slot.
- `programmatic` sample: a command invokes `skills/internal/create-plan/SKILL.md` by explicit path as an execution step; expected decision: the existing programmatic result (plan.md artifact).
