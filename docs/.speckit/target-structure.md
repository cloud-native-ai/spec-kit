# Documentation Target Structure

This file records the project-specific layer above the static documentation baseline. The baseline remains authoritative at `.specify/skills/create-docs/SKILL.md` § Desired-State Baseline.

Content outside the managed block is reserved for human notes and must remain byte-for-byte unchanged when the managed block is refreshed.

<!-- DOCS_TARGET_STRUCTURE_START -->

## 项目形态

Spec Kit（spec-kit）是 SDD 导向的 CLI 工具包：用模板与脚本生成 `.specify/` 结构与指令文件，驱动 `/speckit.*` 的 spec → plan → tasks → implement 流程，支持 `codex`（Codex CLI）、`qodercli`（Qoder CLI）、`deepseek-harness`（DeepSeek Harness）、`hermes`（Hermes Agent）、`qoder`（Qoder Desktop）与 `qoder-ide`（Qoder IDE）六键（唯一 owner：`src/specify_cli/__init__.py` `AGENT_CONFIG`）。仓库同时是框架源（`templates/`、`shared/`、`scripts/`、`src/`、`skills/`、`agents/`）与自托管客户端（`.specify/`）。

## 目标读者

项目维护者与贡献者，以及在仓库内工作的 AI agent；`docs/` 是 spec-kit 自身的开发文档，不随框架分发（依据：`.specify/instructions.md` § Documentation Map 的 shared 与 docs 边界注记）。

## 静态基线引用

`.specify/skills/create-docs/SKILL.md` § Desired-State Baseline

## 项目专属扩展

| Path | Purpose | Evidence |
|------|---------|----------|
| `docs/.speckit/` | Machine area: target-structure declaration, per-run plans, audit log, diagram traceability and exemption records | `skills/external/create-docs/SKILL.md` § Overview (C zone); `docs/reference/commands/docs.md` § Output Artifacts |
| `docs/archive/` | Reader-visible tracked archive for retired formal documents | `docs/concepts/documentation-model.md` § Document lifecycle |
| `docs/assets/` | Single landing for diagram editable sources and rendered faces | `skills/external/create-docs/SKILL.md` § Desired-State Baseline item 5 Assets |

## 内容盘点摘要

| Topic cluster | Intended home | Evidence |
|---------------|---------------|----------|
| Command reference | `docs/reference/commands/` | `templates/commands/*.md`; `docs/reference/commands/` |
| Concepts and methodology | `docs/concepts/` | `docs/concepts/*.md` |
| CLI tool reference | `docs/reference/cli/` | `docs/reference/cli/*.md` |
| Skills / agents / teams reference | `docs/reference/{skills,agents,teams}/` | `docs/reference/skills/*.md`, `docs/reference/agents/*.md`, `docs/reference/teams/*.md` |
| Architecture decisions | `docs/decisions/` | `docs/decisions/0001-*.md`…`0004-*.md`, `docs/decisions/index.md` |
| Tutorials, tasks and contributor guide | `docs/{tutorials,tasks,contribute}/` | `docs/tutorials/*.md`, `docs/tasks/index.md`, `docs/contribute/dev-setup.md` |
| Temporary notes | `docs/notes/` | `docs/notes/index.md` |

## 固定检索入口

| Consumer | Entry point | Refresh method |
|----------|-------------|----------------|
| Human | `README.md` → `docs/` type directories and tree indexes | Update the canonical index in the same reconcile run |
| Agent | `.specify/instructions.md` § Documentation Map | Run `/speckit.instructions` when canonical documentation locations change |

## 最后确认

- Date: 2026-12-15
- Basis: five-layer-alignment remediation batch `w3-docs` (D6-F014), authored from live repository evidence (`.specify/instructions.md`, `skills/external/create-docs/SKILL.md`, `docs/concepts/documentation-model.md`)

<!-- DOCS_TARGET_STRUCTURE_END -->
