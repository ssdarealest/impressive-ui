# Liner Desktop · Make the current item unmistakable

[Source](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) · [Try the adaptation](../assets/examples.html#liner)

## Observed

The desktop app gives the featured listening experience a different scale from the surrounding collection. These details come from revision `188cbe8`. The recommendations in the next section extend the earlier Liner UI handbook.

| Source | Detail | Design reading |
|---|---|---|
| [MyWaveHero.tsx](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx) | Two display lines at 50px and 80px, a 24px inset, and an accent on the second line. The starting state has its own feedback. | The type contrast identifies the feature even before the artwork resolves. |
| [globals.css](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/app/globals.css) | Dark surfaces move from `#000000` through `#0A0A0A` and `#141414` to `#1A1A1A`. Brand fills use `#DCF4CA` in dark mode and `#C4E8A8` in light mode. | Closely spaced surface tones leave strong color available for interaction. |
| [Panel.tsx](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/shared/ui/Panel.tsx) | Rounded panel and fill treatments, including a translucent backdrop. | Background treatment can group related content. |
| [CoverBanner.tsx](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/shared/ui/CoverBanner.tsx) | A 140px square cover, 48px heading and 600ms backdrop crossfade. | Artwork, title and actions form a single identifiable unit. |

## Adapt

For a podcast library, start with the unfinished episode. Put the show name above a two-line episode title and the remaining time beside Resume. Repeat an original contour pattern on the featured cover and small thumbnails. Give the rest of the list plain rows with consistent time alignment. Keep the play action and progress legible when artwork fails.

- **Wide.** Reserve a fixed artwork ratio beside a flexible text column. Use the feature section's inset to align the first list title. Keep secondary actions visually quiet.
- **Narrow.** Use smaller artwork or move it above the title. Let names wrap, keep Resume visible and reserve space for any persistent transport bar. Persist the filter and stable episode ID before opening detail.
- **Theme.** Map the [scoped starter](../assets/liner-ui.css) to existing roles using [the integration notes](integration.md). Its darker light-theme accent text, 44px touch goal, 8/12/20px radii and shorter transitions are choices for this adaptation.
- **Motion.** Crossfade artwork only when useful. Keep the title and controls stable, provide an opaque surface when blur is unavailable, and stop decorative animation for reduced motion.

## Trade-off

Large type gives one item priority. A queue of equally urgent recordings needs compact, aligned rows. Transfer the type hierarchy to the current selection and leave the rest quiet. Keep persistent playback controls only if the product supports playback across screens.

## Verify

At 320 CSS pixels, filter to unfinished episodes, scroll several screens, open one, then go back. Check that the filter, scroll position, focus and selection return to the same episode. Test an item that disappears after completion. Focus the next logical row or the list heading. Repeat with missing art, a long localized title, reduced motion and a failed start. Ensure the last row is reachable above any player.
