# UX Architecture and Heuristics

Flows before screens, hierarchy before decoration, and structured usability audits. Distilled from ux-flow, ux-audit, ui-ux-designer, uxui-principles, information-hierarchy, web-design-guidelines, ui-skills and the ui-ux-pro-max rule set.

## Rule priorities

When rules conflict, resolve them in this order (from the ui-ux-pro-max rule set):

| Priority | Category | Impact | Search domain |
|---|---|---|---|
| 1 | Accessibility | Critical | `ux` |
| 2 | Touch and interaction | Critical | `ux` |
| 3 | Performance | High | `ux`, `react` |
| 4 | Layout and responsive | High | `ux`, `web` |
| 5 | Typography and color | Medium | `typography`, `color` |
| 6 | Animation | Medium | `ux` |
| 7 | Style selection | Medium | `style`, `product` |
| 8 | Charts and data | Low | `chart` |

Look up the detailed rule, its do/don't and code examples with `python scripts/design_data_search.py "<issue>" --domain ux` (or `web`, `react`, or `--stack <framework>`).

Quick rules: 4.5:1 text contrast; visible focus rings; alt text on meaningful images; `aria-label` on icon-only buttons; tab order follows visual order; labels bound to inputs; 44x44px touch targets; click/tap for primary actions (never hover-only); disable buttons during async work; errors next to the problem; `cursor: pointer` on clickables; WebP/AVIF with `srcset` and lazy loading; reserve space for async content; viewport meta `width=device-width, initial-scale=1`; 16px minimum body on mobile; no horizontal scroll; a defined z-index scale (10, 20, 30, 50); body line-height 1.5-1.75; 65-75 characters per line; 150-300ms micro-interactions.

## Information architecture

- **Progressive disclosure:** show complexity only when needed.
- **Miller's law:** chunk content into small groups.
- **Hick's law:** fewer choices per screen means faster decisions.
- **Navigation models:** hub-and-spoke for dashboards and detail views; linear for onboarding, forms and checkout; tabs for 3-5 top-level areas; sidebar for 6+ areas on desktop.
- Key features within about three taps from home. Every non-root screen has a back path. Every flow has a clear entry and a clear success or exit.
- One screen answers one primary question.
- Keep escape hatches visible for risky or destructive steps.

### Flow deliverable

1. ASCII (or Mermaid) flow diagram with entry, decision points and exits.
2. Screen inventory: each screen's purpose and primary action.
3. Edge cases: loading, empty, error, permission denied, offline, partial data, with recovery paths.
4. Page scaffolds and reusable patterns to implement next.

Define state transitions before drawing detailed layouts.

## Information hierarchy (lead with the answer)

- The first thing a reader sees should carry the answer: a section's first sentence is its conclusion; a slide title is its takeaway ("Cache misses double p99", not "Performance"); a UI label carries its full meaning alone.
- Depth (reasoning, evidence, edge cases) sits behind the answer; sources go last.
- **Pick the form that fits:** prose for explanation, a table for enumerable facts, a chart for trends, a mockup for layouts, an example to ground an abstract claim. For pipelines, dependency graphs and state machines put a small diagram early: takeaway, then diagram, then prose.
- **Match the medium:** media that cannot hide content (chat, email, plain documents) need tight ordering and links for depth; media that can hide (HTML, apps) can fold depth into `<details>`, tabs or drill-downs.

## Nielsen heuristics audit (plus mobile checks)

Review the target against:

1. Visibility of system status
2. Match between system and the real world (user language)
3. User control and freedom (undo, cancel, back)
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose and recover from errors
10. Help, onboarding and empty-state guidance

Mobile additions: one-handed reachability, thumb-zone placement of primary actions, input burden (keyboard types, autofill), touch ergonomics, interruption recovery.

**Output:** a prioritized issue list; the heuristic violated; why it matters to real users; a concrete remediation. Separate flow blockers from polish. Judge from the user's point of view, not the implementer's.

## Research-backed principle checks

Use these lenses (from the uxuiprinciples collection) when evaluating:

- **Evaluator:** does the screen follow established principles for decisions, feedback, errors, consistency and cognitive load?
- **Interface smells:** dead ends, mystery-meat navigation, modal overload, ambiguous icons, inconsistent terminology, hidden primary action, destructive action next to primary, form fields without visible labels.
- **AI interface review:** disclose AI involvement, show confidence and sources, let users edit or reject outputs, explain limitations, keep a human in control of consequential actions, avoid anthropomorphic over-promising.
- **Flow checker:** each decision point has enough information; each error has a recovery path; each action has feedback.
- **Before coding:** state the user goal, the primary action, the states, and the accessibility needs for the screen.

## Web Interface Guidelines review

For a strict code-level review, fetch the current Vercel Web Interface Guidelines (`https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`), read the target files, and report findings tersely as `path:line - rule - fix`. Typical rules: keyboard support for every interaction, visible focus, hit targets, no layout shift, `prefers-reduced-motion`, semantic HTML before ARIA, correct input types and `autocomplete`, URL reflects state, loading states that do not flash, numbers with tabular figures, curly quotes and proper ellipsis in copy.

## UI designer capabilities checklist

When acting as the UI/UX designer: plan research (interviews, usability tests, card sorting) when unknowns are about users; build personas only from evidence; map journeys; design with atomic, token-based systems; prototype with real content; prepare handoff with specs, states, tokens and redlines; and validate with usability tests or analytics after release.
