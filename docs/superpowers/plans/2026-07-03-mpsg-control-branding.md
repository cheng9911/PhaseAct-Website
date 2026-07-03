# MPSG-Control Website Branding Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the public-facing PhaseAct brand and lead copy with the approved MPSG-Control manuscript terminology on both language pages.

**Architecture:** Extend the existing standard-library validator with explicit brand assertions, then update English and Chinese static content, repository documentation, and the SVG favicon without changing layout or real lowercase code paths. Verify locally with automated checks and browser screenshots before pushing the static source and checking GitHub Pages.

**Tech Stack:** HTML5, SVG, Markdown, Python 3 standard library, headless Chrome, GitHub Pages.

---

### Task 1: Add Branding Regression Checks

**Files:**
- Modify: `/home/rocos/Documents/GitHub/PhaseAct-Website/scripts/validate_site.py`

- [ ] **Step 1: Add expected bilingual branding constants**

Add exact checks for:

```python
EXPECTED_BRAND = "MPSG-Control"
ENGLISH_HERO = "Structured motor phases for robust long-horizon manipulation."
CHINESE_HERO = "以结构化运动阶段实现鲁棒长时程操作。"
ENGLISH_LEAD = (
    "MPSG-Control decomposes multimodal robot interaction into physically grounded phases, "
    "organizes reusable skills as a perception-conditioned graph, and compiles language "
    "instructions into execution-time topology constraints."
)
CHINESE_LEAD = (
    "MPSG-Control 将多模态机器人交互分解为具有物理一致性的阶段，将可复用技能组织为感知条件化图，"
    "并把语言指令编译为运行时拓扑约束。"
)
```

For `index.html`, require the English hero and lead. For `zh/index.html`, require the Chinese hero and lead. Require `MPSG-Control` and reject case-sensitive `PhaseAct` on both pages.

- [ ] **Step 2: Run the validator and confirm a branding failure**

Run: `python3 scripts/validate_site.py`

Expected: both pages report missing `MPSG-Control` branding and contain the legacy `PhaseAct` name.

### Task 2: Replace Public Branding and Lead Copy

**Files:**
- Modify: `/home/rocos/Documents/GitHub/PhaseAct-Website/index.html`
- Modify: `/home/rocos/Documents/GitHub/PhaseAct-Website/zh/index.html`
- Modify: `/home/rocos/Documents/GitHub/PhaseAct-Website/assets/images/favicon.svg`
- Modify: `/home/rocos/Documents/GitHub/PhaseAct-Website/README.md`

- [ ] **Step 1: Update English public content**

Replace visible brand, title metadata, hero, overview references, figure alternative text, and footer with `MPSG-Control`. Use:

```text
Eyebrow: Bio-Inspired Phase-Aware Skill Graph
Hero: Structured motor phases for robust long-horizon manipulation.
Lead: MPSG-Control decomposes multimodal robot interaction into physically grounded phases, organizes reusable skills as a perception-conditioned graph, and compiles language instructions into execution-time topology constraints.
```

- [ ] **Step 2: Update Chinese public content**

Use:

```text
Eyebrow: 生物启发阶段感知技能图
Hero: 以结构化运动阶段实现鲁棒长时程操作。
Lead: MPSG-Control 将多模态机器人交互分解为具有物理一致性的阶段，将可复用技能组织为感知条件化图，并把语言指令编译为运行时拓扑约束。
```

Replace remaining public `PhaseAct` references with `MPSG-Control` while preserving lowercase real paths such as `phaseact/phase_detector/`.

- [ ] **Step 3: Update repository metadata assets**

Change the favicon accessible label from `PhaseAct` to `MPSG-Control`, and replace the visible mark from `PA` to `MC`. Change the website README heading to `MPSG-Control Project Website` and its description to `Dependency-free bilingual project website for MPSG-Control.` The repository URL remains unchanged.

- [ ] **Step 4: Run automated validation**

Run:

```bash
python3 scripts/validate_site.py
node --check assets/js/main.js
! rg -n 'PhaseAct' index.html zh/index.html assets/images/favicon.svg
rg -n 'MPSG-Control' index.html zh/index.html README.md assets/images/favicon.svg
git diff --check
```

Expected: validator passes, no public-page legacy brand remains, approved branding appears in all four files, and Git reports no whitespace errors.

- [ ] **Step 5: Commit branding implementation**

```bash
git add scripts/validate_site.py index.html zh/index.html assets/images/favicon.svg README.md
git commit -m "feat: align website branding with MPSG-Control"
```

### Task 3: Visual and Live Verification

**Files:**
- No planned source changes unless screenshots reveal a regression.

- [ ] **Step 1: Serve the project under its GitHub Pages subpath**

Run from the parent directory:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory /home/rocos/Documents/GitHub
```

- [ ] **Step 2: Capture English desktop and Chinese mobile screenshots**

Use headless Chrome with reduced motion at `1440x1000` and `390x844`. Verify the longer hero titles wrap cleanly, the `MPSG-Control` navigation brand fits, and no section shifts horizontally.

- [ ] **Step 3: Push and verify Pages**

```bash
git push origin main
curl -fsSIL https://cheng9911.github.io/PhaseAct-Website/
curl -fsSIL https://cheng9911.github.io/PhaseAct-Website/zh/
curl -fsSIL https://cheng9911.github.io/PhaseAct-Website/assets/images/favicon.svg
```

Expected: all endpoints return HTTP 200 after the Pages deployment completes.

- [ ] **Step 4: Verify public branding**

Download both live HTML pages and assert they contain `MPSG-Control`, the approved language-specific hero and lead, and no case-sensitive `PhaseAct` string.
