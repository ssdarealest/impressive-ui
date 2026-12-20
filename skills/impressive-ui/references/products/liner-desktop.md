# Liner Desktop · What happens between Play and playing

[Desktop source at 188cbe8](https://github.com/tryliner/desktop/tree/188cbe889f20bf2ea6b03e33db93008d095b6298) · [Interactive sketch](../../assets/examples.html#liner)

The detail worth taking from My Wave is a fraction of a second long. Press Play. The playback service may report several intermediate states before audio starts. If the icon follows each report literally, the button can appear to change its mind.

## Two clocks in one button

In [MyWaveHero.tsx, lines 225–228](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L225-L228), the icon depends on both the player state and a local `starting` flag. The comment explains the reason for keeping Pause visible through the transition. [The control itself](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L251-L305) holds at least 132px of width, sets `aria-busy`, dims the label and overlays a loading indicator. The handler also [guards against repeated starts](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L155-L162).

That matters more to a listener on a slow connection than the choice of easing. There are two facts to communicate. The app accepted the action. Audio may still be on its way.

## How the hero earns its space

| Where to look | Implementation | What I would borrow |
|---|---|---|
| [Home feature](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/features/home/ui/MyWaveHero.tsx#L251-L323) | A 24px inset, 50px first line and 80px accented second line. The visual at right is capped at 56% of the container. | Give the name and action a shared starting edge. Reserve an area for the artwork and check long translations before adopting the type scale. |
| [Cover banner](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/shared/ui/CoverBanner.tsx#L10-L68) | A 140px square, a single-line 48px title and a 600ms background fade. | Let a cover change slowly while the action stays immediately available. Provide the whole title elsewhere if truncation loses meaning. |
| [Loading banner](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/shared/ui/CoverBanner.tsx#L167-L210) | Loading placeholders occupy the same cover and action regions as the loaded banner. | Measure the distance a control moves between loading and ready. Target zero. |
| [Theme](https://github.com/tryliner/desktop/blob/188cbe889f20bf2ea6b03e33db93008d095b6298/src/app/globals.css) | Dark surfaces step from `#000000` to `#0A0A0A`, `#141414` and `#1A1A1A`. The brand fill changes from `#DCF4CA` in dark mode to `#C4E8A8` in light mode. | Keep the quiet surface ladder. Use the project's own action and focus colors. |

## Try it in a podcast library

The sketch simulates a delayed start and a failed request. Its pending label says Starting because the sample cannot cancel a start. In a real player, delay the start request, press Resume twice, then reject it. Check that only one request ran, that the title stayed put and that the user can retry. Show a cancellable Pause action only if the player can honor it. Otherwise show a clear starting state.

At 320px, return from an episode to a filtered library. Restore focus, selection and scroll by episode ID. If completion removes that episode, move to the next item or list heading. Where browsing is the ongoing task, compare [Spotify's side panels](spotify-desktop.md) before giving one recording the entire top of the screen.

[Theme integration](liner-theme.md) and [scoped CSS](../../assets/liner-ui.css) are adaptations. Their mobile sizes and colors are independent design choices.
