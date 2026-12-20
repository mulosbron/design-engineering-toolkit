# Color, Typography and Iconography

Practical rules for palettes, type pairings, icon systems and favicons. Distilled from theme-factory, premium-typography-kit, iconsax-library, favicon, brand-guidelines and the ui-ux-pro-max color/typography datasets.

## Data and presets in this toolkit

| Need | Source |
|---|---|
| Ten ready-made themes (4 colors + heading/body fonts each) for decks, docs and artifacts | `tools/themes.json` |
| Palette by product type (primary, secondary, CTA, background, text, border hex) | `python scripts/design_data_search.py "<product type>" --domain color` |
| Font pairings with Google Fonts URL, CSS import and Tailwind config | `python scripts/design_data_search.py "<mood>" --domain typography` |
| Icon suggestions with library and import code | `python scripts/design_data_search.py "<concept>" --domain icons` |
| Contrast check with nearest passing color | `python scripts/design_audit.py contrast FG BG --strict` |
| Inventory of CSS variables vs hard-coded hex values | `python scripts/design_audit.py tokens <dir>` |

### Using `themes.json`

1. Show the user the theme names and one-line descriptions (or render swatches) and let them choose; do not apply a theme silently.
2. Map its four colors to roles: background, surface/highlight, primary accent, text or secondary accent. Check every text pair for contrast and adjust lightness, not hue, when a pair fails.
3. Apply heading and body fonts with system fallbacks.
4. If no theme fits, create a custom one in the same shape (name, description, four role-tagged colors, heading/body fonts, best-for) and show it before applying.

## Building a palette

- **Start from neutrals.** 70-90% of the interface is canvas, surface, text and border. Pick a temperature (warm or cool gray) and keep it everywhere.
- **One accent** for primary action, links and focus. A second accent only with a clear job (data series, category).
- **Status colors** (success, warning, danger, info) are reserved for status and always paired with an icon or text.
- **Avoid pure black and pure white** for large areas: use off-black (`#0a0a0a`-`#141413`) and warm or cool off-white (`#faf9f5`).
- **Saturation discipline:** lower saturation for large surfaces, full saturation only for small, important marks.
- **Dark mode is its own palette,** not an inversion: raise surface lightness for elevation, desaturate accents slightly, keep text at about 87% (primary) and 60% (secondary) luminance.
- **Contrast targets:** 4.5:1 body text, 3:1 large text (24px+ or 18.66px+ bold) and UI component boundaries, 7:1 for AAA.
- **Color vision:** never encode meaning by hue alone; check palettes in protanopia/deuteranopia simulation for charts and status.
- **Culture:** color associations vary by market (white, red, green differ across regions); confirm for the audience.

## Typography

### Scale and rhythm

- Choose a modular scale (1.2 for dense apps, 1.25-1.333 for marketing). Fluid display sizes with `clamp()`.
- Body 16px minimum on web (17pt iOS default body, 14-16sp Android), line-height 1.5-1.7, measure 45-75ch (aim for 65).
- Headings: tighter leading (1.05-1.25) and negative tracking at large sizes (-0.01 to -0.03em); small caps and labels get slight positive tracking.
- Use 3-4 weights (400, 500, 600, 700) for hierarchy, not only regular and bold.
- `font-variant-numeric: tabular-nums` for tables, prices, timers and dashboards.
- `text-wrap: balance` for headings, `text-wrap: pretty` for paragraphs to avoid orphans.
- Respect user scaling: rem units on web, Dynamic Type on iOS, sp on Android.

### Pairing principles

- **Contrast, not conflict:** pair an expressive display face with a quiet text face (serif + grotesk, wide display + neutral neo-grotesk). Two families are usually enough; a mono can be the third for data or code.
- **When the display face is very dynamic** (variable widths, extended or condensed), make the body invisible and platform-native (SF Pro, system UI).
- **Useful body faces** with more character than the defaults: Geist Sans, Satoshi, Switzer, General Sans, Plus Jakarta Sans, Outfit, Space Grotesk, Instrument Sans, Work Sans, IBM Plex Sans.
- **Editorial serifs** for headings and quotes: Instrument Serif, Fraunces, Newsreader, Lora, Libre Baskerville, Young Serif, Gloock, Crimson Pro.
- **Mono:** JetBrains Mono, Geist Mono, IBM Plex Mono, DM Mono, Red Hat Mono.
- **Licensing:** confirm the license (OFL, commercial, Envato or Fontshare terms) before shipping a font; self-host with `font-display: swap` and subset where possible.
- Defaults such as Inter or Roboto are acceptable when the product already uses them or the brief is a neutral utility; they are a poor choice when the user asks for a distinctive art direction.

## Iconography

- **One icon family per product,** one style (linear, bold, bulk or two-tone) and one stroke weight (1.5px is a good default at 24px).
- Grid sizes 16/20/24/32; align to whole pixels for crisp rendering on low-DPI screens.
- Good families: Phosphor, Iconsax, Remix Icon, Tabler, Lucide, Heroicons, SF Symbols (Apple platforms only), Material Symbols (Android).
- Icons next to text inherit `currentColor` and are optically centered with the cap height.
- Every icon-only button needs an accessible name (`aria-label`) and a 44x44pt / 48x48dp hit area.
- Do not use emoji as interface icons.

## Favicons and app icons

1. Validate the source (PNG, JPG, WEBP, GIF or SVG; square, at least 512px; SVG preferred).
2. Find the static folder: reuse the folder of existing favicon files if present; otherwise Next.js, Vite, Astro, CRA, Vue CLI and Rails use `public/`; Gatsby, SvelteKit and Hugo use `static/`; Angular `src/assets/`; static sites the folder of `index.html`. Ask when unsure.
3. Generate: `favicon.ico` (16, 32, 48), `favicon-96x96.png`, `apple-touch-icon.png` (180x180, no transparency), `web-app-manifest-192x192.png` and `-512x512.png` (include a maskable variant with a safe zone), and `favicon.svg` when the source is SVG (it can carry a `prefers-color-scheme` media query).
4. Write or update `site.webmanifest` (name, short_name, icons, theme_color, background_color, display).
5. Add link tags in the framework's head: `<link rel="icon" href="/favicon.ico" sizes="48x48">`, `<link rel="icon" type="image/svg+xml" href="/favicon.svg">`, `<link rel="apple-touch-icon" href="/apple-touch-icon.png">`, `<link rel="manifest" href="/site.webmanifest">`.
6. ImageMagick 7 (`magick`) or Pillow can produce the sizes; check the tool is installed before relying on it.

For native platform icons follow Apple HIG app icon rules ([apple-hig-foundations-and-patterns.md](apple-hig-foundations-and-patterns.md)) and Android adaptive icons (108dp canvas, 72dp safe zone).

## Applying an existing brand guide

When the user supplies a brand guide: extract main colors, accents, heading/body fonts and their fallbacks; apply headings and body consistently; cycle accents only for non-text shapes; check contrast of every text pair against the actual background; and keep the guide as the source of truth rather than "improving" it. Do not imitate another organization's brand unless the user owns or is authorized to use it.
