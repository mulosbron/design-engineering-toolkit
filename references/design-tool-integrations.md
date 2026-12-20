# Design Tool Integrations

Working with Google Stitch, Figma, Canva, 21st.dev Magic, Vizcom, Photopea, JSON Canvas and design-philosophy posters. Distilled from stitch-ui-design, stitch-design-taste, stitch-loop, design-md, figma-automation, canva-automation, magic-ui-generator, vizcom, photopea-embedded-editor, json-canvas and canvas-design.

Tool availability changes; confirm the MCP server or account is connected before promising a workflow, and treat paid or rate-limited calls as actions that need the user's go-ahead.

## Google Stitch

AI UI generator (text, sketch or screenshot to UI; multi-screen flows; export to HTML/CSS or Figma).

### Prompting

- Be specific: name the components (sidebar, KPI row, activity feed), layout structure, visual style, density and context of use. "Dashboard" alone produces a generic result.
- Always state the palette, aesthetic, typography preference and spacing density.
- For multi-screen apps list each screen as a bullet before generating; Stitch confirms before producing several screens.
- Iterate with targeted edits ("increase spacing between cards", "make the primary CTA higher contrast") rather than regenerating everything.

### DESIGN.md for Stitch

A `.stitch/DESIGN.md` (or project `DESIGN.md`) is the source of truth that keeps generated screens consistent. To build one from an existing Stitch project: discover the Stitch MCP prefix with `list_tools`, find the project (`list_projects`, owned filter) and screen (`list_screens` with the numeric project id), fetch screen metadata and HTML, then describe atmosphere, color roles (descriptive names + hex), typography, component styling and layout principles in plain design language. The stitch-design-taste variant adds anti-slop constraints (calibrated neutrals, one accent, banned generic patterns) and documents motion intent for later coding agents, since Stitch screens are static. See [design-systems-and-tokens.md](design-systems-and-tokens.md) and [`tools/design-md-template.md`](../tools/design-md-template.md).

### Build loop (baton pattern)

For iterative multi-page builds: keep `.stitch/SITE.md` (vision and roadmap) and `.stitch/next-prompt.md` (the baton, with a `page` field in YAML frontmatter). Each iteration reads the baton, generates the page with the DESIGN.md block included in the prompt, integrates it into the site, verifies it visually when a browser tool is available, and **writes the next baton before finishing**.

## Figma

Via an MCP connection (official Figma MCP or a Composio/Rube toolkit):

1. Extract the file key and node ids from the URL.
2. Fetch file JSON with low depth (2) and the simplified format; fetch specific nodes, published components and component sets only as needed. Node ids are comma-separated strings.
3. Read variables/styles for tokens; export images or SVGs for assets.
4. Post comments for review notes rather than editing shared files unless asked.

Write access (building components or screens through the Plugin API) requires checking permissions first and screenshot validation after each stage. Never overwrite a shared library without explicit approval.

## Canva

Via MCP toolkit: list and search designs (paginate with the continuation token), create from scratch or from brand templates, autofill brand templates with data, manage folders, and export (PDF, PNG, MP4). Exports are asynchronous: poll the job until complete before downloading. Brand template autofill requires the user's plan to support it.

## Component variation with 21st.dev Magic

Use when a new component should be chosen from several directions: confirm the stack (Next.js, TypeScript, Tailwind), generate several distinct variations through the Magic MCP, present them side by side with their stylistic differences, then integrate the chosen one with its dependencies installed and its props typed. SVGL provides brand logos; check the license and trademark rules before using any logo. Combine with the variant picker workflow in [design-workflow-and-boundaries.md](design-workflow-and-boundaries.md) to compare variants in the real app.

## Vizcom (product renders)

For physical product concepts: identify the input (sketch, 3D screenshot, text), pick a render style (photorealistic for finals, refine for iteration), write prompts that name precise materials ("anodized aluminum", "frosted glass", "carbon fiber") and lighting ("softbox studio light, subtle rim light, seamless backdrop"), iterate on the canvas, and present the final render with the prompt used.

## Photopea embedded editor

Embed a full image editor in a web app with `photopea.js` (Promises wrapper around Photopea's live messaging API; do not wire raw `postMessage`).

| Method | Purpose |
|---|---|
| `Photopea.createEmbed(container)` | Inject the iframe; resolves when ready |
| `new Photopea(window.parent)` | Plugin mode |
| `pea.runScript(script)` | Run Photopea JS (documents, layers, text, selections, filters); returns output array |
| `pea.loadAsset(arrayBuffer)` | Load an image, font or brush |
| `pea.openFromURL(url, asSmart)` | Open a remote file as a document or smart object |
| `pea.exportImage("png" \| "jpg")` | Export the active document as a Blob |

Always `await` each call, keep scripts small and idempotent, use `app.echoToOE()` in scripts to return values, and respect CORS when opening remote URLs.

## JSON Canvas (`.canvas`, Obsidian)

Spec 1.0: top-level `nodes` and `edges` arrays.

- Node fields: `id` (unique 16-char hex), `type` (`text`, `file`, `link`, `group`), `x`, `y`, `width`, `height`, optional `color` (`"1"`-`"6"` presets or hex); text nodes carry `text` (Markdown), file nodes `file` (+ optional `subpath`), link nodes `url`, group nodes optional `label` and `background`.
- Edge fields: `id`, `fromNode`, `toNode`, optional `fromSide`/`toSide` (`top`, `right`, `bottom`, `left`), `fromEnd`/`toEnd` (`none`, `arrow`), `color`, `label`.
- Place new nodes with 50-100px spacing to avoid overlap; groups should fully contain their children.
- Validate after every edit: JSON parses, ids are unique across nodes and edges, every edge references existing nodes.

## Design-philosophy posters and static compositions

For posters and art pieces (canvas-design):

1. **Write a design philosophy** (.md): name the movement in 1-2 words and describe in 4-6 short paragraphs how it manifests through space and form, color and material, scale and rhythm, composition and balance, and hierarchy. Emphasize visual expression with minimal words.
2. **Express it visually** (.pdf or .png): roughly 90% visual design, 10% essential text; meticulous craft; nothing overlapping or falling off the canvas; fonts used intentionally (OFL families such as Instrument Sans, Young Serif, Jura, Tektur, Gloock, Big Shoulders, Work Sans, IBM Plex Mono; download them from Google Fonts or the foundry rather than assuming they are installed).
3. Refine in a second pass toward museum-quality restraint instead of adding more elements.

For generative or code-driven art see [shaders-and-generative-art.md](shaders-and-generative-art.md).
