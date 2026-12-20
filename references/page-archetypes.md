# Page Archetypes

Patterns for the page types this toolkit builds most often: landing pages, KPI dashboards, portfolios and self-contained HTML artifacts. Distilled from landing-page-generator (including its conversion-pattern references), landing-page-builder, kpi-dashboard-design, interactive-portfolio and structured-artifact.

## Landing pages

### Inputs

Product name, tagline, audience, main pain point, key benefit, offer and pricing, CTA destination URL, design style, copy framework, and real social proof. Never fabricate testimonials, logos, metrics or quotes; use only what the user supplies and mark placeholders clearly.

### Copy frameworks

| Framework | Structure | Fits |
|---|---|---|
| **PAS** | Problem, agitation, solution | Authoritative or professional voice, painful problems |
| **AIDA** | Attention, interest, desire, action | Formal or enterprise voice, cinematic marketing pages |
| **BAB** | Before, after, bridge | Casual or friendly voice, transformation stories |

Write headline and body copy in the chosen framework before generating components.

### Section order (default)

Navigation, hero (outcome headline, one-sentence subheadline, primary CTA, trust indicator), logo bar (5-7 logos, "Trusted by"), problem, solution and features, how it works, testimonials with measurable outcomes, pricing (2-4 tiers, recommended plan highlighted, monthly/annual toggle), FAQ (with FAQ schema markup), final CTA, footer.

### Hero patterns

| Pattern | Best for | Notes |
|---|---|---|
| Left copy + right product screenshot (60/40) | SaaS with a strong UI | F-pattern reading; product image is proof |
| Centered copy over full-width background | Brand-driven and consumer apps | Check contrast of text over imagery |
| Video hero (60-90s) | Complex products | Always provide a poster; avoid autoplay with sound |
| Interactive demo | Developer and data tools | Focus on one "aha" workflow |

### Conversion rules

- One primary CTA repeated (hero, mid-page, end); every CTA goes to the same destination URL unless the user specifies otherwise.
- Specific CTA verbs ("Start free trial", "Book a demo").
- Social proof right after the hero and near pricing.
- Reduce form fields to the minimum; show reassurance next to the CTA only when true.
- Performance targets: LCP under 2.5s (aim for 1s), CLS under 0.1, INP under 200ms. Optimize hero media first.
- SEO basics: one `h1`, descriptive title and meta description, Open Graph tags, semantic sections, alt text.

### Tools

- Data-driven pattern lookup: `python scripts/design_data_search.py "<product>" --domain landing` and `--domain product`.
- Generate a page from a JSON config: `python scripts/landing_page_scaffolder.py config.json --format html|tsx|json --output <file>`. Top-level config keys: `title`, `meta_description`, `brand`, `design_style` (`dark-saas`, `clean-minimal`, `bold-startup`, `enterprise`), `theme`, `nav_links`, `nav_cta`, `hero` (`headline`, `subheadline`, `primary_cta`, `secondary_cta`), `features` (`title`, `subtitle`, `items`), `testimonials`, `pricing`, `cta`, `footer_text`.
- Single-file HTML starting point with no build step: [`tools/landing-page-template.html`](../tools/landing-page-template.html). It works when dropped into Claude Artifacts, Netlify drag-and-drop, a WordPress Custom HTML block or GoHighLevel. After the first render, iterate from screenshots and specific tweak requests.

## KPI dashboards

| Level | Focus | Update | Audience |
|---|---|---|---|
| Strategic | Long-term goals | Monthly or quarterly | Executives |
| Tactical | Department goals | Weekly or monthly | Managers |
| Operational | Day-to-day | Real-time or daily | Teams |

- KPIs are SMART: specific, measurable, achievable, relevant, time-bound.
- Hierarchy: 5-7 headline KPIs at the top (value, delta vs previous period, target, sparkline), then trend charts, then breakdowns and tables with drill-down.
- Every number has context: comparison period, target, trend direction, unit and time window.
- Consistent semantic colors (good, bad, neutral) that never rely on hue alone; no 3D charts; no vanity metrics; white space between groups.
- Layout patterns: executive summary (KPI cards + 2 trend charts + top-N table), SaaS metrics (MRR, churn, activation, NRR, CAC payback), real-time operations (status tiles, alert list, live charts with clear last-updated time).
- Match refresh frequency to the metric; show stale-data warnings.
- Chart choice and library: see [data-visualization-and-diagrams.md](data-visualization-and-diagrams.md) and `python scripts/design_data_search.py "<data type>" --domain chart`.

## Portfolios

**30-second test:** visitors know who you are, what you do, your best work and how to contact you.

| Section | Priority |
|---|---|
| Hero (identity + hook) | Critical |
| Work / projects | Critical |
| Contact | Critical |
| About (personality, story) | Important |
| Testimonials | Nice to have |
| Writing | Optional |

- Project cards: thumbnail, title, one-liner of what you did, tags, measurable result.
- Case studies: context, problem, your role, process (with artifacts), outcome with numbers, what you learned.
- Write impact, not activity: "Cut checkout time 40% by redesigning the address form" instead of "Built a web app".
- Creative interactions are welcome when they do not hide the work: content must load fast and work without the gimmick.

## Self-contained HTML artifacts

- Plain HTML that opens from `file://` and works on a phone; no build step; plain `<script>` tags from a CDN (vendor them when the artifact must work offline). Check current library versions before using a snippet.
- Start with one `index.html` whose first viewport carries the answer; disclose depth in place with `<details>`, popovers or a collapsible panel. Grow into a folder (`index.html` + child pages + `shared.css`) only when readers need whole pages per branch.
- Narrow viewport first, wider layouts as enhancements; touch targets at least 44px; diagrams can pan and pinch.
- Colors from CSS custom properties on `:root`, light by default, with a theme toggle that adds `.dark` to `<html>` and also re-themes embedded content (Mermaid, charts).
- Common building blocks: card grid, data table, data chart, diagram, diff view, timeline, tree/table of contents, mockups.
- Verify in a browser before calling it done: CDN URLs load, the first viewport carries the answer, pages render at about 375px, the theme toggle works, and links resolve.
