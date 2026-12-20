# Behavioral UX, Onboarding and Ethical Persuasion

Choice architecture, first-use onboarding and framing, with explicit ethical limits. Distilled from ux-persuasion-engineer, onboarding-psychologist and loss-aversion-designer.

## Context to gather

Target human (psychographics, job to be done, awareness stage, risk tolerance), the one behavior the flow must enable, the output (annotated flow, brief, copy), and constraints (platform, accessibility, conversion goals, ethics). If the target behavior or first win is unclear, ask.

## Choice architecture flow

Behavior follows motivation, ability and a prompt; most UX failures come from extra cognitive load or a hidden next step.

1. **Define one target behavior** (explicit and singular).
2. **Audit friction:** list every unnecessary decision, field, screen and hesitation point.
3. **Design the default path:** make the most helpful path the easiest one (sensible defaults, pre-filled data, single primary CTA).
4. **Insert commitment points:** small yes-steps before the big ask (choose a goal, then create the account).
5. **Check for ethical pressure:** guide, do not trap.

Layout cues that help: one visually dominant primary action per screen; secondary actions visually quieter; progress indicators on multi-step flows; social proof near the decision point; reassurance (cancel anytime, no card required) next to the CTA when true.

## Identity-to-habit onboarding

People commit when they feel early progress, competence and ownership.

1. **Define the first win:** the smallest meaningful success that proves value (first project created, first insight shown, first message sent).
2. **Remove unnecessary setup:** defer profile fields, settings and feature tours until after the first win. Ask for permissions (notifications, location, camera) in context, when the benefit is visible, never on launch.
3. **Create ownership through action:** have the user do a small task that creates investment (import data, customize, pick interests).
4. **Attach a stable cue:** link the behavior to an existing routine (a weekly digest on Monday morning, a reminder at a user-chosen time).
5. **Reinforce identity:** reflect the user as someone who successfully uses the product ("You've organized 3 projects").

Patterns: empty states that teach by doing; sample data the user can delete; checklists with 3-5 items and visible progress; contextual tips instead of front-loaded tours; skip always available.

## Reference-point framing (loss vs gain)

People judge outcomes relative to a reference point; credible losses weigh more than equal gains.

1. **Set the reference point:** what the audience currently sees as normal.
2. **Choose gain or loss dominance:** loss framing works when the audience already values the outcome and delay is genuinely costly; aspiration framing works for new categories and low-trust audiences.
3. **Calibrate intensity:** use the minimum loss signal needed; too much threat causes avoidance.
4. **Make the cost concrete and near-term:** "Your trial projects are deleted on 12 March" beats "Don't miss out".
5. **Keep it honest:** real trade-offs, real deadlines, real numbers.

Pricing and upgrade prompts: show what the user keeps or loses with each plan, anchor with an honest comparison, and highlight the recommended plan without hiding the others.

## Ethical limits (non-negotiable)

Do not design or recommend:

- Fake scarcity, fake countdown timers, fake "X people are viewing" counters.
- Confirmshaming ("No thanks, I like paying more").
- Pre-checked consent, hidden costs revealed at the last step, forced continuity without a clear reminder.
- Roach motels: easy sign-up, hidden or multi-step cancellation.
- Disguised ads, trick questions, nagging that cannot be dismissed.
- Manipulative urgency aimed at vulnerable audiences (children, health, financial distress).

Every persuasive element must survive the question: "Would the user be glad they were nudged this way if they saw exactly how it works?" Regulatory context (consumer protection and dark-pattern rules in the EU, UK and US) can make these patterns illegal, not just unethical.

## Deliverable

An annotated flow: each step with its purpose, the friction removed, the cue or default used, the commitment point, and an ethics check note. Include the metric to verify the change (activation rate, time to first win, step completion).
