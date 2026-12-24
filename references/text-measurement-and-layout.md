# Text Measurement and Layout

Use when an interface must know how tall or wide text will be before it is painted: virtualized feeds, masonry, chat bubbles, text on canvas or around shapes, overflow checks for translations.

## Choose the simplest tool

| Need | Use |
|---|---|
| Text that wraps in a normal page | CSS. No measurement |
| Balanced headlines, no orphans | `text-wrap: balance` or `pretty` |
| A box as wide as its text | `width: fit-content` with a `max-width` |
| Equal heights in a row | Grid or flex stretch |
| A few elements measured once | `getBoundingClientRect`, with reads grouped before writes |
| Hundreds of heights, remeasured on resize | A text layout library such as [Pretext](https://github.com/chenglou/pretext) |
| Lines placed by hand on canvas, SVG or WebGL | The same library's line APIs |

Reading `offsetHeight` after changing styles forces the browser to lay the page out again. In a loop over many items that is what makes scrolling and resizing stutter.

## Pretext in short

It separates slow measurement from cheap arithmetic. `prepare()` segments and measures the text once. `layout()` computes height and line count for any width without touching the DOM.

```ts
import { prepare, layout } from '@chenglou/pretext'

const handles = messages.map(m => prepare(m.text, '16px Inter'))    // once per text and font
const heightsFor = (width: number) =>
  handles.map(h => layout(h, width, 24).height)                      // on every resize
```

| Task | API |
|---|---|
| Height for a virtual list or masonry | `prepare`, `layout` |
| Tightest bubble that keeps the line count | `measureLineStats` or `walkLineRanges`, searching for the smallest width |
| Draw lines on canvas or SVG | `prepareWithSegments`, `layoutWithLines` |
| Flow around an image, with a different width per line | `prepareWithSegments`, `layoutNextLine` |

## Rules that keep the numbers right

- Font string, line height, letter spacing and width must match the CSS exactly. Keep them in one token used by both.
- Set `overflow-wrap: break-word` on the painted text; the library assumes it.
- Name a real font. `system-ui` gives wrong results on macOS.
- Load the web font for that text first (`await document.fonts.load('16px Inter', text)`), then prepare.
- Set `lang` on `<html>`. If it changes, prepare again.
- Prepare again only when the text, font or options change, never on resize.
- It needs a canvas. In Node or a DOM emulator you must supply your own measuring, and the result is then an estimate.

## Accessibility

- Keep real, selectable text in the DOM. For text drawn on canvas, provide an equivalent that assistive technology can read.
- Heights must follow the user's text size and zoom. Test at 200 percent and with increased text spacing.
- Text flowing around moving shapes is hard to read. Stop the motion when reduced motion is requested.

## Translation overflow check

Run every string of each fixed-width component through `layout()` in all languages and fail the build when a label needs more lines than allowed. Run it in a real browser, so that fonts match. Fix the component first; shortening translations is the last resort.

## Boundaries

- Do not add a library to replace what CSS already does.
- The API is young. Check the installed version's README, including its list of unsupported CSS.

## Done when

Computed heights match painted elements in every supported browser and script; a resize causes no forced layout in the performance trace; zoom and text spacing still work.
