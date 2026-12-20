# Three.js Scenes, Geometry, Assets and Interaction

Building the base of a web 3D experience: stack choice, renderer and loop, scene graph, geometry, model loading, animation, interaction and Spline embeds. Distilled from 3d-web-experience, threejs-skills, threejs-fundamentals, threejs-scene-setup (and its scene-graph reference), threejs-geometry, threejs-loaders, threejs-gltf-loading, threejs-interaction, threejs-animation and spline-3d-integration. Patterns targeted three r183-r187; **read the installed `three` version first** and keep the project's release unless asked to upgrade. Lighting and materials continue in [Three.js Lighting, Materials, Textures and Post-processing](threejs-lighting-materials-and-post.md).

## When 3D helps

Use 3D when depth, spatial relationships or direct manipulation add understanding (product configurators, spatial data, games, immersive storytelling). Do not use it as decoration that slows the page. Always provide a poster image or 2D fallback, respect reduced motion, and keep the main content accessible without WebGL.

| Stack | Best for | Control |
|---|---|---|
| Spline | Designer-made scenes, quick prototypes | Medium |
| React Three Fiber + drei | React apps, complex scenes | High |
| Three.js (vanilla) | Maximum control, non-React | Maximum |
| Babylon.js / PlayCanvas | Games and heavy 3D engines | Maximum |

## Setup

1. Resolve `three` and `three/addons/...` through the bundler or an import map (ES modules only).
2. Create scene, `PerspectiveCamera(fov 45-60, aspect, near as large as possible, far as small as possible)`, and renderer with `antialias: true`.
3. Cap the pixel ratio: `renderer.setPixelRatio(Math.min(devicePixelRatio, 2))` (lower on mobile or under load).
4. Move the camera back from the origin; **prove the pipeline with `MeshNormalMaterial`** before adding lights.
5. Drive everything from `renderer.setAnimationLoop(tick)` with `THREE.Timer` (pauses on hidden tabs; `Clock` is the legacy option) and a clamped delta (e.g. `Math.min(dt, 0.1)`).
6. Handle resize: update `camera.aspect`, call `camera.updateProjectionMatrix()`, `renderer.setSize(w, h, false)` from a `ResizeObserver` on the container.
7. Choose the renderer: `WebGLRenderer` is the safe default; `WebGPURenderer` (with WebGL fallback) for node materials/TSL and compute. `EffectComposer` is WebGL-only.

Smoke check: expose `renderer` and `scene` on `window` during development and verify from Playwright that the canvas is non-blank and the frame loop runs.

## Scene graph conventions

- Right-handed: +X right, +Y up, +Z toward the viewer; a new camera looks down -Z.
- Rotations in radians (`MathUtils.degToRad`); camera `fov` in degrees.
- glTF units are metres; pick one scale for the whole project.
- Group objects with `Group`; children inherit transforms. Avoid non-unit scale on parents of gameplay or physics objects.
- Use `getObjectByName`, `traverse`, layers for selective rendering and raycasting.
- Orthographic camera for isometric, 2D-in-3D and UI overlays; keep near/far tight to avoid z-fighting.
- Render on demand (only when something changes) for static product viewers; adaptive resolution (lower pixel ratio when frame time rises) for heavy scenes.

### Disposal

Removing from the scene does not free GPU memory. On teardown: `geometry.dispose()`, `material.dispose()`, every texture's `dispose()`, render targets, `controls.dispose()`, `renderer.dispose()`, stop the loop with `setAnimationLoop(null)`, and remove event listeners. In React, R3F disposes automatically for objects it creates.

## Geometry

- Built-ins: Box, Sphere, Cylinder, Cone, Plane, Torus, TorusKnot, Capsule, Circle, Ring, Lathe, Extrude, Tube, Shape, Text (via `TextGeometry` + FontLoader).
- Custom `BufferGeometry` with typed-array attributes (`position`, `normal`, `uv`, `index`); call `computeVertexNormals()` and `computeBoundingSphere()`; mark attributes `needsUpdate` after edits.
- Many identical objects: `InstancedMesh` (set matrices and colors per instance, `instanceMatrix.needsUpdate = true`). Many different geometries with one material: `BatchedMesh`. Static meshes: merge with `BufferGeometryUtils.mergeGeometries`.
- Use indexed geometry, sensible segment counts, and helpers (`EdgesGeometry`, `WireframeGeometry`) for technical looks.
- Center and fit models with `Box3().setFromObject(obj)` to compute size and center, then scale and offset.

## Loading assets

- **Default runtime format: glTF/GLB.** OBJ has no scene graph or animation; FBX is heavy to parse in browsers.
- Inspect first when possible: `npx @gltf-transform/cli inspect model.glb` lists meshes, extensions, clips and texture sizes. Each compression extension needs its decoder:
  - `KHR_draco_mesh_compression` -> `DRACOLoader` with decoder path set.
  - `EXT_meshopt_compression` -> `MeshoptDecoder`.
  - `KHR_texture_basisu` -> `KTX2Loader` with transcoder path and `detectSupport(renderer)`.
- Optimize with gltf-transform (`optimize`, `draco`/`meshopt`, `resize`, `etc1s`/`uastc` textures) before shipping.
- Use `LoadingManager` (or `loadAsync` + `Promise.all`) for progress UI and error handling; show a placeholder or poster while loading; lazy-load non-critical assets; enable `THREE.Cache` for repeated textures.
- HDR environment maps: `RGBELoader`/`HDRLoader` or `EXRLoader`, then `PMREMGenerator` (see [Three.js lighting, materials and post](threejs-lighting-materials-and-post.md)).
- Load errors must surface to the user (fallback image + message), not only the console.

## Animation

- `AnimationMixer` per animated root; `mixer.clipAction(clip)` returns an `AnimationAction`; call `mixer.update(dt)` each frame.
- Crossfade clips with `fadeIn`/`fadeOut` or `crossFadeTo`; use additive blending for layered motion (breathing, aim offsets).
- Listen to mixer `finished` and `loop` events for state changes.
- Many copies of an animated character: `SkeletonUtils.clone` for each instance, one mixer each.
- Morph targets via `mesh.morphTargetInfluences[i]`; skeletal attachments by parenting to bones.
- Procedural motion: drive from the frame delta, never from wall-clock time without clamping.

## Interaction

- `Raycaster` with normalized device coordinates (`x = (clientX / width) * 2 - 1`, `y = -(clientY / height) * 2 + 1`), using the canvas bounding rect; use pointer events so mouse, touch and pen work.
- Throttle hover raycasts, raycast against simplified invisible proxies, filter with layers, and use BVH acceleration (`three-mesh-bvh`) for complex meshes.
- Controls: `OrbitControls` (product viewers; enable damping and call `update()` each frame; clamp distance and polar angle), `MapControls`, `PointerLockControls` (first person), `TransformControls` (editor gizmos), `DragControls`.
- Selection: click to select, box selection, hover highlight via emissive or outline pass; keep a keyboard alternative for essential actions.
- World/screen conversion with `vector.project(camera)` and `unproject` for labels and HTML overlays.

## React Three Fiber notes

`<Canvas>` owns the renderer and loop; use `useFrame` for per-frame updates (mutate refs, never set React state every frame), `useLoader`/drei `useGLTF` for assets with Suspense, drei helpers (`Environment`, `ContactShadows`, `OrbitControls`, `Html`, `Bounds`), `frameloop="demand"` for static scenes, and `dpr={[1, 2]}` to cap resolution.

## Spline

| Context | Integration |
|---|---|
| Vanilla HTML | `@splinetool/runtime` `Application` on a `<canvas>`, or the `<spline-viewer>` web component; template: [`tools/spline-vanilla-embed.html`](../tools/spline-vanilla-embed.html) |
| React / Next.js | `@splinetool/react-spline` (`/next` export for SSR); wrapper: [`tools/spline-react-wrapper.tsx`](../tools/spline-react-wrapper.tsx); runtime control: [`tools/spline-interactive-scene.tsx`](../tools/spline-interactive-scene.tsx) |
| Anything else | iframe embed from Spline's export |

- Use the exported `.splinecode` URL (public scene export), not the editor URL.
- Control the scene at runtime with `findObjectByName`, `emitEvent`, `setVariable`; listen with `addEventListener('mouseDown', ...)`.
- Performance: lazy-load below the fold, show a poster until loaded, reduce polygon count and texture sizes in Spline, limit real-time lights and shadows, pause rendering off-screen, and serve a static image on low-end mobile.
- Common problems: blank canvas (wrong URL or CORS), scene too large on mobile, scroll captured by the canvas (disable zoom/orbit or set `pointer-events` carefully), layout shift (reserve the container size).

## Performance budget

- Draw calls under about 100-200 on mobile; triangles under a few hundred thousand on mid-range devices; textures mostly 1024-2048px and compressed (KTX2).
- Instancing and merging, frustum culling (on by default), LOD for distant detail, `renderer.info` to monitor calls and memory.
- Pause the loop when the canvas is off-screen (`IntersectionObserver`) or the tab is hidden.
- Test on a mid-range phone; target 60fps (or a stable 30fps for heavy scenes with adaptive quality).

Audit a codebase with `python scripts/lighting_tools.py audit-three <dir>`: it detects the `three` version and checks tone mapping, color space, IBL, shadow setup, light intensities and disposal.
