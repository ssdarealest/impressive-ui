# Impressive UI

A frontend design skill for coding agents and a field guide for people building interfaces.

Try moving a GitHub Projects issue between status groups. Then try sorting the same table. Both actions move a row. Only one changes the issue. That difference tells you where to put a save indicator, what Undo should undo and what a teammate should see.

The collection follows decisions like this through **16 product studies**, with a [comparison guide](skills/impressive-ui/references/overall/comparisons.md) for choosing between them.

## Install

Run the [skills CLI](https://github.com/vercel-labs/skills) in your project.

```sh
npx skills add ssdarealest/impressive-ui
```

For Codex only, use `npx skills add ssdarealest/impressive-ui --skill impressive-ui -a codex`. Check project installs with `npx skills list`. The [entry point](skills/impressive-ui/SKILL.md) links directly to each study so agents can load just the relevant material.

## Try a real decision

> Use impressive-ui to fix our team queue. A filter should stay private until someone publishes it. Reassigning an issue should update the record immediately. Compare Notion and GitHub Projects, then implement and test both paths.

> Use impressive-ui to redesign the library. Let me browse a second album while the first one plays. Keep our colors and typography. Check what happens when the next track fails to start.

> Audit our booking results with impressive-ui. Compare the price basis on the card, map, sort order and budget filter. Give me a reproducible mismatch if you find one. Leave the code unchanged.

## 1. [Overall](skills/impressive-ui/references/overall)

Start here for design decisions that recur across products.

| Question | Guide |
|---|---|
| Which example fits my task? | [Seven comparisons](skills/impressive-ui/references/overall/comparisons.md) |
| Why does this screen feel generic? | [Visual direction and screenshot analysis](skills/impressive-ui/references/overall/direction.md) |
| How do I choose hierarchy, typography and responsive states? | [Design process](skills/impressive-ui/references/overall/design.md) |
| What happens to late responses, unsaved edits and focus? | [Implementation recipes](skills/impressive-ui/references/overall/patterns.md) |
| Does this navigation need an application menu? | [W3C disclosure example](skills/impressive-ui/references/overall/disclosure-navigation.md) |
| What can a browser check for me? | [Diagnostic guide](skills/impressive-ui/references/overall/diagnostics.md) and [read-only script](skills/impressive-ui/scripts/inspect-ui.js) |
| What should I verify before shipping? | [Review checklist](skills/impressive-ui/references/overall/review.md) |

## 2. [Specific products](skills/impressive-ui/references/products)

Each study links to the evidence behind it. A dated redesign describes that release. Product documentation describes supported behavior. The implementation advice and offline sketches are independent interpretations.

| Study | Question | Evidence |
|---|---|---|
| [Liner Desktop](skills/impressive-ui/references/products/liner-desktop.md) | Why does the icon stay steady while a track starts? | [Source code](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) |
| [Spotify Desktop](skills/impressive-ui/references/products/spotify-desktop.md) | Which title changes when I browse another playlist? | [2023 desktop release](https://newsroom.spotify.com/2023-06-20/spotify-desktop-experience-redesign-your-library-now-playing-views-customize/) |
| [Linear workspace](skills/impressive-ui/references/products/linear-workspace.md) | What moves when the browser replaces desktop navigation? | [Design retrospective](https://linear.app/now/how-we-redesigned-the-linear-ui) |
| [Linear changelog](skills/impressive-ui/references/products/linear-changelog.md) | How much space should a bug fix get? | [Dated releases](https://linear.app/changelog/2026-12-03-linear-documents) |
| [GitHub Projects](skills/impressive-ui/references/products/github-projects.md) | Does moving a row edit a view or a record? | [Product documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) |
| [Notion database views](skills/impressive-ui/references/products/notion-database-views.md) | Who sees the new filter? | [Product documentation](https://www.notion.com/help/views-filters-and-sorts) |
| [GitHub Command Palette](skills/impressive-ui/references/products/github-command-palette.md) | Which project will a shortcut act on? | [Keyboard walkthrough](https://docs.github.com/en/get-started/accessibility/github-command-palette) |
| [GitHub Code Search](skills/impressive-ui/references/products/github-code-search.md) | Why did a file match if the text is missing? | [Query examples](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) |
| [Apple MacBook Air](skills/impressive-ui/references/products/apple-macbook-air.md) | What stays at the same scale when a variant changes? | [Product page](https://www.apple.com/macbook-air/) |
| [Airbnb pricing](skills/impressive-ui/references/products/airbnb-price-display.md) | When is the cheaper night the more expensive trip? | [2023 and 2025 releases](https://news.airbnb.com/total-price-display-is-now-standard-globally) |
| [Stripe Payment Element](skills/impressive-ui/references/products/stripe-payment-element.md) | Where did the wallet option go? | [Integration examples](https://docs.stripe.com/payments/payment-element) |
| [Our World in Data](skills/impressive-ui/references/products/our-world-in-data.md) | Which date belongs beside a chart? | [Dataset and methods](https://ourworldindata.org/grapher/life-expectancy) |
| [GOV.UK registration](skills/impressive-ui/references/products/govuk-register-to-vote.md) | Can someone decide to leave before starting? | [Service entry page](https://www.gov.uk/register-to-vote) |
| [GOV.UK error summary](skills/impressive-ui/references/products/govuk-error-summary.md) | Which part of a date gets focus after an error? | [Component HTML](https://design-system.service.gov.uk/components/error-summary/) |
| [Resend](skills/impressive-ui/references/products/resend.md) | What can visitors learn before they sign up? | [Developer homepage](https://resend.com/) |
| [Storybook Controls](skills/impressive-ui/references/products/storybook-controls.md) | Which inputs would create impossible component states? | [Component example](https://storybook.js.org/docs/essentials/controls) |

For the original Liner theme, see the [integration notes](skills/impressive-ui/references/products/liner-theme.md) and [scoped CSS](skills/impressive-ui/assets/liner-ui.css).

## Try the interactions offline

Open [examples.html](skills/impressive-ui/assets/examples.html) from a local checkout with the adjacent stylesheet in place. GitHub displays the source. Use the picker or Previous and Next to browse 16 product adaptations and one W3C navigation exercise. Each example links to its study and an external source. Only the external links require a network connection.

The sketches use sample data. They do not play audio, publish shared changes or process payments.

## Contribute

[Contributing](CONTRIBUTING.md) covers source selection, examples and testing. Run `python3 tests/check.py` and `npx skills add . --list` from the repository root. [Browser tests](tests/browser.py) exercise the demos at four widths.

The pack follows the [Agent Skills format](https://agentskills.io/specification). Product names belong to their respective owners. No affiliation or endorsement is implied.
