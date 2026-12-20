# Accessibility and Visual QA

How to prove that a UI is accessible, balanced and visually correct. Distilled from ui-a11y, screen-reader-testing, ui-visual-validator, deterministic-design, screenshots and baseline-ui.

## Default stance

- The change is **not done until visual evidence proves it.** Judge from rendered output, not from the code that should have produced it.
- Prefer **measurement over taste:** contrast ratios, overflow width, target sizes, centroid balance.
- Use a **separate judge** for critique: a fresh agent or model looking at the screenshot, not the author grading its own code.
- Fix semantics before adding ARIA; prefer small, verified fixes over speculative changes.

## Accessibility audit (WCAG 2.2 AA)

### Perceivable
- Text contrast 4.5:1 (3:1 for large text); non-text contrast 3:1 for control boundaries, focus indicators and meaningful graphics.
- Alt text on meaningful images, empty `alt=""` on decorative ones; labels for meaningful icons.
- Information never conveyed by color alone.
- Content reflows at 320 CSS px and survives 200% text zoom.

### Operable
- Every interactive control reachable and usable by keyboard; logical tab order; no keyboard traps.
- Visible focus indicator (`:focus-visible`, at least 2px, 3:1 contrast) that is not hidden by sticky headers (2.4.11).
- Target size at least 24x24 CSS px (2.5.8), with 44x44 recommended for touch; treat failures as real defects.
- Alternatives for drag gestures (2.5.7) and for path-based gestures.
- Non-essential motion disabled under `prefers-reduced-motion`; no flashing above three times per second.

### Understandable
- Visible labels or `aria-label` on inputs; error text programmatically tied to its field (`aria-describedby`, `aria-invalid`).
- Clear error wording and suggestions; `lang` set on `<html>`.
- Consistent help location; no redundant re-entry of information (3.3.7); accessible authentication without cognitive tests (3.3.8).

### Robust
- Semantic HTML first (`button`, `a`, `nav`, `main`, headings in order); ARIA only where semantics are insufficient.
- No fake buttons or links without role, keyboard handling and focusability.
- Name, role, value exposed for custom widgets; status messages announced with live regions.

**Output:** issues grouped by severity, safe autofixes applied, items that need product judgment, and a short risk summary.

## Screen reader testing

| Platform | Reader | Browser |
|---|---|---|
| Windows | NVDA (free), JAWS | Firefox / Chrome |
| macOS / iOS | VoiceOver | Safari |
| Android | TalkBack | Chrome |

Test script for each key flow:

1. Navigate by landmarks and headings; check the page title and heading outline.
2. Tab through all controls; confirm each announces name, role and state (expanded, selected, checked, pressed).
3. Fill and submit forms with errors; confirm errors are announced and focus moves sensibly.
4. Trigger async updates (toasts, search results, loading); confirm `aria-live="polite"` / `role="status"` or `role="alert"` announcements.
5. Open and close dialogs, menus and sheets; confirm focus moves in, is trapped while open, and returns to the trigger.
6. Check tables (headers associated), images (alt), and icon buttons (labels).

Automated checks (axe-core, Lighthouse, `eslint-plugin-jsx-a11y`) catch roughly a third of issues; they never replace this manual pass.

## Static checks in this toolkit

```bash
python scripts/design_audit.py contrast "#5c5b57" "#faf9f5" --strict   # ratio + nearest passing color
python scripts/design_audit.py a11y-scan src --strict                  # missing alt, unlabeled controls, div onclick, outline removal, non-compositor animation
python scripts/design_audit.py tokens src                              # hard-coded colors that bypass tokens
python scripts/mobile_audit.py <react-native-or-flutter-dir> [--json]  # touch targets, list performance, navigation, haptics
```

Treat script output as leads to verify, not final verdicts.

## Deterministic layout audit

A model cannot trust its own eye on layout, so render and measure:

- **Horizontal overflow:** `document.documentElement.scrollWidth - document.documentElement.clientWidth` must be `0` at about 390px and 1024px, re-measured after every change to a horizontal row.
- **Grid and spacing:** elements align to an explicit grid and the 4/8-point spacing scale; measure gaps from bounding boxes.
- **Balance:** compute the visual centroid (weighted by element area and darkness) and compare it with the optical center (slightly above geometric center); large offsets mean a lopsided composition.
- **Pixel oracle:** compare a screenshot against a reference or a previous version; annotate offending boxes on the image.
- **Usability pass:** a separate judge scores the rendered screen against Nielsen's 10 heuristics and returns a prioritized fix list.

Playwright snippet for the overflow and target-size gates:

```js
for (const width of [390, 1024]) {
  await page.setViewportSize({ width, height: 900 });
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const smallTargets = await page.$$eval('a,button,[role=button],input,select,textarea', els =>
    els.filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.width < 24 || r.height < 24); }).length);
  console.log({ width, overflow, smallTargets });
}
```

## Visual validation and regression

- Capture each changed screen at mobile, tablet and desktop, in light and dark mode, and in loading, empty, error and success states.
- Compare against the goal or a baseline; describe the visual evidence for every claim.
- Check text scaling, focus visibility, hover and pressed states, and animation end states.
- Regression tools: Playwright `toHaveScreenshot`, Storybook with Chromatic, Percy, Applitools, BackstopJS, jest-image-snapshot. Pin fonts and disable animations for stable baselines.

## Marketing and documentation screenshots

1. Find the app URL (common dev ports: 3000 Next/CRA/Rails, 5173 Vite, 4000 Phoenix, 8080 Vue CLI) or ask.
2. Ask how many shots, the purpose (launch page, social, landing page, docs) and whether login is needed; the user types any credentials themselves or provides a test account.
3. Read the README, changelog and routes to find the screens worth showing.
4. Capture with Playwright at `deviceScaleFactor: 2` (true HiDPI), consistent viewport (e.g. 1440x900), seeded realistic data, hidden dev overlays and cookie banners, and animations settled.
5. Name files descriptively and list what each shows.

## QA sign-off checklist

- [ ] Rendered and reviewed at 390px, 768px and 1024px+ (and the target devices).
- [ ] Zero horizontal overflow.
- [ ] Contrast and focus visibility pass.
- [ ] Keyboard and screen reader pass on the main flows.
- [ ] All async states present.
- [ ] Reduced motion respected; no layout-property animation.
- [ ] Light and dark themes both checked.
- [ ] Findings recorded with evidence in the [audit finding schema](../tools/design-audit-finding.schema.json).
