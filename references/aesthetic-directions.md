# Aesthetic Directions

How to choose and execute a deliberate visual direction instead of a generic template. Distilled from the frontend-design, design-taste-frontend, high-end-visual-design, gpt-taste, antigravity-design-expert, minimalist-ui, industrial-brutalist-ui, frontend-ui-dark-ts, redesign-existing-projects, ckw-design and ui-skills sources.

## Name the thesis before writing code

Every interface needs:

1. **A named stance**, e.g. editorial minimalism, luxury refined, industrial telemetry, ethereal glass, warm utilitarian, retro-futurist.
2. **A purpose:** persuasive, functional, exploratory or expressive.
3. **One memorable element** the user will recall the next day (a typographic move, a material, a motion signature).
4. **Cohesive restraint:** each flourish must serve the thesis.

### Design Feasibility and Impact Index (DFII)

Score each dimension 1-5: aesthetic impact, context fit, implementation feasibility, performance safety, and consistency risk (inverted).
`DFII = impact + fit + feasibility + performance - consistency risk` (range -5 to +15).

| DFII | Action |
|---|---|
| 12-15 | Execute fully |
| 8-11 | Proceed with discipline |
| 4-7 | Reduce scope or effects |
| 3 or lower | Choose another direction |

### Taste dials

State three dials (1-10) up front and keep them consistent across screens:

- **Design variance:** 1 = strict symmetry, 10 = art-directed asymmetry. Default 6-8 for marketing, 3-5 for apps.
- **Motion intensity:** 1 = static, 10 = cinematic. Default 4-6; dashboards 2-3.
- **Visual density:** 1 = gallery, 10 = cockpit. Marketing 3-4, admin tools 6-8.

## Direction catalogue

| Direction | Fits | Palette and surface | Type | Motion | Avoid |
|---|---|---|---|---|---|
| **Editorial luxury** | Lifestyle, real estate, agencies, portfolios | Warm creams (`#FDFBF7`), muted earth accents, hairline rules, generous whitespace | Editorial serif display + clean grotesk body | Slow fades and masked reveals | Saturated accents, pills, heavy shadow |
| **Premium utilitarian minimalism** | Tools, docs, workspaces (Notion/Linear feel) | Warm monochrome, off-white canvas, 1px low-contrast borders, muted pastel tags | Geometric sans with character; serif for quotes | Quiet 150-200ms transitions | Gradients, glassmorphism, `shadow-lg`, primary-colored hero blocks |
| **Ethereal glass** | AI, SaaS, tech launches | OLED near-black (`#050505`), soft radial mesh glows, translucent layers with `backdrop-filter: blur(12px)` | Geist, Satoshi, Cabinet Grotesk | Floating cards, staggered entrances, parallax | Glass on every surface, low contrast text over blur |
| **Antigravity / spatial** | Immersive product surfaces, showcase dashboards | Layered diffused shadows, Z-depth with `perspective`, isometric tilts | Modern grotesk | GSAP ScrollTrigger float-ins, 0.1s staggers, slower background parallax | Animating layout properties, ignoring reduced motion |
| **Swiss industrial print** | Editorial, portfolios, data stories | Newsprint off-white, black, one signal color, rigid grid, visible rules | Heavy neo-grotesk at `clamp(4rem,10vw,15rem)`, tracking -0.03 to -0.06em, leading 0.85-0.95 | Hard cuts, mechanical steps | Rounded consumer cards |
| **Tactical telemetry / CRT** | Command centers, monitoring, games | Dark only, phosphor greens or ambers, scanlines, dithering, halftone | Monospace dominant, tabular data | Ticker updates, blink sparingly | Mixing with the light Swiss palette; illegible effects |
| **Dark product dashboard** | Admin panels, analytics | Neutral layered backgrounds (`bg1/bg2/bg3`), one brand accent, subtle borders, status colors only for status | Clear sans: page title 2xl/600, section lg/600, body sm | Framer Motion page and list transitions | Pure `#000`, neon everywhere |
| **Cinematic marketing (AIDA)** | Launches, award-style landing pages | High contrast, large media, huge section spacing (`py-32 md:py-48`) | Wide hero headings in 2-3 lines, never six-line wraps | Pinned sections, scrubbed reveals, horizontal scroll | Empty bento cells, cheap meta labels, motion on a restrained brief |

### Style vocabulary

Names clients use for a surface treatment. A style is not a direction yet: combine it with a stance, palette and type choice from the table above.

| Style | Recognized by | Works for | Main risk |
|---|---|---|---|
| **Flat** | Solid color, no depth | Icons, simple apps, broad device support | Controls that do not look clickable |
| **Material** | Layers, elevation, tonal color roles | Android and cross-platform apps | Looks like everyone's default |
| **Skeuomorphism** | Imitated materials and objects | Audio tools, games, instruments | Heavy assets, dated look |
| **Glassmorphism** | Translucent blurred panels over color | Overlays, media controls | Contrast changes with the background; blur costs performance |
| **Aurora / mesh gradient** | Soft moving color fields | Hero backgrounds, AI products | Banding, cliché, text over shifting color |
| **Neumorphism** | Element in the background color with a light and a dark shadow | A few decorative or tactile controls | Fails non-text contrast; states hard to tell apart. Add a border, icon or label |
| **Claymorphism** | Rounded, inflated shapes with inner shadows | Children, casual apps, playful onboarding | Childish in serious products |
| **Neo-brutalism** | Thick outlines, hard offset shadows, raw color | Creative tools, events, indie brands | Tiring in long sessions |
| **Bento** | Grid of cards in different sizes | Feature overviews, dashboards | Boxes without hierarchy, wrong reading order on mobile |
| **Memphis** | Clashing shapes and patterns | Campaigns, posters | Competes with the content |
| **Biophilic / organic** | Natural colors, curves, textures | Wellness, food, sustainability | Green cliché, unsupported eco claims |
| **Iridescent / holographic** | Shifting metallic color | Fashion, music, launches | Contrast, overuse |
| **Spatial** | Depth, glass panels, gaze-sized targets | Headset platforms | Copied to flat screens without a reason |

Combine at most two: one for surfaces and one for layout, for example quiet organic minimalism with a bento feature section. Check contrast in every state against the lightest and darkest background it can sit on.

For palette and type presets see [color-typography-and-iconography.md](color-typography-and-iconography.md) and `tools/themes.json`; for searchable style data run `python scripts/design_data_search.py "<product> <mood>" --domain style`.

## Anti-slop checklist

Fail the design if it ships any of these without being asked:

- Inter, Roboto, Arial or Open Sans as the only face where an art-directed look was requested (fine in existing systems that already use them).
- Generic purple-to-blue gradients, neon glows, glassmorphism on everything.
- Centered hero + three equal feature cards + testimonial carousel, every section the same width.
- Harsh drop shadows (`rgba(0,0,0,.3)`), default 1px gray borders everywhere, pill-shaped large containers.
- `linear` or default `ease-in-out` on everything; instant state changes.
- Emoji used as icons or decoration; thick default icon sets mixed with thin ones.
- Placeholder people and companies, lorem ipsum, AI copy clichés.
- Pure `#000000` backgrounds, oversaturated accents, only 400/700 weights, proportional numerals in data tables.

## Redesigning an existing UI

1. **Scan:** framework, styling method, component library, current patterns.
2. **Diagnose** against this list:
   - Typography: default fonts, weak headlines, body wider than about 65ch, missing 500/600 weights, missing `tabular-nums`, untuned tracking, orphans (`text-wrap: balance | pretty`).
   - Color and surfaces: pure black, oversaturated accent, too many accents, flat surfaces with no elevation logic.
   - Layout: no grid, inconsistent spacing, cramped cards, no rhythm between sections.
   - Interaction: missing hover, focus-visible, active, disabled, loading, empty and error states.
   - Responsiveness: horizontal overflow, tap targets under 44px.
3. **Fix** with the existing stack. No framework migration or IA rewrite unless asked; preserve routing, data flow, accessibility semantics and tests.

## Implementation guardrails

- Check `package.json` before importing anything. Respect the installed Tailwind major (v4 uses `@import "tailwindcss"`, `@theme`, and `@tailwindcss/postcss` or the Vite plugin).
- In Next.js App Router keep server components by default; isolate interactive or animated pieces in small client components.
- Use local state for isolated UI; global state only to avoid deep prop drilling.
- Heavy visual treatments (blur, large shadows, video, WebGL) need a performance budget and must degrade gracefully on low-end devices and with reduced motion.
- When a project already has a brand system, the direction catalogue above is a vocabulary for discussion, not permission to replace it.
