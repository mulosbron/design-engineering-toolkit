# UI States, Copy and Feedback

Every data-dependent surface needs loading, empty, error and success states, written in a clear product voice. Distilled from ux-feedback, ux-copy, react-ui-patterns and angular-ui-patterns.

## Core principles

1. **Never show stale UI:** show a loading indicator only when there is no data to display.
2. **Always surface errors:** never swallow an error silently.
3. **Optimistic updates** for low-risk actions so the UI feels instant; roll back with a clear message on failure.
4. **Progressive disclosure:** render what is ready; stream or defer the rest.
5. **Graceful degradation:** partial data beats no data; isolate failures to the affected section.

## The four required states

| State | Pattern | Rules |
|---|---|---|
| **Loading** | Skeleton that matches the final layout | Delay skeletons about 150-300ms to avoid flashes; keep old data visible during refetch; use a spinner only for unknown shapes, modal actions or button submissions. Reserve space so content does not jump. |
| **Empty** | Friendly observation + next action | Distinguish first-use empty ("No projects yet - create your first"), filtered empty ("No results for 'abc' - clear filters") and cleared empty ("All caught up"). Zero values still render meaningfully (show "0", not a blank). |
| **Error** | Plain-language message + recovery | Say what happened and what to do; offer retry; keep the rest of the page usable; never show raw stack traces or internal codes as the main message. |
| **Success** | Lightweight confirmation | Toast or inline confirmation; add **Undo** for reversible destructive actions instead of a confirm dialog. Use success feedback sparingly. |

### Skeleton or spinner

| Skeleton | Spinner |
|---|---|
| Known content shape | Unknown shape |
| Lists, cards, tables | Modal actions |
| Initial page load | Button submissions |
| Content placeholders | Inline operations |

### Error hierarchy

1. Field-level validation next to the field.
2. Section-level error inside the failing card with a retry.
3. Page-level error with retry and a way back.
4. Global toast only for background failures.
5. Error boundary as the last resort, with a reload and a support path.

### Buttons during async work

- Disable the trigger during the operation and show progress inside the button; keep the width stable.
- Prevent double submission; re-enable on error with the message visible.
- Every mutation has an error handler and visible feedback.

## Framework notes

- **React:** derive states from the data layer (`isPending && !data` for first load, `isFetching` for background refresh); use error boundaries per section; `useOptimistic` or the query library's optimistic helpers for instant feedback; Suspense boundaries placed around independently loading regions.
- **Angular (17+):** `@if / @else` for state branches, `@for` with `track` and an `@empty` block for collections, `@defer` with `@placeholder` and `@loading` for progressive rendering; signals for local state.
- **React Native / mobile:** keep pull-to-refresh, show offline state, and queue mutations when offline if the product needs it.

## Microcopy voice

- Casual but polite; active voice; plain language without internal jargon; every word earns its place; honest positive framing.
- **Buttons:** verb + object ("Save changes", "Send invite"). Avoid "Submit" and "OK" when the action can be named.
- **Empty states:** observation, then the next action.
- **Errors:** what happened, why if useful, how to fix. Blame the system, not the user ("We couldn't save your changes. Check your connection and try again.").
- **Toasts:** confirm the result in a few words; offer Undo where possible.
- **Forms:** always-visible labels; placeholders show format, not the label; helper text explains constraints before the error happens; error text says how to correct.
- **Confirmation dialogs:** title states the action ("Delete 3 files?"); body states the consequence; buttons repeat the verb ("Delete files" / "Cancel"). Use them only for irreversible or high-impact actions.
- **Localization:** leave room for 30-40% text expansion; avoid concatenated strings; use ICU plurals; check right-to-left layouts.

**Deliverable:** microcopy grouped by surface, tone or localization notes, and any places where the UX needs a structural fix rather than better words.

## Completion checklist

- [ ] Error state handled and shown to the user.
- [ ] Loading state shown only when no data exists.
- [ ] Empty state for every collection (first-use, filtered, cleared).
- [ ] Buttons disabled and showing progress during async operations.
- [ ] Every mutation has an error handler and feedback.
- [ ] Destructive reversible actions offer Undo.
- [ ] Live regions announce async results to screen readers (`aria-live="polite"` for status, `role="alert"` for errors).
