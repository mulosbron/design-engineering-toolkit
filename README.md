# Design Engineering Toolkit

Helps you design, build and review interfaces and visuals: websites, apps, design systems, motion, charts, 3D scenes, shaders and AI-made media.

New work starts by agreeing on a visual direction, so the result does not look generic. Reviews start with evidence from local scripts and end in one ranked report.

## Try asking

- "Design a landing page for a small ceramics studio. Agree on the look with me first."
- "Audit this app for accessibility, inconsistent spacing and unclear states."
- "Turn our colors and type into design tokens for light and dark mode."
- "The lighting in this three.js scene looks flat. Fix it."
- "Does this iOS screen follow Apple's guidelines?"

## Install

```bash
git clone https://github.com/mulosbron/design-engineering-toolkit ~/.claude/skills/design-engineering-toolkit
```

This is the Claude Code skills folder. For another agent that reads `SKILL.md`, clone into its skills folder instead. Then describe your task in plain language: [SKILL.md](SKILL.md) picks the mode and the agents.

## Modes

| Mode | Use it when | You get |
|---|---|---|
| **A: Design** | You are making something new | An agreed visual direction, then the design or code |
| **B: Audit** | You have a project to review | One report with verified, prioritized findings |

## Agents

| Agent | Use it for |
|---|---|
| [art-direction](agents/art-direction.md) | Aesthetic direction, palette, type, icons and brand tone |
| [ux-architecture](agents/ux-architecture.md) | Information architecture, flows, states, microcopy and page types |
| [design-system-engineering](agents/design-system-engineering.md) | Tokens, theming, component libraries and design tool handoff |
| [mobile-and-apple-platforms](agents/mobile-and-apple-platforms.md) | Mobile ergonomics and Apple platform guidelines |
| [three-d-lighting-and-shaders](agents/three-d-lighting-and-shaders.md) | three.js, React Three Fiber, Spline, lighting, materials, shaders and pixel-art lighting |
| [motion-and-data-visualization](agents/motion-and-data-visualization.md) | UI motion, view transitions, charts and diagrams |
| [visual-qa-and-accessibility](agents/visual-qa-and-accessibility.md) | WCAG checks, visual consistency and responsive testing |
| [ai-media-production](agents/ai-media-production.md) | AI images, illustrations, video, GIFs and slides |
| [design-report-synthesizer](agents/design-report-synthesizer.md) | Merging audit findings into one report |

## What's inside

| Folder | Contents |
|---|---|
| `agents/` | Nine specialist prompts |
| `references/` | Design, UX, platform, 3D and media guides |
| `scripts/` | Audits, design data search, page scaffolding and asset tools |
| `tools/` | Brief and finding schemas, page and component templates, shaders, palettes and design datasets |

## References

| Topic | Guides |
|---|---|
| Design foundations | [design-workflow-and-boundaries](references/design-workflow-and-boundaries.md), [aesthetic-directions](references/aesthetic-directions.md), [color-typography-and-iconography](references/color-typography-and-iconography.md), [text-measurement-and-layout](references/text-measurement-and-layout.md), [brand-and-emotional-design](references/brand-and-emotional-design.md) |
| UX | [ux-architecture-and-heuristics](references/ux-architecture-and-heuristics.md), [ui-states-copy-and-feedback](references/ui-states-copy-and-feedback.md), [behavioral-ux-and-onboarding](references/behavioral-ux-and-onboarding.md), [page-archetypes](references/page-archetypes.md) |
| Systems and quality | [design-systems-and-tokens](references/design-systems-and-tokens.md), [component-libraries](references/component-libraries.md), [design-tool-integrations](references/design-tool-integrations.md), [accessibility-and-visual-qa](references/accessibility-and-visual-qa.md) |
| Mobile and Apple | [mobile-and-native-ui](references/mobile-and-native-ui.md), [apple-hig-foundations-and-patterns](references/apple-hig-foundations-and-patterns.md), [apple-hig-components](references/apple-hig-components.md) |
| Motion and data | [motion-and-micro-interactions](references/motion-and-micro-interactions.md), [game-ui-and-game-feel](references/game-ui-and-game-feel.md), [data-visualization-and-diagrams](references/data-visualization-and-diagrams.md) |
| Shaders, 3D and lighting | [threejs-scenes-and-assets](references/threejs-scenes-and-assets.md), [threejs-lighting-materials-and-post](references/threejs-lighting-materials-and-post.md), [shaders-and-generative-art](references/shaders-and-generative-art.md), [lookdev-and-visual-tuning](references/lookdev-and-visual-tuning.md), [pixel-art-lighting-and-relighting](references/pixel-art-lighting-and-relighting.md) |
| Media | [ai-image-generation](references/ai-image-generation.md), [game-and-editorial-assets](references/game-and-editorial-assets.md), [video-gif-and-presentation](references/video-gif-and-presentation.md) |

## Templates and data

- **Schemas:** `design-brief.schema.json` (Mode A brief), `design-audit-finding.schema.json` (Mode B agent output).
- **Templates:** `design-md-template.md`, `landing-page-template.html`, `game-art-direction-brief.md`, `game-asset-manifest.json`.
- **Component and scene templates:** Radix (`radix-*.tsx`), Spline (`spline-*.tsx`, `spline-vanilla-embed.html`), D3 (`d3-*.jsx`, `d3-sample-data.json`), Remotion (`remotion-*.tsx`), p5.js generative art (`algorithmic-art-generator-template.js`, `algorithmic-art-viewer.html`).
- **Shaders:** `lutlight2d-lut-light.hlsl`, `xprite-phase-surface.gdshader`, `xprite-phase-water.gdshader` (reference copies from the vendored libraries).
- **Design data:** `themes.json` (10 palette and font pairings) and 23 `uipro-*.csv` datasets (styles, colors, typography, charts, landing patterns, UX rules, icons, stack guidance) read by `design_data_search.py`.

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

## Requirements

- Python 3.9+. `design_audit.py`, `design_data_search.py`, `landing_page_scaffolder.py`, `mobile_audit.py`, `lighting_tools.py` and the validator use only the standard library.
- `asset_report.py` and `build_preview_sheet.py` need Pillow 10+. `gif_builder.py` needs pillow, numpy, imageio and imageio-ffmpeg.
- Optional: `glslangValidator` for compiling shaders, Playwright for screenshots and runtime probes, Node.js for the JavaScript and TypeScript templates.

## Limits

- Static scans cannot prove accessibility, rendering quality or performance. Confirm in a browser, on devices and with assistive technology.
- Apple HIG, WCAG, three.js and provider APIs change. Check current documentation before quoting exact values.
- AI generation and hosted media providers bill per request and receive the files you send. The toolkit never calls them without the user's approval and ships no API clients.

## Related toolkits

- [game-experience-engineering-toolkit](https://github.com/mulosbron/game-experience-engineering-toolkit): game feel, visuals, animation, audio and performance
- [seo-and-geo-toolkit](https://github.com/mulosbron/seo-and-geo-toolkit): search visibility and content structure
- [writing-and-editorial-toolkit](https://github.com/mulosbron/writing-and-editorial-toolkit): writing, editing and worldbuilding

## Credits

License texts for copied and adapted files are in [third-party-notices.md](tools/third-party-notices.md). The guides are rewritten summaries of an earlier collection of community skills. Apple guidelines are summarized from public documentation; developer.apple.com is authoritative.

<details>
<summary>Libraries and skills this toolkit draws on</summary>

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

</details>
