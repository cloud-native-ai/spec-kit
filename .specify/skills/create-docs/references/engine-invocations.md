# Engine invocations — command forms and payload shapes

Scope: the invocation faces this skill's flows run against `scripts/docs-utils.py`, and the payload
shapes they hand it. Which step runs which action stays in `SKILL.md` § Workflow, and the engine's
`--help` is authoritative for every argument. This page relocates detail; it states no rule of its own.

## Notes lifecycle

Run from the project root (`--root .`):

```bash
python3 ${SKILL_HOME}/scripts/docs-utils.py --action scan --root .           # 分组报告 + invalid 修复建议
python3 ${SKILL_HOME}/scripts/docs-utils.py --action expire --root .         # 超期 draft → expired（绝不删除）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action clean --root .          # dry-run 候选清单
python3 ${SKILL_HOME}/scripts/docs-utils.py --action clean --yes --root .    # 人工确认后的真删除（仅 notes 区）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action archive-check --root .  # 归档完整性（target 必须存在）
python3 ${SKILL_HOME}/scripts/docs-utils.py --action stats --root .          # 统计
```

## Validate — the finding kinds

`--action validate` reports reserved-name case / misuse / misplacement, the one-screen root-entry
threshold, broken links, ADR numbering and notes frontmatter.

## Audit — the `--items-file` payload

`--items-file <json>` takes a **flat JSON list** of objects:

```json
[{"action": "...", "source": "...", "target": "...", "result": "..."}, ...]
```

Do NOT pass a grouped/nested object: the engine iterates the list directly and a grouped shape
crashes with a raw `AttributeError`.