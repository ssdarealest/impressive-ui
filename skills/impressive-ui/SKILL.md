---
name: impressive-ui
description: Use when building, redesigning, polishing or auditing frontend UI, including landing pages, dashboards, mobile layouts, design systems, accessibility reviews, screenshot-based implementations, Liner UI, and requests to make an interface feel less generic. Use for visual hierarchy, interaction states, responsive spacing and keyboard navigation.
---

# Impressive UI

Design around the decision someone has to make. Give the screen a recognizable visual idea and make sure the task still works when images, motion, or the network fail.

## Choose the work

| Request | Do this | Deliver |
|---|---|---|
| Build or redesign | Inspect the route, real data, components and theme. Implement one complete path in the existing stack. | Working code, tested states and remaining risks. |
| Polish or fix | Reproduce the defect. Identify the constraint or token responsible. Check another affected instance. | A scoped change and a before/after check under the same conditions. |
| Audit only | Keep files unchanged. Separate observations from possible causes. Rank by task impact. | Each finding includes a location, reproduction, user impact, proposed fix and retest. |
| Design advice or screenshot | Read [visual direction](references/direction.md). Separate visible evidence from assumptions about hidden states. | A concrete composition, its trade-off and behavior at smaller widths. |

Follow the user's scope. For a narrow fix, go directly to the relevant [implementation recipe](references/patterns.md) or [diagnostic](references/diagnostics.md). Skip unrelated studies. If the project already has a design system, start with its primitives and vocabulary. Keep the product locale, permissions, URLs, filters, data contracts and saved state intact.

## Turn the brief into a screen

1. Identify the audience, the primary action and the evidence needed to act. “Find the next overdue proof” gives a stronger starting point than “make it premium.” Infer from the current project when possible. Ask only when missing information would change the outcome materially.
2. For open-ended work, choose a composition using [visual direction](references/direction.md). Decide what is visually dominant, what repeats, and what recedes. Use the case selector for one relevant precedent. Add a second for a distinct interaction problem. Keep observations separate from adaptations.
3. Use [the design process](references/design.md) for type, color, layout, motion and state transitions. Build against real or explicitly labeled sample data. Make visible controls work. Provide a route through failure and back. Keep existing behavior unless explicitly changed.
4. Inspect the result at a narrow and wide width. Check keyboard use and one realistic edge case. When a browser or the app is unavailable, identify the untested behavior. Report only meaningful choices, changes, checks and limits.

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
| Understand a SaaS product quickly | [Resend](references/case-landing.md) | Show a real input and result before asking for commitment. |
| Run a frequent action | [GitHub Command Palette](references/case-commands.md) | Scope suggestions, support dismissal and restore focus. |
| Browse destinations on mobile | [W3C disclosure navigation](references/case-navigation.md) | Reveal a named group of ordinary links with a button. |

## What the studies share

- **Put evidence beside the choice.** A product comparison needs a common scale. A dashboard needs units and a baseline. A form needs a specific correction. Move that evidence before making the heading larger.
- **Vary density by task.** Feature one item when resuming, align many when comparing, and narrow the reading column when explaining. Spend visual emphasis where it changes a decision.
- **Preserve context across changes.** Keep a query editable, a draft recoverable, the preview visible and a return destination stable. Make edits that change shared records visibly different from local view preferences.
- **Use one distinctive device.** Try a wide display face, an original illustration, a repeated alignment or a convincing live example. Carry it into a second detail. Keep routine controls familiar. Remove decoration that competes with the evidence.
- **Match the shortcut to the audience.** A visitor needs a visible path and a believable sample. An experienced user may benefit from searchable actions. Preserve a visible route for both.

## Resources and verification

Resolve paths from this skill directory. Load only the resources that apply.

- For a Liner-inspired theme, read [integration notes](references/integration.md) before adapting the [scoped stylesheet](assets/liner-ui.css). Keep other projects' brand values.
- Open [the offline examples](assets/examples.html) to try the studies. Their sample data and simulated interactions are for exploration.
- On a development page, use [the read-only browser check](scripts/inspect-ui.js) with [instructions and limitations](references/diagnostics.md) to investigate page overflow, clipped controls and possible missing labels. Confirm each finding manually.
- Use [the review checklist](references/review.md) and the project's relevant tests. Prioritize blocked actions or lost work, then slow or confusing behavior, then surface polish. A screenshot cannot confirm keyboard access, runtime errors or measured usability gains.
