# Liner Desktop · How do two oversized lines fit above a steady play control?

[Desktop source at 188cbe8](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) · [Interactive sketch](../../assets/examples.html#liner) · [Theme](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/app/globals.css) · [Cover banner](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/shared/ui/CoverBanner.tsx)

My Wave is wider than a heavy system font at the same size. The two lines share a variable-font configuration, but only the second gets both the larger scale and the brand color. The button below has a different trick. Its contents move inside a stable box.

**Source** · [title axes](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L1-L90), hero, global theme and cover at the revision above.

| Visual detail | What to look for |
|---|---|
| **Typography** | The hero requests the Roboto Flex variable via --font-roboto-flex. Weight 771, width axis 151, optical size 144, GRAD 0 and XOPQ 100. Leading 0.93 and tracking −0.01em bind the 50px and 80px lines. The large line is 1.6× the first. |
| **Color** | Dark mode pairs #FFFFFF with #DCF4CA on the headline. In light mode #18181B pairs with #86B864. The light brand fill is a separate #C4E8A8. Check contrast before reusing either light accent as text. |
| **Spacing** | 24px side and top insets, 14px below. Actions sit 20px under the title, 8px apart. The 16px glyph and its label sit 7px apart inside the main action. |
| **Layout** | Two regions share a 24px gap. Artwork on the right can use up to 56% of the hero. The title and button keep one left edge. The cover banner elsewhere uses a smaller 48px single line beside a 140px square. |
| **Components** | Minimum width 132px and 22px horizontal padding. A 14px loading ring with a 2px stroke sits over the center. The neighboring glyph button has a 52px width. |
| **Motion** | The label enters from +12px and exits toward −12px with 3px blur over 320ms. Pending opacity is 0.3. The loader scales from 0.6 to 1 in 200ms. Both use cubic-bezier(.22,1,.36,1). The backdrop crossfade uses 600ms ease-out. |

**In your project**

In a title with Vietnamese diacritics, inspect the top and bottom of both lines before adopting 0.93 leading. Open up the leading if marks touch. For reduced motion leave the words stationary, keep a readable pending label and update the icon immediately.

## Interaction notes

The detail worth taking from My Wave is a fraction of a second long. Press Play. The playback service may report several intermediate states before audio starts. If the icon follows each report literally, the button can appear to change its mind.

### Two clocks in one button

In [MyWaveHero.tsx, lines 225–228](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L225-L228), the icon depends on both the player state and a local `starting` flag. The comment explains the reason for keeping Pause visible through the transition. [The control itself](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L251-L305) holds at least 132px of width, sets `aria-busy`, dims the label and overlays a loading indicator. The handler also [guards against repeated starts](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L155-L162).

There are two facts to communicate. The app accepted the action. Audio may still be on its way.

### Try it in a podcast library

In the sketch, expand Inspect design and press Resume. The replacement label enters over 320ms. The sample keeps the pending text legible without an overlaid spinner and disables movement for reduced motion. Its pending label says Starting because the sample cannot cancel a start. In a real player, delay the start request, press Resume twice, then reject it. Check that only one request ran, that the title stayed put and that the user can retry. Show a cancellable Pause action only if the player can honor it. Otherwise show a clear starting state.

At 320px, return from an episode to a filtered library. Restore focus, selection and scroll by episode ID. If completion removes that episode, move to the next item or list heading. Where browsing is the ongoing task, compare [Spotify's side panels](spotify-desktop.md) before giving one recording the entire top of the screen.

[Theme integration](liner-theme.md) and [scoped CSS](../../assets/liner-ui.css) are adaptations. Their mobile sizes and colors are independent design choices.
