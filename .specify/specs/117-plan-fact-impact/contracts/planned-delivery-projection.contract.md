# Contract: planned-delivery-projection（特性详情计划交付投影）

**Feature**: 117 | **Spec**: `../requirements.md`
**性质**: 制品契约。投影只携带指针，不携带副本事实。

## 投影段

**C-301** feature-details 模板 MUST 恰含一个二级段 `[[STR-004]]`；该段 MUST 是强制段。 (FR-009)

**C-302** [[STR-004]] MUST 以两行指针投影 plan 的两段：一行指向预期制品集声明并给出声明形态（标准集/缩减集），一行指向清扫段并给出清扫结果（已有 affected 条目/`no hits`）。 (FR-009)

**C-303** [[STR-004]] MUST NOT 复述成员清单、命中清单、测试断言文本或计数。 (FR-009)

**C-304** 指针路径 MUST 解析到 plan 的对应段（repo 根相对的 plan 路径加段名）；内容变化时投影 MUST 保持有效，因为它是指针而非副本。 (FR-009)

**C-305** 零命中特性 MUST 在清扫行明写 `no hits`；静默留空 MUST NOT 被接受。 (FR-009)

## 机械判定

**C-306** 由更新后的模板实例化的 fixture 特性详情 MUST 携带两行指针；对该段做机械 grep，成员名、测试断言文本与计数 MUST 均为零命中；零命中 fixture MUST 明写 `no hits`。 (SC-006)

**C-307** 模板实例化 MUST NOT 改变 feature-details 模板既有段（`## Overview` … `## Status Tracking`）的内容或顺序，也 MUST NOT 改动 `### Canonical Status State Machine` 的转移表。 (FR-009, FR-011)

## 可追溯性

| 条款 | 需求 | 实现期测试 |
|------|------|------------|
| C-301…C-305 | FR-009 | `test_planned_delivery_projection_contract.py` |
| C-306 | SC-006 | 同上（两 fixture 实例 + 机械 grep 零命中） |
| C-307 | FR-011 | 同上 + 既有状态机契约测试保持绿 |