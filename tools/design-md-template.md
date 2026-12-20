# Design System: {{Project name}}

> Source of truth for visual decisions. Agents read this before writing UI and update it only when the user approves a change.
> Scaffold quickly with `python scripts/design_audit.py scaffold-design-md --name "{{Project name}}" --style "{{Aesthetic}}"`, then fill the sections below.

## Visual theme and atmosphere

- **Aesthetic direction:** {{e.g. editorial minimalist, warm monochrome, industrial telemetry}}
- **Mood words (3-5):** {{calm, precise, tactile}}
- **Density:** {{airy / balanced / dense}}; why: {{audience and task}}
- **Reference points:** {{products, print, or physical materials that capture the feel}}
- **Anti-goals:** {{what this must never look like, e.g. generic purple SaaS gradient, glassmorphism everywhere}}

## Color palette and roles

Every pair used for text must pass WCAG 2.2 AA (`python scripts/design_audit.py contrast FG BG --strict`).

| Token | Descriptive name | Light | Dark | Role |
|---|---|---|---|---|
| `--color-canvas` | {{Warm paper}} | `#faf9f5` | `#111214` | Page background |
| `--color-surface` | {{Clean sheet}} | `#ffffff` | `#181a1f` | Cards, sheets, popovers |
| `--color-text` | {{Ink}} | `#141413` | `#f4f4f2` | Body and headings |
| `--color-text-muted` | {{Graphite}} | `#5c5b57` | `#a1a1aa` | Metadata, secondary labels |
| `--color-accent` | {{Signal}} | `#2563eb` | `#60a5fa` | Primary action, focus ring, links |
| `--color-border` | {{Hairline}} | `#e5e3dc` | `#272a33` | Dividers and input borders |
| `--color-success` / `--color-warning` / `--color-danger` | | | | Status only, never decoration |

Rules: one accent; neutrals carry most of the interface; status colors are never the only signal (pair with icon or text).

## Typography

| Role | Family | Size / line-height | Weight | Tracking |
|---|---|---|---|---|
| Display | {{font}} | `clamp(2.25rem, 5vw, 4rem)` / 1.05 | 600 | -0.02em |
| Heading | {{font}} | 1.5rem / 1.2 | 600 | -0.01em |
| Body | {{font}} | 1rem / 1.6, max 68ch | 400 | 0 |
| Caption | {{font}} | 0.8125rem / 1.4 | 500 | 0.01em |
| Data | {{mono or tabular}} | inherit | 500 | `font-variant-numeric: tabular-nums` |

Pairing rationale: {{why these families fit the mood}}. Fallback stack: {{system fallbacks}}.

## Layout, spacing and shape

- **Spacing scale:** 4px base: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- **Grid:** {{12-col / 4-col mobile}}, max content width {{1200px}}, gutters {{24px}}.
- **Radius:** controls {{6px}}, cards {{12px}}, pills 9999px. Pick one family and keep it.
- **Elevation:** {{none / hairline borders / soft layered shadows}}; describe when each level is used.
- **Touch targets:** at least 44x44pt (iOS) / 48x48dp (Android); 24x24 CSS px minimum on web (WCAG 2.5.8).

## Components

Describe the shape, states and do/don't of each core component in plain language.

- **Buttons:** primary / secondary / ghost / destructive; hover, active, focus-visible, disabled, loading.
- **Inputs:** label always visible, helper and error text placement, focus ring.
- **Cards and lists:** padding, separators, selection state.
- **Navigation:** {{top bar / sidebar / tab bar}}, active state treatment.
- **Feedback:** toast, inline error, empty state, skeleton.

## Motion

- Animate only `transform` and `opacity` where possible.
- Durations: micro 120-180ms, standard 200-260ms, large/page 300-420ms.
- Easing: enter `cubic-bezier(0.22, 1, 0.36, 1)`, exit `cubic-bezier(0.4, 0, 1, 1)`.
- `prefers-reduced-motion: reduce` replaces movement with opacity or nothing.

## Imagery, iconography and illustration

- **Icon set:** {{one library}}, stroke {{1.5px}}, size grid {{16/20/24}}.
- **Photography / illustration style:** {{lighting, color treatment, cropping}}.
- **Generated imagery:** record model, prompt and license in the asset manifest.

## Accessibility contract

- Text contrast 4.5:1 (3:1 for large text and UI boundaries).
- Visible focus on every interactive element; logical tab order; no keyboard traps.
- Semantic landmarks, labelled controls, live regions for async feedback.
- Respect user font scaling up to 200% without loss of content.

## Change log

| Date | Change | Reason | Approved by |
|---|---|---|---|
| {{YYYY-MM-DD}} | Initial system | {{project kickoff}} | {{name}} |
