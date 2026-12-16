# Contract: expression-gates.md 接线与规则 owner（expression-gates-wiring）

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**FR 覆盖**: FR-002, FR-004, FR-005, FR-006, FR-007, FR-009, FR-012, FR-013, FR-014, FR-015
**载体**: `shared/workflow/expression-gates.md`（镜像 `.specify/shared/workflow/expression-gates.md`）；设计来源契约，不是第二 owner（规则语义的唯一 owner 是本文件所约束的 `expression-gates.md` 自身）

本契约固定 `shared/workflow/expression-gates.md` 新增/修正的四处内容：四条规则句的唯一 owner 归属、
阶段算子表 `G-plan-structure` / `G-implement-structure` 的基线调用接线、结构面日期快照与机制句的一致性、
以及 gate-then-commit 顺序与读数定义。既有字面量守卫（`test_expression_gates_doc.py` 的 c05/c06 等）所需措辞 MUST 保留。

## 条款

- **C-17** (marker & untracked rule sentences — single owner): `shared/workflow/expression-gates.md` § 证据分级与 as-of MUST 承载两条规则句（为核心概念提供双语表述，例如「散文视图（prose view）」「untracked 基线」）：(a) 标记判定——一行只有在其**散文（剥离行内代码 span 后的文本）**中出现标记 `证据：` / `证据:` 时才被视为带标注的断言行；只出现在行内代码 span（单反引号或多反引号代码段）里的标记字面量不构成注记行、不产生 finding；围栏代码块按既有规则整段跳过；用于标记判定的剥离不破坏合法标注字段中的行内代码（`source:` 值仍被正确解析）。(b) untracked 基线——git 工作树内无提交历史的受检路径（untracked、已 `git add` 未提交、被忽略但经 `--path` 显式指定）的 `as-of` 基线取 `HEAD` 提交日期（`git log -1 --format=%cs HEAD`，与 tracked 文件 `%cs` 同钟），不使用文件系统 mtime；过期仍报 `as-of-stale`；仓库无 `HEAD`（unborn）或非 git 上下文保持显式 `not-evaluated` 降级（退出 1，`--allow-degraded` 为唯一显式放宽）；同日提交前后读数一致。两条规则句的定义点计数 MUST 为 1（仅本文件），其他位置只按路径引用或指针。(FR-002, FR-004, FR-005, FR-012, FR-014; SC-007)
- **C-18** (pointer-only definition & baseline rule sentence): 同节 MUST 以双语定义 `pointer-only commit`（指针提交）并写出可机械判定的判据形态：针对某文件的提交相对其首父只改动指针/引用记号（Markdown 链接目标、URL、含 `/` 的路径引用 token（可带 `#anchor`））与封闭的指针框架词（ASCII 不分大小写：`owner` / `pointer` / `see` / `reference` / `ref` / `path`；CJK 精确：`指针` / `路径` / `路径引用` / `见` / `链接`）与封闭的指针框架标点（反引号 `` ` ``、`:`、`：`、`→`、`->`；该封闭词集与标点集 MUST 与 C-05 / data-model E-4 完全一致）而不改动断言内容（其余 token 序列逐项相等且指针 token 序列确有变化）；混合改动（指针+内容）、文件首次提交（无父版本）、仅空白/标点改动均按内容提交（保守侧）；判定不读提交信息措辞。并 MUST 声明：as-of 基线取该文件最近一次非 pointer-only（内容提交）的 `%cs` 提交日期，pointer-only 提交 MUST NOT 重置 as-of 基线；内容提交 MUST 仍推进基线。既有 `## 证据分级与 as-of` 的 `as-of-stale` 句 MUST 与该基线口径对齐（「早于该文件的 as-of 基线」），不与之冲突。(FR-006, FR-007, FR-012, FR-014; SC-003, SC-007)
- **C-19** (gate-then-commit order & reading set): `shared/workflow/expression-gates.md` MUST 定义 gate-then-commit（写入→门禁→提交）顺序与读数：顺序固定为「写入/编辑（工作树）→ 门禁（对工作树内容判定，不要求先有提交）→ 提交 → 提交后复跑同一命令」；门禁 MUST 可在提交存在之前完成判定（不得要求先提交后过门禁）。「提交后复跑一致」= 同一工作树内容下提交前与提交后的四项读数全部相同：退出码、evidence face 状态（`pass` / `fail` / `not-evaluated`）、finding `(rule, path, line)` 集与 degradation `(status, path, line, reason)` 集（`requirements.md` FR-012 Q4 称「读数三元组」即指该四项集合）；同日提交不翻转，跨日按既有 as-of 语义。pointer-only 提交后复跑仍退出 0；过期/畸形标注或基线外新增结构违规仍 MUST 非零退出。(FR-012, FR-013; SC-005)
- **C-20** (operator table wiring): § 阶段算子表的 `G-plan-structure` 与 `G-implement-structure` 两行「执行算子」列 MUST 指向可复用基线的调用形态，命令形如 `` `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root . --baseline docs/.speckit/validate-baseline.json` ``，判据写为「零新增违规：`new` 为空」（已知/豁免与陈旧条目可见但不阻断）；该命令的脚本路径 MUST 存在，且命令中每个 `--flag` MUST 出现在该脚本的 `--help` 中（既有算子命令可调用守卫动态成立）。算子表 MUST 保持 8 阶段覆盖、列集不变、算子 id（`G-plan-structure` / `G-implement-structure`）不变、对应面 `structure-links-build` 不变、阻断级别 `blocking` 不变、行数不减少。示例命令在 plan 阶段不执行（前提：`docs-utils.py` 新增 `--baseline` 旗标与 `validate` 基线分类由 implement 阶段落地）；钉住该示例的守卫 = `tests/contract/test_docs_evidence_gate.py` 的 CLI 契约与算子行用例（C-25(f)/(g)）及既有 `tests/contract/test_expression_gates_doc.py::test_c15`（动态读该脚本 `--help`）。(FR-009, FR-012, FR-014; SC-007)
- **C-21** (structure baseline consistency): § 结构/链接/构建只是必要条件 MUST 保持既有判据句（「零新增违规」、结构只是必要条件、MUST NOT 援引为内容正确性证据、站点层缺失记 `not-applicable`），同时对齐可复用基线机制：零新增判据 MUST 指向 docs-utils 基线调用形态并**只按路径指针**引用其存储形态/旗标（指向 `skills/external/create-docs/scripts/docs-utils.py` 与 `skills/external/create-docs/references/engine-invocations.md` § Validate），不复述字段或 schema；2026-10-24 快照（`violations = 3` — `broken-link` 2 + `note-frontmatter` 1）可保留为 dated record，但 MUST NOT 与机制句冲突或被称为机制基线。(FR-012, FR-014; SC-007)
- **C-22** (OSOT and preserved value domains): 四条规则句（标记判定、untracked 基线、pointer-only 定义与基线、gate-then-commit 顺序/读数）的唯一定义点 MUST 是 `shared/workflow/expression-gates.md`；validate 引擎、基线存储 schema、旗标与身份/生命周期定义点 MUST 是 `skills/external/create-docs/scripts/docs-utils.py` 及其 `references/engine-invocations.md` § Validate（`--help` 为旗标词表 owner）；六面封闭集、算子 id、阶段集合、`confirmation-gates.md` 判据与阈值、`evidence-step.md` 七态与 `single-run-evidence.md` 值域、`structure-baseline.txt` 机制 MUST NOT 被重定义、合并或放宽；其他位置（命令模板、技能、特性文档）MUST 只按路径指针引用，`skills/external/create-docs/SKILL.md` 至多允许必要的指针加法。(FR-014, FR-015; SC-007, SC-010)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-17 / C-18 / C-19 | FR-002, FR-004, FR-005, FR-006, FR-012, FR-013, FR-014 | 定义点检索计数 = 1（expression-gates.md）；指针可解析；c05/c06 字面量保留 |
| C-20 | FR-009, FR-012, FR-014 | 算子行命令 `--help` 可接住（`test_expression_gates_doc.py` c15 动态守卫）；id/面/阻断级不变 |
| C-21 | FR-012, FR-014 | 快照保留为 dated record；机制句只按路径引用 docs-utils 侧 |
| C-22 | FR-014, FR-015 | 值域与封闭集不变；他处只指针 |
