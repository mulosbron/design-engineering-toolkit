# Apple HIG: Components and System Experiences

Rules for Apple-platform components. Distilled from hig-components-content, -controls, -dialogs, -layout, -menus, -search, -status and -system. Read [Apple HIG: Foundations, Platforms, Patterns, Inputs and Technologies](apple-hig-foundations-and-patterns.md) first. Prefer the system component; build custom only when the system cannot express the need, and then match its accessibility behaviour.

## Content

- Adapt to every size, orientation and multitasking configuration (Auto Layout, size classes, `ViewThatFits`).
- **Charts (Swift Charts):** one clear message per chart; accessible with Audio Graphs and VoiceOver descriptions; consistent colors; label axes; interactive selection where it helps.
- **Collections and lists:** lazy loading, cell reuse, prefetching; logical VoiceOver order; tvOS uses large lockups with parallax, iOS compact cells.
- **Image views:** alt text (`accessibilityLabel`) for meaningful images; appropriate content mode; placeholders while loading.
- **Web views:** only for web content, not to fake native UI; provide navigation controls when browsing.
- **Activity views (share sheet):** standard share sheet with relevant custom activities only.
- Other content components: color wells (macOS), image wells, lockups (tvOS).
- Every content area has a designed empty state with guidance.

## Selection and input controls

| Control | Use | Rules |
|---|---|---|
| Toggle | Binary on/off | Immediate effect in settings-style screens; commits on confirmation inside modal forms |
| Segmented control | 2-5 mutually exclusive options of similar importance | Short labels or icons, not both mixed; not for navigation between unrelated views |
| Slider | Continuous values where precision is not critical | Min/max labels or icons; live feedback |
| Stepper | Small precise adjustments | Show current value next to it; sensible min/max |
| Picker / date picker | Long option lists, dates, times | Inline, compact or wheel styles depending on space |
| Text field | Short single-line input | Matching keyboard type, content type for autofill, clear button, secure entry for passwords |
| Text view | Multi-line input | Scrolls; supports Dynamic Type |
| Combo box, token field, gauge, rating indicator, label | Specialized | Follow platform styles; gauges show value in context |

Always show the current state clearly; never rely on color alone for selection.

## Presentation (dialogs)

- **Alerts:** sparingly, for critical information, destructive confirmations or required acknowledgment. Short title, brief optional message, specific verb buttons ("Delete", "Save"), destructive style for destructive actions, a Cancel option, and Cancel as the default (bold) when the action is destructive. Never use alerts for marketing or routine success.
- **Sheets:** focused tasks that keep context (create, edit, compose). Use detents (medium, large) on iPhone; include Cancel/Done; confirm before discarding edits.
- **Popovers:** non-modal on iPad and Mac, anchored to the trigger, dismissed by tapping outside; adapt to sheets on iPhone.
- **Action sheets / confirmation dialogs:** choosing among actions, especially when one is destructive; on iPhone from the bottom, on iPad as a popover.
- **Digit entry views:** codes and PINs with clear field count.
- Before reaching for a modal, consider inline presentation or making the action undoable.

## Layout and navigation

- Organize hierarchically: sidebars for top-level sections, lists for browsing, detail views for content.
- **Tab bars (iPhone):** flat navigation between 3-5 peer sections; never hide on scroll in ways that confuse; do not use for actions. On recent OS versions tab bars can minimize and float over content.
- **Sidebars and split views (iPad, Mac, visionOS):** `NavigationSplitView`, two or three columns that collapse to a stack on compact widths.
- **Navigation bars:** title (large title for top-level screens), back button with the previous title, up to a few trailing actions.
- **Scroll views:** paging for discrete units, pull-to-refresh where appropriate, respect safe areas.
- **Windows and panels (macOS):** resizable windows with sensible minimum sizes; panels for auxiliary controls.
- **Ornaments (visionOS):** toolbars and tab bars attached outside the window edge.
- Other layout components: boxes, column and outline views (macOS), tab views, lists and tables (grouped, inset grouped, plain; swipe actions with full-swipe only for non-destructive or undoable actions).
- Keep navigation predictable: people always know where they are, how they got there and how to go back.

## Menus and buttons

- Standard button styles (bordered prominent for the primary action, bordered, borderless/plain, glass on recent OS versions); one prominent button per view.
- **Toolbars:** the most frequent actions; group related items; use SF Symbols with labels available.
- **macOS menu bar:** every command reachable from it with standard ordering (App, File, Edit, Format, View, Window, Help) and shortcuts; toolbars and context menus supplement it.
- **Context menus:** secondary actions relevant to the item; never the only place a command lives; destructive items last and styled destructive.
- **Pop-up buttons:** choose exactly one option (shows current selection). **Pull-down buttons:** a list of commands (no selection).
- **Action button:** consolidates related actions behind one icon (macOS, iPadOS).
- **Disclosure controls:** show or hide additional content; triangle for lists, button for sections.
- **Edit menus:** standard cut/copy/paste/select plus relevant custom items.
- **Dock menus (macOS):** short, frequently useful commands.

## Search and navigation controls

- **Search fields:** where people expect them (top of the list, toolbar or navigation bar); show results as people type; suggestions and recent searches; scope bars to narrow large result sets; a helpful empty state with corrections or alternatives; Cmd-F activates search.
- **Page controls:** position in a flat sequence of equal pages (onboarding, galleries); not for hierarchy; keep the page count modest.
- **Path controls (macOS):** show meaningful path segments; each segment is clickable.

## Status

- Show progress for operations longer than a second or two. Determinate bars when the duration or percentage is known (downloads, uploads); indeterminate spinners when unknown. Prefer determinate.
- Place progress where the content will appear; do not stack multiple indicators; describe the operation when it helps.
- **Status bar:** keep visible except in immersive contexts (full-screen media, games, AR); match its style to the content; never place interactive content behind it; restore it promptly.
- **Activity rings:** only for Move/Exercise/Stand-style progress data from HealthKit, using Apple's ring colors and rules; do not imitate them for unrelated data.

## System experiences

| Surface | Rules |
|---|---|
| **Widgets** | Glanceable, relevant subset of content; each size has its own layout (not a scaled copy); deep-link on tap to the relevant content; update on a sensible timeline; support Lock Screen, StandBy, tinted and clear appearances where applicable; no ads |
| **Live Activities** | Events with a clear start and end (delivery, score, ride, timer); designs for Dynamic Island compact, minimal and expanded, plus Lock Screen; stay current; end promptly |
| **Notifications** | Only information people care about; no promotions; actionable and self-contained; appropriate interruption level (passive, active, time-sensitive, critical only when warranted); group with thread identifiers |
| **Complications and watch faces** | Tiny, glanceable data with the right family; update efficiently |
| **App Clips** | Fast, focused task; minimal or no sign-in (Sign in with Apple, Apple Pay); invite full app download after value |
| **App Shortcuts and Home Screen quick actions** | A handful of the most common tasks; clear titles and symbols |
| **Top Shelf (tvOS)** | Showcase content with full-bleed imagery |
| **Controls (Control Center, Lock Screen)** | Simple toggles or launch actions with clear state |

## Component review checklist

- [ ] System component used where one exists.
- [ ] State is visible and announced (VoiceOver value and traits).
- [ ] Destructive actions styled and placed to avoid reflexive taps, with Cancel available.
- [ ] Modals have a clear dismiss; sheets confirm before discarding changes.
- [ ] Layout adapts across size classes and multitasking.
- [ ] Empty, loading and error states designed for content and search.
