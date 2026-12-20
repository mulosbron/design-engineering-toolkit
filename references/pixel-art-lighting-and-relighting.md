# Pixel-Art Lighting and Relighting

Lighting 2D and pixel-art scenes without breaking the palette. Distilled from the two vendored libraries the old repo carried: LutLight2D (NullTale, MIT, Unity URP 2D) and @xprite/phase (rhinoc, MIT, browser/Node with Godot 4 and WebGL2 export). The shader files in `tools/` are copied from those libraries; full sources and licenses are upstream (see README credits).

## The problem

Standard 2D lights multiply or add color, which produces new in-between colors. In pixel art that blurs the palette, creates muddy gradients and breaks the hand-picked shading ramps. Palette-preserving lighting instead **replaces** each color with another color from its own ramp, chosen by light intensity.

## Approaches

| Approach | How | Use |
|---|---|---|
| Multiply/additive 2D lights (URP 2D lights, Godot `PointLight2D`) | Blend light color over sprites | Painterly or high-res 2D where new colors are fine |
| Normal-mapped 2D lighting | Sprite normal maps lit by 2D lights | Volume on high-res sprites; needs hand-made or generated normals |
| **LUT color replacement** (LutLight2D) | Lighting texture gives brightness; a LUT built from per-color gradient ramps picks the replacement | Pixel art that must stay in palette |
| **Discrete phase fields** (@xprite/phase) | Precomputed per-pixel maps drive stepwise effects (snow, rain, ash, moss, dissolve) and tone-quantized relighting | Weather and weathering over pixel scenes, palette conserved |
| Baked shading | Artists paint lit variants | Small sprite counts, maximum control |

## LutLight2D (Unity URP 2D Renderer)

- Every palette color gets its own manually defined shading gradient, as in pixel-art palettes. Ramps are baked into LUT tables (16, 32 or 64 size variants).
- The shader reads the scene's light brightness and picks the replacement color from the table; optional interpolation blends between ramp steps for smoother transitions.
- Effects from ramp choices and material options: pattern shading, sharp gradient shading, objects visible in shadow, outline in shadow.
- Handles color space: converts linear to sRGB before the lookup when the project is in linear space.
- Tested with Unity 2021 and 2022, URP 2D Renderer and Shader Graph. Upstream: github.com/NullTale/LutLight2D.
- Reference code: [`tools/lutlight2d-lut-light.hlsl`](../tools/lutlight2d-lut-light.hlsl) (`lut_pix_float` and the LUT size macros). Use it to understand or port the technique; install the package from upstream for production.

## @xprite/phase (browser, Node, Godot 4, WebGL2)

- Reconstructs 2.5D layer data from flat RGBA layers with roles (`Ground`, `Water`, `Path`, `WaterProp`, `Prop`, `Canopy`), then bakes phase-field maps.
- Presets include winter snow, night rain, autumn leaves, sand, ash, moss, petrification and ember dissolve; options for wind angle and strength, layered coupling (wind/canopy shelter, contact occlusion, shoreline distance), morphology and adaptive ramps.
- `evaluateSceneFrame(baked, { stage, frontProgress, time, particles, preservePalette })` produces a frame; Oklab-based palette conservation keeps palette cardinality.
- Exports a compact RGBA8 `phaseMapTexture` per layer for engines.
- Install: `npm install @xprite/phase` (version 0.1.0 was vendored). Images are `{ width, height, data: Uint8ClampedArray }` in straight-alpha RGBA.
- Godot shaders in `tools/`:
  - [`tools/xprite-phase-surface.gdshader`](../tools/xprite-phase-surface.gdshader): `canvas_item` surface shader. `phase_map` channels: R arrival rank (0-255), G normal-lit tone index (0-4), B bitflags (stage 1-4, lifted outline, extruded cap, overhang). Uniforms: `stage` (0-4), `accum_progress` (0-1, or -1 to use stage), `cool_amount`, `tones[5]`, `outline_color`, `overhang_color`.
  - [`tools/xprite-phase-water.gdshader`](../tools/xprite-phase-water.gdshader): water surfaces. Uniforms: `front_progress` (0 open to 1 frozen), `drift_stage` (0-3), `synchronized_wavefront`, `water_ramp[5]`, `rim_color`.
- Use `filter_nearest` sampling and integer scaling so pixels stay crisp.

## Practical rules for pixel-art lighting

- Decide the palette and each color's ramp first (3-5 steps per hue, hue-shifted: shadows cooler and more saturated, highlights warmer).
- Keep light direction consistent across sprites and tiles; bake rim highlights only on the lit side.
- Light count and radius should snap to the pixel grid; avoid sub-pixel soft gradients unless the style allows dithering.
- Use dithering patterns (ordered/Bayer) for intentional gradients instead of alpha blends.
- Integer scaling, nearest filtering and pixel-perfect cameras; no mipmaps on pixel textures.
- Check readability of the player and interactive objects in the darkest lighting state; add rim or outline-in-shadow when they disappear.
- For game feel around light (flashes, flicker), respect photosensitivity limits from [Game UI and Game Feel](game-ui-and-game-feel.md).

## Verification

Screenshots at 1x and the target integer scale in lit and dark states; count unique colors in a frame (should stay within the palette plus intended extras); confirm no blurred pixels from filtering; test on the target engine version.
