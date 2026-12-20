# Mobile and Native UI

Touch-first design and native implementation for iOS, Android, React Native/Expo and Flutter. Distilled from mobile-design (and its touch, navigation, performance, typography, color, testing and platform references), building-native-ui, expo-tailwind-setup, expo-ui-jetpack-compose and android-jetpack-compose-expert. Apple-specific guidance continues in [Apple HIG: Foundations, Platforms, Patterns, Inputs and Technologies](apple-hig-foundations-and-patterns.md) and [Apple HIG: Components and System Experiences](apple-hig-components.md).

**Core law:** mobile is not a small desktop. Think constraints first (touch, thumb reach, battery, network, interruptions), aesthetics second.

## Mobile Feasibility and Risk Index (MFRI)

Score 1-5: platform clarity, interaction complexity, performance risk, offline dependence, accessibility risk.
`MFRI = (platform clarity + accessibility readiness) - (interaction complexity + performance risk + offline dependence)`, range -10 to +10.

| MFRI | Action |
|---|---|
| 6-10 | Proceed normally |
| 3-5 | Add performance and UX validation |
| 0-2 | Simplify interactions or architecture |
| below 0 | Redesign before building |

Always confirm the target platform (iOS, Android, both) before designing.

## Touch

| Platform | Minimum target | Recommended |
|---|---|---|
| iOS | 44x44pt | 48pt+ |
| Android | 48x48dp | 56dp+ for primary |
| WCAG 2.2 | 24x24 CSS px (44 recommended) | |
| Critical actions | | 56-64px |

- Visual size can be smaller than the hit area: icon buttons 24-32px visual, 44-48px hit area; list rows 48-56px tall; checkboxes 20-24px visual, 44-48px tap area.
- At least 8px between adjacent targets.
- **Thumb zone:** primary CTA bottom center/right, tab bar at the bottom, FAB bottom right, infrequent navigation at the top, destructive actions away from the easy zone.
- Every gesture has a visible alternative (swipe-to-delete also has a menu item).
- Touch feedback within about 50ms (pressed state, ripple, highlight); haptics for confirmations and selections, sparingly.

## Navigation

| Pattern | Use |
|---|---|
| Tab bar (3-5 items) | Top-level sections; preserve each tab's stack and scroll position |
| Stack | Drill-down; native back behaviour (swipe back on iOS, system back on Android) |
| Modal sheet | Short focused tasks (`.sheet` / bottom sheet) |
| Full-screen modal | Complex forms, onboarding |
| Alert / dialog | Confirmations only |
| Action sheet / menu | Choosing among options |
| Drawer | Many secondary destinations; avoid as the only top-level nav |

- Plan deep links from day one with a clear URL structure; every deep-linked screen can be reached and exited sensibly.
- Persist navigation state across restarts when users expect it.
- Use platform-default transitions; shared-element transitions only where they clarify continuity.
- Anti-patterns: more than 5 tabs, hamburger as the only navigation, nested modals, hijacked back button, losing form input on navigation.

## Typography and color

- **iOS (SF Pro, Dynamic Type mandatory):** Large Title 34pt bold, Title 1 28, Title 2 22, Title 3 20 semibold, Headline 17 semibold, Body 17, Callout 16, Subhead 15, Footnote 13, Caption 12/11.
- **Android (Roboto, Material 3 scale in sp):** Display 57/45/36, Headline 32/28/24, Title 22/16/14, Body 16/14/12, Label 14/12/11. Respect the user's font scale.
- Support system light/dark modes; Android dynamic color (Material You) where the brand allows; semantic color roles instead of raw values.
- Test with the largest accessibility text sizes; layouts must grow, wrap or scroll, never clip.

## Performance

### React Native
- Never render long lists in `ScrollView`; use `FlatList` or **FlashList**.
- List checklist: `React.memo` row components, `useCallback` for `renderItem`, stable `keyExtractor` (never the index), `getItemLayout` for fixed heights, tuned `windowSize` / `maxToRenderPerBatch`, `removeClippedSubviews` on Android.
- Animations on the UI thread: Reanimated worklets or `useNativeDriver: true`; animate `transform` and `opacity` only.
- Clean up listeners, timers and subscriptions; remove `console.log` from production; avoid inline functions and objects in hot paths.
- Optimize images (sizes, caching with `expo-image`).

### Flutter
- Avoid `setState` high in the tree; use targeted state (Riverpod, Provider, Bloc) and `const` constructors.
- `ListView.builder` for long lists; `RepaintBoundary` around expensive animated widgets; dispose controllers.

### Both
- 60fps budget (16ms per frame; 8ms on 120Hz screens). Profile on a mid-range Android device, not only a flagship.
- Battery: batch network work, avoid polling, stop location and animation when off-screen.
- Offline: cache what users need, show offline state, queue mutations when the product needs it.

Run `python scripts/mobile_audit.py <dir>` for a static scan of touch targets, list usage, animation drivers, tab counts and other rules above.

## Expo and React Native

- **Try Expo Go first** (`npx expo start`). Custom builds (`npx expo run:ios|android`, `eas build`) are needed only for local Expo modules, Apple targets (widgets, app clips, extensions), third-party native modules not in Expo Go, or native config that `app.json` cannot express.
- Expo Router for file-based navigation; native tabs and headers for platform feel; `expo-image`, `expo-haptics`, `expo-blur`, `expo-glass-effect` (iOS 26 Liquid Glass) for native effects; Reanimated and Gesture Handler for interaction.
- Respect safe areas (`react-native-safe-area-context`), keyboard avoidance, and the platform's back behaviour.

### Tailwind v4 in Expo (react-native-css + NativeWind v5)

1. Install `tailwindcss`, `@tailwindcss/postcss`, `react-native-css`, `nativewind@5`; add a `lightningcss` resolution if the package manager reports conflicts. Autoprefixer is not needed; PostCSS ships with Expo.
2. `metro.config.js`: wrap the default config with NativeWind's Metro helper pointing at `src/global.css`.
3. `postcss.config.mjs`: `{ plugins: { "@tailwindcss/postcss": {} } }`.
4. `src/global.css`: `@import "tailwindcss";` plus `@theme` tokens.
5. No Babel preset is needed; remove old NativeWind Babel config.
6. Because react-native-css needs explicit CSS-aware elements, export wrapped `View`, `Text`, `Pressable`, `Image` and animated components from one module (e.g. `src/tw/`) and import from there.

### Expo UI with Jetpack Compose (`@expo/ui/jetpack-compose`)

- APIs mirror Jetpack Compose and Material 3; components from `@expo/ui/jetpack-compose`, modifiers from `@expo/ui/jetpack-compose/modifiers`. Check the docs for the installed SDK version before using a component.
- Every Compose tree is wrapped in `Host` (`<Host matchContents>` for intrinsic size or `style={{ flex: 1 }}` to fill).
- Use `LazyColumn` for long native lists. A native rebuild is required after installing.

## Native Android with Jetpack Compose

- Compose BOM in `libs.versions.toml`; Material 3; type-safe Navigation Compose.
- MVVM/MVI: `ViewModel` exposes immutable `StateFlow<UiState>`; screens collect with `collectAsStateWithLifecycle()` and pass data down to stateless composables; events go up as lambdas.
- `remember` and `derivedStateOf` to avoid recomputation; mark UI state classes `@Immutable`/`@Stable` when they hold collections; `LaunchedEffect` for one-off effects; never sort or filter inside composition.
- `LazyColumn` with stable `key`s; preview composables with `@Preview` for light/dark and font scales.

## Mobile testing

- Test on real devices (small and large phones, a tablet, low-end Android), both orientations if supported, largest font size, screen reader (VoiceOver, TalkBack), slow and offline networks, interruptions (calls, backgrounding, permission dialogs).
- Automate with Detox or Maestro (React Native), `integration_test` (Flutter), Espresso / Compose UI tests (Android), XCUITest (iOS).
