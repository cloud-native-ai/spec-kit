# Contract: expected-artifact-set（预期制品集与 tasks 覆盖映射）

**Feature**: 117 | **Spec**: `../requirements.md`
**性质**: 制品契约。声明落在 review 派生规则已读取的位置；派生规则 owner 不变，本契约不引入第二派生或校验器。

## plan 侧声明

**C-201** plan 模板 MUST 在 `## Project Structure` 内恰含一个三级段 `[[STR-002]]`；plan 模板的二级段序列 MUST 保持不变（唯一新增二级段是 `[[STR-001]]`）。 (FR-005)

**C-202** [[STR-002]] MUST 要求在 plan 检查点前定稿成员声明，且 MUST NOT 推迟到 review 或 implement。 (FR-005)

**C-203** 成员声明 MUST 枚举本 spec 将创建或修改的每个制品：标准 spec 阶段成员、特性专属交付（源码/测试/镜像/文档）、清扫分类为 `affected` 的每个 pinned 测试文件（其断言钉住被改动事实；`coincidental` 命中不是成员）、仓库声明的标准生命周期目标；每个成员 MUST 记录路径（整文件、repo 相对）、类别与创建或修改。 (FR-005)

**C-204** 刻意不产出某个标准成员时，声明 MUST 写成缩减集并为每个被省略成员给出理由；tasks MUST NOT 为被省略成员生成行。 (FR-005)

**C-205** [[STR-002]] 的落点 MUST 是 `shared/workflow/acceptance-hardening.md` § Review Composition 已读取的位置；该派生规则 MUST 继续拥有预期集的 review 侧派生，本特性 MUST NOT 引入第二派生规则、重复枚举或新校验器。 (FR-006)

**C-206** 仓库声明了「每个特性都必须创建或更新」的标准生命周期目标时，[[STR-002]] MUST 以标准成员身份点名该目标及其注册规则，tasks MUST 含其注册行；仓库无此声明时，plan MUST 记录显式 `none` 读数。 (FR-007)

**C-207** 本仓的标准生命周期目标是 `.specify/features.md` 特性注册表行与绑定特性详情文件（注册规则 owner：`shared/workflow/feature-integration.md` § Feature Binding Rules）；本特性的 plan MUST 以标准成员点名它，MUST NOT 以沉默充当 `none`。 (FR-007)

**C-208** [[STR-002]] MUST 以指针声明其与 review 派生规则的关系：plan 声明是输入，review 侧派生是 owner；段内 MUST NOT 复制 review 侧的派生枚举。 (FR-006)

## tasks 侧覆盖

**C-209** tasks 模板 MUST 恰含一个二级段 `[[STR-003]]`；该段 MUST 要求把每个 affected pinned 测试与每个预期制品集成员映射到至少一个 owning 任务行。 (FR-004, FR-008)

**C-210** [[STR-003]] MUST 定义映射动作为生产、更新或执行该条目的 re-pin，并要求映射表逐条记录来源、条目与 owning 任务行。 (FR-008)

**C-211** [[STR-003]] MUST 声明：存在未认领的 affected 条目或未覆盖的成员时，tasks 生成 MUST NOT 判完成。 (FR-004, FR-008)

**C-212** [[STR-003]] MUST NOT 引入 plan 两段之外的来源条目，也不得成为第三处成员枚举。 (FR-008)

## fixture 判定

**C-213** 标准集 plan MUST 被判定辅助函数接受；缩减集 plan MUST 被接受且其每个省略理由在场、tasks 无对应行；缺声明 plan MUST 被判红。判定辅助函数对标准集与缩减集均须通过（反空真）。 (SC-004)

**C-214** closure-registry 形 fixture MUST 使目标以标准成员出现并带注册规则，且 tasks 含注册行；无声明 fixture MUST 在 plan 内被显式记录为 `none`。 (SC-004)

## 可追溯性

| 条款 | 需求 | 实现期测试 |
|------|------|------------|
| C-201…C-204, C-208 | FR-005, FR-006 | `test_expected_artifact_set_contract.py` |
| C-205 | FR-006 | 同上（指针关系；无第二派生的文本断言 + 稳定性证据） |
| C-206, C-207 | FR-007 | 同上（本仓注册表标准成员 + `none` 分支文本） |
| C-209…C-212 | FR-004, FR-008 | 同上（`[[STR-003]]` 段与映射规则） |
| C-213, C-214 | SC-004 | 同上（三 plan fixture、三 tasks fixture 与 lifecycle fixture 群判定：标准/缩减 plan、缺声明红相、`tasks/reduced-set.tasks.md` 无省略成员行、`lifecycle/tasks-with-registration.tasks.md` 注册行、`none` 读数） |