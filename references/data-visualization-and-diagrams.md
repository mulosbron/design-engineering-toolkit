# Data Visualization and Diagrams

Choosing chart forms, building custom D3 visualizations and writing clear Mermaid diagrams. Distilled from claude-d3js-skill (with its pattern, scale and color references), mermaid-expert, kpi-dashboard-design and the ui-ux-pro-max chart dataset. Templates: [`tools/d3-chart-template.jsx`](../tools/d3-chart-template.jsx), [`tools/d3-interactive-template.jsx`](../tools/d3-interactive-template.jsx), [`tools/d3-sample-data.json`](../tools/d3-sample-data.json).

## Choose the form

Look up the recommended chart, secondary options, color guidance, accessibility notes and library for a data type with `python scripts/design_data_search.py "<data type or question>" --domain chart`.

| Question | Form |
|---|---|
| Change over time | Line (area for cumulative totals); sparkline in KPI cards |
| Compare categories | Horizontal bar (sorted); grouped bar for 2-3 series |
| Part of a whole | Stacked bar or 100% bar; pie/donut only for 2-5 parts |
| Distribution | Histogram, box plot, violin, beeswarm |
| Relationship | Scatter (bubble for a third variable) |
| Matrix / patterns across two categories | Heatmap |
| Flows | Sankey, chord diagram |
| Networks | Force-directed graph, adjacency matrix for dense graphs |
| Hierarchy | Tree, treemap, sunburst, icicle |
| Geography | Choropleth with a sensible projection; proportional symbols for counts |
| Single key value | Big number with delta, target and trend |

Rules: start bar axes at zero; avoid dual axes unless clearly labelled; no 3D charts; label directly instead of relying on legends when possible; sort categorical bars; one message per chart, stated in the title ("Signups doubled after launch", not "Signups").

## Color

- Categorical palettes with up to about 8 distinguishable hues; reuse the same color for the same series everywhere.
- Sequential (single hue light to dark) for magnitude; diverging (two hues around a meaningful midpoint) for above/below comparisons.
- Check color-vision deficiency; pair color with labels, shapes or patterns.
- Gray for context, one accent color for the point being made.
- Semantic status colors (good, bad, neutral) consistently across the dashboard.

## D3.js

**Use D3 for** custom encodings, complex pan/zoom/brush interactions, force-directed networks, trees, chord diagrams, custom geographic projections, choreographed transitions and publication-quality graphics. For standard charts in an app, a higher-level library (Recharts, shadcn `Chart`, Observable Plot, ECharts, Vega-Lite) is usually faster. For 3D use Three.js.

### Integration patterns

- **A. Direct DOM:** D3 selects and manipulates an SVG/Canvas element imperatively (in React, inside a `useEffect` that owns a `ref`). Best for transitions and rich interaction.
- **B. Declarative:** D3 computes scales, shapes and layouts; the framework renders the elements. Best for simple charts in React/Vue/Svelte.

### Structure of a drawing function

1. Set dimensions and margins (`{top, right, bottom, left}`); compute inner width and height.
2. Prepare and validate data (parse dates and numbers, drop or flag missing values).
3. Build scales (`scaleLinear`, `scaleTime`, `scaleBand`, `scaleOrdinal`, `scaleSequential`, `scaleLog`, `scaleSqrt` for areas).
4. Draw axes with tick formatting (`d3.format`, `d3.timeFormat`) and gridlines.
5. Join data to marks with `selection.join()` (enter, update, exit) and keys.
6. Add interaction (tooltips, hover highlight, `d3.zoom`, `d3.brush`, click to filter).
7. Animate with `transition().duration().ease()` only for meaningful changes.

### Responsiveness and performance

- Use `viewBox` with `preserveAspectRatio`, or redraw on container resize with `ResizeObserver`.
- More than about 1,000 marks: use Canvas (or WebGL) instead of SVG, aggregate or sample data, debounce interactions, and use quadtrees for hit-testing.

### Accessibility

`role="img"` with `aria-label` (or `<title>`/`<desc>`) on the SVG; a data table or summary as an alternative; keyboard-focusable interactive marks; tooltips that also work on focus and touch; sufficient contrast for marks and text; respect reduced motion for transitions.

## KPI and dashboard visuals

See [page-archetypes.md](page-archetypes.md) for KPI selection and layouts. Visual rules: 5-7 headline numbers, each with comparison, target and trend; consistent time windows; tabular numerals; clear last-updated time; drill-down from summary to detail.

## Mermaid diagrams

| Need | Diagram |
|---|---|
| Process, decision tree | `flowchart` (TD or LR) |
| API or user-system interaction over time | `sequenceDiagram` |
| Data model | `erDiagram` |
| Lifecycle, UI states | `stateDiagram-v2` |
| User experience over steps | `journey` |
| Timeline / plan | `gantt`, `timeline` |
| Architecture | `flowchart` with subgraphs, or `architecture-beta` / C4 where supported |
| Code structure | `classDiagram` |
| Concept breakdown | `mindmap` |

Rules:

- One idea per diagram and a handful of nodes; split large diagrams.
- Short, meaningful node labels; quote labels containing special characters; consistent direction.
- Use `classDef` for a small set of semantic styles instead of per-node colors; make styles readable in light and dark themes (or set the theme with `%%{init: {"theme": "neutral"}}%%`).
- Validate rendering before delivery (Mermaid Live Editor or `mmdc` from `@mermaid-js/mermaid-cli`); broken syntax is the most common failure.
- Provide a basic and, if useful, a styled version; add a one-sentence takeaway and an accessible text description next to the diagram.
- Export to SVG for documents, PNG for slides.
