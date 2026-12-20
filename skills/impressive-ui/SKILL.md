---
name: impressive-ui
description: Use when building, redesigning, polishing or auditing frontend UI, translating a screenshot into code, or choosing design precedents for dashboards, landing pages, media libraries, forms, commerce, search, navigation, responsive layouts and interaction states. Use for Impressive UI, Liner UI or specific product case studies.
---

# Impressive UI

Start with the user's decision. Find the screen, inspect the actual data and follow the action through its next state. A screenshot of a queue can tell you its spacing. It cannot tell you whether dragging a row updates a shared record.

## Work in the requested mode

- **Build or redesign.** Identify the primary task, inspect the existing components, tokens and data flow, then implement a working path. Preserve the product's locale, permissions, URLs, filters and saved state. Include a realistic failure and recovery path.
- **Polish or fix.** Reproduce the symptom. Check the constraint or component that causes it. Make the smallest change that addresses the cause and inspect a second affected instance.
- **Audit only.** Leave the project unchanged. Rank findings by impact. Give the location, reproduction, observation, effect and retest. Label suspected causes until verified.
- **Advice or screenshot.** Explain the composition and one trade-off. Separate what is visible from what you infer about other widths, keyboard behavior and hidden states.

## 1. Overall guidance

For a narrow fix, go directly to the applicable guide. For an open brief, choose the closest decision in [the comparison guide](references/overall/comparisons.md), then read one product study. Add another when the two designs make different choices that affect the task.

- [Visual direction](references/overall/direction.md) covers composition and translating a screenshot to project tokens.
- [Design process](references/overall/design.md) covers hierarchy, type, color, images, motion and states.
- [Implementation recipes](references/overall/patterns.md) cover toolbars, stale results, failed saves and dialogs.
- [Disclosure navigation](references/overall/disclosure-navigation.md) covers a short list of ordinary links.
- [Diagnostics](references/overall/diagnostics.md) explain how to run the optional [read-only browser expression](scripts/inspect-ui.js) and confirm its findings.
- [Review checklist](references/overall/review.md) covers keyboard use, narrow layouts, contrast and regressions.

## 2. Specific products

| Design decision | Study |
|---|---|
| Why does the icon stay steady while a track starts? | [Liner Desktop](references/products/liner-desktop.md) |
| Which title changes when I browse another playlist? | [Spotify Desktop](references/products/spotify-desktop.md) |
| What moves when the browser replaces desktop navigation? | [Linear workspace](references/products/linear-workspace.md) |
| How much space should a bug fix get? | [Linear changelog](references/products/linear-changelog.md) |
| Does moving a row edit a view or a record? | [GitHub Projects](references/products/github-projects.md) |
| Who sees the new filter? | [Notion database views](references/products/notion-database-views.md) |
| Which project will a shortcut act on? | [GitHub Command Palette](references/products/github-command-palette.md) |
| Why did a file match if the text is missing? | [GitHub Code Search](references/products/github-code-search.md) |
| What stays at the same scale when a variant changes? | [Apple MacBook Air](references/products/apple-macbook-air.md) |
| When is the cheaper night the more expensive trip? | [Airbnb pricing](references/products/airbnb-price-display.md) |
| Where did the wallet option go? | [Stripe Payment Element](references/products/stripe-payment-element.md) |
| Which date belongs beside a chart? | [Our World in Data](references/products/our-world-in-data.md) |
| Can someone decide to leave before starting? | [GOV.UK registration](references/products/govuk-register-to-vote.md) |
| Which part of a date gets focus after an error? | [GOV.UK error summary](references/products/govuk-error-summary.md) |
| What can visitors learn before they sign up? | [Resend](references/products/resend.md) |
| Which inputs would create impossible component states? | [Storybook Controls](references/products/storybook-controls.md) |

## Apply a precedent

Take the part of the example that explains the behavior. If browsing and playing can happen independently, use separate state for the selected collection and the playing track. The project may need a compact strip instead of Spotify's panels.

Cite the relevant source when the user asks for research or a comparison. Keep the date on historical examples. A product's documented feature, the author's interpretation and a proposed change to the user's app carry different levels of evidence. Never infer a conversion lift or accessibility result from a picture.

Resolve file paths from this skill directory. The [local sketches](assets/examples.html) demonstrate isolated decisions with sample data. Use [Liner integration](references/products/liner-theme.md) and the [scoped stylesheet](assets/liner-ui.css) only when adapting that theme.

Test the primary path, one recovery, a narrow and a wide layout, and keyboard access where applicable. Use the project's existing checks. Report what changed, what you actually verified and anything still uncertain.
