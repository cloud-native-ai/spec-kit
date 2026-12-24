# Self-Improvement Contract（本技能自身的改进契约）

> 本文承载 SKILL.md `## Self-Improvement Contract` 的细则；SKILL.md 只保留指针。

## 归属与镜像

- Repository canonical source：`skills/external/draw-diagram/`；runtime mirror `.specify/skills/draw-diagram/` 由 `scripts/python/sync-mirrors.py --write --only skills/external/draw-diagram` 生成，**不手改镜像**。已安装项目内只有运行时副本（`.specify/skills/draw-diagram/`），以它为准。
- 约束：改 canonical 后同步镜像并以 `sync-mirrors.py --check --only skills/external/draw-diagram` 验证 byte-identical。

## 观察、修订、验证与对比

- **Own-run observation**：每次分派的路由命中（独占/矩阵/tie-break/问用户）、验收覆盖结果、重渲染次数、用户评价（见 [evaluation-form.md](./evaluation-form.md)）。
- **Mutation route**：`improve-skills`——路由错配、矩阵缺口、LDM 字段不足、引擎层语法/坑位均走此路由修订本技能，不手改运行态。
- **Validation route**：路由判定用 arena 账本历史案例回放；纪律类修订按 create-skills 压力测试法 RED-GREEN；**合并无损性**用 [merge-provenance.md](./merge-provenance.md) 首行的复核命令（退出 0 = 六引擎能力与事实仍在本技能内）。
- **Comparison signal**：同类请求的“问用户次数 ↓、重渲染次数 ↓、验收一次通过率 ↑”；语义确认一次通过率、阶段 2 语义零变化率、迭代预算遵守率。
- **Escalation boundary**：引擎渲染缺陷不再外移到独立技能——记入 `skill:draw-diagram` 反馈单元，并在条目中**点名引擎层**（如 `engine: plantuml`），以便处置时定位到 `references/types/<engine>/`。
