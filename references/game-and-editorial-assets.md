# Game Assets and Editorial Illustrations

Turning a visual intent into a consistent, shippable asset family, and planning illustrations for articles. Distilled from create-game-assets (with its art-direction brief and asset manifest) and article-illustrations. Generation providers and prompt blocks are in [AI Image Generation and Image Sourcing](ai-image-generation.md).

## Part A: Game asset production

Image generation is one tool inside a controlled pipeline, never proof that an asset is shippable.

### Workflow

1. **Inspect before inventing:** screenshots, concept art, sprites, models, fonts, import settings, camera framing, target resolution, naming. Keep a coherent existing direction unless a redesign is requested.
2. **Lock the technical frame:** engine, 2D/3D, camera/view, native display size, asset dimensions, world scale, transparency, palette, filtering, animation frames, texture budget, platforms. Copy [`tools/game-art-direction-brief.md`](../tools/game-art-direction-brief.md).
3. **Name the visual system:** shape language, silhouette priorities, value structure, palette roles, materials, lighting, detail density, edge treatment, motion character. Describe concrete properties; never substitute a living artist's name.
4. **Make an asset manifest:** copy [`tools/game-asset-manifest.json`](../tools/game-asset-manifest.json) and list every asset, state, variant, size, pivot, collision role, source, license and approval status. Separate production assets from greybox placeholders.
5. **Approve one visual target** (a hero asset or small style board) at actual game scale over a gameplay background before producing the set. If the user delegated the choice, pick the strongest direction and record the decision.
6. **Produce families:** reuse the approved target as the reference input; keep palette, view, proportions, lighting, outline and texture density invariant; generate small coherent batches.
7. **Normalize deterministically:** crop, size, anchor, slice, name, compress, check alpha with ordinary tools. Never trust generated grids, transparency, seams, pivots, topology or dimensions without inspection.
8. **Import with engine-native settings:** filtering, mipmaps, pixels-per-unit, color space, compression, slicing, materials, collision.
9. **Validate in context:** contact sheet plus the running game at native resolution: silhouette, scale, animation stability, seams, legibility, palette, collision fit, memory, compression artifacts. Fix the source asset, not only runtime compensation.
10. **Record provenance:** source URL or tool, license or generation note, edit history, restrictions.
11. **Finish with checks:**

```bash
python scripts/asset_report.py assets/sprites/*.png --expect-size 64x64 --require-alpha --max-colors 32 --json
python scripts/build_preview_sheet.py assets/sprites/*.png --out preview/sprites-sheet.png --columns 8 --cell-size 128
```

`asset_report.py` must exit 0; look at the contact sheet; every shipped manifest entry needs a source, a license and `technical_checks_passed: true`. Then ask the user to view the assets in the game. Both scripts need Pillow 10+.

### Production paths

| Need | Default path |
|---|---|
| Controlled change to an existing asset | Edit the original; state what must stay unchanged |
| New 2D family | Approve seed, generate or source the family, normalize, preview, import |
| True pixel art | Generated output is only a draft; enforce grid, palette, clusters and frames with pixel tools; lighting in [Pixel-Art Lighting and Relighting](pixel-art-lighting-and-relighting.md) |
| Tileable surface or tileset | Small family, repair seams, test a repeated 3x3 before approval |
| UI art and icons | Keep text and interaction in code; SVG/vector for simple symbols; layout rules in [Game UI and Game Feel](game-ui-and-game-feel.md) |
| 3D model or material | Concepts as reference; author and clean in a DCC tool; validate topology, UVs, scale, pivots, LODs |
| No generation tool | Brief and manifest; source licensed packs or keep explicit greybox placeholders |

### Game-asset prompt blocks

```
ROLE/PURPOSE: production asset for [gameplay role]
SUBJECT: [object/character and action]
VIEW: [orthographic/top-down/side/three-quarter], [camera and facing]
ART DIRECTION: [shape language], [palette roles], [materials], [edge treatment]
GAME-SCALE READ: [silhouette and focal details that must survive at WxH]
TECHNICAL OUTPUT: [dimensions/aspect], [transparent or scene background], [frame/slot count]
LOCKS: preserve [identity, proportions, palette, costume, lighting, line weight]
EXCLUDE: text, labels, mockup frames, scenery, duplicate objects, cropped edges, signatures
```

For edits, say what changes and what stays fixed. Ask for transparent output when supported, but verify alpha yourself. Tell the user the batch size and cost before large runs.

## Part B: Editorial and article illustrations

### Workflow

1. **Digest the article:** find cognitive anchor points (core judgments, turning points, input/output loops, before/after contrasts, common pitfalls). One illustration per anchor, not per section.
2. **Shot list:** for each image record placement (after which section), theme, core meaning (one idea), structure type, the character's action if a recurring character is used, and 3-5 short annotation labels.
3. **Structure types:** workflow, system close-up, before/after, role states, conceptual metaphor, layered method, map route, mini comic.
4. **Consistent visual language:** one style for the whole article or series (line weight, palette of 2-4 colors plus neutrals, paper or flat background, handwriting-style labels of 2-5 words, at most 5-8 per image). A recurring mascot can carry continuity; design an original one.
5. **Generate or draw** at 16:9 for inline article images (also export 1:1 or 4:5 for social when needed).
6. **Review:** does each image make its one point without the caption? Are labels legible at column width? Does the set feel like one family?

### Rules

- Concrete visual metaphors over generic stock scenes; hand-drawn explanation sketches over slide-style infographics when the goal is understanding.
- Do not copy another illustrator's recurring character or signature style; define your own.
- Alt text describes the idea, not only the drawing.
- Keep source files and prompts for later edits.
