# Contract: 逐字承载（input-and-verbatim）

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**FR 覆盖**: FR-001, FR-002

本契约规定两项逐字承载义务：委托原文与 R1/R2 规则正文对派发简报的无损承载。两者在 requirements 阶段已完成；条款在此作为可复核的验收形态，约束后续阶段 MUST NOT 改动它们。

## 条款

- **C-01** (verbatim delegation input): `requirements.md` 的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的委托原文（131 chars，含中英标点），MUST NOT 改写、摘要或翻译。可复算判据：该行引文与简报原文逐字符比对差为空（SC-009；证据 `test-evidence/verbatim-check.txt`）。(FR-001)
- **C-02** (verbatim rule text): `requirements.md` § 规则正文的 R1 与 R2 条目 MUST 与派发简报 §2 逐行一致（19 行），MUST NOT 在承载时改写、合并或删减条目；Functional Requirements 是对正文的可判定解读，二者冲突时以 § 规则正文为准。可复算判据：逐行比对差为空（SC-009）。(FR-002)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-01 | FR-001 | `test-evidence/verbatim-check.txt`（requirements 阶段已采集，差为空） |
| C-02 | FR-002 | 同上；本契约的条款引用不构成对正文的复述——正文只存在于 requirements § 规则正文（设计来源例外 (iv)） |

## 守卫义务

- 两项均为已满足的输入义务；`tests/contract/test_docs_pattern_discipline.py` MUST NOT 复检 requirements 的逐字内容（其 owner 是 requirements 阶段的 verbatim-check 证据，守卫复检会形成第二判据面）。
- 后续阶段（tasks / implement / review）MUST NOT 编辑 `**Input**` 行与 § 规则正文；变更集判定（SC-008）以名称级 diff 覆盖该保证。
