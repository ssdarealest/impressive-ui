---
name: impressive-ui
description: Use when designing, building, redesigning, or reviewing a frontend interface, especially when a screen feels generic, hierarchy is unclear, responsive behavior breaks, or the user requests Liner UI or a concrete design case study. Covers product pages, media, onboarding, settings, forms, search, tables, charts, checkout, previews, and editorial feeds.
---

# Impressive UI

Design around the decision someone has to make. Give the screen a recognizable visual idea and make sure the task still works when images, motion, or the network fail.

## Start with the project

1. Identify the route, audience, primary verb, and what someone must see to act. Inspect real content, existing components, tokens, locale, data and behavior. Respect the requested scope. An audit stays read-only.
2. State the design problem concretely. “People need to find the unfinished episode after a detour” gives more direction than “make it premium.”
3. Pick the closest study below. Read only what you need. Use a second study for a separate problem such as error recovery. Preserve the product's own identity, permissions, URLs, and saved state.
4. Build one complete path in the existing stack. For advice, describe the proposed hierarchy and trade-off. For a review, rank findings by impact and give evidence, fix and retest steps.

## Overview and case selector

| When the user needs to… | Start here | Decision to carry over |
|---|---|---|
| Resume an item in a library | [Liner Desktop](references/case-liner.md) | Give the current item visual weight and keep the collection easy to scan. |
| Compare product variants | [Apple MacBook Air](references/case-apple.md) | Show the difference at a common scale, beside the choice. |
| Decide whether to begin | [GOV.UK registration](references/case-start.md) | Reveal effort and prerequisites before the commitment. |
| Fix a failed account form | [GOV.UK error summary](references/case-errors.md) | Connect a summary to precise, recoverable fields. |
| Narrow a broad search | [GitHub Code Search](references/case-search.md) | Let simple text grow into an editable query. |
| Triage a queue | [GitHub Projects](references/case-table.md) | Separate the view people configure from the records they edit. |
| Interpret a metric | [Our World in Data](references/case-data.md) | Keep the definition, period and source near the number. |
| Choose a checkout method | [Stripe Payment Element](references/case-checkout.md) | Reveal only the selected method's requirements. |
| Catch up on changes | [Linear changelog](references/case-linear.md) | Give major changes room and minor fixes a compact rhythm. |
| Explore component variants | [Storybook Controls](references/case-controls.md) | Pair each editable property with immediate, reversible feedback. |

## What the studies share

- **Put evidence beside the choice.** A product comparison needs a common scale. A dashboard needs units and a baseline. A form needs a specific correction. Move that evidence before making the heading larger.
- **Vary density by task.** Feature one item when resuming, align many when comparing, and narrow the reading column when explaining. Spend visual emphasis where it changes a decision.
- **Preserve context across changes.** Keep a query editable, a draft recoverable, the preview visible and a return destination stable. Make edits that change shared records visibly different from local view preferences.
- **Use one distinctive device.** Try a wide display face, an original illustration, a repeated alignment or a convincing live example. Carry it into a second detail. Keep routine controls familiar. Remove decoration that competes with the evidence.

## Build and check

Read [the design process](references/design.md) for type, composition, color, motion, states and responsive implementation. For Liner styling only, see [theme integration](references/integration.md) and [scoped CSS](assets/liner-ui.css). Open [the interactive examples](assets/examples.html) locally to try the studies with original sample data.

Use [the review checklist](references/review.md). Test the primary path, one failure and recovery, and a narrow layout. Report what changed, the reason, checks actually run and remaining uncertainty. Keep observed source details distinct from proposals. Never infer usability gains from a screenshot.
