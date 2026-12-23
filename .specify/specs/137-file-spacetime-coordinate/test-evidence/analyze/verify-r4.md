# Feature 137 — Verify R4：2 条 HIGH findings 独立复核

- **worker**: fresh-context 独立验证 verify-r4（只读叶子；未携带分析 worker 结论偏见，未派发、未写状态脊、未修改规格制品）
- **待验证 findings**: r4-a2-F001、r4-a2-F002（原报告：`test-evidence/analyze/r4-a2-findings.md`）
- **复核时点**: 2026-12-23（worktree HEAD `adb5afccc`，branch `137-file-spacetime-coordinate`）
- **harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate/AGENTS.md`（symlink → `.specify/instructions.md`）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/{data-model.md,contracts/engine-interface.contract.md,contracts/coordinate-grammar.contract.md,requirements.md}`；仅读复核严重度分级参考 `skills/internal/analyze-artifacts/references/detection-and-severity.md` / `validation-and-report.md`。
- **方法**: 逐条亲读权威制品并独立复算（只读 grep / 行号核对），不照抄分析结论；并以当前制品为准对 E-04…E-07 与 C-21…C-32 做同类（成功/失败形状混淆、大小写/保真冲突）顺带扫描。

---

## r4-a2-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `data-model.md:45`：`resolve` 成功记录与 `check` 逐项成功记录是两种不同形状（C-23、C-24）。
  - `data-model.md:47` 表头 `**resolve 成功记录**`，`:53` 逐字为 ``| `result` | enum（9） | `resolved` 或失败类别之一（E-09） |``；该表字段包含成功专属字段 `filepath`（`:56`）、`hash`（`:57`）、`commit`（`:58`）、`blob`（`:59`）、`workspace_observation`（`:60`）、`input_category`（`:61`），且**没有** `message` 字段。
  - `data-model.md:63` 表头 `**check 逐项成功记录**`，`:69` 逐字为 ``| `result` | enum（9） | `resolved` 或失败类别之一（E-09） |``；该表字段同样为成功形状（`:67-75` 含 `input_category`/`filepath`/`hash`/`commit`/`blob`/`workspace_observation`），**没有** `message`；`:77` 另写明 `check` 逐项失败为 `{index, locator, result, message}`（C-24、C-29）。
  - `contracts/engine-interface.contract.md:24`（C-23）：成功 JSON MUST 输出 `{schema_version:1, action:"resolve", result:"resolved", input_form:"text"|"structured", locator?(仅 text 输入), filepath, hash, commit, blob, workspace_observation, input_category}`；定位符失败为 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`；环境失败为 `{schema_version, action:"resolve", result, message}`（失败形状带 `message`，不含 `commit`/`blob`/`workspace_observation`/`input_category`）。
  - `contracts/engine-interface.contract.md:26`（C-24）：逐项成功按固定键序 `{index, locator, result:"resolved", input_category, filepath, hash, commit, blob, workspace_observation}`；逐项失败 `{index, locator, result, message}`；环境失败 `{schema_version, action:"check", result, message}`（无 `results`）。
  - `contracts/engine-interface.contract.md:6`：`实体验证规则见 data-model.md E-04…E-07 / V-07…V-20`——E-04 的字段约束按引用进入规范面；`data-model.md:180`（V-11）同文件也写 `resolve 成功 → resolved（exit 0），字段按 E-04 固定键序`，与 E-04 表内 `result` 约束自相矛盾。
  - 可复现读数：`grep -n "resolved.*失败类别之一" data-model.md` → 仅 `53`、`69` 两行；`grep -n 'result:"resolved"' contracts/engine-interface.contract.md` → `:24`、`:26`。
- **Rationale**: 证据成立。两张表均为「成功记录」形状（带 `commit`/`blob`/`workspace_observation` 等成功专属字段、无失败必需的 `message`），其 `result` 约束却允许 `enum（9）` 中的任一失败类别，直接与 C-23/C-24 的「成功记录 `result` 固定为 `"resolved"`、失败记录为独立形状（带 `message`、无 success-only 字段）」冲突；按 E-04 生成 schema/守卫会把失败类别塞进无 `message` 且带 commit/blob 的自相矛盾记录中，且 V-11 的「成功 → resolved」又与之相反。该冲突是规范验证规则之间的真实冲突而非措辞风格问题；其传播面（data-model 实体验证规则 → 引擎输出 schema / 契约守卫 / 测试）非 `none`，按冲突需求判据维持 **HIGH**。修复建议（同原 finding）：两表 `result` 约束改为固定 `resolved` 并指向 C-23/C-24 的失败形状；9 值闭集说明留在通用/失败 `result` 字段（引 C-26/E-09）；核对 V-11 引用保持自洽。

---

## r4-a2-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `contracts/engine-interface.contract.md:42`（C-32）逐字：`路径与对象标识以规范小写形式输出，消息不含绝对路径/时间戳`。
  - `contracts/coordinate-grammar.contract.md:16`（C-03）：`<filepath> 按字面原样承载 … MUST NOT 被编码、解码、二次解码或静默规范化 … MUST NOT 做大小写折叠或 Unicode 归一化。parse/format 的往返 MUST 原样保留 filepath 字面。`
  - `contracts/coordinate-grammar.contract.md:28`（C-09）：`format 输出 file://<filepath>@<hash> 字面形态（不转义、不归一化、不改写路径），parse 返回原样字面 filepath 与输入 hash`，且 `parse(format(x)) == x` MUST 成立。
  - `contracts/coordinate-grammar.contract.md:36`（C-13）：路径在提交树不存在（`不跟随重命名、不做大小写或 Unicode 归一化、精确树匹配`）判 `path-absent`。
  - `data-model.md:28`（E-02）：`无大小写折叠/Unicode 归一化（C-03）`；`data-model.md:56,71`（E-04）：`filepath` 约束为 `原样字面 filepath`；`:57,72` `hash` 为输入时间 token（未归一化/原样输入）。
  - `requirements.md:175`（路径安全）：`不做大小写折叠、Unicode 归一化或重命名跟随；精确树匹配`；`:195`（FR-006）：`不做大小写折叠与 Unicode 归一化`；`:196`（FR-007）：`<filepath> 按字面原样承载 … format MUST 原样输出 … 不做转义、归一化或路径改写`，`parse(format(x)) == x` 为 MUST。
  - 可复现读数：在规范制品（spec 目录，不含 `test-evidence/`）中 `grep -n "规范小写" contracts/*.md data-model.md requirements.md` 仅命中 `contracts/engine-interface.contract.md:42` 一处。
  - 反例推演：合法结构化值 `x = {"filepath":"Src/App.py","hash":"<40hex>"}` 按 C-03/C-09 必须满足 `parse(format(x)) == x`，输出 filepath 必须保留 `Src/App.py` 大小写；C-32 若按其字面要求「路径…规范小写形式输出」则会输出 `src/app.py`（或拒绝混合大小写），同时破坏 C-13 精确树匹配前提。另：C-23/C-24 成功记录输出输入 `hash`（`HEAD`、大写/混合 hex 属 C-07 合法 `mutable-ref`），若把「对象标识」宽读为含输入 hash，同样与 C-09/C-12 的原样回显冲突。
- **Rationale**: 证据成立。C-32 的 MUST 句将「路径」与「对象标识」一并纳入「规范小写形式输出」，与 C-03/C-09/C-13/E-02 及 requirements FR-006/FR-007 的 MUST（不做大小写折叠、filepath 原样字面往返、精确树匹配）在同一混合大小写路径上不可同时满足，属规范条款间的真实冲突（对象标识 commit/blob 本就为小写 Git OID，冲突源在把「路径」纳入小写输出）。传播面为契约 C-32/SC-004 → 实现输出行为与守卫断言，非 `none`，按冲突需求判据维持 **HIGH**。修复建议（同原 finding）：将该分句限定到对象标识（commit/blob 等小写 hex），明确 filepath/locator/输入 hash 按 C-03/C-09 原样保真输出，保留 C-32 其余确定性/环境无关语义与 traceability 不变。

---

## 汇总

| Verdict | 计数 | Findings |
|---------|------|----------|
| confirm | 2 | r4-a2-F001、r4-a2-F002 |
| downgrade | 0 | — |
| reject | 0 | — |

- **Severity_after 分布**: HIGH 2 条（r4-a2-F001、r4-a2-F002）。
- **confirm 总数**: 2。

### 同类 sibling 顺带扫描（E-04…E-07 / C-21…C-32；仅报告，未修改）

1. **E-06 `hash` 校验动作面未按 `format`/`resolve` 区分（大小写/归一化类，现文本仍在）**
   - 位置：`data-model.md:97`（E-06 `hash` 行：`按 E-03/C-08 校验；空串 → invalid-locator`；E-06 首句 `data-model.md:92` 同时覆盖 `format` 与 `resolve`）。
   - 冲突：`contracts/coordinate-grammar.contract.md:26`（C-08）仅针对 `format`，要求 hash 恰为完整小写 40/64 位 `[0-9a-f]` 并 MUST 拒绝缩写提交、可变 ref、大写/混合小写十六进制；而 `:34`（C-12）要求 `resolve` 接受结构化 `{filepath, hash}` 输入（三类时间输入含 `mutable-ref`），`:24`（C-07）明确大写/混合大小写十六进制属于合法 `mutable-ref`。按 E-06 字面把 C-08 同时施于 `resolve`，会把 `resolve --structured '{"filepath":"src/app.py","hash":"HEAD"}'` 或大写 hex 判为非规范而拒绝，直接违背 C-12/C-07/FR-011。
   - 邻接同型措辞（不在本次扫描上限切片 C-21…C-32，但同属该动作面歧义）：`contracts/coordinate-grammar.contract.md:30`（C-10「hash 语法或规范化违例」）与 `contracts/engine-interface.contract.md:18`（C-20「hash 非规范或非法」）同样未分动作。建议在修复时将 E-06/C-10/C-20 明确拆分为「`format` → C-08 完整小写 40/64 hex；`resolve` → E-03/C-05 词法（三类时间输入均合法）；非法 token → `invalid-locator`」。
2. **E-04 未给出 `resolve` 失败记录形状（成功/失败形状定义缺口，非冲突）**
   - 位置：`data-model.md:45-77`（E-04）。当前只显式列出 `check` 逐项失败形状 `{index, locator, result, message}`（`:77`），`resolve` 定位符失败/环境失败形状仅存在于 `contracts/engine-interface.contract.md:24`（C-23），data-model 内未列。该项不构成与 C-23 的矛盾（`:45` 已引 C-23），但修复 F001 时可顺带补对称引用/形状（`{schema_version, action:"resolve", result, input_form, locator?, message}` 与 `{schema_version, action:"resolve", result, message}`），避免 E-04 对失败形状定义不完整。
3. **其余扫描结论**：E-04…E-07 与 C-21…C-32 内未发现另一处成功/失败形状混淆或大小写/保真冲突；`E-05` 工作区观察条件与 C-16 一致，`E-07` 事实键集/值无大小写冲突，`C-21`/`C-22` 成功不输出 `result` 与 C-26 一致，`C-23`/`C-24` 成功/失败形状分工明确，`C-25`…`C-31`/`C-33` 无该类冲突。

- **未发现异常**。
