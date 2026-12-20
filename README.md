# Impressive UI

A frontend design skill for coding agents and a field guide for people building interfaces.

Why does Linear leave 48px above and below a release image? Why does Resend switch from a large serif to a closely spaced sans when the integration begins? How does Liner move a label without moving its button?

Explore **16 product studies** through [the visual guide](skills/impressive-ui/references/overall/visual-design.md). Each covers typography, color, spacing, layout, component details and motion, followed by interaction notes. The studies distinguish live measurements, versioned source and design suggestions.

## Install

Run the [skills CLI](https://github.com/vercel-labs/skills) in your project.

```sh
npx skills add ssdarealest/impressive-ui
```

For Codex only, use `npx skills add ssdarealest/impressive-ui --skill impressive-ui -a codex`. Check project installs with `npx skills list`. The [entry point](skills/impressive-ui/SKILL.md) links directly to each study so agents can load just the relevant material.

## Try a design brief

> Use impressive-ui to redesign our changelog. Start with Linear’s image spacing and title weight. Use our fonts, include a three-line release title and compare at 360px and 1440px.

> Compare the type hierarchy of Apple and Resend for our homepage. Choose one, map it to our tokens and show where the layout changes when the heading wraps. Keep the animation subtle and support reduced motion.

> Use impressive-ui to fix our team queue. A filter should stay private until someone publishes it. Reassigning an issue should update the record immediately. Compare Notion and GitHub Projects, then implement and test both paths.

> Use impressive-ui to redesign the library. Let me browse a second album while the first one plays. Keep our colors and typography. Check what happens when the next track fails to start.

> Audit our booking results with impressive-ui. Compare the price basis on the card, map, sort order and budget filter. Give me a reproducible mismatch if you find one. Leave the code unchanged.

## 1. [Overall](skills/impressive-ui/references/overall)

Start here for design decisions that recur across products.

| Question | Guide |
|---|---|
| How do the 16 screens use type, space, color and motion? | [Visual study guide](skills/impressive-ui/references/overall/visual-design.md) |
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
| [Liner Desktop](skills/impressive-ui/references/products/liner-desktop.md) | How do two oversized lines fit above a steady play control? | [Source code](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) |
| [Spotify Desktop](skills/impressive-ui/references/products/spotify-desktop.md) | How does artwork set the hierarchy across three dark panes? | [2023 desktop release](https://newsroom.spotify.com/2023-06-20/spotify-desktop-experience-redesign-your-library-now-playing-views-customize/) |
| [Linear workspace](skills/impressive-ui/references/products/linear-workspace.md) | Which edges keep a dense workspace aligned? | [Design retrospective](https://linear.app/now/how-we-redesigned-the-linear-ui) |
| [Linear changelog](skills/impressive-ui/references/products/linear-changelog.md) | How does a 580px column hold a wide release page? | [Dated releases](https://linear.app/changelog/2026-12-03-linear-documents) |
| [GitHub Projects](skills/impressive-ui/references/products/github-projects.md) | What keeps a table legible when every cell is editable? | [Product documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) |
| [Notion database views](skills/impressive-ui/references/products/notion-database-views.md) | How does a database fit into a document? | [Product documentation](https://www.notion.com/help/views-filters-and-sorts) |
| [GitHub Command Palette](skills/impressive-ui/references/products/github-command-palette.md) | How can scope, input and selection share one small panel? | [Keyboard walkthrough](https://docs.github.com/en/get-started/accessibility/github-command-palette) |
| [GitHub Code Search](skills/impressive-ui/references/products/github-code-search.md) | How do you separate a file path from a matched line? | [Query examples](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) |
| [Apple MacBook Air](skills/impressive-ui/references/products/apple-macbook-air.md) | Why is the product name smaller than the promise? | [Product page](https://www.apple.com/macbook-air/) |
| [Airbnb pricing](skills/impressive-ui/references/products/airbnb-price-display.md) | Why does the price read as a link underneath the photo? | [2023 and 2025 releases](https://news.airbnb.com/total-price-display-is-now-standard-globally) |
| [Stripe Payment Element](skills/impressive-ui/references/products/stripe-payment-element.md) | What makes a hosted field belong to the checkout? | [Integration examples](https://docs.stripe.com/payments/payment-element) |
| [Our World in Data](skills/impressive-ui/references/products/our-world-in-data.md) | How can a chart carry a serif title and dense labels? | [Dataset and methods](https://ourworldindata.org/grapher/life-expectancy) |
| [GOV.UK registration](skills/impressive-ui/references/products/govuk-register-to-vote.md) | What gives a plain start button its visual weight? | [Service entry page](https://www.gov.uk/register-to-vote) |
| [GOV.UK error summary](skills/impressive-ui/references/products/govuk-error-summary.md) | How do the error border and focus outline coexist? | [Component HTML](https://design-system.service.gov.uk/components/error-summary/) |
| [Resend](skills/impressive-ui/references/products/resend.md) | Where does the serif give way to the interface? | [Developer homepage](https://resend.com/) |
| [Storybook Controls](skills/impressive-ui/references/products/storybook-controls.md) | Where should a component preview stop inheriting styles? | [Component example](https://storybook.js.org/docs/essentials/controls) |

For the original Liner theme, see the [integration notes](skills/impressive-ui/references/products/liner-theme.md) and [scoped CSS](skills/impressive-ui/assets/liner-ui.css).

## Inspect the examples offline

Open [examples.html](skills/impressive-ui/assets/examples.html) from a local checkout with the adjacent stylesheets in place. GitHub displays the source. Use the picker or Previous and Next to browse 16 product adaptations and one W3C navigation exercise. Each example links to its study and an external source. Only the external links require a network connection.

Expand **Inspect design** to see computed type, color swatches, spacing, dimensions and motion on the sample components. Resize the window or change states to compare. These readings describe the local adaptations.

The sketches use sample data. They do not play audio, publish shared changes or process payments.

## Contribute

[Contributing](CONTRIBUTING.md) covers source selection, examples and testing. Run `python3 tests/check.py` and `npx skills add . --list` from the repository root. [Browser tests](tests/browser.py) exercise the demos at four widths.

The pack follows the [Agent Skills format](https://agentskills.io/specification). Product names belong to their respective owners. No affiliation or endorsement is implied.
