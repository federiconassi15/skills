# Evidence-led creative production and QA

**Use for:** Output critique, visual QA, rendering validation, browser testing, accessibility and iterative repair.

**Prerequisites:** Real artifacts, screenshots/frame extraction, test runner, media probe, accessible comparison tools.

## Choose a workflow

### 1. Define acceptance criteria

Translate brief into required deliverables, measurable checks and observed quality goals. Pick applicable rubric sections before implementing.

**Acceptance evidence:** Acceptance checklist and source/asset manifest.

### 2. Capture actual evidence

Render target artifacts. For websites capture desktop/tablet/mobile, console, overflow and key states. For videos sample first/last, scene changes and periodic frames, probe media.

**Acceptance evidence:** Evidence paths and observed results; unrun checks marked not checked.

### 3. Independent critique

Review macro composition, meso flow and micro details; where genuinely possible use separate reviewer contexts and detectors. Compare references against actual renders.

**Acceptance evidence:** Scored criteria with concrete observations; never invent independent review.

### 4. Fix and re-evaluate

Select three lowest criteria, address highest severity issues, re-render and rescore; cap at three rounds unless user approves further work. Do not move goalposts.

**Acceptance evidence:** Before/after evidence and outstanding failures.

### 5. Hard gates

Check broken interactions, missing/corrupt deliverables, placeholders, factual errors, accidental blank frames or missing requested audio, inaccessible public UI, asset rights. Block claims of completion on failures.

**Acceptance evidence:** Explicit pass/fail/not-checked list and actual artifacts.

### 6. Handoff and deployment

Verify production URL and asset paths if deployment requested; verify archive contents and commands. Include source, evidence, limitations and changes.

**Acceptance evidence:** Working link/file, version, tests and a candid handoff report.

## Tool selection

Use Emilia’s source rubric (references/quality-rubric.md) as baseline. Report prioritizes site-world, motionmaxxing, Impeccable, UI Verify, browser testing and verification-before-completion. No upstream checker is silently installed.

Read only useful legacy adapters (paths relative to this module): [`pilot`](../references/legacy/pilot.md), [`foundry`](../references/legacy/foundry.md). These are first-party adaptations from the existing collection; follow the master safety and evidence rules.

## Research shortlist

These entries were selected from the supplied report, not independently tested. Review the exact release, licensing and capabilities before use. No upstream instructions are bundled.

| ID | Candidate | Type | Reported license |
|---|---|---|---|
| R0667 | [site-world](https://github.com/oicit/site-world) | native-skill | MIT License |
| R0647 | [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | native-skill | Apache License 2.0 |
| R0641 | [Impeccable](https://github.com/pbakaus/impeccable) | native-skill | Apache License 2.0 |
| R0672 | [UI Verify (uiverify)](https://github.com/uiverify/uiverify) | native-skill | MIT License |
| R0633 | [Anthropic webapp-testing skill](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | native-skill | Apache License 2.0 (skills/webapp-testing/LICENSE.txt) |
| R0652 | [OpenAI Playwright Interactive skill](https://github.com/openai/skills/tree/main/skills/.curated/playwright-interactive) | native-skill | Apache License 2.0 (skill LICENSE.txt) |
| R0632 | [agent-browser (Vercel Labs)](https://github.com/vercel-labs/agent-browser) | native-skill | Apache License 2.0 |
| R0670 | [Superpowers: verification-before-completion](https://github.com/openai/plugins/tree/main/plugins/superpowers/skills/verification-before-completion) | native-skill | MIT License (plugins/superpowers/LICENSE) |
| R0675 | [Visant skills](https://github.com/pedrojaques99/visant-skills-public) | native-skill | MIT License |
| R0678 | [World-Class Web Design OS](https://github.com/Lrinvl1203/world-class-web-design-os) | native-skill | MIT License |
| R0674 | [ui-testing skill](https://github.com/viviannnl/ui-testing) | native-skill | MIT License |
| R0635 | [axe-core](https://github.com/dequelabs/axe-core) | library | Mozilla Public License, version 2.0 |

Full category: [`../catalog/quality.jsonl`](../catalog/quality.jsonl). For search or details, use `scripts/catalog.py` from the master skill.
