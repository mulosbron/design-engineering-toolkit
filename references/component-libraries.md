# Component Libraries: shadcn/ui, Radix and Rayden

How to use headless and copy-in component libraries correctly. Distilled from shadcn, radix-ui-design-system, rayden-code and rayden-use. Examples: [`tools/radix-dialog-example.tsx`](../tools/radix-dialog-example.tsx), [`tools/radix-dropdown-example.tsx`](../tools/radix-dropdown-example.tsx), [`tools/radix-component-template.tsx`](../tools/radix-component-template.tsx).

## Shadcn/ui

Components are copied into the project as source by the CLI. Run commands with the project's package runner: `npx shadcn@latest`, `pnpm dlx shadcn@latest` or `bunx --bun shadcn@latest`.

- `npx shadcn@latest info` shows the project config, installed components and whether the base is Radix or Base UI.
- `npx shadcn@latest search <query>` checks the official and community registries before you write custom UI.
- `npx shadcn@latest docs <component>` returns docs and example URLs.
- `npx shadcn@latest add <component>` installs; `init --preset <code>` applies a design preset (pass preset codes as given; never decode them by hand).

### Principles

1. Use existing components first; check registries before writing custom markup.
2. Compose, do not reinvent: a settings page is Tabs + Card + form controls; a dashboard is Sidebar + Card + Chart + Table.
3. Built-in variants (`variant="outline"`, `size="sm"`) before custom styles.
4. Semantic colors only (`bg-primary`, `text-muted-foreground`), never raw palette classes like `bg-blue-500`.

### Rules

**Styling**
- `className` is for layout, not for overriding component colors or typography.
- No `space-x-*`/`space-y-*`; use `flex` + `gap-*` (`flex flex-col gap-*` for stacks).
- `size-10` instead of `w-10 h-10`; `truncate` instead of the three-class combination.
- No manual `dark:` color overrides; semantic tokens handle themes.
- `cn()` for conditional classes; no manual z-index on overlays (Dialog, Sheet, Popover manage stacking).

**Forms**
- Layout with `FieldGroup` + `Field`; group checkboxes and radios with `FieldSet` + `FieldLegend`.
- `InputGroup` contains `InputGroupInput` / `InputGroupTextarea`; buttons inside inputs use `InputGroupAddon`.
- Option sets of 2-7 choices use `ToggleGroup`, not looped buttons with manual active state.
- Validation: `data-invalid` on `Field`, `aria-invalid` on the control; disabled: `data-disabled` on `Field`, `disabled` on the control.

**Composition**
- Items inside their group (`SelectItem` in `SelectGroup`, `DropdownMenuItem` in `DropdownMenuGroup`, `CommandItem` in `CommandGroup`).
- Custom triggers via `asChild` (Radix base) or `render` (Base UI base).
- Dialog, Sheet and Drawer always have a Title (visually hidden with `sr-only` if needed).
- Full Card composition: Header, Title, Description, Content, Footer.
- Buttons have no `isLoading` prop: compose `Spinner` + `data-icon` + `disabled`.
- `TabsTrigger` inside `TabsList`; `Avatar` always has `AvatarFallback`.

**Use components, not custom markup**
- Callouts: `Alert`. Empty states: `Empty`. Toasts: `sonner`. Dividers: `Separator`. Loading: `Skeleton`. Labels: `Badge`.

**Icons**
- Icons in buttons carry `data-icon="inline-start"` or `"inline-end"`; no sizing classes on icons inside components; pass icon components as objects, not string keys.

### Which component

| Need | Use |
|---|---|
| Action | `Button` variants |
| Inputs | `Input`, `Select`, `Combobox`, `Switch`, `Checkbox`, `RadioGroup`, `Textarea`, `InputOTP`, `Slider` |
| 2-5 options | `ToggleGroup` |
| Data display | `Table`, `Card`, `Badge`, `Avatar` |
| Navigation | `Sidebar`, `NavigationMenu`, `Breadcrumb`, `Tabs`, `Pagination` |
| Overlays | `Dialog`, `Sheet`, `Drawer`, `AlertDialog` |
| Feedback | `sonner`, `Alert`, `Progress`, `Skeleton`, `Spinner` |
| Command palette | `Command` inside `Dialog` |
| Charts | `Chart` (Recharts wrapper) |
| Layout | `Card`, `Separator`, `Resizable`, `ScrollArea`, `Accordion`, `Collapsible` |
| Menus | `DropdownMenu`, `ContextMenu`, `Menubar` |
| Info | `Tooltip`, `HoverCard`, `Popover` |

## Radix UI primitives

Unstyled, accessible React primitives (Dialog, DropdownMenu, Popover, Tabs, Select, Tooltip, Accordion, etc.). Choose Radix when you need full styling control over an accessible base; choose shadcn when you want a styled starting point on top of it.

- **Accessibility first:** keyboard navigation (Tab, arrows, Enter, Escape), ARIA, focus trapping and restoration are built in. Never remove them.
- **Composition:** each primitive is a set of parts (`Root`, `Trigger`, `Portal`, `Overlay`, `Content`, `Title`, `Description`, `Close`). Keep the part structure.
- **Styling:** target state through data attributes (`data-state="open"`, `data-side`, `data-highlighted`, `data-disabled`) with CSS, Tailwind (`data-[state=open]:`) or CSS-in-JS.
- **Theming:** CSS variables on `:root` and `.dark`; components read semantic variables.
- **Animation:** animate on `data-state` with keyframes; Radix waits for exit animations when content is unmounted. Respect reduced motion.
- **Controlled vs uncontrolled:** use `open`/`onOpenChange` only when outside state must drive it.
- **`asChild`** merges props into your own element; the child must forward refs and spread props.
- Wrap primitives once in your design system (see the component template) instead of styling them ad hoc across the app.

## Rayden UI

A 34-component React + Tailwind design system with a matching Figma library.

- **Code (rayden-code):** parse the request (page type, components, data model), load the Rayden rules (components, props, tokens, layout patterns, anti-patterns), plan structure and elevation, write code using only documented components and token classes, then self-check validity (components, props, tokens, nesting) and design quality (whitespace, hierarchy).
- **Figma (rayden-use):** verify the Figma MCP connection and write access, load component specs and tokens, choose the task (component with variants, screen, audit, adding variants, syncing code back), apply a style mode (conservative, balanced, expressive), build with the required helper functions, and screenshot after each stage to check alignment, spacing, color accuracy and hierarchy.

## Choosing a library

| Situation | Choice |
|---|---|
| Existing project already has a library | Use it; do not mix a second primitive system into the same surface |
| New React app, wants speed and ownership of code | shadcn/ui |
| Custom brand system on accessible foundations | Radix or Base UI primitives wrapped in your own components |
| Team already designs in a component system with Figma parity | That system (e.g. Rayden) |
| Angular | Angular CDK / Material or Spartan; Vue: Reka UI / Nuxt UI; Svelte: Bits UI |
| Mobile native | Platform components first: see [mobile-and-native-ui.md](mobile-and-native-ui.md) |
