# 既有判定纪律零改动读数 — FR-015 封闭成员集逐成员比对（T041）

**Date (UTC)**: 2026-12-09
**Task**: T041（US5；FR-015、FR-028；C-064；SC-006）
**比较区间**: `BASELINE..HEAD`，`BASELINE = 1b1174e5f`（`requirements.md` 首次落盘提交 `d0a5cc745` 的第一父提交，按 requirements § Success Criteria 度量口径计算；MUST NOT 用裸 `git diff`）
**比较单位**: **成员级规范化正文**（MUST NOT 以整文件 diff 代替；owner 页 `superagent-definitions.md` 的整文件 diff 因新增通道节而**非空**，本文件对其只比较 § Termination 段落）

## 1. 成员集（运行期从 FR-015 owner 句读回，本文件不复制其数量声明）

```
['完成哨兵字面量与「最后非空行」判定', '退出记录', 'watcher 判定与退出码',
 '阶段 deadline', '卡死处置', '结算值域与每值正证据要求', '确认门']
```

映射指针完整性：requirements § 度量口径的「FR-015 成员 → owner 文件映射」所列五个 owner 路径（`skills/external/sdd-loop-driver/references/watch-model.md`、`skills/external/sdd-loop-driver/SKILL.md`、`shared/definitions/superagent-definitions.md`、`shared/guidelines/confirmation-gates.md`、`scripts/python/scan-confirmation-gates.py`）逐一在 `requirements.md` 文中在位。

## 2. 规范化规则

比较对象 = 成员在 owner 文件中的正文；规范化 = 行尾 CRLF→LF、每行去行尾空白、去末尾空行、保留单一末尾换行。抽取器与 `tests/contract/test_channel_engineering.py::_member_kind` / `_member_reading` 同一机械形态（成员 ② = watch-model § 1 的正文字段 + 同文件 § 2 中 `status-<line>-<stage>` 的格式/语义行；成员 ⑤ = watch-model § 3.1 + driver SKILL 的「**卡死处置**」条目行；成员 ⑥ = owner 页 § Termination 整段；成员 ⑦ = 判据文件整文 + 扫描器整文件字节）。

## 3. 逐成员读数

| FR-015 成员 | owner（成员级抽取） | BASE 行数 | HEAD 行数 | BASE sha256（前 16） | HEAD sha256（前 16） | diff |
|---|---|---|---|---|---|---|
| 完成哨兵字面量与「最后非空行」判定 | `watch-model.md` § 3 | 47 | 47 | `f1065b09f6ecb8b2` | `f1065b09f6ecb8b2` | **空** |
| 退出记录 | `watch-model.md` § 1 + § 2 退出记录行 | 14 | 14 | `10c60b4e6f720711` | `10c60b4e6f720711` | **空** |
| watcher 判定与退出码 | `watch-model.md` § 3 | 47 | 47 | `f1065b09f6ecb8b2` | `f1065b09f6ecb8b2` | **空** |
| 阶段 deadline | `watch-model.md` § 3.1 | 7 | 7 | `6f2d6a8206fb6a90` | `6f2d6a8206fb6a90` | **空** |
| 卡死处置 | `watch-model.md` § 3.1 + `SKILL.md` 卡死处置条目 | 10 | 10 | `7a7efe9d30b00264` | `7a7efe9d30b00264` | **空** |
| 结算值域与每值正证据要求 | `superagent-definitions.md` § Termination | 78 | 78 | `1ea2477b003a622b` | `1ea2477b003a622b` | **空** |
| 确认门 | `confirmation-gates.md` 全文 + `scan-confirmation-gates.py` 全文 | 149 | 149 | `edf7ad9984baabc6` | `edf7ad9984baabc6` | **空** |

补充读数：成员 ⑦ 的扫描器 `scripts/python/scan-confirmation-gates.py` 在 BASE 与 HEAD 的**字节相等**（`bytes_equal=True`）；成员 ② 的写入方 `stage-runner.sh` 在本变更集内为**纯附加**（删除行数 = 0，见 T034 `test_no_second_runner` 与 pkg4 C-054 读数）——退出记录格式/语义的 owner 正文未变，写入方只增加通道附加字段。

## 4. 非盲校验与复算入口

- 非盲：对成员 ① 的规范化正文追加一词后，同一比较器检出差异（`_normalize(before + "drifted\n") != before` 为真）。
- 复算入口：`tests/contract/test_channel_engineering.py::test_existing_judgement_discipline_unchanged`（经 `scripts/bash/run-tests.sh` 全绿；见 T046 读数）。

**结论**：FR-015 的 7 个成员逐成员在 BASELINE 与 HEAD 之间的规范化正文差异**为空**（SC-006 判据满足）。
