# Motion and Micro-interactions

Purposeful, performant motion for web and app UI. Distilled from fixing-motion-performance, vercel-react-view-transitions, scroll-experience, animejs-animation, design-spells, magic-animator, baseline-ui and the motion parts of high-end-visual-design and antigravity-design-expert. Game-specific feedback is in [game-ui-and-game-feel.md](game-ui-and-game-feel.md).

## When to animate

Every animation must communicate something: a spatial relationship, continuity, a state change, or feedback. If you cannot say what it communicates, do not add it. In restrained briefs (dashboards, regulated products, low-end devices) add no animation unless asked.

### Timing and easing

| Use | Duration | Easing |
|---|---|---|
| Interaction feedback (press, hover, toggle) | 100-200ms (never above 200ms) | `ease-out` |
| Small element enter/exit | 150-250ms | enter `cubic-bezier(0.22, 1, 0.36, 1)`, exit `cubic-bezier(0.4, 0, 1, 1)` |
| Panels, sheets, page transitions | 250-400ms | ease-out or a gentle spring |
| Cinematic marketing reveals | 600-1200ms | expressive curves, staggered |

- Stagger lists and grids by 30-100ms per item, with a cap on total time.
- Exit faster than enter.
- Springs feel physical for drag and direct manipulation; keep bounce subtle in product UI.
- Avoid default `linear` for UI motion (fine for progress and continuous rotation).

### Reduced motion

`@media (prefers-reduced-motion: reduce)`: remove parallax, large movement, auto-playing loops and scroll-jacking; replace movement with opacity changes or nothing. In JS, read `matchMedia('(prefers-reduced-motion: reduce)')` or the library's helper (`useReducedMotion` in Motion, `gsap.matchMedia()`).

## Performance rules (by priority)

Rendering cost: **composite** (transform, opacity) < **paint** (color, borders, gradients, masks, images, filters) < **layout** (size, position, flow, grid, flex).

1. **Never:** interleave layout reads and writes in one frame; animate layout continuously on large surfaces; drive animation from `scrollTop`/`scrollY`/scroll events; run `requestAnimationFrame` loops without a stop condition; mix several animation systems that each measure or mutate layout.
2. **Choose the mechanism:** default to `transform` and `opacity`; JS animation only when interaction requires it; paint or layout animation only on small, isolated elements; one-shot effects are more tolerable than continuous ones.
3. **Measurement:** measure once, then animate with transforms (FLIP); batch reads before writes; never read layout repeatedly during an animation.
4. **Scroll:** prefer CSS scroll-driven animations (`animation-timeline: scroll()` / `view()`) where supported; use `IntersectionObserver` for visibility and pausing; pause off-screen animations; scroll-linked motion must not trigger layout or paint on large surfaces.
5. **Paint:** no paint-heavy animation on large containers; do not animate CSS variables that feed transform/opacity/position or inherited variables; scope animated variables locally.
6. **Layers:** layer promotion is not guaranteed; use `will-change` briefly and surgically (add before, remove after); avoid many or large promoted layers; verify with DevTools (Layers, Performance, Rendering > Paint flashing).
7. **Blur and filters:** at most about 8px, short one-time effects only, never continuous or on large surfaces; prefer opacity and translate.
8. **View transitions:** for navigation-level changes, not interaction-heavy UI or anything that must be interruptible.
9. **Tool boundaries:** do not migrate animation libraries unless asked; apply these rules inside the existing system; never mix APIs within one component.

Review output format: violation (quoted line), why it matters (one sentence), concrete fix. `python scripts/design_audit.py a11y-scan <dir>` flags `transition: all`, transitions on layout properties and missing reduced-motion handling.

## Library choice

| Library | Best for |
|---|---|
| CSS transitions/animations, scroll-driven animations | Simple states, native scroll effects, zero JS |
| Motion (`motion/react`, formerly Framer Motion) | React state, layout animations, gestures, exit animations |
| GSAP + ScrollTrigger | Complex timelines, pinning, scrubbing, cross-framework |
| Anime.js | Lightweight timelines, SVG path drawing and morphing, staggers |
| Lenis | Smooth scrolling only (respect reduced motion and native scroll behaviour) |
| Lottie | Designer-authored vector animations (logos, icons, loaders) exported from After Effects or AI tools |
| React View Transitions | Route and shared-element transitions in React/Next.js |

Check `package.json` and reuse what the project has.

## React View Transitions

Declare **what** animates with `<ViewTransition>` and trigger **when** with `startTransition`, `useDeferredValue` or Suspense. Implement every pattern that fits, in this order:

| Priority | Pattern | Communicates |
|---|---|---|
| 1 | Shared element (`name` prop) | Same thing, going deeper |
| 2 | Suspense reveal | Data loaded |
| 3 | List identity (per-item `key`) | Same items, new arrangement |
| 4 | State change (`enter` / `exit`) | Something appeared or disappeared |
| 5 | Route change (layout level) | Going to a new place |

- Hierarchical navigation (list to detail): direction-typed `nav-forward` / `nav-back` slides. Lateral navigation (tabs): plain fade or `default="none"`. Background revalidation: `default="none"`.
- Directional slides only for hierarchy and ordered sequences (prev/next, carousels, pagination).
- Next.js App Router already bundles the React canary that includes `ViewTransition`; do not install `react@canary` there. Elsewhere it needs `react@canary` and `react-dom@canary`. Browser support starts at Chromium 111; other browsers simply skip the animation.
- Style with `::view-transition-old(name)` / `::view-transition-new(name)` and respect reduced motion.

## Scroll experiences

- Treat scroll as narrative: story beats, sticky sections, progress indicators, scroll snapping where content is discrete.
- Parallax layer speeds: background 0.2x, midground 0.5x, foreground and readable content 1.0x, floating accents 1.2x. Keep text at 1.0x.
- Text reveals: fade-up on enter, word or line masks, typewriter only for short phrases.
- Do not hijack scroll speed or direction; keep native scrolling, keyboard and screen reader navigation working; provide a reduced-motion version with the same content.
- Test on mobile and low-end devices; pinning and scrubbing are expensive.

## Timelines and SVG (Anime.js, GSAP)

- Sequence with timelines using relative offsets (`'-=200'`) rather than chained timeouts.
- Stagger (`anime.stagger()`, GSAP `stagger`) for organic rhythm; use grid staggers from the interaction point.
- SVG line drawing via `strokeDashoffset`; shape morphing needs matching point counts.
- Kill or revert timelines on unmount (`gsap.context().revert()`, `anime.remove`).

## Micro-interactions and delight

- Target "boring" moments: submit buttons, loaders, toggles, copy-to-clipboard, empty states, scroll indicators.
- Patterns: magnetic hover on primary CTAs, tactile press (scale 0.97-0.98), checkmark draw on success, skeleton shimmer, number tickers for changing values, cursor-following highlights, playful empty-state illustrations.
- Delight must not block the task; a janky "spell" is worse than none. Keep it at 60fps and off for reduced motion.
- Brand and logo motion: export Lottie JSON for web and app (crisp and small), GIF or MP4 for social.

## Motion spec deliverable

For each animated element: trigger, property, from/to values, duration, easing, delay/stagger, reduced-motion fallback, and the library or CSS used. Put shared tokens (durations, easings) in `DESIGN.md` and CSS variables.
