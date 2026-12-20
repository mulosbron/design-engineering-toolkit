# AI Image Generation and Image Sourcing

Choosing a provider, writing prompts, editing and upscaling, and sourcing licensed photography. Distilled from image-studio, ai-studio-image, imagen, stability-ai, comfyui-gateway, the fal group (fal-generate, fal-image-edit, fal-upscale, fal-workflow, fal-platform, fal-audio), mmx-cli, runapi-cli and unsplash-integration. Provider model names and prices change often: confirm them in the provider's current docs before use. The old repo's API client scripts were not carried over; call providers through their official SDKs or CLIs.

## Ground rules

- **Paid services need consent.** Generation, editing, upscaling and video calls usually bill per request. State the provider, model, count and rough cost and wait for the user's yes before calling, especially for batches. Record `paid_services_allowed` in the design brief ([`tools/design-brief.schema.json`](../tools/design-brief.schema.json)).
- **Keys stay in the environment.** Read `FAL_KEY`, `GEMINI_API_KEY`, `STABILITY_API_KEY`, `RUNAPI_API_KEY`, `MINIMAX_API_KEY` and similar from environment variables or the provider's own login. Never print, log, commit or write keys into files, prompts or receipts, and never read `.env` files.
- **Generation is a production tool, not proof.** Inspect every output at its real size and context before using it.
- **Provenance:** keep provider, model, prompt, seed, date and license or terms beside each asset (the asset manifest in [Game Assets and Editorial Illustrations](game-and-editorial-assets.md) has fields for this).
- **Respect people and IP:** no imitation of living artists by name, no real people's likeness without consent, no trademarked characters or logos, label AI-generated imagery where the platform or law requires it.

## Provider choice

| Need | Good fit | Notes |
|---|---|---|
| Fast general text-to-image, many models behind one API | fal.ai | Queue-based API, image and video models, upscalers, editing, workflows |
| Photo-like people and lifestyle shots | Google Gemini image models (Imagen / Gemini image) | Natural-light, casual realism; strong at edits with reference images |
| Illustration, concept art, stylized and cinematic images; inpainting, outpainting, search-and-replace, background removal | Stability AI (SD 3.5, Ultra, Core) | Style presets; community license terms apply |
| Full local control, custom pipelines, LoRAs | ComfyUI (self-hosted) | Wrap with a gateway (queue, auth, caching, webhooks) for apps |
| Image, video, speech and music from one CLI | MiniMax `mmx` CLI | Use `--non-interactive --quiet --output json`; `--dry-run` to preview; `--async` for video |
| Many vendor models through one CLI with async tasks | RunAPI `runapi` CLI | Inspect the installer before running; check auth state first; tasks consume credits |
| Real photography | Unsplash (or other licensed stock) | Free license with attribution and API hotlinking rules |

Route by intent: a human photo goes to a photoreal model, art and illustration to a stylized model, edits of an existing image to an edit-capable model with the source as reference, and pure layout placeholders to no model at all (use a neutral placeholder or stock photo).

## Fal.ai patterns

- Client: `@fal-ai/client` (JavaScript) or `fal-client` (Python); auth with the `FAL_KEY` environment variable.
- Use the queue: `fal.subscribe(modelId, { input, logs: true })` waits with status updates; for long jobs submit with `fal.queue.submit` and poll or use a webhook.
- Model families: text-to-image (FLUX variants, Imagen, Stable Diffusion, Recraft and others), image editing (instruction edits, inpainting, background removal, style transfer), upscaling (image and video), text-to-video and image-to-video, audio (text-to-speech, speech-to-text).
- Workflows chain models (generate, then upscale, then remove background) as one JSON workflow; keep intermediate URLs for debugging.
- Platform APIs list models, pricing and usage; check pricing before batch runs.
- Download results immediately; hosted result URLs can expire.

## Prompt structure

Build prompts from blocks:

```
SUBJECT: who/what, action, expression
SETTING: place, time of day, weather
COMPOSITION: shot type (close-up, wide), angle, framing, aspect ratio, negative space for text
STYLE: medium (photo, 3D render, flat vector, watercolor), era, art direction keywords from the brief
LIGHT: key direction, quality (soft, hard), color temperature, mood
CAMERA (photo): lens (35mm, 85mm), depth of field, film or sensor character
PALETTE: brand colors by role
LOCKS (edits): what must not change
EXCLUDE: text, watermarks, extra limbs, logos, borders
```

- Photoreal "human" feel: phone-camera framing, imperfect natural light, slight grain, off-centre composition, real environments. Avoid plastic skin and over-perfect symmetry.
- Leave space for headlines when the image is a hero background.
- Text inside images is unreliable in many models; add text in HTML or design tools.
- Generate small batches (2-4), choose, then iterate with a seed or reference image for consistency.

## Editing and post-processing

- **Inpainting / search-and-replace:** mask or describe the region; state what stays unchanged.
- **Outpainting:** extend canvas for new aspect ratios.
- **Background removal:** check edges at 200% zoom; fix halos.
- **Upscaling:** upscale once from the best source; do not upscale compressed thumbnails; check for invented detail in faces and text.
- **Color matching:** grade toward the palette in [Color, Typography and Iconography](color-typography-and-iconography.md); run contrast checks for any text over images.

## Delivery for the web

- Export WebP or AVIF with a JPEG/PNG fallback where needed; responsive `srcset` and `sizes`; explicit width and height to prevent layout shift; lazy-load below the fold; `fetchpriority="high"` for the LCP hero.
- Meaningful `alt` text; empty `alt=""` for decorative images.
- Unsplash: search with descriptive art-directed keywords, filter by orientation and color, use dynamic parameters (`?w=1600&q=80&fit=crop&auto=format`), follow the API guidelines (attribution, download tracking endpoint when using the API).

## Self-hosted pipelines (ComfyUI)

Expose a gateway instead of the raw ComfyUI server: workflow templates with placeholders, a job queue with priorities, webhooks, result caching, storage backends, authentication and rate limiting. Validate workflow inputs, cap resolution and steps, and keep model licenses recorded.
