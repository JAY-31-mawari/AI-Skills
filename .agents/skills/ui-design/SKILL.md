---
name: ui-design
description: "Visual and interaction design: colour, type, layout, motion, loading and empty states, microcopy. Use for any new screen, restyle or UI revamp."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# UI design

## Ground it in the product
Name the subject, audience and primary task. Take colour, type and shape from the product's own world. If the project has a design system or brand, it wins over everything here.

## Colour
- Define tokens in OKLCH in one `tokens.css`: `--surface`, `--surface-raised`, `--text`, `--text-muted`, `--accent`, `--success`, `--warning`, `--danger`. Components use tokens only.
- Pick a harmony on purpose and say why: analogous for calm tools, complementary for a single strong action, split-complementary for richer products.
- Roughly 60% surface, 30% supporting, 10% accent. The accent marks action, so it stays rare.
- Build ramps by changing lightness evenly; reduce chroma at the extremes. Tint neutrals slightly toward the brand hue.
- Text contrast at least 4.5:1 (3:1 for large text). Never signal meaning by colour alone. Design dark mode as its own set of values.

## Type and layout
- One or two families, a consistent scale, body lines under 80 characters.
- Spacing from a 4 px scale. Hierarchy comes from size, weight and space before borders and boxes.

## Delight and attentiveness
Choose one signature moment tied to the product and keep the rest quiet. Then handle what people notice:
- Feedback within 100 ms of every action; optimistic updates with a real rollback.
- Preserve typed input, scroll position and filters across errors and navigation.
- Empty states offer the next action. Errors say what happened and how to fix it.
- Offer undo instead of confirm dialogs where the action is reversible.
- Buttons name their result ("Save changes"), and the confirmation uses the same verb.

## Reject these defaults
Gradient hero with three feature cards; identical rounded cards with soft shadows everywhere; fade-up on every section; emoji as icons; all-caps eyebrow labels; a palette you would use for any other product. A "surprise" must never move controls, delay a task or change expected behaviour.

## Waiting states
| Situation | Show |
|---|---|
| Under 300 ms | nothing new |
| First load of a page or list | skeleton in the final layout, soft shimmer |
| Refetch with data on screen | keep the data, thin progress bar |
| Button action | spinner inside the button, same width, disabled |
| Long job | named steps or real progress, with cancel |

Animate with transform and opacity, and replace movement with a static state under reduced motion.

## Done when
Check mobile and desktop widths, keyboard use, contrast, dark mode and every state. Take screenshots if a browser is available.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
