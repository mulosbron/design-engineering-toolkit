# Apple HIG: Foundations, Platforms, Patterns, Inputs and Technologies

Distilled from hig-project-context, hig-foundations, hig-platforms, hig-patterns, hig-inputs and hig-technologies (based on Apple's Human Interface Guidelines). Component-level rules are in [apple-hig-components.md](apple-hig-components.md). The HIG changes with each OS release; check developer.apple.com/design/human-interface-guidelines for the current version before citing exact values.

## Shared project context

Before giving Apple-platform design advice, look for `.claude/apple-design-context.md`. If it is missing, discover what you can and ask only for the rest, then write the file so later work can reuse it.

Discover from: `README.md` (product, platforms), `Package.swift` / `.xcodeproj` (platforms, minimum OS, dependencies), `Info.plist` (category, capabilities, orientations), imports (SwiftUI vs UIKit/AppKit, HealthKit, CloudKit, ARKit), `Assets.xcassets` (color sets, icons, dark variants), and existing accessibility modifiers.

Record:

1. **Product:** one-sentence purpose, category, stage (concept, development, shipped, redesign).
2. **Platforms:** iOS, iPadOS, macOS, tvOS, watchOS, visionOS; minimum OS versions; universal or per-platform.
3. **Stack:** SwiftUI, UIKit, AppKit or mixed; single-window, multi-window or document-based; Apple technologies in use.
4. **Design system:** system defaults or custom; brand colors, fonts, icon style; dark mode and Dynamic Type status.
5. **Accessibility target:** baseline, enhanced or comprehensive; specific needs (VoiceOver, Switch Control, hearing).
6. **Users and constraints:** audience, contexts of use, localization, known pain points.

## Foundations

1. **Content over chrome:** reduce clutter; system materials and subtle separators instead of heavy borders and backgrounds.
2. **Accessibility from the start:** VoiceOver, Dynamic Type, Reduce Motion, Increase Contrast, Reduce Transparency, Switch Control, Voice Control. Minimum contrast 4.5:1 for text (7:1 preferred for small text).
3. **System colors and materials:** semantic colors (`label`, `secondaryLabel`, `systemBackground`, `secondarySystemBackground`, `separator`, `tint`) adapt to light/dark, increased contrast and vibrancy. Custom colors need light, dark and high-contrast variants in the asset catalog.
4. **Platform fonts and symbols:** SF Pro (SF Compact on watchOS), SF Mono, New York for serif. Use text styles so Dynamic Type works; minimum 11pt. SF Symbols for icons (match weight and scale to adjacent text; use rendering modes: monochrome, hierarchical, palette, multicolor).
5. **Platform conventions:** direct manipulation and immediate feedback.
6. **Privacy:** ask for permission only when needed, explain why in the purpose string, give value first, collect minimal data.
7. **Internationalization:** text expansion, right-to-left mirroring (mirror directional icons, not logos or media controls), locale-aware dates and numbers.
8. **Purposeful motion:** animation conveys meaning and spatial relationships; honor Reduce Motion with crossfades.

Other foundations covered by the HIG: app icons (single layered source, platform masks applied by the system, no text or photos, recognizable at small sizes), branding (brand through color and tone, not by overriding system controls), images (provide @2x/@3x or vector, HDR where supported), layout (safe areas, layout margins, readable content width, size classes), materials (thin to ultra-thick blur; Liquid Glass on recent OS versions for controls and navigation layered over content), spatial layout for visionOS (comfortable depth, content within the field of view), immersive experiences, and inclusion (people-first language, diverse imagery).

## Platforms

| Platform | Identity | Key conventions |
|---|---|---|
| **iOS** | Touch-first, handheld, one-handed | Tab bar + navigation stacks, swipe back, sheets, safe areas, 44pt targets |
| **iPadOS** | Expanded canvas | Sidebars and multi-column (`NavigationSplitView`), Split View, Slide Over, Stage Manager, pointer and keyboard support, Apple Pencil |
| **macOS** | Pointer and keyboard, dense information | Menu bar holds every command, toolbars, keyboard shortcuts, resizable multiple windows, hover states |
| **tvOS** | Remote and focus, viewed from distance | Focus engine, large text, parallax lockups, simple linear navigation, Menu/Back button behaviour |
| **visionOS** | Spatial | Windows, volumes and immersive spaces; eyes to target, indirect pinch to act; ornaments for toolbars; comfortable placement; 60pt target spacing |
| **watchOS** | Glanceable and brief | Short interactions, Digital Crown, complications, Smart Stack widgets, haptics |
| **Games** | Own interaction model | Still respect system UI: notifications, Game Center, controllers, accessibility settings |

Do not port a design between platforms unchanged; adapt navigation, density and input.

## Interaction patterns

1. **Minimize modality:** only when attention is critical, a task must be completed or abandoned, or unsaved changes are at stake. Always provide a clear dismiss.
2. **Clear feedback:** visible, audible or haptic for every action; determinate progress when possible.
3. **Undo over confirmation:** make destructive actions reversible when possible; confirm only what cannot be undone.
4. **Launch quickly:** a launch screen that matches the first screen (no logo splash); restore previous state.
5. **Defer sign-in:** let people explore first; offer Sign in with Apple and passkeys.
6. **Brief onboarding:** at most about three screens, skippable; teach in context.
7. **Progressive disclosure:** essentials first, details on demand.
8. **Respect attention:** consolidated, user-controlled notifications; never marketing via notifications.

Also covered: charting data (accessible charts with Audio Graphs), collaboration and sharing (share sheet, activity views), drag and drop (spring-loading, multi-item, clear drop targets), entering data (prefill, appropriate keyboards, autofill), file management (document browser), going full screen, loading (show content as it arrives, placeholders), managing accounts (account deletion must be available in-app), modality, notifications, offering help, playing audio/video (respect silent mode and interruptions), ratings and reviews (system prompt at natural moments, never after errors), searching, settings (in-app for frequent options, Settings app for rare ones), undo and redo (shake to undo on iPhone, Cmd-Z), workouts and live activities.

## Inputs

- **Multiple input methods:** touch, pointer, keyboard, Pencil, voice, eyes, hands, game controllers; consistent feedback for each.
- **Gestures:** tap to activate, swipe to scroll or navigate, pinch to zoom, long press for context menus, drag to move, edge swipe for back. Use system gesture recognizers; make custom gestures discoverable and give them visible alternatives; never override system gestures (Home indicator, Control Center, Notification Center edges).
- **Apple Pencil:** pressure, tilt, hover; finger pans while Pencil draws when appropriate; support Scribble in all text fields; double-tap/squeeze actions configurable.
- **Keyboards:** standard shortcuts (Cmd-C/V/Z/F), custom ones discoverable (iPadOS Cmd overlay, macOS menus); full keyboard navigation and logical focus order; move content out of the way of the software keyboard.
- **Game controllers:** extended gamepad profile, sensible defaults, remapping, on-screen fallback controls.
- **Pointer and trackpad:** hover effects, pointer shape adapts to targets, two-finger scroll, pinch, swipe.
- **Digital Crown:** primary scrolling and value adjustment on watchOS with haptic detents.
- **Eyes and hands (visionOS):** targets at least 60pt including spacing, hover highlights from gaze, no custom gaze-dwell activation.
- **Focus (tvOS, keyboard):** clear focus appearance, predictable movement, no focus traps.

## Technologies

| Area | Guidance |
|---|---|
| Siri and App Shortcuts | Natural, predictable phrases; complete quickly; confirm results; support recovery |
| Apple Pay and in-app purchase | Standard Apple Pay buttons; never ask for card details when Apple Pay is available; describe what is being purchased and recurring terms clearly |
| HealthKit, CareKit, ResearchKit | Explain the benefit before requesting access; request only needed data types; encouraging tone; clear consent flows |
| HomeKit / Matter | Immediate response, clear device state, graceful connectivity errors |
| ARKit | Use AR only when spatial context adds value; coach setup (surface, lighting, space); always provide an exit |
| Machine learning and generative AI | Enhance without surprising; attribute AI-generated content; let people edit, reject and give feedback; handle sensitive content responsibly |
| Sign in with Apple, passkeys, ID Verifier | Sign in with Apple as a top option with standard button styles; respect email hiding; guided verification flows; do not store more identity data than needed |
| Live Activities, widgets, App Clips, iCloud, CarPlay, SharePlay, Wallet, Maps, Photos, Tap to Pay | Follow each technology's system patterns; see component and system-experience rules in [Apple HIG components](apple-hig-components.md) |

## Review checklist for Apple-platform UI

- [ ] Uses system navigation and controls appropriate to the platform.
- [ ] Dynamic Type works up to the accessibility sizes without truncating essential content.
- [ ] Light, dark and increased-contrast appearances checked.
- [ ] VoiceOver labels, traits and order verified; Reduce Motion and Reduce Transparency honored.
- [ ] Safe areas respected; no interactive content under the status bar or Home indicator.
- [ ] Permissions requested in context with clear purpose strings.
- [ ] Destructive actions are undoable or explicitly confirmed with a destructive-styled button.
