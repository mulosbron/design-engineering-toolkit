# Lookdev and Visual Tuning

Tuning what is judged by eye rather than by spec: interactive lookdev studios for the user, and a model-judged loop when an automatic judge is appropriate. Distilled from lookdev (connerkward/lookdev-studio-skill, MIT) and lookdev-auto (connerkward/lookdev-auto-skill, MIT).

## Part A: Lookdev studios (the user picks)

Use when the user says "lookdev", "dial in", "tune", "let me adjust", "compare variations", or when a visual decision is easier to choose by feel than to specify as a number.

### Two studio shapes

- **Visual-parameter lookdev:** the look is set by numbers or choices (color, type, layout, image treatment, animation, lighting, 3D). Controls are sliders, pickers, toggles and presets with a live preview.
- **Text and media lookdev:** the artifact is a document, copy or media set; the user edits, highlights, comments and annotates directly on it.

### What it covers

Image processing (dither, halftone, posterize, quantize, color grade), color (palette extraction with coverage, per-band pickers, curves, harmony presets, theme tokens), typography (font, size, weight, leading, tracking, measure), layout and spacing (draggable elements, rulers, snap), crop and framing (aspect-locked crop with production-size preview), animation (easing curve editor, duration, scrubber, replay), component variants side by side (hover, focus, disabled, loading, dark), icon parameters, lighting and materials for 3D (key intensity, environment, exposure, tone mapping, roughness), and AI-generated content (prompt plus parameters plus a regeneration grid).

### Rules

1. **Controls stay reachable while inspecting:** a sticky control bar (`position: sticky; top: 0` with a distinct background) or a hotkey-toggled fixed overlay. A control panel that scrolls out of view is an anti-pattern.
2. **Round-trip is mandatory:** every control state serializes to a settings JSON (copy and download), and the studio loads that JSON back. Text edits and annotations export as a structured diff or comment list the agent can apply.
3. **Coherent ranges:** bounds propagate (if max size changes, dependent sliders clamp), paired controls cannot cross (min never exceeds max), sensible defaults are marked, and reset is always available.
4. **Preview at real size and in context;** show before/after or A/B where useful; label variants with their parameter values.
5. **3D lookdev:** when the camera orbits, show an orientation gizmo and offer reset-camera and fixed camera presets so screenshots are comparable.
6. Keep the studio a single self-contained HTML file or a dev-only route, separate from production code; apply the chosen values back to tokens or source.

### Workflow

1. Identify the parameters that actually change the look; set ranges from the design direction.
2. Build the studio with live preview, labels and the settings JSON round-trip.
3. Let the user tune; ask them to paste or save the JSON.
4. Apply values to `DESIGN.md` tokens, CSS variables, material settings or the rig preset, then remove or gate the studio.

## Part B: Model-judged loop (lookdev-auto)

Use when "looks right" is the criterion, there is no cheap numeric metric, and the judgment is not purely the user's taste: animation easing and timing, camera or zoom feel, grade consistency, legibility.

### Loop

1. **Render N labeled variants into one artifact** (a contact sheet for images; a labeled sequence for motion) with parameters burned into the image ("A, 2.2Hz, damping 0.5").
2. **One model call with structured output:** send the artifact and an explicit rubric (what good, too much and too little look like); ask for JSON like `{"ratings": {"A": 7}, "best_so_far": "C", "suggest": [[p1, p2]]}`.
3. **Coarse to fine:** round 1 wide spread, round 2 the suggestions plus the current best; usually converges in two rounds.
4. **Stop when sufficient** (best rated high, suggestions cluster) and apply the winner.

### Savings and quality

- One artifact per round, not one call per variant.
- Short representative samples (3-5 seconds, one frame, one component); render the full asset once at the end.
- Cap at about 5-6 variants; keep spacing perceptible.
- Include calibration anchors each round: one deliberately bad, one safe default.
- State the rubric before showing variants; do not ask "which do you like".
- Use the cheapest judge that can see the failure: an image model for spatial qualities, a video model only for temporal ones.
- Reuse renders across rounds; exit early when round 1 is already excellent.

### When not to use it

- A real numeric metric exists (contrast ratio, frame time, file size): optimize that directly. Contrast, for example, is checked with `python scripts/design_audit.py contrast`.
- The decision is the user's taste or brand: show variants in a studio (Part A) and let them choose.
- Only one or two variants: look yourself.

The model's pick is an opinion. Compare the winner with the safe default before committing. Vision models notice gross differences reliably and fine ones poorly. Calling hosted vision or video models may cost money; confirm with the user first (see [AI Image Generation and Image Sourcing](ai-image-generation.md) for provider rules).
