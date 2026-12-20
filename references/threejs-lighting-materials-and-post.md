# Three.js Lighting, Materials, Textures and Post-processing

Making surfaces read correctly and look intentional. Distilled from threejs-materials-lighting (and its materials/lights table), threejs-lighting, threejs-materials, threejs-textures and threejs-postprocessing. Patterns target three r155+ (physically based lighting) and were written against r183-r187.

## Workflow

1. **Rule out geometry:** swap to `MeshNormalMaterial`. If the mesh still does not appear, the problem is camera, scale or loading, not lighting.
2. **Default to `MeshStandardMaterial`** (reacts to lights and `scene.environment`, matches glTF PBR). `MeshPhysicalMaterial` only for clearcoat, transmission, sheen, iridescence; `MeshBasicMaterial` for unlit UI, sprites and flat color.
3. **Light the scene:** an environment map (IBL) or hemisphere fill, plus one directional key light at intensity 2-3. Add fill and rim only when the form needs them.
4. **Shadows in three places:** `renderer.shadowMap.enabled = true`, `light.castShadow = true`, and `castShadow` / `receiveShadow` on meshes. Then fit the shadow camera to the play area.
5. **Color space:** color textures (`map`, `emissiveMap`) as `THREE.SRGBColorSpace`; data maps (normal, roughness, metalness, AO) stay linear.
6. **Tone mapping:** choose once (`ACESFilmicToneMapping` for cinematic contrast, `AgXToneMapping` for natural highlight rolloff, `NeutralToneMapping` for product color accuracy) and tune `toneMappingExposure`. With post-processing, end the chain with `OutputPass` so tone mapping and color conversion happen once.
7. **Verify** (section 7).

## Lights

| Light | Shape | Shadows | Starting intensity (r155+) | Notes |
|---|---|---|---|---|
| `AmbientLight` | Uniform | No | 0.3-1 | Flat; removes form. Prefer hemisphere or IBL |
| `HemisphereLight(sky, ground)` | Sky-to-ground gradient | No | 0.5-1.5 | Cheap outdoor fill |
| `DirectionalLight` | Parallel (sun) | Yes (orthographic camera) | 2-3 as key | The usual key and shadow light |
| `PointLight` | Omni | Yes (6 renders, expensive) | Tens to hundreds (inverse-square `decay` 2) | Bulbs, torches |
| `SpotLight` | Cone (`angle`, `penumbra`) | Yes (perspective camera) | Tens to hundreds | Stage, flashlight |
| `RectAreaLight` | Soft rectangle | No | 1-10 | Softboxes, screens; call `RectAreaLightUniformsLib.init()`; Standard/Physical only |
| `LightProbe` | Captured ambient | No | n/a | Baked ambient from a cube map |

Old tutorials used pre-r155 intensities (`intensity: 1` everywhere, `physicallyCorrectLights`); in current three these look far too dark. Point and spot lights fall off fast: raise intensity or lower `decay` if a lamp seems dim.

### Lighting rigs

Print a calibrated rig with `python scripts/lighting_tools.py rig-preset <preset> [--r3f]`. Presets: `studio-product`, `dramatic-rim`, `daylight-outdoor`, `neon-dark`.

| Rig | Setup | Use |
|---|---|---|
| Three-point | Key (45 degrees side, above), fill (opposite, about 1/3-1/2 of key), rim/back light (behind, separates silhouette) | Characters, products |
| Studio product | Soft IBL (RoomEnvironment or studio HDR) + one soft key + contact shadow; neutral tone mapping | E-commerce, configurators |
| Outdoor daylight | Warm directional sun (2-4) + hemisphere sky/ground fill + sky HDR | Landscapes, architecture |
| Dramatic | Strong rim, low fill, dark environment, bloom on emissive accents | Hero shots, games |
| Neon / night | Dark IBL, colored point/rect lights, emissive materials, selective bloom | Cyberpunk, UI showcases |

Color temperature: warm key with cool fill (or the reverse) adds depth; keep one dominant light direction so shadows agree.

### Shadows

- Shadow map 1024-2048 (512 often enough on mobile); `PCFSoftShadowMap` for soft edges, `VSMShadowMap` for blur with care.
- Fit the directional shadow camera tightly (`left/right/top/bottom/near/far`); for large levels move the light and `light.target` with the player (add the target to the scene) instead of growing the frustum.
- Fix acne with a small negative `shadow.bias` (around -0.0005) and `shadow.normalBias` (0.02-0.05); fix peter-panning by reducing bias.
- Cheaper alternatives: baked lightmaps for static scenes, contact shadows (drei `ContactShadows`, or a blurred depth plane), shadow-only planes with `ShadowMaterial`.

## Image-based lighting (IBL)

```js
const pmrem = new THREE.PMREMGenerator(renderer);
// With an HDR file:
const hdr = await new RGBELoader().loadAsync('/env/studio.hdr'); // HDRLoader in newer releases
hdr.mapping = THREE.EquirectangularReflectionMapping;
scene.environment = hdr;            // lighting and reflections
scene.background = hdr;             // optional; or a solid color / blurred background
// Without an HDR file:
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
```

Tune with `scene.environmentIntensity`, `scene.backgroundBlurriness`, `scene.backgroundIntensity`, and per-material `envMapIntensity`. Dynamic reflections: `CubeCamera` (expensive; update rarely).

## Materials

| Material | Lit | Use | Key parameters |
|---|---|---|---|
| `MeshBasicMaterial` | No | UI, flat color, billboards | `color`, `map` |
| `MeshLambertMaterial` | Diffuse | Cheap matte | `color`, `map` |
| `MeshPhongMaterial` | Legacy specular | Cheap shiny | `shininess`, `specular` |
| `MeshStandardMaterial` | PBR | Most surfaces | `roughness`, `metalness`, `map`, `normalMap`, `roughnessMap`, `metalnessMap`, `aoMap`, `emissive` |
| `MeshPhysicalMaterial` | PBR+ | Glass, car paint, fabric, coatings | `clearcoat`, `clearcoatRoughness`, `transmission`, `thickness`, `ior`, `sheen`, `iridescence`, `anisotropy` |
| `MeshToonMaterial` | Toon | Cel shading | `gradientMap` (NearestFilter) |
| `MeshNormalMaterial` / `MeshDepthMaterial` | No | Debugging | |
| `ShaderMaterial` / `RawShaderMaterial` | Custom | Custom effects | see [Shaders and Generative Art](shaders-and-generative-art.md) |
| Node materials (TSL) | Custom | WebGPU-first custom shading | `MeshStandardNodeMaterial` etc. |

PBR intuition:

- `metalness` 0 for non-metals (plastic, wood, skin, stone), 1 for bare metal; in-between only for transitions (rust, worn paint).
- `roughness` 0 = mirror, 1 = fully diffuse; most real surfaces 0.3-0.8.
- Metals take color from albedo; dielectrics reflect the environment near-white.
- Glass: `transmission: 1`, `roughness: 0-0.1`, `thickness` > 0, `ior: 1.5`, and an environment map (transmission needs something to refract).
- Car paint: base color + `metalness ~0.5-0.9` flakes look, `clearcoat: 1`, `clearcoatRoughness: 0.03-0.1`.

Performance: reuse materials (batching), avoid transparency where `alphaTest` works (transparent objects need sorting; set `depthWrite: false` for particles and use `renderOrder` deliberately), cost rises Basic < Lambert < Phong < Standard < Physical.

## Textures

- PBR set: albedo (`map`, sRGB), `normalMap` (OpenGL-style +Y for three; flip green or set `normalScale.y = -1` for DirectX maps), `roughnessMap`/`metalnessMap` (often packed into one ORM texture: AO=R, roughness=G, metalness=B), `aoMap` (uses `uv` in recent releases; older ones needed `uv2`), `emissiveMap` (sRGB), `displacementMap` (needs dense geometry).
- Wrapping (`RepeatWrapping`), `repeat`, `offset`, `rotation`, `center`; `anisotropy = renderer.capabilities.getMaxAnisotropy()` for floors at grazing angles.
- Filtering: `NearestFilter` for pixel art; mipmaps for distant surfaces (power-of-two sizes are safest).
- Delivery: KTX2/Basis compression; 2048px usually enough on the web; atlases to cut texture switches; `CanvasTexture`, `VideoTexture`, `DataTexture` for dynamic content.
- Dispose textures you replace; pool shared textures.

## Post-processing

WebGL: `EffectComposer` with `RenderPass` first and `OutputPass` last.

| Effect | Pass | Notes |
|---|---|---|
| Bloom | `UnrealBloomPass` (strength, radius, threshold) | Threshold so only bright/emissive parts glow; selective bloom via layers or emissive intensity above 1 |
| Anti-aliasing | `FXAAPass`/`SMAAPass` or MSAA render target | Needed when composer disables native AA |
| Ambient occlusion | `GTAOPass` / `SAOPass` | Expensive; half resolution |
| Depth of field | `BokehPass` | Focus distance tied to subject |
| Outline | `OutlinePass` | Selection highlight |
| Color grading | LUT pass, custom shader | Keep after tone mapping decisions |
| Film grain, vignette, chromatic aberration, pixelation, halftone, glitch | Built-in or custom `ShaderPass` | Subtle; respect reduced motion for animated grain |

WebGPU uses the node-based `PostProcessing` class (`pass(scene, camera)`, `bloom(scenePass)`, `outputNode`) instead of `EffectComposer`.

Performance: every pass is a full-screen render; run blur and AO at reduced resolution; toggle effects by device tier; resize composer and passes with the renderer.

## Verify

1. Build passes (`npm run build` or `npx tsc --noEmit`).
2. Static audit: `python scripts/lighting_tools.py audit-three src --strict`.
3. Runtime probe (expose `renderer` and `scene` on `window` in development, run in the page via Playwright `page.evaluate` or the browser console):

```js
(() => {
  const lights = [], casters = [], srgbMissing = [];
  window.scene.traverse((o) => {
    if (o.isLight) lights.push(`${o.type}:${o.intensity}${o.castShadow ? ':shadow' : ''}`);
    if (o.isMesh && o.castShadow) casters.push(o.name || o.type);
    for (const m of [].concat(o.material ?? [])) {
      if (m.map && m.map.colorSpace !== 'srgb') srgbMissing.push(m.name || m.type);
    }
  });
  return { lights, environment: !!window.scene.environment, shadowMap: window.renderer.shadowMap.enabled,
           shadowCasters: casters.length, toneMapping: window.renderer.toneMapping, colorMapsNotSRGB: srgbMissing };
})();
```

4. Look at a screenshot: highlights not clipped, shadows grounded, materials distinguishable (metal vs plastic), no black faces (missing normals or backface issues), color matches brand references under the chosen tone mapping. Tune interactively with the lookdev workflow in [Lookdev and Visual Tuning](lookdev-and-visual-tuning.md).
