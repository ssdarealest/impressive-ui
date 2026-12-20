# Read a screen like a frontend designer

Start with the relationship that gives the page its character. Does the photo share an edge with the text? Is a filter distinguished by weight, tint or a rule? Is the panel moving, or only the word inside its button? Pick one study by that relationship.

| Screen | Question | Strongest evidence for the visual reading |
|---|---|---|
| [Linear Changelog](../products/linear-changelog.md) | How does a 580px column hold a wide release page? | Measured |
| [Resend](../products/resend.md) | Where does the serif give way to the interface? | Measured |
| [Apple MacBook Air](../products/apple-macbook-air.md) | Why is the product name smaller than the promise? | Measured |
| [Our World in Data](../products/our-world-in-data.md) | How can a chart carry a serif title and dense labels? | Measured |
| [GOV.UK registration](../products/govuk-register-to-vote.md) | What gives a plain start button its visual weight? | Measured |
| [Liner Desktop](../products/liner-desktop.md) | How do two oversized lines fit above a steady play control? | Source |
| [Linear workspace](../products/linear-workspace.md) | Which edges keep a dense workspace aligned? | Design retrospective |
| [Spotify Desktop](../products/spotify-desktop.md) | How does artwork set the hierarchy across three dark panes? | Release artwork |
| [Airbnb pricing](../products/airbnb-price-display.md) | Why does the price read as a link underneath the photo? | Release artwork |
| [Notion database views](../products/notion-database-views.md) | How does a database fit into a document? | Documented controls |
| [GitHub Projects](../products/github-projects.md) | What keeps a table legible when every cell is editable? | System |
| [GitHub Code Search](../products/github-code-search.md) | How do you separate a file path from a matched line? | System |
| [GitHub Command Palette](../products/github-command-palette.md) | How can scope, input and selection share one small panel? | System |
| [GOV.UK error summary](../products/govuk-error-summary.md) | How do the error border and focus outline coexist? | Source |
| [Storybook Controls](../products/storybook-controls.md) | Where should a component preview stop inheriting styles? | Source |
| [Stripe Payment Element](../products/stripe-payment-element.md) | What makes a hosted field belong to the checkout? | API example |

## How to read the numbers

- **Measured** entries record computed CSS and rounded bounding boxes in desktop Chrome at 1363 × 936 CSS pixels on 20 Dec 2026. Measurements describe the linked page at that width and appearance. Positions use the viewport at the initial scroll position. Family names describe the CSS stack. Check the actual rendered font in your build. A transition declaration gives a duration for a property, without measuring playback or proving a particular trigger.
- **Source** values come from a pinned implementation or versioned package. **System** values belong to a design system. **API example** values are one configuration. Only use values for the role and version identified. A theme token alone cannot establish the padding of a particular live control.
- **Release artwork**, **design retrospective** and **documented controls** establish relative hierarchy, arrangement or supported variants. Their numerical recipes are proposed starting points. Verify with your own content. All offline examples use sample data and local font fallbacks.
- `32/36px` means font size and line height. Tracking in em scales with font size. A 32px heading at −0.022em has −0.704px letter spacing. Keep the em value as the size changes. Quoted widths are outer boxes unless a study names a CSS property.

## Decide what to carry across

**Scale.** Resend puts two 96px lines in a 480px measure. A single extra line adds half the original headline height. Linear’s 32px entry title sits over a 580px image. Try an actual release title in both settings. If you need to crop out the proof just to fit the words, switch to the editorial scale.

**Color and material.** Liner steps up through near-black surfaces. Spotify’s panes are separated by dark gaps. Linear’s changelog largely does without panels. Start with black and white, add one level of elevation at a time and stop when the edges can be followed. Test the brightest artwork and the dimmest metadata together. Do a separate contrast check on interactive states.

**Spacing.** Compare the 4px between a chart title and its description with the 48px on either side of a release image. One pair belongs to a single thought. The other asks for a pause. Mark the two text boxes, measure from the bottom of one to the top of the next and account for line height before adding margins.

**Layout.** Apple centers two different widths on one axis. A workspace aligns many narrow columns to one starting edge. Draw guides through the significant edges in the existing design. Move the guides inward for the narrow screen, then clear secondary regions that threaten the main text measure.

**Components.** Look at the resting outline, then focus, selection and error separately. GOV.UK can draw two rectangular edges at once. Stripe offers theme controls for the inner field. GitHub’s table needs a stable text position when editing begins. Test the actual text origin before and after a border change.

**Motion.** Write down the moving layer, changed property, start and end values, duration, easing and interrupt behavior. Test midway through the transition. For a play control, a second press can arrive during the first label’s departure. For a search result, a match highlight that outlives the query points at the wrong word. Prefer an immediate update when overlapping frames could be misleading.

## Reproduce one relationship

This example borrows the changelog’s wide-screen proportions. The narrow values are adaptations. Use project variables where available.

```css
.entry {
  inline-size: min(36.25rem, 100% - 2rem);
  margin-inline: auto;
  font: 400 1.0625rem/1.6 system-ui, sans-serif;
}
.entry h1 {
  margin: 0;
  font-size: clamp(1.625rem, 5vw, 2rem);
  line-height: 1.125;
  font-weight: 590;
  letter-spacing: -.022em;
}
.entry figure { margin: clamp(1.5rem, 5vw, 3rem) 0; }
.entry img { display: block; width: 100%; height: auto; border-radius: .5rem; }
.entry figure + p { margin-block-start: 0; }
```

Use an image with intrinsic width and height. Check a two-line title at 320px and a single line at 1440px. Open the [local examples](../../assets/examples.html#linear), expand **Inspect design**, and resize. Compare the local line heights, swatches and geometry with the source table. The sketch deliberately uses original artwork. In reduced motion mode, verify that the final state remains visible without movement.
