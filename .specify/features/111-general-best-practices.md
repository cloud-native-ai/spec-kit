# Feature Detail: General Best Practices（通用最佳实践模块）

**Feature ID**: 111
**Name**: General Best Practices（通用最佳实践模块）
**Description**: 通用最佳实践模块：清单 README + 四个分类 owner 文件（封闭集）、条目形态、经既有 feedback + memory 引擎的渐进积累/晋升与来源回溯、随 `shared/` 的 init 分发与镜像、守卫与框架地图登记；纯文档新增。
**Status**: Ready for Review
**Created**: 2026-11-27
**Last Updated**: 2026-11-27

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 111（General Best Practices（通用最佳实践模块））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 111（General Best Practices（通用最佳实践模块））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Ported from the closed ai-harness `087-general-best-practices` capability as additive documentation surfaces only. The module is a manifest README plus four category owner files (programming-frameworks / programming-languages / programming-tools / system-interfaces) forming a closed set; each entry has a declared shape; observations are captured through the existing feedback and memory engines and promoted by the manifest-owned promotion procedure without a second store or registry. Distribution rides the existing `shared/` init copy and mirror projection; the framework map carries the registration row. No engine, runtime behavior, store layout or decision-governance change.

## Key Changes

1. `shared/best-practices/` five documents (manifest + four category owners) with the closed category set and entry shape.
2. Manifest-owned promotion procedure and generality criterion (A-22), citing `knowledge-promotion.md` only for the recording obligation it owns.
3. Observation capture through `feedback-utils.py --action record` using `--review`/`--points` text with the marker and owner-file stem; legal ad-hoc identity `custom:best-practices/observation` (A-23).
4. Mirror regeneration ordered before the green checkpoints (T007A, A-24); framework-map row; init distribution proof.
5. Contract/guard tests and a containment reading; docs-only test budget (targeted guard + one full suite).

## Implementation Notes

- Tasks T001–T020 closed (including T007A); implement P1/P2 serial write units; GATE-1…GATE-8 green; containment 0 violations; full-suite zero NEW failed names.
- Analyze: round 1 CRITICAL/HIGH repaired (AR1-01/02/03); round 2 open set C 0 / H 0 / M 4 / L 6 deferred.
- Registry row added by driver repair after the implement closure because the stage did not register the feature; reconcile with master's rows at U6.

## Status Criteria

- Implemented: tasks closed, verification input complete, gates green, containment clean (met 2026-11-27).
- Ready for Review requires the four-segment review + ARC acceptance.
