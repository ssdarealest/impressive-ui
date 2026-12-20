# From a brief to a working screen

## Define the visual direction

Write one sentence naming the action, the evidence and the mood. For example, “Editors should spot a late proof by its deadline in a quiet, tightly aligned production list.” Use a real long title, an overdue item and an unassigned item before styling.

Sketch two plausible arrangements in terms of reading order. For single-item action, lead with the item, then evidence, action and related items. For comparison, lead with the question, shared filters, aligned values and detail. Pick the order that minimizes what people must remember. Keep DOM and keyboard order coherent.

| If the first draft feels… | Try this change | How to tell |
|---|---|---|
| Generic | Replace the generic feature grid with the actual artifact, such as a marked-up proof or playable excerpt. | A visitor can identify the product with the logo hidden. |
| Cluttered | Remove repeated container fills and group related items by space. | Section boundaries survive in grayscale. |
| Flat | Give one meaningful element a different scale or edge alignment. | The eye lands on the right value or action first. |
| Empty | Show a relevant example, route to creation, or clear-filter action. | The next step works with an empty account. |
| Fragile | Use the longest supported label and a failed fetch. | Actions remain available and retry preserves work. |

## Compose with a few deliberate constraints

- **Grid.** Start from the smallest usable column. Let a panel collapse before a label or unit breaks. On wide screens, cap prose around 60–75 characters and give comparison tables the remaining width. Reuse the product gutter. In a new UI, try 16px at the narrow edge and 24–32px on larger screens. Keep within-group gaps smaller than between-group gaps.
- **Type.** Define display, heading, body and metadata roles. Start with 1rem body text and 1.5 line height, then test the actual font. Use relative units and allow text to wrap. Reserve expressive widths or tight spacing for large, short titles. Check diacritics, fallback fonts, currency signs, numeric precision and mixed scripts.
- **Palette.** Define canvas, surface, text, muted text, control edge, action, on-action, focus and status roles. Check each pair on its rendered background in every theme. Color can reinforce a label or shape. Keep brand and error colors independent. An accent suitable for a filled button can disappear as text.
- **Images.** Choose art that explains scale, texture or use. Use licensed material. Reserve its dimensions, choose the crop per width, and provide a stable fallback. Supply useful alt text when the image contributes information. Use empty alt text for decorative images. Keep essential text in HTML.
- **Motion.** Name the event each transition explains. A brief opacity change can confirm a selection. Keep controls responsive while transitions run. Stop decorative loops offscreen and when the document is hidden. Respect reduced motion in CSS and JavaScript. Preserve a static status signal.

## Implement the path

Reuse the current framework and controls. Map existing variables before adding new ones. Scope styling to the route or component, including portaled overlays. Prefer native buttons, links, inputs, headings and tables. Verify keyboard access, visible focus, accessible names and touch alternatives to hover.

A layout can respond to the space it gets inside a panel. This example keeps the action close on desktop and wraps it below the content when the panel narrows.

```css
.summary { container-type: inline-size; }
.summary-body {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: center;
  gap: 1rem;
  overflow-wrap: anywhere;
}
.summary-body > button { white-space: normal; max-inline-size: 100%; }
@container (width < 28rem) {
  .summary-body { grid-template-columns: minmax(0, 1fr); }
  .summary-body > button { justify-self: start; }
}
```

Keep sticky controls clear of content and focus, including with the software keyboard open. Preserve critical columns or place a genuinely wide comparison in a named, focusable scrolling region. Avoid solving overflow by hiding it on the whole page.

## Make states part of the design

| State | Visible behavior | Data contract |
|---|---|---|
| Opening | Reserve space for the expected result | Avoid fabricated values. |
| Refreshing | Keep useful content and mark it as updating | Prevent stale responses replacing newer results. |
| Empty | Explain how to add the first item | Distinguish a first visit from no filter matches. |
| Editing | Expose unsaved changes, save and cancel | Keep a draft separate from the confirmed record. |
| Saving | Give immediate status and prevent duplicate actions | Confirm success only on acknowledgment. |
| Failure | Explain what failed and offer a safe recovery path | Preserve permitted inputs and avoid false success. |
| Returning | Restore selection, filters, focus and position | Use stable item IDs and handle deleted items. |

Use a switch for an immediate preference. For deferred changes, show a consistent save path. If an optimistic update fails, restore the confirmed value and explain why. Confirm destructive actions in proportion to the loss. Return focus when an overlay closes.

## Evaluate the result

Compare screenshots with identical data and viewport sizes. Test the task with effects off and a keyboard. Run the project's checks. For a finding, describe the action, observed outcome, cost to the user, smallest fix and verification. A reviewer might write, “At 320px, opening the keyboard hides Save. The user must dismiss it to finish. Move the action into the scrollable form and verify it stays reachable with the last field focused.”
