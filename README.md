# Impressive UI

A frontend design skill for coding agents and a field guide for developers. Start with the decision someone needs to make, study a real interface, then adapt one design choice to your own product.

[Overview](skills/impressive-ui/SKILL.md) · [Design process](skills/impressive-ui/references/design.md) · [Interactive examples](skills/impressive-ui/assets/examples.html) · [Review checklist](skills/impressive-ui/references/review.md)

## Install

From the project where you want to use the skill, run the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add ssdarealest/impressive-ui
```

For a specific agent, for example Codex, use `npx skills add ssdarealest/impressive-ui --skill impressive-ui -a codex`. Use `npx skills list` to check project installs. The pack has one entry point so the overview and all case studies travel together. Each study loads on demand.

## Try it

> Use impressive-ui to redesign our podcast library. Adapt Liner's featured item, keep our brand colors and restore the listener's place when they go back. Implement and test the narrow layout.

> Use impressive-ui to audit our settings form without changing code. Check the path from a failed save to a corrected field. Rank findings by impact and give retest steps.

> Use impressive-ui to design the order queue. Show which actions change shared records and which only change my view. Test sorting with keyboard input.

## Overview

**Choose what deserves emphasis.** A current episode warrants a large title. A comparison needs a shared scale. A dense queue benefits from stable columns. Make type, color and spacing serve that distinction.

**Keep evidence and action together.** Pair the choice with the product difference, required effort, metric definition or correction that makes it intelligible.

**Design the way back.** A good path includes the user's second attempt. Preserve state through edits, filter changes, loading, navigation and recoverable failures.

## Case studies

Each study separates source observations from a worked adaptation, explains a trade-off, and ends with a test. The source may be an implementation, a live page or a documented component. These are independent design analyses. They make no claims about measured product outcomes.

| # | Study | Apply it to | Evidence |
|---|---|---|---|
| 01 | [Liner Desktop](skills/impressive-ui/references/case-liner.md) | Media library | [Source](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) |
| 02 | [Apple MacBook Air](skills/impressive-ui/references/case-apple.md) | Product comparison | [Source](https://www.apple.com/macbook-air/) |
| 03 | [GOV.UK registration](skills/impressive-ui/references/case-start.md) | Service onboarding | [Source](https://www.gov.uk/register-to-vote) |
| 04 | [GOV.UK error summary](skills/impressive-ui/references/case-errors.md) | Form recovery | [Source](https://design-system.service.gov.uk/components/error-summary/) |
| 05 | [GitHub Code Search](skills/impressive-ui/references/case-search.md) | Search and filters | [Source](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) |
| 06 | [GitHub Projects](skills/impressive-ui/references/case-table.md) | Data tables | [Source](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) |
| 07 | [Our World in Data](skills/impressive-ui/references/case-data.md) | Metric definition | [Source](https://ourworldindata.org/grapher/life-expectancy) |
| 08 | [Stripe Payment Element](skills/impressive-ui/references/case-checkout.md) | Checkout | [Source](https://docs.stripe.com/payments/payment-element) |
| 09 | [Linear changelog](skills/impressive-ui/references/case-linear.md) | Editorial feeds | [Source](https://linear.app/changelog) |
| 10 | [Storybook Controls](skills/impressive-ui/references/case-controls.md) | Live previews | [Source](https://storybook.js.org/docs/essentials/controls) |

Open [examples.html](skills/impressive-ui/assets/examples.html) from a local checkout or downloaded copy in a browser. GitHub displays the source. The ten interactive sketches work offline, with synthetic data and no build step. They isolate one idea each. They are independent examples, without production integrations or third-party artwork.

For a Liner-inspired component, see the [scoped stylesheet](skills/impressive-ui/assets/liner-ui.css) and [integration notes](skills/impressive-ui/references/integration.md). The broader skill works with your existing design system.

## Maintain the collection

See [Contributing](CONTRIBUTING.md) for adding a study and updating the overview. Run `python3 tests/check.py` with Python 3.10+ and `npx skills add . --list` from the repository root. The optional [browser checks](tests/browser.py) use Python Playwright and Chromium.

The pack follows the [Agent Skills format](https://agentskills.io/specification). Liner UI was the starting point. Product names belong to their respective owners. No affiliation or endorsement is implied.
