# Storybook Controls · Keep an experiment reversible

[Source](https://storybook.js.org/docs/essentials/controls) · [Try the adaptation](../assets/examples.html#controls)

## Observed

Storybook Controls exposes component arguments using inputs such as booleans, bounded numbers, radios, selects and colors. A developer can exercise different states of the same story by changing those values.

## Adapt

For a theme editor, pair a realistic sample with controls labeled by role. Let a density choice change row spacing and a label input test wrapping. Keep preview settings local. Offer a clear reset and show a separate apply action only if saving is supported. Use the same component as production so changes reveal actual constraints.

Place controls alongside the preview when both fit. At narrow widths put the preview near the active field, without a sticky region that covers the form. Keep focus on the edited control while the preview updates. Announce discrete outcomes such as reset.

## Trade-off

A live preview suits cheap, reversible changes. Expensive rendering may need debouncing or an explicit preview action. Never connect an exploratory control to a destructive side effect. Avoid assuming every combination of props is valid.

## Verify

Enter a very long name, switch density twice, then reset. Check the actual component and every control agree with initial values. Navigate with the keyboard, test at 200% zoom, and confirm that previewing has left the saved preference untouched.
