# Game UI and Game Feel

HUDs, menus and focus navigation that work on every screen and input device, plus the feedback layer ("juice") that makes actions read. Distilled from game-ui-ux (with its layout-and-flow reference) and game-feel (with its feedback-recipes reference). Snippets in the sources targeted Godot 4.x and Unity 6 LTS; check the project's engine version.

## Part A: Game UI

### Workflow

1. **Inspect first:** stretch or CanvasScaler settings, theme, fonts, screen-switching code, target input devices.
2. **Lay out with anchors and containers.** Anchor to edges, corners or centre; let rows, columns and grids place children. Hard-coded positions are correct at one resolution only.
3. **One scaling policy for the whole UI:** a reference resolution (usually 1920x1080) that scales to fit, plus an aspect rule: `expand` with HUD corners anchored outward (default) or letterbox when a fixed frame is essential.
4. **Safe area:** inset critical UI (health, timers, prompts) to the platform safe area; decorative art may bleed. Reapply on resize and orientation change.
5. **Gamepad navigable:** one control focused when a screen opens, explicit neighbours where the engine guesses wrong, a focus style distinct from hover, focus trapped inside modals.
6. **Screens as a stack:** push overlays, pop for back; only the top screen takes input; the screen below regains its previous focus.
7. **Event-driven HUD:** subscribe to `health_changed`, `score_changed`; set the initial value once on connect (signals do not replay). Never poll game state every frame.
8. **Verify:** a headless script opens each screen and fails if nothing has focus (Godot `get_viewport().gui_get_focus_owner()`, Unity `EventSystem.current.currentSelectedGameObject`); a size sweep at 1280x720, 2560x1080 and 1080x2340 with screenshots; then ask the user to play with the mouse unplugged.

### Scaling settings

- **Godot:** Stretch mode `canvas_items`, aspect `expand` (or `keep` to letterbox), scale mode `integer` for crisp pixel-art UI, `fractional` otherwise; `keep_width`/`keep_height` to pin an axis.
- **Unity:** `CanvasScaler` = Scale With Screen Size, reference 1920x1080, Match Width Or Height with match 0.5 (1.0 if vertical must never clip, 0.0 if horizontal), reference pixels per unit 100.

### Safe area

Godot `DisplayServer.get_display_safe_area()`; Unity `Screen.safeArea`. Recompute on size or orientation change, cache the last applied rect, and remember TV overscan margins.

### Focus navigation

Initial focus on open; explicit neighbours for predictable movement; visible focus independent of color; intentional wrap or stop at list ends; modal focus trap (disable or block controls behind it); mouse and gamepad coexist (moving the mouse may change selection, but never clear focus).

### Diegetic vs non-diegetic

Diegetic UI (in-world screens, ammo on the weapon) adds immersion but must stay legible; keep critical information non-diegetic or duplicated. Spatial and meta UI (damage vignettes, markers) should not hide gameplay.

### Accessibility and localization

Scalable text (at least 28px at 1080p for body text on TV distance), colorblind-safe indicators (shape plus color), remappable controls, subtitles with speaker names and background, hold/toggle options, no time-critical text. Layouts that grow for 30-40% longer translations, no text baked into images, right-to-left support where targeted.

For HUD and menu art and icons see [game-and-editorial-assets.md](game-and-editorial-assets.md).

## Part B: Game feel (juice)

Feedback sells an action: several small, brief, exaggerated responses fired together on one event. Juice never changes the simulation: shake moves the camera, hit-stop scales time, neither moves bodies or stalls gameplay logic.

### Workflow

1. **Find event hooks** (`hit`, `landed`, `picked_up`, `died`); add signals or C# events if missing; never poll.
2. **Assign each event a tier** and fire the bundle from one `feedback(tier, position)` call so the game stays proportional.
3. **Start with 2-3 channels** (sound, particles, shake), playtest, add channels until the event reads. Keep hit-stop and shake for impacts.
4. **Ease everything that moves:** overshoot (`back`) for pops, ease-out for settling, ease-in only for anticipation.
5. **Decide what runs during hit-stop:** time scale slows timers, tweens and delta; shake decay and UI tweens use real time.
6. **Ship accessibility toggles:** shake 0-100%, reduce flashing, reduce camera motion.
7. **Verify:** fire the event twice 30ms apart and assert time scale returns to 1.0 after the longer stop, trauma reaches 0 within `1 / decay` seconds, and every scale tween ends exactly at rest. Then playtest for readability, nausea and input responsiveness.

### Tiers

| Tier | Trauma | Hit-stop | Particles | Extra | Examples |
|---|---|---|---|---|---|
| Small | 0.10-0.20 | none | 0-4 | tick SFX | footstep, coin, UI hover |
| Medium | 0.30-0.50 | 0.04-0.06s | 6-12 | flash | normal hit, landing, pickup |
| Large | 0.70-1.00 | 0.10-0.15s | 20-40 | flash, zoom, number | crit, boss hit, death, explosion |

### Trauma shake model

Keep one `trauma` value in [0, 1]. Events add trauma; it decays linearly each frame. Shake amount = `trauma^2` (or `^3`) so small events barely nudge and big ones punch, and shake always ends. Offset and roll = `max * shake * noise(t)` using noise or summed sines, never a new random value per frame (that buzzes). Starting points: max offset 8-16px x, 6-10px y; max roll 0.05-0.12 rad; decay 1.0-1.5 per second; per-hit trauma 0.15 (light) to 0.8 (heavy).

### Easing cheat sheet

| Goal | Ease | Godot Tween |
|---|---|---|
| Pop in | overshoot | `TRANS_BACK`, `EASE_OUT` |
| Bouncy landing | bounce / elastic | `TRANS_ELASTIC` / `TRANS_BOUNCE`, `EASE_OUT` (sparingly) |
| Settle | ease-out | `TRANS_CUBIC` / `TRANS_QUAD`, `EASE_OUT` |
| Anticipation | ease-in | `TRANS_CUBIC`, `EASE_IN` |
| Smooth A to B | ease-in-out | `TRANS_SINE`, `EASE_IN_OUT` |

Unity has no built-in tween library: use `Vector3.SmoothDamp`, `Mathf.SmoothStep` or hand-rolled eases in coroutines, Animator curves, or the tween package the project already has. The curve choice stays the same regardless of tool. The same curves are available in `scripts/gif_builder.py` (`interpolate(start, end, t, "back_out")`) for 2D demo animations.

### Other feedback channels

- **Flash:** tint white for 1-3 frames, then tween back.
- **Knockback:** short clamped impulse away from the hit normal plus a brief control lockout.
- **Number pop:** rises, fades and eases out with random horizontal drift so stacked hits fan out.
- **Particles:** short pooled bursts at the contact point.
- **Squash and stretch:** preserve volume (`x * y` roughly constant), return exactly to rest.
- **Sound:** layered, pitch-randomized slightly; time scale does not slow audio, so keep long freezes short.

### Pitfalls

Shaking the body instead of the camera; per-frame random offsets; hit-stop that never ends (timers that ignore or obey time scale incorrectly); overlapping hit-stops restoring time early; shake frozen off-centre during hit-stop; UI tweens crawling during hit-stop (set them to ignore time scale); hit-stop on every frame of a multi-hit attack; juice that never returns to rest; over-juicing routine actions; feedback that blocks input; flashing more than three times per second.
