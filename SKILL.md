---
name: design-engineering-toolkit
description: Route UI/UX design, art direction, design systems, accessibility, mobile and Apple HIG, motion, data visualization, web 3D lighting and shaders, and AI media production work to focused agents and local tools. Mode A designs something new from a locked brief; Mode B audits an existing project with parallel specialists and one synthesized report.
version: 1.0.0
language: en
metadata:
  category: design-engineering
  triggers:
    - design a landing page, dashboard or app screen
    - art direction, color palette or font pairing
    - design system, design tokens or component library
    - UX review, accessibility audit or visual QA
    - Apple Human Interface Guidelines or mobile UI
    - animation, micro-interactions or game feel
    - chart, data visualization or diagram
    - three.js lighting, materials, shaders or lookdev
    - pixel art lighting
    - AI image generation, game assets, video or GIF
---

# Design Engineering Toolkit

Use this toolkit to design and build interfaces and visuals that are deliberate, accessible and fast, and to audit existing ones with evidence. It covers the path from direction to pixels: art direction, UX structure, tokens and components, platform conventions, motion, data visuals, 3D lighting and shaders, and media production. Select the single best-fit agent; consult others only when the task crosses domains.

## Agent routing

| Request | Agent |
|---|---|
| Visual direction, mood, palette, typography, icons, brand feel | [`agents/art-direction.md`](agents/art-direction.md) |
| Sitemap, flows, heuristics, UI states, microcopy, landing pages, dashboards, onboarding | [`agents/ux-architecture.md`](agents/ux-architecture.md) |
| Design tokens, theming, dark mode, component libraries, Figma or design-tool handoff | [`agents/design-system-engineering.md`](agents/design-system-engineering.md) |
| Mobile UI, touch ergonomics, iOS, iPadOS, macOS, watchOS, tvOS, visionOS, Apple HIG | [`agents/mobile-and-apple-platforms.md`](agents/mobile-and-apple-platforms.md) |
| three.js, React Three Fiber, Spline, lighting rigs, materials, post-processing, shaders, pixel-art lighting, generative art, lookdev | [`agents/three-d-lighting-and-shaders.md`](agents/three-d-lighting-and-shaders.md) |
| UI animation, view transitions, scroll effects, game UI and game feel, charts, D3, Mermaid | [`agents/motion-and-data-visualization.md`](agents/motion-and-data-visualization.md) |
| WCAG accessibility, contrast, keyboard and screen reader checks, visual consistency, responsive QA | [`agents/visual-qa-and-accessibility.md`](agents/visual-qa-and-accessibility.md) |
| AI images, stock photos, game asset families, article illustrations, Remotion video, screen recordings, GIFs, slides | [`agents/ai-media-production.md`](agents/ai-media-production.md) |
| Merging several agents' findings into one report | [`agents/design-report-synthesizer.md`](agents/design-report-synthesizer.md) |

## Mode A: design something new

1. **Brief intake.** Collect project, surface, audience, goal, constraints (stack, platforms, brand assets, accessibility target, deadline, whether paid services are allowed) and what already exists. Ask only for what changes the design; record the rest as assumptions. The brief shape is [`tools/design-brief.schema.json`](tools/design-brief.schema.json).
2. **Direction.** The art direction agent proposes two or three directions and recommends one. **Lock the direction with the user before building.**
3. **Structure.** The UX architecture agent defines screens, flows, sections and states.
4. **System.** The design system agent turns the direction into tokens and components and writes `DESIGN.md` ([`tools/design-md-template.md`](tools/design-md-template.md)).
5. **Build.** Implement with the specialist agents the surface needs (platform, motion, 3D, media).
6. **Verify.** Run the visual QA agent's checks and fix blockers before delivery.

## Mode B: audit an existing project

1. **Scope.** Identify the surfaces, stack, running URL or build command, design sources and the user's concern.
2. **Scripts first.** Run the relevant local checks and keep their output as evidence:
   - `python scripts/design_audit.py a11y-scan <src>` and `python scripts/design_audit.py tokens <src>`
   - `python scripts/design_audit.py contrast <fg> <bg>` for token color pairs
   - `python scripts/mobile_audit.py <path>` for mobile code
   - `python scripts/lighting_tools.py audit-three <src>` and `shader-check <dir>` for 3D and shaders
   - `python scripts/asset_report.py <files> --json` for raster assets
3. **Parallel specialists.** Run each relevant specialist agent independently on the same scope. Each returns JSON following [`tools/design-audit-finding.schema.json`](tools/design-audit-finding.schema.json) with its own ID prefix (`ART`, `UX`, `DS`, `MOB`, `LGT`, `MOT`, `QA`, `MED`).
4. **Synthesis.** The report synthesizer merges duplicates, resolves conflicts, prioritizes and lists what was not checked.
5. **Fixes only when asked.** Deliver the report; edit code only when the user asks, starting with blockers.

## Shared constraints

- Lock the direction before building; do not mix several aesthetics in one product.
- Accessibility is a requirement, not polish: WCAG 2.2 AA contrast, keyboard access, visible focus, labels, reduced motion and Dynamic Type or text scaling where the platform supports it.
- Prefer the project's existing stack, tokens and libraries. Do not migrate frameworks, component libraries, animation libraries or the `three` version unless asked.
- Every claim needs evidence: script output, `path:line`, a screenshot or a cited source. Label hypotheses. Script results are leads to verify, not final verdicts.
- Paid generation or hosted media services need the user's approval with provider, count and expected cost first. Keys come from environment variables or provider logins; never read secrets files or print keys.
- No imitation of living artists, other brands' identities, real people's likeness or trademarked characters. Record the source and license of every asset.
- No dark patterns: no fake urgency, confirmshaming, hidden costs or pre-checked consent.
- Platform guidelines (Apple HIG, Material, WCAG) and library APIs change; check current documentation before quoting exact values as current.

## Local scripts

| Script | Use |
|---|---|
| [`scripts/design_audit.py`](scripts/design_audit.py) | `contrast` (WCAG ratios and suggestions), `tokens` (hard-coded values), `a11y-scan` (static accessibility and motion checks), `scaffold-design-md` |
| [`scripts/design_data_search.py`](scripts/design_data_search.py) | Search styles, palettes, fonts, charts, landing patterns, UX rules and stack guidance; `--design-system` builds a recommended system |
| [`scripts/landing_page_scaffolder.py`](scripts/landing_page_scaffolder.py) | Generate a landing page (HTML, TSX or JSON) from a config file |
| [`scripts/mobile_audit.py`](scripts/mobile_audit.py) | Static mobile UX checks for touch targets, spacing and layout |
| [`scripts/lighting_tools.py`](scripts/lighting_tools.py) | `audit-three`, `rig-preset` (four calibrated rigs, `--r3f`), `shader-check` |
| [`scripts/asset_report.py`](scripts/asset_report.py) | Raster asset size, alpha and color-count checks (Pillow) |
| [`scripts/build_preview_sheet.py`](scripts/build_preview_sheet.py) | Labeled nearest-neighbor contact sheet (Pillow) |
| [`scripts/gif_builder.py`](scripts/gif_builder.py) | Easing, frame drawing, optimized GIF building and Slack validation |
| [`scripts/validate_toolkit.py`](scripts/validate_toolkit.py) | Check this toolkit's layout, front matter and links |
| [`scripts/test_toolkit.py`](scripts/test_toolkit.py) | Smoke tests for the scripts and data files |

## References

- [Design Workflow and Boundaries](references/design-workflow-and-boundaries.md)
- [Aesthetic Directions](references/aesthetic-directions.md)
- [Color, Typography and Iconography](references/color-typography-and-iconography.md)
- [Text Measurement and Layout](references/text-measurement-and-layout.md)
- [Brand Perception and Emotional Design](references/brand-and-emotional-design.md)
- [UX Architecture and Heuristics](references/ux-architecture-and-heuristics.md)
- [UI States, Copy and Feedback](references/ui-states-copy-and-feedback.md)
- [Behavioral UX, Onboarding and Ethical Persuasion](references/behavioral-ux-and-onboarding.md)
- [Page Archetypes](references/page-archetypes.md)
- [Design Systems and Tokens](references/design-systems-and-tokens.md)
- [Component Libraries: shadcn/ui, Radix and Rayden](references/component-libraries.md)
- [Design Tool Integrations](references/design-tool-integrations.md)
- [Accessibility and Visual QA](references/accessibility-and-visual-qa.md)
- [Mobile and Native UI](references/mobile-and-native-ui.md)
- [Apple HIG: Foundations, Platforms, Patterns, Inputs and Technologies](references/apple-hig-foundations-and-patterns.md)
- [Apple HIG: Components and System Experiences](references/apple-hig-components.md)
- [Motion and Micro-interactions](references/motion-and-micro-interactions.md)
- [Game UI and Game Feel](references/game-ui-and-game-feel.md)
- [Data Visualization and Diagrams](references/data-visualization-and-diagrams.md)
- [Three.js Scenes, Geometry, Assets and Interaction](references/threejs-scenes-and-assets.md)
- [Three.js Lighting, Materials, Textures and Post-processing](references/threejs-lighting-materials-and-post.md)
- [Shaders and Generative Art](references/shaders-and-generative-art.md)
- [Lookdev and Visual Tuning](references/lookdev-and-visual-tuning.md)
- [Pixel-Art Lighting and Relighting](references/pixel-art-lighting-and-relighting.md)
- [AI Image Generation and Image Sourcing](references/ai-image-generation.md)
- [Game Assets and Editorial Illustrations](references/game-and-editorial-assets.md)
- [Video, GIF, Screenshots and Presentations](references/video-gif-and-presentation.md)
