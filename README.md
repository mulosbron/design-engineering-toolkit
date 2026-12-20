# Design Engineering Toolkit

A modular, **nine-agent toolkit** for designing, building and auditing interfaces and visuals: art direction, UX architecture, design systems, mobile and Apple platforms, motion and data visualization, web 3D lighting and shaders, visual QA and accessibility, and AI media production.

It works in two modes. **Mode A** designs something new from a brief and locks the visual direction before any building starts. **Mode B** audits an existing project: local scripts collect evidence, specialist agents review in parallel and return JSON findings, and a synthesizer merges them into one prioritized report. All user-facing documentation is in English.

## Repository structure

```text
design-engineering-toolkit/
├── SKILL.md
├── README.md
├── agents/       Nine specialist Markdown prompts
├── references/   26 flat guides
├── scripts/      Flat Python utilities and tests
└── tools/        Flat templates, schemas, shaders and design datasets
```

There are no nested subdirectories under `agents/`, `references/`, `scripts/` or `tools/`.

## Agent map

| Agent | Focus | Key references and local files |
|---|---|---|
| `agents/art-direction.md` | Aesthetic direction, palette, type, icons, brand tone | Workflow, aesthetic, color and brand references, `scripts/design_data_search.py`, `tools/themes.json` |
| `agents/ux-architecture.md` | IA, flows, heuristics, states, microcopy, page archetypes | UX, states, behavioral UX and page archetype references, `scripts/landing_page_scaffolder.py` |
| `agents/design-system-engineering.md` | Tokens, theming, component libraries, design-tool handoff | Design system, component library and design tool references, `scripts/design_audit.py tokens`, Radix templates |
| `agents/mobile-and-apple-platforms.md` | Mobile ergonomics, Apple HIG for all Apple platforms | Mobile and Apple HIG references, `scripts/mobile_audit.py` |
| `agents/three-d-lighting-and-shaders.md` | three.js, R3F, Spline, lighting rigs, PBR, post, shaders, pixel-art lighting, lookdev | Three.js, shader, lookdev and 2D lighting references, `scripts/lighting_tools.py`, shader files |
| `agents/motion-and-data-visualization.md` | UI motion, view transitions, game feel, charts, Mermaid | Motion, game feel and data visualization references, D3 templates |
| `agents/visual-qa-and-accessibility.md` | WCAG checks, visual consistency, responsive QA | Accessibility, UI states and color references, `scripts/design_audit.py` |
| `agents/ai-media-production.md` | AI images, stock, game assets, illustrations, video, GIFs, slides | AI image, asset and video references, asset and GIF scripts, Remotion templates |
| `agents/design-report-synthesizer.md` | Merge, deduplicate and prioritize findings | `tools/design-audit-finding.schema.json` |

Start at [`SKILL.md`](SKILL.md) for routing, the two modes and shared constraints. Each agent's front matter lists its references, scripts and tools.

## References

| Area | References |
|---|---|
| Design foundations | `design-workflow-and-boundaries.md`, `aesthetic-directions.md`, `color-typography-and-iconography.md`, `brand-and-emotional-design.md` |
| UX | `ux-architecture-and-heuristics.md`, `ui-states-copy-and-feedback.md`, `behavioral-ux-and-onboarding.md`, `page-archetypes.md` |
| Systems and quality | `design-systems-and-tokens.md`, `component-libraries.md`, `design-tool-integrations.md`, `accessibility-and-visual-qa.md` |
| Mobile and Apple | `mobile-and-native-ui.md`, `apple-hig-foundations-and-patterns.md`, `apple-hig-components.md` |
| Motion and data | `motion-and-micro-interactions.md`, `game-ui-and-game-feel.md`, `data-visualization-and-diagrams.md` |
| Shaders, 3D and lighting | `threejs-scenes-and-assets.md`, `threejs-lighting-materials-and-post.md`, `shaders-and-generative-art.md`, `lookdev-and-visual-tuning.md`, `pixel-art-lighting-and-relighting.md` |
| Media | `ai-image-generation.md`, `game-and-editorial-assets.md`, `video-gif-and-presentation.md` |

## Scripts

| Script | Commands |
|---|---|
| `scripts/design_audit.py` | `contrast <fg> <bg> [--strict]`, `tokens <dir>`, `a11y-scan <dir>`, `scaffold-design-md` |
| `scripts/design_data_search.py` | `"<query>" --domain style\|prompt\|color\|chart\|landing\|product\|ux\|typography\|icons\|react\|web`, `--stack <stack>`, `--design-system [-p name] [-f ascii\|markdown]`, `--json`, `-n` |
| `scripts/landing_page_scaffolder.py` | `<config.json> --format html\|tsx\|json --output <dir>` |
| `scripts/mobile_audit.py` | `<path> [--json]` |
| `scripts/lighting_tools.py` | `audit-three <dir> [--strict]`, `rig-preset <studio-product\|dramatic-rim\|daylight-outdoor\|neon-dark> [--r3f]`, `shader-check <dir> [--strict]` |
| `scripts/asset_report.py` | `<files> [--expect-size WxH] [--require-alpha] [--max-colors N] [--json]` |
| `scripts/build_preview_sheet.py` | `<files> --out <sheet.png> [--columns N] [--cell-size N] [--padding N]` |
| `scripts/gif_builder.py` | `demo <out.gif> [--size N] [--frames N]`, `validate <gif> [--emoji]`; also importable as a module |
| `scripts/validate_toolkit.py` | Layout, front matter and link checks for this repository |
| `scripts/test_toolkit.py` | `python -m unittest scripts/test_toolkit.py -v` |

## Tools

- **Schemas:** `design-brief.schema.json` (Mode A brief), `design-audit-finding.schema.json` (Mode B agent output).
- **Templates:** `design-md-template.md`, `landing-page-template.html`, `game-art-direction-brief.md`, `game-asset-manifest.json`.
- **Component and scene templates:** Radix (`radix-*.tsx`), Spline (`spline-*.tsx`, `spline-vanilla-embed.html`), D3 (`d3-*.jsx`, `d3-sample-data.json`), Remotion (`remotion-*.tsx`), p5.js generative art (`algorithmic-art-generator-template.js`, `algorithmic-art-viewer.html`).
- **Shaders:** `lutlight2d-lut-light.hlsl`, `xprite-phase-surface.gdshader`, `xprite-phase-water.gdshader` (reference copies from the vendored libraries).
- **Design data:** `themes.json` (10 palette and font pairings) and 23 `uipro-*.csv` datasets (styles, colors, typography, charts, landing patterns, UX rules, icons, stack guidance) read by `design_data_search.py`.

## Requirements

- Python 3.9+. `design_audit.py`, `design_data_search.py`, `landing_page_scaffolder.py`, `mobile_audit.py`, `lighting_tools.py` and the validator use only the standard library.
- `asset_report.py` and `build_preview_sheet.py` need Pillow 10+. `gif_builder.py` needs pillow, numpy, imageio and imageio-ffmpeg.
- Optional: `glslangValidator` for compiling shaders, Playwright for screenshots and runtime probes, Node.js for the JavaScript and TypeScript templates.

## Limitations

- Static scans cannot prove accessibility, rendering quality or performance. Confirm in a browser, on devices and with assistive technology.
- Apple HIG, WCAG, three.js and provider APIs change. Check current documentation before quoting exact values.
- AI generation and hosted media providers bill per request and receive the files you send. The toolkit never calls them without the user's approval and ships no API clients.

## Credits and sources

License texts for copied and adapted files are in [`tools/third-party-notices.md`](tools/third-party-notices.md).

This toolkit distills an earlier collection of about 160 community skills and two vendored libraries into one structure. The guides are rewritten summaries; the scripts and templates listed below are adapted from their sources with their licenses.

Vendored libraries (MIT, reference shader files copied into `tools/`):

- LutLight2D by NullTale: https://github.com/NullTale/LutLight2D (revision `fc346b267069ff7557d8bf0dd19f411beab064ba`)
- @xprite/phase by rhinoc: https://github.com/rhinoc/xprite-phase (revision `62b3927b11d116ebf3db7c1cfb7458b2dd6cf308`)

Skill sources the guides, scripts and templates draw on include:

- Anthropic example skills (Apache 2.0): theme-factory (`themes.json`), algorithmic-art (p5.js templates), slack-gif-creator (`gif_builder.py`)
- The ui-ux-pro-max community skill (design datasets and `design_data_search.py`)
- fal.ai community skills: https://github.com/fal-ai-community/skills
- three.js skills: https://github.com/CloudAI-X/threejs-skills and the three.js project https://github.com/mrdoob/three.js
- connerkward skills (MIT): lookdev-studio-skill, lookdev-auto-skill, screenstudio-alternative-skill, deterministic-design-skill, ckw-design-skill
- StyleSeed: https://github.com/bitjaru/styleseed
- ibelick ui-skills: https://github.com/ibelick/ui-skills
- Vercel agent skills: https://github.com/vercel-labs/agent-skills
- Remotion: https://github.com/remotion-dev/remotion
- Google Stitch skills: https://github.com/google-labs-code/stitch-skills
- Article illustrations: https://github.com/vipin-si/article-illustrations
- NanoBanana PPT skills: https://github.com/op7418/NanoBanana-PPT-Skills
- RunAPI CLI skill (Apache 2.0): https://github.com/runapi-ai/cli-skill
- MiniMax CLI: https://github.com/MiniMax-AI/cli
- shadcn/ui: https://github.com/shadcn-ui/ui
- Other community skills: uxuiprinciples/agent-skills, playbookTV/rayden-ui-design-skill, sanjay3290/ai-skills, Shpigford/skills, mbenhard/unship, yikuansun/PhotopeaAPI

Apple Human Interface Guidelines content is summarized from Apple's public documentation; consult developer.apple.com for the authoritative version.
