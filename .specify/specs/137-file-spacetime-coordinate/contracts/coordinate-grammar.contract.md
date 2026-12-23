# Contract: 文件时空坐标文法、切分与零转义（coordinate-grammar）

**Feature**: 137-file-spacetime-coordinate → Feature 137 File Space-Time Coordinate（文件时空坐标）
**FR 覆盖**: FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012
**SC 覆盖**: SC-002, SC-003, SC-004, SC-005
**载体**: `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]，语义 owner）；`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]，机器封闭值域）；`scripts/python/path-time-positioning.py`（[[STR-003]]，只读确定性引擎）。实体与校验规则见 `data-model.md` E-01…E-06 / V-01…V-16；引擎接口见 `contracts/engine-interface.contract.md`。

本契约固定规范文本文法与坐标级语义；封闭值域成员以声明事实为准，本契约不另立第二值域。

## 条款

- **C-01** (canonical text form and fixed literal prefix): 规范文本形态 MUST 为 `file://<filepath>@<hash>`：协议前缀 MUST 是固定字面量 `file://`（小写、大小写敏感），紧跟仓库根相对 `<filepath>`；前缀后 MUST NOT 解析 RFC file URI 的 authority/host 分量（`file://host/path@<hash>` 中 `host/path` 即仓库根相对 filepath；`file:///abs@<hash>` 按路径安全判 `unsafe-path`）。任何不以该字面前缀开头的输入（含旧形态 `<commit>:<path>`、`<40hex>:<path>` 与其他 scheme）MUST 判 `invalid-locator`（退出 1），无兼容分支、自动转换或降级。(FR-004, FR-008; SC-003, SC-005)

- **C-02** (last-`@` segmentation): 在精确匹配前缀 `file://` 后，余下字符串 MUST 在**最后一个 `@`（从右往左）** 处切分为 `<filepath>`（左）与 `<hash>`（右）；两者 MUST 均非空。缺失 `@`、空 filepath（如 `file://@<hash>`）或空 hash（如 `file://path@`）MUST 判 `invalid-locator`（`missing '@' separator` / `empty filepath component` / `empty hash component`，退出 1）。`<filepath>` MAY 含字面 `@`（如 `user@host/file.py` 解析为 filepath `user@host/file.py`）。`#` 不是坐标分隔符。文本形态的 reflog 选择符（如 `file://src/app.py@HEAD@{1}`）经末位 `@` 切分后 hash 侧为 `{1}`，由 C-05 的 `{`/`}` 禁用规则拒绝；切分点左侧的 `{`/`}` 属 filepath 字面字符（C-03）。(FR-006; SC-003)

- **C-03** (zero-escaping literal filepath): 本协议 MUST 不存在百分号转义层：`<filepath>` 按字面原样承载；`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]`、`{`/`}` 均为普通字面字符，MUST NOT 被编码、解码、二次解码或静默规范化（`%25`/`%23` 按字面三字符处理；`file://a@{1}/b@<full40>` 的 filepath `a@{1}/b` 合法）；MUST NOT 做大小写折叠或 Unicode 归一化。`parse`/`format` 的往返 MUST 原样保留 filepath 字面。(FR-006, FR-007; SC-003)

- **C-04** (path safety): 切分后的 `<filepath>` MUST 通过路径安全校验：MUST NOT 为绝对路径或前导 `/`；MUST NOT 以 `./` 开头；MUST NOT 含 `.` 或 `..` 段；MUST NOT 含空段（`//`）或尾斜杠 `/`；MUST NOT 含反斜杠 `\`、NUL 或控制字符（`ord < 0x20` 或 `0x7F`）。违规 MUST 判 `unsafe-path`（退出 1），消息取对应固定模板；空 filepath 按 C-02 判 `invalid-locator`。(FR-006, FR-007; SC-003)

- **C-05** (hash token lexical rules and selector rejection): `<hash>` MUST 非空；MUST NOT 含 `:`、`#`、`{`、`}`、空白或控制字符；MUST NOT 为区间（`base..head`）、相对 revision 表达式（`~`/`^`）、reflog 选择符（`@{...}`）、`?`、`*`、`[`、`]`、`\`、前导 `-`、前导/尾随 `/`、`//` 或 `.lock` 后缀。`<hash>` 位置含 `#` 或 `[`（包括 `[#<selector>]` 作为定位符组成部分或坐标尾部 `#…` 后缀）MUST 判 `invalid-locator`（消息 `selector is not part of a file coordinate`，退出 1）；其余违反 MUST 判 `invalid-locator`（消息 `unsupported temporal expression`，退出 1）。`<filepath>` 中的字面 `#` 只作文件名字符，不构成 selector。`{`/`}` 禁用使文本与结构化输入对称拒绝 reflog：文本 `file://src/app.py@HEAD@{1}` 经末位 `@` 切分得 hash `{1}`，结构化 `{"filepath":"src/app.py","hash":"HEAD@{1}"}` 得 hash `HEAD@{1}`，两者均判 `invalid-locator`（消息 `unsupported temporal expression`，退出 1）；`file://a@{1}/b@<full40>` 合法（filepath 侧 `{`/`}` 为字面字符，C-03）。(FR-004, FR-005, FR-006, FR-008; SC-002, SC-003)

- **C-06** (file-only model; anchor/selector/content_identity removed): 定位对象 MUST 严格是 Git 提交树中的一个文件条目（常规文件 blob mode `100644`/`100755`），不是文件内部某行/标题/符号/文本；规范文本形态 MUST 恰含三部分——固定协议前缀 `file://`、仓库根相对 `<filepath>`、Git 版本标识 `<hash>`（文本分隔符 `@`，C-01/C-02）；结构化值 MUST 恰为两键 `{filepath, hash}`——协议前缀由协议固定、不是字段/不参与键集（C-08/C-10/C-20、E-06），携带 `locator`/`prefix` 等未知键按 C-10/C-20 畸形结构化输入退出 2；两种形态均 MUST NOT 包含 `#line=`、`#heading=`、`#symbol=`、`[#<selector>]`、`anchor`、`selector` 或 `content_identity` 维度。任何 selector 形态输入在 `parse`、`resolve`、`check` 中 MUST 一律判 `invalid-locator`（退出 1），MUST NOT 被解析为锚点、忽略或降级为可选；旧格式 `<40hex>:<path>` 同样一律 `invalid-locator`（退出 1），不静默兼容。文件内部的行/标题定位归既有 `path:line` 与 `path#Heading` pinning 等相邻机制（语义与格式不变），本协议不越界、不复制。(FR-005, FR-008; SC-002, SC-005)

- **C-07** (time input classification at parse): 时间输入 MUST 封闭为三类：`full-commit`（恰 40 或 64 位小写 ASCII 十六进制 `[0-9a-f]`）、`abbreviated-commit`（长度 ≥4 且不为 40/64 的小写 ASCII 十六进制串）、`mutable-ref`（其余可接受 token，含 `HEAD`、branch、轻量/annotated tag 与大写/混合大小写十六进制）。`parse` MUST 只按无仓库词法规则分类并披露 `input_category`，MUST NOT 访问仓库、归一化或判定可解析性；合法 `parse` 退出 0，语法失败 `invalid-locator`（退出 1），路径安全失败 `unsafe-path`（退出 1）。(FR-009, FR-011; SC-003, SC-004)

- **C-08** (format acceptance and rejection): `format` MUST 只接受规范结构化值 `{filepath, hash}`：`hash` 必须恰为完整小写 commit hash（40 或 64 位 `[0-9a-f]`），不访问仓库；`filepath` 必须通过 C-03/C-04 的零转义与路径安全规则。`format` MUST 拒绝缩写提交、可变 ref、大写/混合十六进制或 hash 含 `#`/`[` 等非法字符（含 selector 形态）→ `invalid-locator`（退出 1，消息 `non-canonical temporal component` / `selector is not part of a file coordinate`）；拒绝非法路径 → `unsafe-path`（退出 1）；畸形结构化输入 → 退出 2（C-10）。`format` 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（`parse`/`resolve`/`check`；C-01、C-06）；`format` 结构化输入携带 `locator`/`prefix` 等键属未知键，按 C-10/C-20 畸形结构化输入退出 2。`format` MUST NOT 静默升级、归一化、转义或访问仓库。(FR-007, FR-008; SC-003, SC-004)

- **C-09** (round-trip and literal preservation): 对规范结构化位置值 `x = {filepath, hash}`（`hash` 完整小写 40/64 位、`filepath` 合法且零转义）MUST 满足 `parse(format(x)) == x`：`format` 输出 `file://<filepath>@<hash>` 字面形态（不转义、不归一化、不改写路径），`parse` 返回原样字面 `filepath` 与输入 `hash`。对规范文本 `s`，`format(parse(s))` MUST 产出规范文本形态。(FR-007; SC-003)

- **C-10** (structured input schema and malformed partition): `--structured` MUST 解析单一 JSON 对象；`format` 与 `resolve` 的结构化输入键集均 MUST 恰为 `{filepath, hash}`，两键必填且均为字符串。非 JSON、非 JSON 对象、缺必填键、类型错误、未知键（含已移除的 `anchor`、`selector`、`content_identity` 以及文本/前缀键 `locator`、`prefix`）MUST 判畸形结构化输入（stderr 诊断，退出 2），MUST NOT 输出结果类别标签或部分成功。字段存在但为空字符串或非法值按定位符级失败分类：空 filepath/空 hash → `invalid-locator`（退出 1）；路径安全违例 → `unsafe-path`（退出 1）；hash 按动作面校验：`format` → C-08 规范形（完整小写 40/64 位 `[0-9a-f]`，拒缩写/可变 ref/大写混合 hex）→ `invalid-locator`（退出 1）；`resolve` → E-03/C-05 词法（三类时间输入 `full-commit`/`abbreviated-commit`/`mutable-ref` 均合法，含大写/混合 hex 属 `mutable-ref`，C-07/C-12/FR-011；不施 C-08 规范形限制）；任一动作遇 C-05 非法 token → `invalid-locator`（退出 1）。(FR-007, FR-009; SC-003, SC-004)

- **C-11** (malformed versus locator-level boundary): 结构化输入校验 MUST 区分 schema 级错误与定位符级错误：schema 级错误（C-10 的畸形形态）在仓库上下文与定位符判定之前以退出 2 失败关闭；定位符级错误（语法、路径安全、时间解析、对象类型、缺失对象）按对应结果类别与退出码 1 判定。MUST NOT 把 schema 级错误降级为 `invalid-locator`，MUST NOT 把定位符级错误退化为畸形结构化输入，MUST NOT 保留任何仅内容标识的例外分支。(FR-007, FR-009, FR-010; SC-004)

- **C-12** (normalization in resolve/check; blob as file-location proof): `resolve` MUST 接受单条文本 `file://<filepath>@<full-commit|abbreviated-commit|mutable-ref>` 或结构化 `{filepath, hash}` 输入；`check` MUST 接受一条或多条文本 `file://<filepath>@<full-commit|abbreviated-commit|mutable-ref>` 定位符（结构化输入仅限 `format`/`resolve`，`check` 禁止 `--structured`，C-18）。`resolve`/`check` 的解析 MUST 只经目标仓库只读 Git 对象库把时间组件归一化为完整小写 commit 对象 ID；成功结果 MUST 输出归一化 `commit`、提交树中该路径的 `blob` 对象 ID（定位到文件本身的证明）、原 `filepath`、输入 `hash` 与 `input_category`，且 MUST NOT 含 `anchor`/`content_identity` 字段。解析 MUST NOT 读取工作区或索引内容作为定位来源；`workspace_observation` 四值保留并只作只读观察。(FR-009, FR-011, FR-012; SC-003, SC-004)

- **C-13** (commit-tree object type and path lookup): 路径目标 MUST 解析为解析提交树中的常规文件 blob（mode `100644`/`100755`）；树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（退出 1）；路径在该提交树不存在（不跟随重命名、不做大小写或 Unicode 归一化、精确树匹配）MUST 判 `path-absent`（退出 1）。空文件与二进制/非 UTF-8 文件仍是可解析的文件条目（返回 blob 对象 ID，不做文本解码或锚点解析）。符号链接或子模块 MUST NOT 被当作常规文件。(FR-005, FR-011; SC-002, SC-003)

- **C-14** (repository context is explicit only): 仓库上下文 MUST 只由显式 `--repo PATH` 提供；`--repo` MUST 指向仓库工作树根（或 bare 仓库根）：不存在、非目录、非 Git 仓库或工作树子目录（非根）MUST 判 `not-a-git-repo`（结果信封，退出 2）；仓库/索引/对象存储不可读 MUST 判 `unreadable`（结果信封，退出 2）。嵌套 worktree MUST 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作上下文且 `workspace_observation` 恒为 `not-applicable`。引擎 MUST NOT 从自身路径或 `.specify/` 祖先搜索自定位；MUST NOT fetch、访问网络或回退工作树/HEAD/空值猜测；只读 Git 查询 MUST 使用 argv 数组、无 shell 插值。(FR-011, FR-012; SC-004)

- **C-15** (revision and object failure taxonomy): 完整 commit ID 长度与仓库对象格式（`sha1` → 40 位、`sha256` → 64 位）不符、缩写提交歧义、ref 不存在、对象非 commit、annotated tag 剥离链后仍非 commit MUST 判 `revision-unresolvable`（退出 1）；浅克隆缺失 commit/tree/blob 对象 MUST 判 `object-missing`（退出 1）且 MUST NOT fetch；不可读对象存储按 C-14 判 `unreadable`（退出 2）。可变 ref MUST 在调用时解析一次并归一化为完整 commit ID 写入结果；冻结载体只允许完整提交 ID。(FR-011; SC-003, SC-004)

- **C-16** (workspace observation four values): `workspace_observation` MUST 封闭为 `not-applicable` / `clean` / `dirty` / `absent` 四值：`not-applicable` = 输入为不可变提交（完整或缩写）、输入为可变 ref 但解析提交不等于当前 `HEAD`、或上下文为 bare 仓库（无工作树）；仅当输入类别为 `mutable-ref`、解析提交等于当前 `HEAD` 且上下文有工作树时计算：`absent` = 工作树该路径无目录项；`clean` = 工作树该路径为常规文件、字节内容等于解析 blob 字节且索引以同一 blob 对象 ID 跟踪；`dirty` = 其余情形（字节不同、索引对象不同或未跟踪、已暂存改动、非普通文件等）。观察 MUST 只读（nofollow `lstat`、字节比较、只读索引查询），不刷新索引/不写状态，且 MUST NOT 改变解析结果。(FR-012; SC-004)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-01 | FR-004, FR-008 | SC-003, SC-005 | 规范前缀/旧格式拒绝断言 |
| C-02 | FR-006 | SC-003 | last-`@` 切分与空侧断言 |
| C-03 | FR-006, FR-007 | SC-003 | 零转义字面往返断言 |
| C-04 | FR-006, FR-007 | SC-003 | 路径安全 `unsafe-path` 断言 |
| C-05 | FR-004, FR-005, FR-006, FR-008 | SC-002, SC-003 | hash token 拒绝与 selector 模板断言 |
| C-06 | FR-005, FR-008 | SC-002, SC-005 | 文件级模型与 selector/旧格式拒绝断言 |
| C-07 | FR-009, FR-011 | SC-003, SC-004 | 三类词法分类断言 |
| C-08 | FR-007, FR-008 | SC-003, SC-004 | `format` 接受/拒绝断言 |
| C-09 | FR-007 | SC-003 | 往返性质断言 |
| C-10 | FR-007, FR-009 | SC-003, SC-004 | 结构化 schema 与畸形退出 2 断言 |
| C-11 | FR-007, FR-009, FR-010 | SC-004 | 畸形与定位符级错误分区断言 |
| C-12 | FR-009, FR-011, FR-012 | SC-003, SC-004 | resolve/check 归一化与 blob 断言 |
| C-13 | FR-005, FR-011 | SC-002, SC-003 | 提交树对象类型与 `path-absent` 断言 |
| C-14 | FR-011, FR-012 | SC-004 | 显式 `--repo`/env 结果/bare/worktree 断言 |
| C-15 | FR-011 | SC-003, SC-004 | revision/object 失败分类与浅克隆断言 |
| C-16 | FR-012 | SC-004 | 工作区观察四值条件断言 |
