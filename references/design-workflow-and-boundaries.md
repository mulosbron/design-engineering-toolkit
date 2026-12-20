# Design Workflow and Boundaries

The shared operating procedure for every agent in this toolkit. Read it before any other reference.

## Inspect before proposing

Look at what already exists before suggesting a style or writing code:

- `package.json` (framework, `tailwindcss` major version, `three` version, motion libraries, component libraries such as `shadcn`, Radix, MUI).
- Styling sources: `tailwind.config.*` or `@theme` blocks (Tailwind 4), CSS variables, `DESIGN.md`, brand guides, Figma links.
- Platform files: `app.json` / Expo config, `Info.plist`, `build.gradle`, Godot/Unity project files.
- Existing screens: screenshots, routes, Storybook.

Only ask questions the workspace cannot answer. Capture the answers in the [design brief schema](../tools/design-brief.schema.json).

## Two operating modes

| Mode | When | Behaviour |
|---|---|---|
| **A. New design** | Greenfield product, new page, new scene, new media set, or a redesign the user explicitly wants from scratch. | Lock the brief first: surface, audience, primary action, constraints, aesthetic direction. List blocking questions; build only after they are answered or an explicit assumption is accepted. Write or update `DESIGN.md` before components. |
| **B. Existing project audit** | The user points at a repo, URL, screenshots or a live app and wants review, polish or fixes. | Run the deterministic scripts, fan out to the relevant specialist agents, collect findings in the [audit finding schema](../tools/design-audit-finding.schema.json), and merge them with the report synthesizer. Do not redesign what was not asked. |

## Work in visual layers

1. **Direction and hierarchy.** Aesthetic thesis, palette, type, spacing, flows. Output: `DESIGN.md` (template: [design-md-template.md](../tools/design-md-template.md)).
2. **System.** Tokens, primitives, component states, platform conventions.
3. **Surface.** Pages, screens, HUDs, scenes.
4. **Depth and light** (3D work). Geometry check with `MeshNormalMaterial`, then material, then IBL plus key/fill/rim, then tone mapping, then post-processing.
5. **Motion.** Compositor-safe transitions, reduced-motion fallbacks.
6. **Verification.** Render, measure, compare.

Do not jump to layer 3 while layer 1 is still undefined.

## Risk and escalation (design orchestration)

Classify each design decision before building:

| Risk | Signals | Action |
|---|---|---|
| Low | Reversible, local, low user impact | Proceed. |
| Moderate | New pattern, affects several screens, unclear audience reaction | Show 2-3 alternatives or ask for a quick review. |
| High | Irreversible brand change, checkout/onboarding flows, accessibility-critical flows, regulated content | Require explicit review of the direction and a decision log before implementation. |

During review, do not reopen the problem definition or expand scope; review only the locked design.

## Comparing variants in the real app

When the user wants to choose between alternatives, build 2-4 short-labelled variants in the actual source behind a development-only picker (the Unship approach), let the user judge them in the running app, then keep the winner and **remove every losing variant and the picker code** before calling the work done. Do not use this for production A/B tests, analytics or feature flags, and skip it when hidden variants would duplicate IDs, fire analytics, or trap focus.

## Verification gates (all modes)

A UI is not done until:

- It has been **rendered and looked at**, ideally by a separate judge looking at the image rather than the code.
- **Horizontal overflow is zero** at about 390px and 1024px: `document.documentElement.scrollWidth - document.documentElement.clientWidth === 0`. Default header and toolbar rows to `flex-wrap: wrap`, add `body { overflow-x: clip }`, and re-measure whenever an item is added to a horizontal row.
- Text contrast passes WCAG 2.2 AA (`python scripts/design_audit.py contrast FG BG --strict`).
- Loading, empty, error and success states exist for every async surface.
- Motion respects `prefers-reduced-motion` and animates compositor properties only.
- 3D scenes were checked for tone mapping, color space, light intensity units and disposal (`python scripts/lighting_tools.py audit-three <dir>`).

See [accessibility-and-visual-qa.md](accessibility-and-visual-qa.md) for the full QA procedure.

## Boundaries

- **No generic AI defaults.** Avoid unrequested purple-blue SaaS gradients, rainbow glows, centered-hero-plus-three-cards layouts, cramped cards, emoji used as icons, placeholder names such as "John Doe" or "Acme", and copy clichés ("elevate", "seamless", "unleash", "next-gen").
- **Respect existing systems.** Never overwrite an existing `DESIGN.md`, Tailwind theme tokens or component primitives unless the user asked for a redesign. Extend them.
- **Check versions.** Do not write Tailwind 4 syntax into a Tailwind 3 project, or pre-r155 light intensities into a modern Three.js scene.
- **Verify dependencies** in `package.json` before importing any library; add new ones only intentionally.
- **Compositor-only motion.** Do not animate `width`, `height`, `top`, `left` or `margin` when `transform` and `opacity` can do the job.
- **Clean up.** Remove lookdev harnesses, scratch screenshot scripts and losing variants unless the user wants to keep them.
- **Paid services.** Image, video and audio APIs cost money. Confirm before calling them, and never print or log API keys.
- **Licensing.** Record the source and license of every font, image, model output and vendored shader.
