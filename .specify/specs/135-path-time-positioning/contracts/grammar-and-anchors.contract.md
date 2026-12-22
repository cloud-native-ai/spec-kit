# Contract: 规范形态、锚点与时空语义（grammar-and-anchors）

**Feature**: 135-path-time-positioning → Feature 135 Path-Time Positioning（文件路径的时空定位）
**FR 覆盖**: FR-003, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012
**载体**: `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]）拥有语义；`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]）拥有机器值域；`scripts/python/path-time-positioning.py`（[[STR-003]]）是唯一确定性解析/校验入口。实体见 `data-model.md` E-01…E-07 / E-10。

## 条款

- **C-15** (canonical text form): 规范文本形态 MUST 为 `<commit-id>:<path>[#<anchor>]`：`commit-id` 为完整小写十六进制提交对象 ID（长度随仓库对象格式，40 或 64）；`path` 为仓库根相对 POSIX 路径（解码后的值不含前导 `/`、无 `..`/`.` 段、无反斜杠、无尾斜杠、无 NUL/控制字符）；`anchor` 可选且至多一个；仓库身份 MUST NOT 内嵌于定位符；内容标识 MUST NOT 出现在规范文本语法中。(FR-003, FR-006; SC-002)

- **C-16** (fixed segmentation order): 文本输入 MUST 按固定顺序分段与消歧：(1) 在第一个 `:` 处切分为时间组件（须非空）与路径短语（须非空；缺 `:`、空时间、空路径均 `invalid-locator`）；(2) 在路径短语的首个未转义 `#` 处切分为路径短语与可选锚点短语（至多一个锚点；`#` 字面数据必须先编码为 `%23`）；(3) 在锚点短语的第一个 `=` 处切分为锚点种类与值（仅首个 `=` 为分隔符，值内 `=` 为字面数据）；(4) 按 C-17 解码路径与锚点值；(5) 按 C-18 做解码后路径安全校验；(6) 判断锚点种类与空值语法（空值/缺 `=`/未知种类/多锚点 → `invalid-locator`；非空值的语义判据归 C-22…C-24）。(FR-006; SC-002)

- **C-17** (closed escaping and literal characters): 百分号编码 MUST 且仅 MAY 用于 `%` → `%25` 与 `#` → `%23` 两个字符，十六进制数字 MUST 大写；`%` 与 `#` 在路径与锚点值中都必须以该编码出现；任何其他 `%XX`（含小写十六进制、解码为其他字符）、孤立 `%`、二次解码或未转义 `#` 一律 `invalid-locator`，MUST NOT 静默规范化；`/`、`@`、`:`（首个 `:` 之后为路径字面数据）、空格、Unicode、锚点值中的 `=` 均按字面保留并可往返；不做大小写折叠或 Unicode 归一化；编码/解码单次扫描（`%2523` 解码为字面 `%23` 三字符而非 `#`）。(FR-006; SC-002)

- **C-18** (path safety and exact tree matching): 解码后路径 MUST 被校验并拒绝：绝对路径/前导 `/`、前导 `./`、任意 `.` 或 `..` 段、空段、尾斜杠、反斜杠 `\`、NUL 与控制字符（`ord < 0x20` 或 `0x7F`）→ `unsafe-path`（exit 1），检查顺序固定且不清理后继续（空路径属 C-16 语法失败 `invalid-locator`）；路径匹配 MUST 只经 Git 树对象按字节/码点精确匹配，不遍历文件系统、不跟随符号链接、不做大小写折叠、不做 NFC/NFD 归一化、不跟随重命名历史（缺失即 `path-absent`）；子进程调用 MUST 使用 argv 数组而非 shell 插值。(FR-012; SC-002, SC-004)

- **C-19** (accepted time input variants and rejected expressions): 可接受时间输入 MUST 封闭为：完整小写十六进制提交 ID 形状（40 或 64 位，形状固定）、缩写提交 ID 形状（长度 ≥4 且非 40/64 位的小写十六进制）、`HEAD`、branch 名、轻量或 annotated tag 名（剥离到提交）；大写或混合大小写十六进制不属提交 ID 类（按 `mutable-ref` 候选处理）；`parse` 无仓库词法分类为 `full-commit`（40/64 位小写 hex）/`abbreviated-commit`（≥4 位且非 40/64 位小写 hex）/`mutable-ref`（其余可接受输入），对象格式核对与唯一性解析归 `resolve`/`check`；区间（`base..head`）、相对 revision 表达式（`~`、`^` 等）、reflog 选择符（`@{...}`）及其他 revision 表达式 MUST 按 `invalid-locator` 拒绝（退出 1）；时间 token MUST 非空且不含 `:`；禁用字符/序列（`..`、`~`、`^`、`@{`、空白/控制字符、`?`、`*`、`[`、`\`、前导 `-`、前导/尾随 `/`、`//`、`.lock` 结尾）同归 `invalid-locator`。(FR-006, FR-010; SC-002, SC-004)

- **C-20** (time normalization and object semantics): 引擎 MUST 把时间输入归入封闭输入类别 `full-commit` / `abbreviated-commit` / `mutable-ref`（fact `time_input_categories`）并在结果中披露；`parse` 按 C-19 的无仓库词法规则分类且不归一化，归一化 MUST 只在 `resolve`/`check` 执行（任一可接受输入解析后归一化为完整小写提交对象 ID）；仓库对象格式经只读 Git 查询读取（`sha1` → 40 位、`sha256` → 64 位）；完整 ID 形状但长度与仓库对象格式不符 MUST 判 `revision-unresolvable`（exit 1），不回退解释为缩写或 ref；缩写提交形状不短于仓库完整 ID 长度（如 SHA-1 收到 41–63 位）、缩写歧义、ref 不存在、非 commit 对象、annotated tag 剥离链后仍非 commit MUST 判 `revision-unresolvable`；大写或混合大小写十六进制按 `mutable-ref` 候选解析（无同名 ref/tag 判 `revision-unresolvable`），`format` 拒绝为 `invalid-locator`；annotated tag MUST 剥离链至提交；可变 ref MUST 在调用时对当前仓库状态解析一次、归一化完整提交 ID 写入结果且返回后不再改变；冻结载体只允许完整提交 ID，可变 ref/缩写提交 MUST NOT 持久化为冻结锚点；引擎 MUST NOT fetch 或自动解析缺失对象。(FR-010; SC-004)

- **C-21** (object types and path entry classification): 时间组件 MUST 解析为提交对象；路径目标 MUST 解析为该提交树中的常规文件 blob（mode `100644`/`100755`）；路径指向树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（exit 1）；路径在该提交树不存在（含重命名、大小写/Unicode 不同）MUST 判 `path-absent`（exit 1）；只有常规文件 blob 可进入锚点/内容标识判定。(FR-010, FR-011; SC-004)

- **C-22** (line anchor semantics): 内容锚点 `line` MUST 的值（解码后）为无符号、无前导零的 ASCII 十进制 1-based 正整数（`[1-9][0-9]*`）；目标 blob MUST 按 LF（`\n`）切行，末尾换行不产生额外空行，空 blob 行数为 0；值非法（0、负数、前导零、非十进制、含空白）或 `n` 超过行数 MUST 判 `anchor-unresolvable`（exit 1）；空值 `#line=` 属 `invalid-locator`；成功时解析位置为第 `n` 行（1-based）。(FR-005; SC-002)

- **C-23** (heading anchor semantics aligned with pin-audit): 内容锚点 `heading` MUST 与既有 `path#Heading` locator 同源（owner：`shared/definitions/pinning-definitions.md` § 定位符；执行实现：`scripts/python/pin-audit.py::_heading_texts` 与 `HEADING_RE = ^(#{1,6})\s+(.*?)\s*$`）：逐行取行首 `#` 运行加空白后的标题文本并去首尾空白，与解码后的 `<text>` 逐字相等（区分大小写、不做 Unicode 归一化），在目标 blob 中恰出现一次；0 次或多次 MUST 判 `anchor-unresolvable`（exit 1）；标题值中的 `#`/`%` 分别以 `%23`/`%25` 转义；空值 `#heading=` 属 `invalid-locator`；本引擎 MUST NOT 修改 pin-audit 或其 4 份事实/finding 集。(FR-005, FR-006; SC-002)

- **C-24** (symbol anchor and binary/non-UTF-8 rule): 内容锚点 `symbol` MUST 的值（解码后）为 ASCII 标识符形态 `[A-Za-z_][A-Za-z0-9_]*`，并按最大连续 `[A-Za-z0-9_]` 片段作为整标识符字面出现（两侧不紧邻 `[A-Za-z0-9_]`），在目标 blob 全文（含注释与字符串）恰命中一次；0 次、多次或非标识符形态 MUST 判 `anchor-unresolvable`（exit 1）；MUST NOT 做语言特定解析、作用域判定或注释/字符串排除；空值 `#symbol=` 属 `invalid-locator`；任何锚点种类均要求目标 blob 可严格解码为 UTF-8 且不含 NUL 字节——严格解码失败或含 NUL 时带锚点判 `anchor-unresolvable`（exit 1），不带锚点时仍可解析路径并回报 blob 对象 ID。(FR-005, FR-006; SC-002)

- **C-25** (content identity as independent optional component): 内容标识 MUST 为可选独立组件，取 Git blob 对象 ID（完整小写十六进制，长度随仓库对象格式）；MUST NOT 出现在规范文本定位语法内、MUST NOT 参与 `parse(format(x)) == x` 比较、MUST NOT 替代空间或时间组件；结构化输入只提供内容标识而无空间+时间组件时 MUST 按 `invalid-locator`（exit 1）拒绝（该情形是 C-45 畸形结构化输入的具名例外，不判 exit 2）；仅在结构化输入显式提供且格式合法时与解析出的 blob 对象 ID 比对，不等记 `content-mismatch`（exit 1）；格式非法的内容标识属结构化输入错误（exit 2）；未提供时不做任何内容一致声称。(FR-005; SC-002, SC-004)

- **C-26** (parse action): `parse` MUST 接受单条文本定位符并返回规范结构化组件（`temporal_input`、`input_category`、`path`（已解码）、`anchor`（null 或 `{kind,value}`（已解码）），以及原 `locator`）；`input_category` MUST 按 C-19/C-20 的无仓库词法规则分类（`full-commit`：40/64 位小写 hex；`abbreviated-commit`：≥4 位且非 40/64 位小写 hex；`mutable-ref`：其余可接受输入，含大写/混合大小写 hex），不做归一化、不以仓库对象格式判定；它 MUST 执行 C-16…C-18 的语法/分段/转义/路径安全校验，MUST NOT 访问仓库、MUST NOT 判定 ref/对象/锚点是否存在或可解析（含 `#line=0`/`#symbol=1abc` 等只作语法接受）；合法退出 0；`invalid-locator`/`unsafe-path` 退出 1；解析成功时不输出 result 类别标签（封闭类别仅覆盖失败与定位结果）。(FR-007, FR-008; SC-002, SC-003)

- **C-27** (format action and round-trip boundary): `format` MUST 接受规范结构化位置值 `{temporal, path, anchor?}`（`temporal` 为完整小写十六进制提交 ID 40/64 位，`path` 为已解码合法路径，`anchor` 为可选规范锚点对象）并输出规范文本形态；`format` MUST 拒绝：缩写提交、大写/混合大小写十六进制、`HEAD`/branch/tag 等可变 ref 与非规范时间组件 → `invalid-locator`（exit 1）；非法路径（绝对、`.`/`..`、空段、尾斜杠、反斜杠、NUL/控制字符）→ `unsafe-path`（exit 1）；非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符）→ `invalid-locator`（exit 1，不访问仓库、不使用 `anchor-unresolvable`）；畸形结构化输入（非 JSON、非 JSON 对象、缺必填、类型错、未知键、携带 `content_identity`）→ exit 2；只做最小必要转义（`%`/`#` → `%25`/`%23` 大写，`line` 无前导零）；MUST NOT 静默升级/解析/降级；对规范结构化位置值 `x`（不含内容标识）MUST 满足 `parse(format(x)) == x`；对以规范时间组件构成的合法输入 `s`，`format(parse(s))` MUST 产生规范文本形态。(FR-006, FR-007, FR-008; SC-002, SC-003)

- **C-28** (resolve action): `resolve` MUST 接受单条定位符（文本 `--locator` 或结构化 `--structured`，二者互斥且恰一）+ 显式 `--repo`，可在结构化输入携带可选 `content_identity`；合法时输出 `resolved` 结果，含完整小写提交 ID、时间输入类别、目标 blob 对象 ID、解码路径、锚点解析结果（`kind`/`value`/`line`，如适用）与 `workspace_observation`（按 C-32）；单条判定顺序固定为语法/路径安全 → 仓时解析 → 路径存在/对象类型 → 锚点 → 内容标识，失败取首个类别；合法退出 0，定位符级失败退出 1，环境/输入错误退出 2；解析 MUST NOT 读取工作树/索引内容作为来源，MUST NOT 回退到 HEAD/工作树/空值猜测。(FR-007, FR-008, FR-011; SC-003, SC-004)

- **C-29** (check action): `check` MUST 接受 ≥1 条 `--locator` + 显式 `--repo`，按输入顺序稳定输出逐项封闭结果（每项携带 0-based `index` 与原始 `locator`），重复定位符各自给出独立结果、MUST NOT 去重；全部 `resolved` 退出 0；至少一项定位符级失败退出 1；空输入集合退出 2 且 MUST NOT 输出任何 `resolved` 或报告已定位；环境/输入错误（缺 `--repo`、`not-a-git-repo`、`unreadable`、事实不可用）退出 2 且 MUST NOT 伪造逐项 `resolved`；任何按内容排序的清单按 UTF-8 字节序稳定排序。(FR-007, FR-009; SC-003)

- **C-30** (closed result categories): 结果类别 MUST 封闭为 fact `result_categories` 的 11 值：`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`、`not-a-git-repo`、`unreadable`；任何非 `resolved` 类别 MUST 作为失败呈现，MUST NOT 伪造成功、静默降级为 `resolved` 或回退猜测；语法失败（`invalid-locator`/`unsafe-path`）与合法输入但不可解析的失败 MUST 可区分；畸形结构化输入与格式非法内容标识不输出结果类别而以 stderr 诊断退出 2；`not-a-git-repo`/`unreadable` 以结果类别形式可见并退出 2。(FR-008; SC-003)

- **C-31** (exit codes and priority): 引擎退出码 MUST 固定为三值语义：`0` = 请求的全部操作成功；`1` = 至少一个定位符级失败（`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`）；`2` = 用法/输入/环境错误（未声明选项、缺失/非法参数、畸形结构化输入、格式非法内容标识、空输入集合、`not-a-git-repo`、`unreadable`、事实缺失/损坏/失配）；多值冲突优先级 MUST 为 `2 > 1 > 0`；空输入集合 MUST 退出 2 且不得输出 `resolved`；退出 2 时不输出猜测的成功信封。(FR-009; SC-003)

- **C-32** (workspace observation closed four values): 工作区观察 MUST 为 fact `workspace_observations` 的封闭四值：`not-applicable`（输入为不可变提交——完整或缩写；或输入为可变 ref 但解析提交 ≠ 当前 `HEAD`；或 `bare` 仓库）；仅当输入类别为 `mutable-ref`、解析提交 == 当前 `HEAD` 且上下文有工作树时计算：`absent` = 工作树该路径无目录项；`clean` = 工作树该路径为常规文件、字节内容等于解析 blob 字节、且索引以同一 blob 对象 ID 跟踪；`dirty` = 其余情形（内容字节不同、索引对象不同或未跟踪、该路径在工作树非普通文件、已暂存改动等）；解析 MUST 永不读取工作树/索引内容作为解析来源，未提交内容 MUST NOT 被声称为该提交内容；观察实现 MUST 只读（nofollow lstat/字节比较 + 只读索引查询）且不刷新索引或写入状态。(FR-011; SC-004)

- **C-33** (explicit repository context and read-only git resolution): 仓库上下文 MUST 只由显式 `--repo PATH` 提供（`resolve`/`check` 必填；缺省/从引擎自身路径或 `.specify/` 祖先搜索自定位 MUST NOT 存在）；上下文非 Git 仓库或顶级目录不可解析 MUST 判 `not-a-git-repo`（exit 2）；仓库/对象存储不可读 MUST 判 `unreadable`（exit 2）；嵌套 worktree MUST 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作解析上下文（观察 `not-applicable`）；缺失 commit/tree/blob 对象（浅克隆/部分克隆）MUST 判 `object-missing`（exit 1）且 MUST NOT fetch/回退；只读 Git 对象查询（`rev-parse --verify ...^{commit}`、`ls-tree`、`cat-file blob`、`ls-files`）MUST 使用 argv 数组与固定只读环境（`--no-optional-locks`、`GIT_OPTIONAL_LOCKS=0`、`GIT_TERMINAL_PROMPT=0`、`LC_ALL=C`、`GIT_NO_LAZY_FETCH=1`），MUST NOT 写工作树/索引/refs/对象库或访问网络。(FR-007, FR-010, FR-011, FR-012; SC-003, SC-004)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-15 | FR-003, FR-006 | SC-002 | 规范文本形态/无内嵌仓库身份断言 |
| C-16 | FR-006 | SC-002 | 首个 `:`/首个未转义 `#`/首个 `=` 分段夹具 |
| C-17 | FR-006 | SC-002 | 封闭转义 `%25`/`%23` 与明文往返夹具 |
| C-18 | FR-012 | SC-002, SC-004 | 路径安全拒绝与大小写/Unicode/重命名夹具 |
| C-19 | FR-006, FR-010 | SC-002, SC-004 | 时间变体接受与区间/相对表达式拒绝夹具 |
| C-20 | FR-010 | SC-004 | 归一化/对象格式/annotated tag/可变 ref 夹具 |
| C-21 | FR-010, FR-011 | SC-004 | 树/symlink/gitlink/缺失路径/非 commit 对象夹具 |
| C-22 | FR-005 | SC-002 | line 锚点边界/前导零/空 blob 夹具 |
| C-23 | FR-005, FR-006 | SC-002 | heading 与 pin-audit 同源唯一命中夹具 |
| C-24 | FR-005, FR-006 | SC-002 | symbol 整词唯一/二进制/NUL 夹具 |
| C-25 | FR-005 | SC-002, SC-004 | 内容标识格式/匹配/仅内容标识反例 |
| C-26 | FR-007, FR-008 | SC-002, SC-003 | parse 动作与组件输出/错误分区断言 |
| C-27 | FR-006, FR-007, FR-008 | SC-002, SC-003 | format 往返与拒绝矩阵（时间/锚点 invalid-locator；路径 unsafe-path） |
| C-28 | FR-007, FR-008, FR-011 | SC-003, SC-004 | resolve 成功/失败/优先级/不读工作树夹具 |
| C-29 | FR-007, FR-009 | SC-003 | check 批量/空集/重复/索引/稳定输出夹具 |
| C-30 | FR-008 | SC-003 | 11 结果类别红绿 fixture |
| C-31 | FR-009 | SC-003 | 退出码 0/1/2 与 2>1>0 优先级断言 |
| C-32 | FR-011 | SC-004 | 工作区观察四值夹具 |
| C-33 | FR-007, FR-010, FR-011, FR-012 | SC-003, SC-004 | 显式仓库/嵌套 worktree/bare/浅克隆/只读 git 夹具 |
