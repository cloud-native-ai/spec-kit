# Feature 137 — Analyze repair-r4（成功/失败记录形状、大小写输出范围、hash 动作面拆分）

- **worker**: analyze repair-r4 执行者（叶子；不派发驱动、不写状态脊、不加载驱动/循环技能）
- **日期**: 2026-12-23
- **worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate`
- **baseline HEAD**: `adb5afccc`（repair-r3 之后）
- **输入 findings**: `test-evidence/analyze/verify-r4.md`（confirm 2 HIGH：r4-a2-F001、r4-a2-F002；sibling 2 条：E-06/C-10/C-20 hash 动作面、E-04 resolve 失败形状）与 `r4-a2-findings.md`
- **协议边界**: 未改变协议设计（四动作、`file://<filepath>@<hash>`、last-`@` 切分、零转义、9 类结果、结构化 `{filepath, hash}`、退出码 0/1/2）；仅做记录形状、输出范围与 hash 校验动作面的离散措辞修正
- **门读数**: 见 `test-evidence/repair-r4-gates.txt`（全部 blocking 门 rc=0）

**结论**: **2/2 confirmed HIGH + 2 sibling 已关闭**（r4-a2-F001、r4-a2-F002、E-06/C-10/C-20 hash 动作面、E-04 resolve 失败形状）；自洽扫描三项清零，无新增级联。

---

## 1. 修复项位置与读数

### 1.1 r4-a2-F001（HIGH）— E-04 成功记录 `result` 约束 + resolve 失败记录形状

- **修复**:
  - `data-model.md:45`：E-04 引言明确成功记录 `result` 恒 `resolved`，失败类别属独立失败记录形状（带 `message`、无 success-only 字段）；
  - `data-model.md:53`（resolve 成功记录）与 `:69`（check 逐项成功记录）：`result` 约束由「enum（9）`resolved` 或失败类别之一（E-09）」改为固定 `resolved`（C-23、C-24），失败类别指向独立失败记录形状（C-26/E-09）；
  - `data-model.md:77`：补 `resolve` 失败记录对称形状——定位符失败 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`、环境失败（`not-a-git-repo`/`unreadable`）`{schema_version, action:"resolve", result, message}`（引 C-23）；失败 `result` 取 9 值闭集中非 `resolved` 类别（C-26、E-09），带 `message`、不含 success-only 字段；
  - `data-model.md:79`：check 段落同步「逐项成功 `result` 固定为 `resolved`；逐项失败 `{index, locator, result, message}`（非 `resolved`、带 `message`、无 success-only 字段；C-24、C-26、C-29）」；
  - `data-model.md:182`（V-11）：定位符失败/环境失败显式引用 E-04 对应失败形状，与 C-23 自洽。
- **读数**: `grep -c '固定为 \`resolved\`' data-model.md` = 4（E-04 引言 + 2 成功表 + check 段）；`固定为 \`resolved\`` 成功表 2 行；resolve 失败形状段 1 处；残留「`resolved` 或失败类别之一 / 失败类别之一」= **0**。

### 1.2 r4-a2-F002（HIGH）— C-32 小写输出范围限定到对象标识

- **修复**:
  - `contracts/engine-interface.contract.md:42`（C-32）：将「路径与对象标识以规范小写形式输出」改为「对象标识（commit/blob 等 Git 对象 ID）以规范小写 hex 形式输出，filepath/locator/hash 按 C-03/C-09 原样保真输出（MUST NOT 做大小写折叠或 Unicode 归一化）」；消息不含绝对路径/时间戳与其余确定性/环境无关语义、traceability 行（`:73`）保持不变；
  - 同步引用落点：`tasks.md:244`（T034）由 `paths/object identifiers canonical lowercase` 改为「object identifiers (commit/blob Git object IDs) emitted as canonical lowercase hex; filepath/locator/hash preserved verbatim per C-03/C-09 (no case folding or Unicode normalization); messages contain no absolute paths/timestamps」。
- **读数**: 旧句「路径与对象标识以规范小写形式输出 / `paths/object identifiers canonical lowercase`」= **0**；C-32 对象标识限定句 = 1；全规格 `规范小写` 仅命中 C-32 的对象标识限定句。

### 1.3 sibling 1 — E-06/C-10/C-20 hash 校验按动作面拆分

- **修复**:
  - `data-model.md:99`（E-06 `hash` 行）：改为按 `E-03`/C-05 词法校验（`full-commit`/`abbreviated-commit`/`mutable-ref` 三类均合法，含大写/混合 hex 属 `mutable-ref`，C-07/C-12/FR-011）；`format` 另施 C-08 规范形校验（完整小写 40/64 位 `[0-9a-f]`，拒缩写/可变 ref/大写混合 hex）；任一动作遇 C-05 非法 token → `invalid-locator`；空串 → `invalid-locator`；
  - `contracts/coordinate-grammar.contract.md:30`（C-10）：hash 违例拆为 `format` → C-08 规范形；`resolve` → E-03/C-05 词法（不施 C-08 规范形限制）；任一动作遇 C-05 非法 token → `invalid-locator`；
  - `contracts/engine-interface.contract.md:18`（C-20）：同步同一动作面拆分；
  - 同步引用落点：`research.md:41`（R-02）与 `tasks.md:225`（T026）补同一动作面拆分，消除「把 C-08 同时施于 resolve」的读法。
- **读数**: `hash 按动作面校验` 命中 3 文件（data-model/C-10/C-20）+ 同步 2 处（R-02/T026）；旧模糊措辞「hash 语法或规范化 / hash 非规范或非法 / 按 E-03/C-08 / non-canonical hash / E-03/C-08」= **0**；C-08 余留引用全部为 `format` 限定（E-01/E-03/I-07/V-06/C-08/C-10 format 分支/quickstart format 例/plan format 用例）。

### 1.4 sibling 2 — E-04 resolve 失败形状

- 已并入 1.1（`data-model.md:77` + V-11 引用），不再单列修改。

---

## 2. 提交前自洽扫描（只读）

| # | 扫描项（范围：E-04…E-07 / C-21…C-33 / C-03/C-05/C-07/C-08/C-09/C-10/C-12/C-13/C-20 及同步落点） | 结果 | 读数 |
|---|------|------|------|
| ① | 成功/失败记录形状混淆（`resolved 或失败类别`、成功表 enum(9) 含失败类别、失败形状缺 `message`） | 清零 | `resolved 或失败类别|失败类别之一|enum（9）.*(resolved|失败)` = 0；E-04 成功表 `result` 固定 `resolved`；resolve/check 失败形状与 C-23/C-24 一致 |
| ② | 大小写/保真冲突（路径被要求小写输出 vs C-03/C-09/C-13 字面保真与精确树匹配） | 清零 | 旧句 `路径与对象标识|规范小写形式输出|paths/object identifiers canonical lowercase` = 0；C-32 仅对象标识（commit/blob Git OID）小写 hex，filepath/locator/hash 原样保真，无折叠/归一化 |
| ③ | hash 校验动作面歧义（C-08 规范形误施于 resolve；resolve 合法 `mutable-ref`/大写混合 hex 被拒） | 清零 | 旧措辞 `hash 语法或规范化|hash 非规范或非法|按 E-03/C-08|non-canonical hash|E-03/C-08` = 0；E-06/C-10/C-20/R-02/T026 均 `format`→C-08、`resolve`→E-03/C-05 词法、非法 token→`invalid-locator` |

- 其余核对：C-21/C-22 成功不输出 `result` 与 C-26 一致；C-23/C-24 成功/失败形状分工明确；C-25 模板未动；E-05 工作区观察与 C-16 一致；E-07/E-09 闭集与 C-26/C-38 一致；C-31/C-33 确定性/接口语义未受影响。未发现残留冲突。

---

## 3. PLAN-EDIT 声明（plan-owned minor 一致性修复）

- `PLAN-EDIT: contracts/coordinate-grammar.contract.md — r4-a2-F001/sibling 1（C-10 结构化 hash 校验按动作面拆分：format→C-08 规范形、resolve→E-03/C-05 词法、非法 token→invalid-locator）；分类=minor`
- `PLAN-EDIT: contracts/engine-interface.contract.md — r4-a2-F002（C-32 小写范围限定到 commit/blob 等对象标识，filepath/locator/hash 按 C-03/C-09 原样保真）+ sibling 1（C-20 hash 校验按动作面拆分）；分类=minor`
- `PLAN-EDIT: data-model.md — r4-a2-F001（E-04 两张成功表 result 固定 resolved + resolve 定位符/环境失败形状 + check 失败字段说明 + V-11 引用）+ sibling 1（E-06 hash 行按动作面校验）；分类=minor`
- `PLAN-EDIT: research.md — sibling 1（R-02 结构化 hash 校验按动作面拆分同步）；分类=minor`

**非 plan-owned 一致性修正（允许类）**:
- `tasks.md`：sibling 1（T026 结构化 hash 动作面拆分）、r4-a2-F002（T034 C-32 对象标识小写/保真同步）。

---

## 4. 门读数、并发读数与 residue

- **确定性门**（`test-evidence/repair-r4-gates.txt`）：validate-requirements `0 error / 0 warning`（407 行，status ok）；validate-decision-tensions `status ok`（5 records，480 行，0/0）；clause_extract `16/21/15` 共 52 连续（C-01…C-52）；validate-tasks `PASS — 0 error / 0 warning`；account-clause-coverage `claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok`；decomposition-check `--mode tasks` `decision=proceed`（22 FR / 61 tasks）；pre-analyze-check `--stage tasks` / `--stage plan` 均 `decision=pass errors=0 advisories=10`；sync-mirrors `--check` rc=0（templates 23 / skills external 540 / internal 163 / agents 20 / scripts 146 / shared 152 byte-identical + 6 projection ok）；validate-checklist `0 error / 0 warning`（104 行/40 items）；`git diff --check` rc=0；gitignore-gate classify 候选路径 verdicts 见 gates 文件 § 13。
- **并发读数**: `requested=24` / `effective=1` / `effective_reason=single-unit`。
- **residue**: 本轮前 51 条（MEDIUM 29 / LOW 22）；R4 新 findings 未关闭者 19 条（r4-a1：MEDIUM 2 / LOW 3；r4-a2 除已关闭 2 HIGH：MEDIUM 2 / LOW 5；r4-a3：MEDIUM 3 / LOW 4）；**累计 residue 70 条（MEDIUM 36 / LOW 34）**，留待 implement；本轮 2 条 confirmed HIGH + 2 sibling 全部关闭。
