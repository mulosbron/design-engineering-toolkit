# Shaders and Generative Art

Cross-engine shader technique (GLSL with HLSL equivalents) and seeded generative art. Distilled from shader-programming (with its effects reference), threejs-shaders and algorithmic-art. Engine wiring for three.js materials is in [Three.js Lighting, Materials, Textures and Post-processing](threejs-lighting-materials-and-post.md); 2D pixel lighting shaders are in [Pixel-Art Lighting and Relighting](pixel-art-lighting-and-relighting.md).

## Part A: Shader programming

### Workflow

1. **Name the stage.** Vertex: moves vertices to clip space and passes data on. Fragment: runs per pixel and outputs a color. Most effects are fragment work.
2. **Pick one space** for lighting math (world or view) and convert every vector into it.
3. **Drive effects with UVs (0..1), uniforms (constant per draw) and time.** Varyings are interpolated from vertex to fragment.
4. **Prefer `mix`, `step`, `smoothstep`, `clamp` over branches** on per-pixel values; neighbouring pixels run in lockstep, so divergent branches execute both sides. Branches on uniforms are cheap.
5. **Keep texture samples few**; they are usually the main cost.
6. **Compile before looking:** `glslangValidator effect.frag` (stage from the suffix). Run `python scripts/lighting_tools.py shader-check <dir-or-file> [--strict]` for two common mistakes: a fragment shader without a precision qualifier, and `pow(dot(...))` without `max(..., 0.0)` (NaN on negative dot products). Review the rest by hand: initialized uniforms in GLSL ES, `gl_FragColor` in GLSL 3, unwrapped time.
7. **Ask for a visual check on the target device** with specific questions (edge glow visible, no banding, correct at 0 and 1).

### Dialect notes

- **GLSL ES 3.00** (WebGL 2, three.js `ShaderMaterial`, PixiJS filters): add `precision highp float;` (or `mediump` where enough on mobile); set uniform defaults from code, because ES rejects initialized uniforms. Godot's shading language accepts them.
- **three.js `ShaderMaterial`** provides `projectionMatrix`, `modelViewMatrix`, `position`, `normal`, `uv` automatically; `RawShaderMaterial` provides nothing. Update `material.uniforms.uTime.value` each frame. For WebGPU, write node materials in TSL instead of GLSL.
- **Godot:** `shader_type canvas_item` / `spatial`, built-ins like `UV`, `TEXTURE`, `TIME`, `COLOR`, `TEXTURE_PIXEL_SIZE`.
- **Unity URP:** HLSL with SRP core library macros or Shader Graph.
- **WGSL** in raw WebGPU.

### GLSL to HLSL quick map

| GLSL | HLSL | Note |
|---|---|---|
| `vec2/3/4`, `mat3/4` | `float2/3/4`, `float3x3/4x4` | |
| `mix(a, b, t)` | `lerp(a, b, t)` | |
| `fract(x)` | `frac(x)` | |
| `mod(a, b)` | `a - b * floor(a / b)` | HLSL `fmod` truncates and differs for negatives |
| `texture(s, uv)` | `tex.Sample(samp, uv)` | separate sampler object |
| `inversesqrt` | `rsqrt` | |
| `atan(y, x)` | `atan2(y, x)` | |
| `M * v` | `mul(M, v)` | keep the multiply order the source engine used; check row/column-major packing instead of swapping operands by reflex |
| `dFdx/dFdy` | `ddx/ddy` | |

Also watch clip-space depth (OpenGL -1..1, D3D/Vulkan/Metal/WebGPU 0..1) and Y orientation when porting raw shaders.

### Effect recipes (concepts)

| Effect | Idea |
|---|---|
| Tint and combine | `texture(tex, uv) * tint`, alpha preserved |
| Scrolling UVs | `uv + speed * time`, wrapped with `fract`; frame-rate independent because time is absolute |
| Dissolve with glowing edge | Compare a noise texture to a threshold: `discard` below, `smoothstep(threshold, threshold + edge, n)` band colored as emissive |
| Fresnel rim | `pow(1.0 - max(dot(N, V), 0.0), power) * rimColor`, both vectors in the same space |
| 2D sprite outline | Sample alpha at neighbouring texels (8 for smooth); needs a transparent margin as wide as the outline; clamp UVs to the atlas frame |
| 3D outline | Inverted hull (back faces scaled along normals) or a post-process edge detect on depth/normals |
| Vignette | Darken by distance from screen centre with `smoothstep` |
| Color grading | Brightness, contrast, saturation using Rec.709 luminance `(0.2126, 0.7152, 0.0722)`; or a 3D LUT |
| Noise | Value, Perlin/simplex, fBm (sum of octaves), domain warping for organic motion |
| Raymarching SDFs | Signed distance functions combined with min/smooth-min, normals from gradient; expensive, keep steps bounded |

### Performance checklist

Fewer texture samples; move per-object math to the vertex stage or CPU; avoid dependent texture reads in loops; use `mediump` on mobile where precision allows; avoid `discard` on large overdrawn surfaces (breaks early depth); half-resolution for expensive full-screen effects; wrap time (`mod(time, period)`) to avoid precision loss in long sessions.

## Part B: Generative and algorithmic art

### Two-step process

1. **Write an algorithmic philosophy** (a Markdown manifesto, 4-6 short paragraphs): name the movement in 1-2 words ("Organic Turbulence", "Emergent Stillness") and describe how it appears through computational processes, noise, particles and fields, temporal evolution and parametric variation. Say each idea once. Stress craftsmanship: the result should look meticulously refined, not random.
2. **Express it in code:** a p5.js sketch that is mostly algorithmic generation with a few curated parameters.

### Implementation rules

- **Seeded randomness** for reproducible output (`randomSeed(seed)` and `noiseSeed(seed)`); expose the seed, allow previous/next/random seed and show it on screen.
- Expose a small set of meaningful parameters (density, palette, turbulence, scale) with live controls.
- Composition first: balance, negative space and focal points matter more than complexity.
- Palettes from the design direction ([Color, Typography and Iconography](color-typography-and-iconography.md)); 3-5 colors plus background.
- Performance: cap particle counts, draw to offscreen buffers, use `noLoop()` for static pieces.
- Export PNG (and SVG where the renderer supports it) at print resolution when needed.

Templates: [`tools/algorithmic-art-generator-template.js`](../tools/algorithmic-art-generator-template.js) (seeded p5.js structure with parameters) and [`tools/algorithmic-art-viewer.html`](../tools/algorithmic-art-viewer.html) (viewer with seed navigation and parameter controls). Use [lookdev-and-visual-tuning.md](lookdev-and-visual-tuning.md) to let the user pick parameters by eye.

### Originality

Create original algorithms and philosophies. Do not reproduce a named artist's specific work or signature series; influence at the level of technique (flow fields, circle packing, subdivision) is fine.
