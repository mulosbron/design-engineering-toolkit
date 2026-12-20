# Video, GIF, Screenshots and Presentations

Programmatic video, product walkthroughs, screen recordings, marketing screenshots, animated GIFs and AI-assisted slides. Distilled from remotion, remotion-best-practices (rule set), screenstudio-alt, screenshots, slack-gif-creator, videodb and nanobanana-ppt-skills. Motion principles are in [Motion and Micro-interactions](motion-and-micro-interactions.md).

## Remotion (React video)

Templates: [`tools/remotion-bar-chart.tsx`](../tools/remotion-bar-chart.tsx), [`tools/remotion-typewriter.tsx`](../tools/remotion-typewriter.tsx), [`tools/remotion-word-highlight.tsx`](../tools/remotion-word-highlight.tsx).

Core rules:

- **Everything derives from the frame.** Use `useCurrentFrame()` and `useVideoConfig()` (`fps`, `width`, `height`, `durationInFrames`). Do not use CSS transitions, CSS animations, `setTimeout` or `requestAnimationFrame`; they do not render deterministically.
- Animate with `interpolate(frame, [in, out], [from, to], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing })` and `spring({ frame, fps, config })`.
- Express timing in seconds times `fps`, not raw frame numbers.
- Structure with `<Composition>` (id, component, duration, fps, size, default props validated with a Zod schema), `<Sequence from durationInFrames>` and `<Series>` for back-to-back scenes; `@remotion/transitions` (`<TransitionSeries>`) for fades, slides and wipes; `calculateMetadata` for duration derived from data or media.
- Assets: put files in `public/` and reference them with `staticFile()`; use `<Img>`, `<OffthreadVideo>`/`<Video>` and `<Audio>` (trim, volume curves, playback rate) so rendering waits for loading; load fonts with `@remotion/google-fonts` or `@remotion/fonts` before rendering.
- Captions: transcribe or import SRT, show TikTok-style pages with word highlighting; keep captions inside safe areas.
- 3D with `@remotion/three` (`<ThreeCanvas>`), Lottie with `@remotion/lottie`, charts by animating values from frame, measuring text with `@remotion/layout-utils`.
- Preview with `npx remotion studio`; render with `npx remotion render <id> out/video.mp4` (stills with `remotion still`). Rendering large videos is CPU-heavy; Lambda rendering costs money.

### App walkthrough videos

1. Collect screens (exported designs or screenshots) in order with titles and a one-line purpose each.
2. Script: hook (2-3 seconds), 3-6 feature beats, call to action; 30-60 seconds for social, longer for docs.
3. Per beat: screen in a device frame, a zoom or pan toward the relevant area, a short text overlay, a transition.
4. Keep text on screen long enough to read (about 3 words per second plus 1 second).
5. Export 16:9 for web and docs, 9:16 for social, with captions burned in or as a sidecar file.

## Screen recording polish

- Capture input events while recording (cursor at 60Hz, clicks, keys); auto-zoom and cursor smoothing need them and cannot be recovered from pixels later.
- Post-production: speed up idle sections (freeze detection works without events), spring-physics camera zoom toward click regions with tunable frequency and damping, render from the original high-resolution frames with Lanczos downscaling, 60fps, horizontal and 9:16 versions.
- Hide secure input, notifications and personal data before sharing.
- Tune zoom feel with the lookdev loop in [Lookdev and Visual Tuning](lookdev-and-visual-tuning.md); the owner's eye has the final say.

## Marketing screenshots

- Capture with Playwright at true HiDPI (`deviceScaleFactor: 2`), at a fixed viewport (for example 1440x900) with realistic seed data, logged-in state where needed and no dev overlays.
- Pick 3-10 key features; wait for network idle and fonts; hide cookie banners; capture light and dark if both ship.
- Frame them consistently (device frames or plain backgrounds), add short headlines, export PNG and WebP. App store screenshots follow each store's required sizes.

## Animated GIFs

Use [`scripts/gif_builder.py`](../scripts/gif_builder.py) (needs pillow, numpy, imageio, imageio-ffmpeg):

```bash
python scripts/gif_builder.py demo out.gif --size 128 --frames 12
python scripts/gif_builder.py validate out.gif --emoji
```

The module also offers easing functions (`linear`, `ease_in`, `ease_out`, `ease_in_out`, `bounce_*`, `elastic_*`, `back_*`), frame composition helpers (gradients, shapes, text) and a `GIFBuilder` that optimizes colors and removes duplicate frames.

Slack and chat constraints:

| Type | Size | FPS | Colors | Duration |
|---|---|---|---|---|
| Emoji GIF | 128x128 | 10-30 | 48-128 | under about 3 seconds |
| Message GIF | 480x480 | 10-30 | 48-128 | short loop |

Make graphics polished: lines at least 2px, gradients and layered shapes for depth, highlights and glows, smooth easing, seamless loops (last frame flows into the first). Do not rely on emoji fonts.

## Video understanding and editing services (VideoDB)

Hosted services can ingest files, URLs, live streams or desktop sessions, build visual, spoken and keyword indexes, return timestamped moments with playable evidence, create clips from search results, generate or translate subtitles, add overlays, music and voiceover, and transcode. They are paid and upload media to a third party: confirm consent and data sensitivity first, and keep the API key in the environment.

## Presentations

- One idea per slide; headline states the takeaway; at most about 6 lines of text; visuals carry the explanation.
- Consistent theme: pick from [`tools/themes.json`](../tools/themes.json) (10 palette and font pairings) or the brand tokens; one accent color; 16:9.
- AI-assisted decks: analyze the source document into an outline first, then generate styled images per slide with one consistent style prompt, and keep text editable (not baked into images).
- Charts follow [Data Visualization and Diagrams](data-visualization-and-diagrams.md); diagrams in Mermaid export to SVG.
- For PPTX or PDF output use the available document tools; check contrast and font embedding.
