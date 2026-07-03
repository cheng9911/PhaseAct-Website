# MPSG-Control Website Branding Design

Date: 2026-07-03
Status: Approved for implementation

## Objective

Replace the public-facing `PhaseAct` website brand with manuscript-aligned terminology centered on `MPSG-Control` while preserving the existing bilingual layout, figures, videos, results, URLs, and verified code links.

## Brand System

- Short brand: `MPSG-Control`
- Hero eyebrow: `Bio-Inspired Phase-Aware Skill Graph`
- English hero title: `Structured motor phases for robust long-horizon manipulation.`
- Chinese hero title: `以结构化运动阶段实现鲁棒长时程操作。`
- Favicon mark: `MC`

## Lead Description

English:

> MPSG-Control decomposes multimodal robot interaction into physically grounded phases, organizes reusable skills as a perception-conditioned graph, and compiles language instructions into execution-time topology constraints.

Chinese:

> MPSG-Control 将多模态机器人交互分解为具有物理一致性的阶段，将可复用技能组织为感知条件化图，并把语言指令编译为运行时拓扑约束。

## Replacement Scope

Update public-facing brand and descriptive text in:

- English page metadata, navigation, hero, overview, method figure alternative text, result figure alternative text, and footer.
- Chinese page metadata, navigation, hero, overview, method figure alternative text, result figure alternative text, and footer.
- Website repository README title and description.
- Favicon accessibility label and visible initials.

Do not change:

- The GitHub repository name `PhaseAct-Website` or published URL.
- The source repository name `mpsg_control`.
- Real lowercase code paths such as `phaseact/phase_detector/`.
- Existing page structure, styling, figures, videos, metrics, or deployment configuration.
- The separate source repository README in this branding-only change.

## Validation

- Website validation script continues to pass.
- `PhaseAct` no longer appears in the public English or Chinese HTML or favicon.
- Lowercase `phaseact/` code paths remain unchanged and linked correctly.
- Both pages contain `MPSG-Control`, the approved hero title, and the approved lead description.
- Desktop and mobile screenshots show no overflow or navigation regression.
- The live English page, Chinese page, stylesheet, and representative video return HTTP 200 after deployment.
