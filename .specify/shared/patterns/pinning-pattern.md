# Pinning Patterns(钉住模式集)

> **Owner**: 定义层事实(对象与定义、闭集、阈值)归 `.specify/shared/definitions/pinning-definitions.md`;本页承载五个可复用的放置式子(A–E),每节含适用判据 / 不适用判据 / 本仓范例 / owner 指针,MUST NOT 内联定义层的闭集或阈值。行为指导见 `.specify/shared/guidelines/pinning-guidelines.md`。

## Pattern A — L1 Contract Line + L2 Anchor + L3 Script(L1 契约行 + L2 锚点 + L3 脚本)

- **适用判据(Applicability)**: 规则必须随 SKILL 触发在 L1 可见,但其判据细节与算法可下推;消费时刻跨「触发」与「执行」两阶。
- **不适用判据(Non-applicability)**: 规则只在执行时消费(纯 L3 即可);或属于完全位置免疫的琐碎规则——改走 L3,不以散文钉(散文钉定义见定义 owner 对 FR-007(5) 的指针形态)。
- **本仓范例(Example)**: `.specify/skills/improve-skills/SKILL.md` § Hard Constraints;`.specify/skills/improve-skills/references/skill-slimming-principles.md`;`.specify/skills/improve-skills/scripts/skill-shape.py`。三层各以指针互达,内容只在各自 owner 出现。
- **owner 指针(Owner pointer)**: `.specify/shared/definitions/pinning-definitions.md`。

## Pattern B — Cross-Layer Pointer-Form Repetition(跨层指针化重复)

- **适用判据(Applicability)**: 同一规则须在多个消费面可见(owner 页 / 常驻摘要 / 决策点),且各面不能各自维护内容;「强调」诉求来自注意力而非内容差异化。
- **不适用判据(Non-applicability)**: 各面需要不同表述(那其实是不同规则,应各有 owner);或某面无法解析指针——此时先补解析能力,不要退化为内容复制。
- **本仓范例(Example)**: `.specify/shared/guidelines/one-source-of-truth.md`;`.specify/templates/instructions-template.md` § One Source Of Truth;`tests/contract/test_one_source_of_truth.py`。同一事实一份 owner,其余是摘要指针与漂移守卫。
- **owner 指针(Owner pointer)**: `.specify/shared/definitions/pinning-definitions.md`。

## Pattern C — Problem-Time Pointer(问题时刻指针)

- **适用判据(Applicability)**: 某条高风险规则在特定决策点反复被忽略,且该决策点可插入规则的具体契约句。
- **不适用判据(Non-applicability)**: 决策点由外部宿主控制、无法插入文本(此时评估受控副本形态,不在本模式内);或只剩泛化提醒可用——那是被实测为 no-op 的形态,不得冒充修复。
- **本仓范例(Example)**: `.specify/shared/definitions/re-anchoring-definitions.md`;`.specify/templates/instructions-template.md` § Re-Anchoring (不忘初心 · 温故而知新);`tests/contract/test_reanchoring_contract.py`。运行内重读环在决策点以具体陈述重述,事实仍归 owner。
- **owner 指针(Owner pointer)**: `.specify/shared/definitions/pinning-definitions.md`。

## Pattern D — Contract-Inline vs Descendable-Content Decision(契约钉死 vs 可下推内容的判定)

- **适用判据(Applicability)**: 一段内容是否必须留在 L1 存在分歧,需要可判定的下推/保留结论。
- **不适用判据(Non-Applicability)**: 规则已有明确的「契约强制内联」来源(spec 义务或契约测试),不再逐段判定。
- **本仓范例(Example)**: `.specify/skills/improve-skills/references/pushdown-optimization.md` § The ladder — one question per content chunk。
- **本仓范例(Example, second anchor)**: 同一文件的 `.specify/skills/improve-skills/references/pushdown-optimization.md` § Pass 1 — L1 → L2 (the push)。
- **owner 指针(Owner pointer)**: `.specify/shared/definitions/pinning-definitions.md`。

## Pattern E — Anti-Patterns and Repairs(反模式与修复)

- **适用判据(Applicability)**: 审计一份候选改动,把重复写成复制(AP-01)、把强调写成膨胀(AP-02),或出现泛化提醒(AP-03)、无 owner 的钉(AP-04)、散文钉(AP-05)时,按本节给出纠正形态。
- **不适用判据(Non-applicability)**: 尚无可判定的 owner 语句——先按 AP-04 的修复方向指定 owner,再来这里;没有 owner 时任何放置都不可判定。
- **本仓范例(Example)**: `.specify/skills/improve-skills/references/constraint-placement.md` § Fix ladder (apply in order, minimally);本特性自身的四表面 dogfooding(owner 页 → 常驻摘要指针节 → 决策点入口指针 → 守卫,SC-008)。
- **owner 指针(Owner pointer)**: `.specify/shared/definitions/pinning-definitions.md`。