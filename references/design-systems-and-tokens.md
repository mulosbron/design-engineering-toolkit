# Design Systems and Tokens

Token architecture, Tailwind v3/v4 setup, component conventions and code-level UI baselines. Distilled from core-components, baseline-ui, tailwind-design-system, tailwind-patterns, design-md and the StyleSeed set (ui-setup, ui-tokens, ui-component, ui-pattern, ui-page, ui-review).

## Token layers

| Layer | Example | Rule |
|---|---|---|
| **Primitive** | `--blue-600: #2563eb`, `--space-4: 16px` | Raw scale; components never use these directly. |
| **Semantic** | `--color-accent`, `--color-text-muted`, `--surface-card`, `--shadow-card` | Named by intent; light and dark values defined here. |
| **Component** (optional) | `--button-primary-bg` | Only for components with real variation needs. |

Rules: never hard-code a value that has a token; prefer semantic names over descriptive ones (`accent` not `blue`); extend existing scales before adding tokens; every new color gets a dark value and a contrast check; keep JSON sources and CSS variables in sync and update the implementation, not just the manifest; after changing a token, search for components that hard-code the old value.

Inventory what a project actually uses with `python scripts/design_audit.py tokens <dir>` (CSS variables plus hard-coded hex values) before adding anything.

### Default scales

- **Spacing:** 4px base: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- **Type:** 12, 14, 16, 18, 20, 24, 30, 36, 48 (plus fluid display sizes).
- **Radius:** one family (e.g. 6 / 12 / 9999).
- **Z-index:** fixed scale such as base 0, dropdown 10, sticky 20, overlay 30, modal 40, toast 50. No arbitrary values.
- **Elevation:** 2-3 shadow tokens, soft and low-opacity, or hairline borders instead.

## DESIGN.md as source of truth

Keep a `DESIGN.md` at the project root (template: [`tools/design-md-template.md`](../tools/design-md-template.md); quick scaffold: `python scripts/design_audit.py scaffold-design-md --name <App> --style "<direction>"`). It records atmosphere, color roles with hex values and descriptive names, typography, layout and shape, component behaviour, motion, imagery and an accessibility contract, and it explains the why behind each decision. When synthesizing one from an existing product (including Google Stitch projects), extract the real values from screens and code, describe them in plain design language, and keep exact hex codes next to descriptive names.

## Tailwind CSS

### Version check first

Read `package.json`. Do not write v4 syntax into a v3 project or the reverse.

| v3 | v4 |
|---|---|
| `tailwind.config.js` theme | CSS-first `@theme { --color-brand: ...; }` |
| `@tailwind base; @tailwind components; @tailwind utilities;` | `@import "tailwindcss";` |
| `tailwindcss` PostCSS plugin | `@tailwindcss/postcss` or `@tailwindcss/vite` |
| `darkMode: 'class'` | `@custom-variant dark (&:where(.dark, .dark *));` |
| Plugins for container queries | Native `@container` with `@sm:`, `@md:` and named containers `@container/card` |

All v4 theme values are exposed as CSS variables (`var(--color-brand)`), which makes runtime theming simple.

### Patterns

- **Extend vs override:** extend to add values alongside defaults; override only when replacing a scale entirely; add semantic tokens for project concepts (primary, surface).
- **Viewport breakpoints** for page layout; **container queries** for reusable components that live in different widths.
- **Variants** with CVA (or a similar helper) only when a component genuinely has variants; merge classes with `cn()` (`clsx` + `tailwind-merge`).
- `@apply` still works but should be rare; prefer components.
- Dark mode through semantic tokens, not manual `dark:` color overrides on every element.

## Component conventions

- Use the project's primitives before raw platform elements (Box/Stack/Text/Button/Input/Card in a component library; `components/ui/` for primitives, `components/patterns/` for composed sections).
- Function components with native prop typing (`React.ComponentProps<"button">`), `className` passthrough, `data-slot` for identification, `cn()` for merging.
- Button variants: solid (primary), outline (secondary), ghost (tertiary), link (inline), destructive.
- Patterns (card section, two-column grid, horizontal scroller, list section, form section, stat grid, data table, detail card, chart card, filter bar, action sheet) take data through props and do not assume a single page.
- Pages orchestrate existing primitives and patterns; they rarely define new styling.

### Mobile-first page recipe (StyleSeed)

1. Inspect the page shell, top bar, bottom navigation and sibling pages.
2. Define the page name, the one question it answers and its top one or two actions.
3. Order by an information pyramid: summary/hero, key metrics or actions, detail cards, lists and history.
4. Layout: content width about `max-w-[430px]` on mobile shells, `px-6`, section rhythm `gap-6`, extra bottom padding when a bottom nav exists, semantic card surfaces with light shadows.
5. Handle safe-area insets, keyboard overlap and long content.

### Project setup wizard

When bootstrapping a design system with the user, ask **one question at a time**: app type (SaaS dashboard, e-commerce, fintech, social/content, productivity/internal), brand color (offer safe defaults plus custom hex; derive a lighter accessible dark-mode variant), an optional reference product to borrow density and tone from (never its assets or trademarks), typography (keep default or swap), then scaffold the first screen.

## Baseline UI rules (code review)

Apply when reviewing Tailwind/React code; report violations with the exact line, why it matters, and a fix.

- **Stack:** Tailwind defaults unless custom values exist; `motion/react` for JS animation; `cn()` for class logic.
- **Components:** accessible primitives (Base UI, React Aria, Radix) for anything with keyboard or focus behaviour; use the project's primitives first; never mix primitive systems in one interaction surface; `aria-label` on icon-only buttons; never hand-roll focus or keyboard behaviour.
- **Interaction:** `AlertDialog` for destructive or irreversible actions; structural skeletons for loading; `h-dvh` instead of `h-screen`; respect `safe-area-inset` on fixed elements; errors next to the action; never block paste.
- **Animation:** none unless requested; compositor properties only; no layout-property animation; `ease-out` on entrance; at most 200ms for interaction feedback; pause off-screen loops; respect reduced motion.
- **Typography:** `text-balance` for headings, `text-pretty` for paragraphs, `tabular-nums` for data, `truncate` or `line-clamp` in dense UI.
- **Layout:** fixed z-index scale; `size-*` for squares.
- **Performance:** never animate large `blur()` or `backdrop-filter`; `will-change` only during an active animation; no `useEffect` for what render logic can express.
- **Design:** no gradients unless requested (never purple or multicolor by default); no glow as the primary affordance; default shadow scale; one accent per view; empty states with one clear next action.

## UI review output

Verdict (Pass / Needs improvement / Fail), prioritized issues with `file:line`, a concrete fix per issue, and open questions. Check: tokens (no stray hex, shadows, radii or spacing), component conventions, accessibility (targets, focus, labels, contrast, reduced motion), mobile UX (no overflow, safe areas, readable sizes, thumb-friendly spacing, sticky elements not covering content) and typography rhythm. Use the [audit finding schema](../tools/design-audit-finding.schema.json) in Mode B.
