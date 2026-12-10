# Commission Fidelity（委托保真）— Complete Discipline Owner Page（完整纪律 owner 页）

**归属 / Owner**: 本页是 **Commission Fidelity（委托保真）** 完整纪律的单一运行时 owner。它拥有以下五个内容面：① 规范载体（原文保留位置与提示词引用形态）；② 保真台账的字段封闭集（字段成员、取值域、必填条件、落点与排序）；③ 要件四类的成员判据与判别程序；④ 回译程序（四步、行动前时机、两类处置与两跳同规）；⑤ 适用面映射（接触点封闭集与逐行欠/不欠读数）。

本页的框架源是 `shared/definitions/commission-fidelity-definitions.md`；运行时镜像 `.specify/shared/definitions/commission-fidelity-definitions.md` 由 `scripts/python/sync-mirrors.py --only shared` 生成，MUST NOT 手写。其余位置——本规格、原则草案、命令与技能文档——引用这些内容时 MUST 使用路径 + 节锚点，MUST NOT 复述本页的字段表、取值域、判别程序或成员清单正文。本页按名称引用原则，不以编号引用。增长与删除规则：成员集或判据的任何变化须一次 owner 修订，并同批更新守卫模块 `tests/contract/test_commission_fidelity.py`。

## 1. 规范载体（Canonical Carrier）

本节拥有原文保留位置与提示词引用形态的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

## 2. 台账字段封闭集（Fidelity ledger field closed set）

本节拥有 Fidelity ledger（保真台账）的字段封闭集、取值域、必填条件、落点与排序的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

## 3. 要件四类成员与判别程序（Load-bearing classes and discriminator）

本节拥有 Load-bearing classes（要件四类）的成员判据与判别程序的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

## 4. 回译程序（Back-Translation Procedure）

本节拥有回译程序（四步、行动前时机、两类处置与两跳同规）的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

## 5. 适用面映射（Applicability Mapping）

本节拥有接触点封闭集与逐行欠/不欠判据的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。
