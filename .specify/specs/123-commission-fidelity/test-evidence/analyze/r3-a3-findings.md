# Analyze Findings — analyze-r3-a3（Round 3 增量复检，a3 读域）

- **Line / Run / Stage / Package / Attempt**: `123-commission-fidelity` / `r20261210T040000Z-123a` / `analyze` / `analyze-r3-a3` / `stage_attempt 3`
- **Date**: 2026-12-10 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊）
- **口径 owner**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **读域（本轮重检）**: `contracts/`（5 文件 / 28 条款）、`tasks.md`（32 行）、`research.md`
- **基线**: 第 2 轮 `r2-a3-findings.md`（5 条：HIGH 1 / MEDIUM 2 / LOW 2；全部经修复提交 `3bc59e034` 处置，含第 2 轮 HIGH 的独立验证 pass 记录）
- **域外只读核对（仅前提核验，不作域内新判定）**: `data-model.md:31,39,45,122`（E-3 投影与 V-05）、`requirements.md` FR-007 / FR-008（`:191-193`）、`.gitignore:2`、`scripts/bash/run-tests.sh`、`pyproject.toml:55-62`
- **写面**: 本文件（唯一；未修改任何其他文件）

**复用声明**: **a1（需求侧）与 a2（计划侧）复用第 1 轮读数**（`a1-findings.md` / `a2-findings.md`）——依据：a1/a2 读域自第 1 轮基线 `2c0510a11` 起未被任何后续提交触碰（`git log 2c0510a11..HEAD -- <a1/a2 域路径>` 输出为空）；本轮复算的 11 个复用文件 sha256 与第 2 轮登记值前缀一致（§ 1）。域内未重检文件（`mapping` / `scope-and-handoff` / `research`）未被 `3bc59e034` 触碰（哈希与第 2 轮登记一致）。

## 0. 头部统计

- 第 2 轮 5 条四态：**resolved 5 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0**（按级：HIGH 1 → resolved；MEDIUM 2 → resolved；LOW 2 → resolved）
- **本轮新增 2 条：MEDIUM 1 / LOW 1**（`r3-a3-F001…F002`）；**修复引入的新问题：0 条**（两条新增均为被修 loci 上检出的残余，非回归）
- CRITICAL 0 / HIGH 0 → 本轮无独立验证波义务（口径 owner §5.5：MEDIUM/LOW 跳过验证）
- **Verdict**: 修复闭合了第 2 轮全部 5 条（含唯一 HIGH）；修复未引入新问题；同句重写遗留 1 MEDIUM + 1 LOW 残余（谓词判定集双向灵敏度、锚③精度边界）。按 skill §9，仅 M/L 可带建议推进；不建议把本轮读作对残余两条的关闭。

## 1. 增量复检协议字段

**Touched-loci set（`3bc59e034` 在本域触及的 loci）**: C-06（锚③ + 守卫义务）· C-08（条款 + 守卫义务）· C-21② · C-23（条款 + 守卫义务）· tasks T003 / T004 / T008 / T011 / T013 / T023 / T024。
**One-hop neighbors re-checked**: C-28 第 3 项（`scope-and-handoff.contract.md:18`，引用锚③）· C-21⑥（`contract-test.contract.md:12`）· T012 / T022（C-08/C-07 认领行）· GATE-1（`tasks.md:29`，`--names-out` 语境）· C-19 / C-25（设计来源边界，未受触碰，只核前提）。

**Reused domains（path + sha256；第 1 轮读数）**:

| domain | 路径 | sha256 |
|--------|------|--------|
| a1 | `requirements.md` | `fd0b5474…d8c0ad` |
| a1 | `checklists/requirements.md` · `checklists/requirements-quality-2026-12-10.md` | `e7022b66…c1e4a` · `4ac3a8b4…9ac835` |
| a1 | `.specify/features.md` · `.specify/features/123-commission-fidelity.md` | `00c70318…3e3e0d` · `9ab9fa92…47333` |
| a1 | `test-evidence/analyze/a1-findings.md`（读数载体） | `007067cf…102c91` |
| a2 | `plan.md` · `data-model.md` | `de737522…60ec2` · `33d21a38…593d19` |
| a2 | `quickstart.md` · `feature-ref.md` | `2b94d2f2…0826ca` · `ac8496d0…380b8` |
| a2 | `test-evidence/analyze/a2-findings.md`（读数载体） | `f040cb7b…55b2fa` |

**本轮复检文件（内容哈希，供下轮复用判定）**: `contract-test.contract.md` `0004a0e4…f8a9c8` · `ledger-and-classes.contract.md` `0e387cc4…8027c4` · `principle-and-owner.contract.md` `44911cde…706b49` · `mapping.contract.md` `633452c7…6ccc07`（未触碰）· `scope-and-handoff.contract.md` `a4d26f3a…3cf317b`（未触碰）· `tasks.md` `24ec698c…d0d6fb` · `research.md` `8d875b3b…1b528e`（未触碰）。

**Carried finding disposition（摘要）**: 5 条全部 `fixed`（逐条证据见 § 2）。

## 2. 第 2 轮发现逐条判定

| id | 第 2 轮 severity | 判定 | 闭合证据 |
|----|------------------|------|----------|
| r2-a3-F001 | HIGH | **resolved** | C-23 `contract-test.contract.md:14` 改为「测试逻辑零写仓库树」：判据 = ①运行前后两次 `git status --porcelain` 剔除 `?? .pytest_cache/` 行后逐行一致 ∧ ②测试代码静态审计；解释器 / 运行器缓存路径（`__pycache__`、`.pytest_cache`）显式不计入判据，`PYTHONDONTWRITEBYTECODE=1` 与 `-p no:cacheprovider` 为可选抑制；tmp_path 副本豁免成文。守卫义务 `:52`、T024 `tasks.md:155` 同步；T004 `:82` / T023 `:154` 增可选抑制。前提复验：`.gitignore:2` 仅覆盖 `__pycache__/`（`git check-ignore` 命中），`.pytest_cache` 未被忽略 → 该剔除行确为必要且足量；`pyproject.toml:55-62` 的 pytest 配置无 addopts / junit / coverage → 默认运行无其它非缓存写口，判据可满足。两种读法并存的互斥已消除。 |
| r2-a3-F002 | MEDIUM | **resolved** | C-08 `ledger-and-classes.contract.md:12` 把 `target_span` 恢复为「对所有条目恒必填（`kind = dropped` 时承载台账内的具名缺口位）」，并显式挂靠 `data-model.md` E-3。对端前提复验：`data-model.md:31` E-3 节存在、`:39` 明言「丢弃时为台账内的具名缺口位」、`:45` 谓词投影以 `source_span` / `kind` / `target_span` 非空为无条件合取项——三方一致；旧条件化负例「dropped 填 target_span」已撤，正例补「`target_span` 为具名缺口位」（`:12`）。上游前提核验：FR-007 / FR-008（`requirements.md:191-192`）不载任何 `target_span` 条件 → 取向 (b) 无上游冲突。 |
| r2-a3-F003 | MEDIUM | **resolved**（所述两分支已闭；同类残余另立 r3-a3-F001） | C-08 `:12` 判定集由「恰七例」改为「至少十例」并补 ⑦（renamed 缺 `target_span`）、⑩（dropped + excluded-with-reason 缺 `reason`）⇒ 该条所述两分支现各有负例；另补 ⑧（dropped 缺 `target_span`，恒必填跨类别判别样本）与 ⑨（dropped 缺 `disposition`）。C-21② `contract-test.contract.md:12`、守卫义务 `ledger-and-classes.contract.md:39`、T003 `tasks.md:81`、T013 `:111` 全部改「至少十例」并指向 C-08。旧措辞「七例 / 恰七」零残留（§ 4）。 |
| r2-a3-F004 | LOW | **resolved**（所述样本已闭；同类残余另立 r3-a3-F002） | C-06 锚③ `principle-and-owner.contract.md:23` 改为三路合取：(a) 全文不含 `XXV`（大小写不敏感）；(b) 名称行无独立 `25`；(c) 候选 `\b[IVXLCDM]{1,8}\b` 经白名单 `ID/CLI/XML/MD` 剔除后做全词罗马结构 fullmatch。机械复验：`MILD` / `LID` 不命中（结构校验），`MD` / `CLI` / `XML` / `ID` 不命中（白名单），`xxv` 被 (a) 捕获，`原则 25`（带空格）被 (b) 捕获，`MIX` 正确转红——r2 所述「过宽四样本 + 过窄两形态」全部闭合。误报防护回归样本已入守卫义务 `:39`；T008 `tasks.md:95` / T011 `:98` 同步。 |
| r2-a3-F005 | LOW | **resolved** | C-08 `:12` 失败面括注改为「（缺失必填字段、出现禁止字段或取值越域）」，与判定集第 ③ 例（越域 `kind`）对齐；守卫义务 `:39` 与 T013 `:111` 无需改（不含该枚举）。 |

## 3. 本轮新增发现（2 条；修复引入 0 条，被修 loci 残余 2 条）

### r3-a3-F001 · MEDIUM · underspecification · C-08 判定集双向灵敏度仍有缺口（残余，非修复引入；同句重写未闭合）
- **artifact**: `contracts/ledger-and-classes.contract.md:12`（C-08 十例负例 + 一例正例）、`:39`（守卫义务）；`contracts/contract-test.contract.md:12`（C-21②「至少十例」）；`tasks.md:81`（T003）、`:111`（T013）
- **statement**: 判定集仍有两向不可判别的谓词形态通过全部十一例：
  (i) **负例侧**：十例中没有「`dropped` 且 `disposition` 取值越域」的样本（例如误填验收域值 `resolved`——正是 `research.md` C-D2 警告的同形混淆值）。不实现 `disposition` 域检查的谓词拒绝全部十例负例、接受正例，却把 `dropped + disposition = resolved` 判为**完整**；
  (ii) **正例侧**：仅钉一种合法形态（`dropped + excluded-with-reason + reason + 具名缺口位 target_span`）。按 C-08 的「`reason` 仅在 `renamed` 或 `excluded-with-reason` 必填」，合法的 `dropped + deferred`（无 `reason`）与 `carried` 条目均无「判为完整」样本——过严谓词（如「`dropped` ⇒ `reason` 必填」）同样通过全部十一例，却把合法条目判为**不完整**。
  两类缺陷与 r2-a3-F003 同属「判定集灵敏度不可证明」，故同按 MEDIUM 计；该缺口在修复前即存在（非回归），但本轮 C-08 将该句重写为「至少十例」，是闭合该类的时机而未闭合。
- **evidence**（可复算，本轮内存模拟）: 按 C-08 正确谓词 → 十例负例全拒 + 正例接受；变体 P3（缺 `disposition` 域检查）→ 同样全绿，但 `dropped + disposition = resolved` 被判完整；变体 P2（`dropped` ⇒ `reason`）→ 同样全绿，但合法 `dropped + deferred`（无 `reason`）被判不完整。C-08 条件句与十例清单同见 `:12`；`reason` 的必填条件仅 `renamed` / `excluded-with-reason` 两情形。
- **propagation_surface**: 完整性谓词（`tests/contract/test_commission_fidelity.py` 的断言语义，implement 阶段产物）+ C-21②「判定集灵敏度」意图 + owner 文档 § 2 的运行时台账判定读法。
- **recommendation（offer，不自动应用）**: 负例集补「`kind = dropped`、`disposition` 越域（如 `resolved`）」；正例集补合法形态样本（`dropped + deferred` 无 `reason`；`carried`；`renamed + reason`），或将集合表述改为「至少覆盖上述分支（含一例接受样本/合法形态）」并以两侧样本各负其责。

### r3-a3-F002 · LOW · underspecification · C-06 锚③ 残余精度边界（残余，非修复引入；白名单封闭枚举与词元边界未钉死）
- **artifact**: `contracts/principle-and-owner.contract.md:23`（C-06 锚③ (b)(c)）、`:39`（守卫义务变异方向）；`tasks.md:95`（T008）、`:98`（T011）；前提面 `contracts/scope-and-handoff.contract.md:18`（C-28 第 3 项引用锚③）
- **statement**: 修复闭合了 r2 点名的样本，但同两类边界仍欠指定：
  (i) **白名单为封闭枚举，而同形缩写是开放集**：`CI`（=101）/ `CD`（=400）/ `CM`（=900）/ `DV`（=505）等常见缩写通过罗马结构 fullmatch 且不在白名单 → 合规的「Commission Fidelity」行会误转红（`:23` 的「`CLI`/`MD` **一类**」措辞把豁免面说得比实现宽）；
  (ii) **「独立词元」的边界语义未固定**：按契约字面的 `\b` 读法，CJK 相邻形态不产生候选/边界——`原则25`（无空格）不被 (b) 捕获、`原则XXIV` 不被 (c) 捕获（`XXV` 仍由 (a) 全文子检查兜底）；若实现改用数字 lookaround，又会被 (b) 捕获——同一契约存在两种可判读结果；
  (iii) (b) 为「同行判定」已明示，但守卫义务的「『原则 25』变体」变异样本未钉所在行形态：名称行外的 `原则 25` 按 (b) 不转红，变异样本的可判红性依赖未钉的边界读法（(ii)）。
- **evidence**（可复算，本轮模拟）: `Commission Fidelity 在 CI 流水线中执行评审` → 候选 `CI` fullmatch 命中（误红）；`CD` / `CM` / `DV` 同；`原则25落地` → `\b25\b` 不命中（数字 lookaround 命中）；`原则XXIV落地` → 候选提取为空（带空格形态 `原则 XXIV 落地` 命中）；`MILD` / `LID` / `MD` / `CLI` 均不误红（与 § 2 F004 一致）。白名单与结构校验原文见 `:23`；变异方向原文见 `:39`。
- **propagation_surface**: `test_principle_pointer_consistency` 的误报 / 漏报面；C-28 第 3 项「不回写」前提的机械强制面（owner 文档写作期）。
- **recommendation（offer）**: 把白名单扩为含 `CI` / `CD` / `CM` / `DC` / `DV` 等（或改为「原则/Principle 邻域内」的范围收窄）；把 (b)(c) 的边界形态钉死（如 `(?<![0-9A-Za-z])25(?![0-9A-Za-z])`，并显式规定 CJK 相邻是否计入「独立」）；把「原则 25」变异样本所在行形态写死（名称行内）。

## 4. 确定性门读数（本轮全量复跑）

- `python3 .specify/scripts/python/validate-tasks.py .specify/specs/123-commission-fidelity/tasks.md` → `PASS — 0 error(s), 0 warning(s)`，exit 0（32 行）。
- `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/123-commission-fidelity` → `status: ok`，exit 0；`[fr-uncovered] pass (0)`；`[clause-uncovered] pass (785)`（基线内）；`[coverage-baseline-delta] pass (0)`；`[clause-unparsable] fail (111)` 为全仓既有类（与第 2 轮同读数，非本修复引入）。
- 结构计数（可复算）: 条款 28（`**C-NN**` 标签各恰一次、无 C-29+）；任务 32（T001…T032 无重复）；`[green:]` 真认领 28（每条款恰一次）；断言分布 18 个测试函数。
- 旧措辞残留扫描（本域）: 「七例」「恰七」「不含 target_span」「仓库树零写入」「dropped 禁现」「MIX」「不改任何文件」「恰十例」均零命中。
- 前提核验: `data-model.md` E-3（`:31,:39,:45`）与新 C-08 语义一致；`requirements.md` FR-007/FR-008 不含 `target_span` 条件（取向 (b) 无上游冲突）；`.gitignore:2` 仅忽略 `__pycache__/`；pytest 配置无 addopts/junit/coverage。

## 5. Cross-domain notes（未作域内新判定依据）

- **data-model V-05**（`data-model.md:122`「三条负例与一条正例」）现窄于 C-08 的「至少十例 + 一例」（修复记录 Notes 已披露「供 a2 域下轮增量核验」）；a2 读域只读，本轮未作新判定，也未重复立条。
- **requirements FR-008**（`:192`）保留「`kind = renamed` **与** `disposition = excluded-with-reason`」合取字面（a3-F009 遗留备注，C-08 已用「或」）；归 a1 域。
- **research R-06**（`research.md:79`）的原型读数（三负例 + 一正例）是 plan 期 dated record（该文件第 6 行明示「dated record 只作可行性输入」），不构成规范性冲突；规范性判定集归 C-08。
- **SC-008** 在本域仍无锚点（第 1 轮 cross-domain note 原样保留）；归持有 requirements / plan 的域处理。

## 6. Anomalies

未发现异常

- 说明：第 2 轮两条 ANOMALY 已由 `3bc59e034` 裁定并闭合——F002 取向 (b) 经 data-model E-3 与 FR-007/FR-008 前提核验成立（无上游冲突）；F001 以缓存路径豁免 + porcelain 相对判据闭合，经 `.gitignore` 与 pytest 配置核验可满足。本轮两条新增（r3-a3-F001/F002）为带建议的检出项，无需裁定。

## 7. Metrics

- 第 2 轮 5 条四态：resolved 5（H 1 / M 2 / L 2）/ partially-resolved 0 / unresolved 0 / invalidated-by-change 0；修复引入新问题 0。
- 本轮新增：2（MEDIUM 1 / LOW 1）；无 C/H → 无验证波；建议 implement 前顺手闭合 F001（判定集补样本）与 F002（边界钉死）。
- 计数：条款 28 / 任务 32 / 测试函数 18 / 绿点 28 / 复用 a1·a2 文件 11 / 域内未触碰复用 3。
- 只读证明：除本文件（唯一写面）外未创建或修改任何文件；未提交、未 push、未派发子代理、未写状态脊。
