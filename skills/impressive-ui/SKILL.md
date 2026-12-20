---
name: impressive-ui
description: Use when building, redesigning, polishing or auditing frontend UI, translating a screenshot into code, studying product typography, palettes, spacing, composition, components and animation, or choosing design precedents for dashboards, landing pages, media libraries, forms, commerce, search, navigation, responsive layouts and interaction states. Use for Impressive UI, Liner UI or specific product case studies.
---

# Impressive UI

For visual work, identify the specific screen and compare its typography, color roles, spacing, layout, component states and motion with the brief. Open the [visual study guide](references/overall/visual-design.md) or jump directly to a product below. Read the visual table before the interaction notes. Keep the action and its next state intact while you change presentation.

## Work in the requested mode

- **Build or redesign.** Identify the primary task, inspect the existing components, tokens and data flow, then implement a working path. Preserve the product's locale, permissions, URLs, filters and saved state. Include a realistic failure and recovery path.
- **Polish or fix.** Reproduce the symptom. Check the constraint or component that causes it. Make the smallest change that addresses the cause and inspect a second affected instance.
- **Audit only.** Leave the project unchanged. Rank findings by impact. Give the location, reproduction, observation, effect and retest. Label suspected causes until verified.
- **Advice or screenshot.** Explain the composition and one trade-off. Separate what is visible from what you infer about other widths, keyboard behavior and hidden states.

## 1. Overall guidance

For a narrow fix, go directly to the applicable guide. For an open visual brief, pick the strongest visual relationship below. For a workflow question, choose the closest decision in [the comparison guide](references/overall/comparisons.md), then read one product study. Add another when the two designs make different choices that affect the task.

- [Visual direction](references/overall/direction.md) covers composition and translating a screenshot to project tokens.
- [Design process](references/overall/design.md) covers hierarchy, type, color, images, motion and states.
- [Implementation recipes](references/overall/patterns.md) cover toolbars, stale results, failed saves and dialogs.
- [Disclosure navigation](references/overall/disclosure-navigation.md) covers a short list of ordinary links.
- [Diagnostics](references/overall/diagnostics.md) explain how to run the optional [read-only browser expression](scripts/inspect-ui.js) and confirm its findings.
- [Review checklist](references/overall/review.md) covers keyboard use, narrow layouts, contrast and regressions.

## 2. Specific products

| Design decision | Study |
|---|---|
| How do two oversized lines fit above a steady play control? | [Liner Desktop](references/products/liner-desktop.md) |
| How does artwork set the hierarchy across three dark panes? | [Spotify Desktop](references/products/spotify-desktop.md) |
| Which edges keep a dense workspace aligned? | [Linear workspace](references/products/linear-workspace.md) |
| How does a 580px column hold a wide release page? | [Linear changelog](references/products/linear-changelog.md) |
| What keeps a table legible when every cell is editable? | [GitHub Projects](references/products/github-projects.md) |
| How does a database fit into a document? | [Notion database views](references/products/notion-database-views.md) |
| How can scope, input and selection share one small panel? | [GitHub Command Palette](references/products/github-command-palette.md) |
| How do you separate a file path from a matched line? | [GitHub Code Search](references/products/github-code-search.md) |
| Why is the product name smaller than the promise? | [Apple MacBook Air](references/products/apple-macbook-air.md) |
| Why does the price read as a link underneath the photo? | [Airbnb pricing](references/products/airbnb-price-display.md) |
| What makes a hosted field belong to the checkout? | [Stripe Payment Element](references/products/stripe-payment-element.md) |
| How can a chart carry a serif title and dense labels? | [Our World in Data](references/products/our-world-in-data.md) |
| What gives a plain start button its visual weight? | [GOV.UK registration](references/products/govuk-register-to-vote.md) |
| How do the error border and focus outline coexist? | [GOV.UK error summary](references/products/govuk-error-summary.md) |
| Where does the serif give way to the interface? | [Resend](references/products/resend.md) |
| Where should a component preview stop inheriting styles? | [Storybook Controls](references/products/storybook-controls.md) |

## Apply a precedent

Map the chosen relationship to project tokens. For example, preserve the ratio between headline and prose, the shared alignment axis, and the layer that moves. Use the named source and its version when describing an exact value. Label adaptations, including unmeasured breakpoints, font substitutions and suggested motion. Avoid importing brand assets by default. Compare real content at two widths and check reduced motion.

For behavior, trace the state that changes. If browsing and playing can happen independently, use separate state for the selected collection and the playing track. The project may need a compact strip instead of Spotify's panels.

Cite the relevant source when the user asks for research or a comparison. Keep the date on historical examples. A product's documented feature, the author's interpretation and a proposed change to the user's app carry different levels of evidence. Never infer a conversion lift or accessibility result from a picture.

Resolve file paths from this skill directory. The [local sketches](assets/examples.html) include an Inspect design panel that reads the rendered sample. See the [example styles](assets/visual-studies.css) for local adaptations. Use [Liner integration](references/products/liner-theme.md) and the [scoped stylesheet](assets/liner-ui.css) only when adapting that theme.

Test the primary path, one recovery, a narrow and a wide layout, and keyboard access where applicable. Use the project's existing checks. Report what changed, what you actually verified and anything still uncertain.
