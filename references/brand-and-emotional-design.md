# Brand Perception and Emotional Design

How visual and verbal signals create perception and feeling, and how to design product concepts with a recognisable identity. Distilled from brand-perception-psychologist, visual-emotion-engineer, emotional-arc-designer, product-design and product-inventor.

## Context to gather first

1. **Target human:** psychographics, culture, category expectations, emotional state on arrival.
2. **Objective:** the perception, emotion or action the design must produce.
3. **Output:** audit, visual brief, page, flow, deck.
4. **Constraints:** existing assets, brand rules, accessibility, platform, ethics.

If the intended position or emotional target is unclear, ask before designing.

## Brand schema alignment (perception audit)

People infer a brand from repeated visual, verbal and behavioural signals, not from mission statements.

1. Describe the **current schema**: what the audience most likely concludes today (e.g. "cheap but friendly", "enterprise and slow").
2. State the **intended position** in the same terms.
3. Find the **largest mismatch** across layers: visual (type, color, imagery, layout density), verbal (tone, claims, vocabulary), behavioural (onboarding friction, response times, error handling).
4. Change the **highest-salience signal first** (often hero typography, imagery style or the first interaction) with the smallest useful correction.
5. Verify **consistency across touchpoints** (site, app, email, store listing, social).

| Gap size | Response |
|---|---|
| Small | Targeted refinements |
| Medium | Realign the strongest mismatched layer |
| Large | Rework the identity system across all layers |

Premium or trust positioning needs restraint, proof and consistency; mass-market warmth tolerates more color and playful shapes.

## Arousal-valence visual mapping

Pick one primary emotion and map the visual levers to it.

| Target | Color | Type | Space and layout | Imagery | Motion |
|---|---|---|---|---|---|
| Calm | Low contrast, desaturated, cool or soft neutrals | Humanist sans or soft serif, generous leading | Lots of whitespace, few elements | Nature, soft light | Slow, minimal |
| Trust | Restrained palette, blues/greens or deep neutrals, one accent | Clear sans, conservative scale | Orderly grid, visible structure | Real people, real product, credentials | Subtle, predictable |
| Prestige | Dark or warm off-white, metallic or muted accents, high value contrast | Editorial serif display, wide tracking on labels | Asymmetric, very generous margins | Studio photography, close-ups of material | Slow reveals |
| Warmth | Warm neutrals, earth or coral accents | Rounded or humanist faces | Friendly density, rounded corners | Candid people, natural light | Soft springs |
| Excitement / energy | Saturated accents, high contrast | Heavy display, tight tracking | Dynamic diagonals, large type | Action, bold crops | Fast, bouncy |
| Urgency | Warm high-arousal accent used sparingly | Bold weight on key numbers | Focused, single path | Minimal distraction | Short attention cues |

Color-emotion associations are real but culturally variable; check them for the market. Accessibility and contrast rules still apply to every mood.

## Emotional arc across a page, flow or deck

1. **Entry emotion:** skeptical, overwhelmed, curious, hopeful, defensive, anxious or ready.
2. **Destination emotion** that supports the action: relief, confidence, clarity, belonging, desire, certainty.
3. **Transition path:** the smallest believable sequence of steps; abrupt jumps raise skepticism.
4. **Peak moment:** place the strongest beat (key insight, proof, demo, offer) deliberately; memory is shaped by the peak and the end.
5. **Exit state:** end on the feeling that drives the next step, not a generic high.

Typical landing arc: recognition of the problem (tension) -> credible mechanism (curiosity to understanding) -> proof (confidence) -> low-risk action (relief). Do not manufacture fear or fake scarcity; see [behavioral-ux-and-onboarding.md](behavioral-ux-and-onboarding.md) for ethical limits.

## Product design principles

- **Radical simplicity:** remove everything that is not essential; if a button needs a tooltip, the button is wrong.
- **Function defines form:** aesthetics serve the task; every element has a reason.
- **Systemic coherence:** one system of tokens, components and behaviour across all screens.
- **Details are the product:** negative space, micro-interactions, transitions, hover and focus states.
- **Accessibility by default,** not as an add-on.
- **Each screen is a story beat:** promise (what do I gain here), action (what do I do), reward (what did I get), inevitable next step.
- **A signature:** one visual signature (a color, shape or typographic rhythm) and one behavioural signature (an interaction, feedback or sound) that belong to the product.
- **Innovation through unexpected combination:** a familiar mental model plus one new twist beats total novelty.

### Cognitive design checks

- Near-zero cognitive load on the main path; clear affordances (what is clickable looks clickable).
- Immediate feedback for every action; prevent errors through constraints instead of error messages.

### UI critique checklist

- Clear visual hierarchy (the eye knows where to go first).
- Text contrast meets WCAG AA (4.5:1).
- Touch targets at least 44x44pt.
- Consistent with the design system.
- Hover, active, focus and disabled states defined.
- Responsive at the target breakpoints.
- Empty, loading and error states designed.
- Copy is specific and in the product voice.

### Voice interfaces (when relevant)

Zero visual load, easy undo, confirmation only for irreversible actions, varied phrasing, and comfortable silence (about two seconds) before offering help.
