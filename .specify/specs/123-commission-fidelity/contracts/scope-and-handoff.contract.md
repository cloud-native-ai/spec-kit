# Contract: 范围纪律与落位交接（scope-and-handoff）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**FR 覆盖**: FR-024, FR-025, FR-026, FR-027, FR-028
**载体**: 变更集记录（`verification.md` / SC-007 证据）、owner 文档与规格的写作纪律、收尾报告与状态脊的披露。

本契约规定范围闭合、One Source of Truth 层级、术语命名、相对判据与线后落位交接。它不规定映射与台账内容（归前三份契约）。

## 条款

- **C-24** (no new machinery): 本线 MUST NOT 新增 linter / 评分器 / 登记系统 / 新流程步骤 / 功能性脚本；MUST NOT 新建目录（除既有 `shared/definitions/`、`tests/contract/` 内的文件、`.specify/specs/123-commission-fidelity/` 子树与既有 registry 载体）。执行形态 = 评审 + 按需的定向契约测试。(FR-024)
- **C-25** (One Source of Truth layering): 台账字段表与取值域 MUST 只在 owner 文档出现一次（运行时 owner）；本规格（FR 与原则草案）连同 `.specify/specs/123-commission-fidelity/` 下的设计制品（含 `contracts/` 契约集——SC-006 度量口径例外 (iv) 的逐项成员）是本特性的**设计来源**（dated design source，MUST NOT 被读作运行时 owner；契约条款内的成员重列属设计来源形态，不构成运行时第二 owner）；`tests/` 下的字面量是宪法 XIV 允许的**测试钉值**；其余位置 MUST 按路径引用。判定读数是 SC-006 的「规范性定义正文」计数 = 1（含允许例外集），不是测试的整仓断言。(FR-025)
- **C-26** (grounded naming): 三个术语 MUST 按以下写法出现并使用同形：**Commission Fidelity（委托保真）**、**Fidelity ledger（保真台账）**、**Load-bearing classes（要件四类）**；`shared/definitions/` MUST 是 owner 文档的落位处。(FR-026)
- **C-27** (relative criteria): 镜像与测试读数 MUST 以**相对判据**记录——镜像一致性以「相对编辑前实测基线无**新增**漂移」计（基线：2026-12-10 `sync-mirrors.py --check --only shared` rc 0、138 文件逐字节一致）；测试以「失败名相对冻结基线**零新增**」计（基线与比较命令记录在 `test-evidence/`）；MUST NOT 在既有失败存在时以「全绿 / 绝对通过」作判据。(FR-027)
- **C-28** (handoff contract): 收尾 MUST 披露原则的落位状态（待落位）与线后 `/speckit.constitution` 的输入指针（本规格 + owner 文档），MUST NOT 宣称原则已生效或已落位。交接契约四项 MUST 在收尾报告的披露中逐项可定位：
  1. **入参** = 本规格 § 待落位原则草案的逐字文本 + owner 文档路径 + A-08 的最终编号与 `x.y.z.ddd` 版本裁决权；
  2. **回指** = 落位后由落位运行的 Sync Impact Report 记载来源指针（本规格路径 + owner 文档路径）；
  3. **不回写** = owner 文档按名称「Commission Fidelity（委托保真）」引用原则、不引用编号——该前提由 C-06 的判定锚 ③（`XXV` 与编号引用形态的缺席）强制且可机械复算，故落位后无需回写 owner 文档；本规格作为日期化设计来源不回写；
  4. **非编号预留** = 草案编号 `XXV` 不构成编号预留，「待落位」标记 MUST NOT 被读作宪法现状断言。(FR-028)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-24 | FR-024 | SC-007 变更集 ⊆ 允许差异集（①–⑥）；无新脚本 |
| C-25 | FR-025 | SC-006 检索记录（计数 = 1 + 例外集归类） |
| C-26 | FR-026 | 术语出现形态检查（review 记录；不新增测试断言） |
| C-27 | FR-027 | 镜像基线 / 测试基线读数记录于 `test-evidence/` |
| C-28 | FR-028 | 收尾报告 + 状态脊的披露（四项逐项可定位） |

## 守卫义务

- C-24 / C-25 / C-27 的判定是范围与检索读数，在 review / 收尾阶段执行并留痕；契约测试不复跑这些全仓判定（避免第二个范围判定器）。
- C-26 由 review 的措辞检查承载：三个术语在 owner 文档与规格内按上述写法出现；测试不断言术语字面（避免把命名漂移变成结构失败）。
- C-28 的披露载体是收尾报告与状态脊；quickstart S-2/S-3 给出落位运行的入参与期望，供线后子代理按图索骥。
