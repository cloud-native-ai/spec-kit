# Contract: 委托原文与输入逐字承载（input-and-verbatim）

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**FR 覆盖**: FR-001
**载体**: `.specify/specs/125-gitignore-discipline/requirements.md`、`test-evidence/verbatim-check.txt`（设计来源，不是第二 owner）

本契约规定用户委托原文的承载形态与复算判据：委托文本与原文语言为 canonical，任何转述遵守
Commission Fidelity。运行时规则正文归 `shared/guidelines/gitignore-discipline.md`，本契约不复述。

## 条款

- **C-01** (input verbatim carries the commission): `requirements.md` 的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的用户委托原文（含 `@.gitignore` 原样，不增删改、不翻译、不概括），原文及其语言为 canonical；对委托的任何转述 MUST 遵守 Commission Fidelity（宪法 XXV）。可复算判据：`test-evidence/verbatim-check.txt` 记录的逐字符比对差为空；本 plan 的 Summary 携带 fidelity ledger（carried / renamed / dropped 显式处置）。(FR-001)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-01 | FR-001 | `requirements.md` `**Input**` 引文与简报 §1 逐字符相等；fidelity ledger 见 `plan.md` § Summary |
