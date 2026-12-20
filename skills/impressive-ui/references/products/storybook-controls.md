# Storybook · A text field that accepts impossible states

[Storybook’s Controls example](https://storybook.js.org/docs/essentials/controls) · [Interactive sketch](../../assets/examples.html#controls)

In Storybook's button example, the variant is represented by a string. A free text input follows naturally from the type. It also permits a designer to type a value the button cannot render.

The documentation narrows the domain to two choices, `primary` and `secondary`, and uses a radio control. It is a small before-and-after with a useful lesson for any configuration screen. The storage type tells you less about the right control than the set of valid values.

## A review exercise for an inspector panel

| Property | What to ask | Sketch or project treatment |
|---|---|---|
| Title | Can any customer text appear here? | Keep free text. Test diacritics, blank values and a long unbroken name. |
| Density | Are there exactly two states? | A labeled checkbox is enough for the sketch. Offer named choices if a third density is introduced. |
| Width | Is every number meaningful? | Use bounds and a visible unit. Include exact entry if the work requires it. |
| Preview mode | Does switching discard work? | Preserve the draft and expose Reset separately. |

Storybook shows arguments driving the component in a live preview. The table above is an application exercise. It makes no claim that a particular reset or persistence policy comes from Storybook.

Try entering a long title in the sketch and changing density without blurring the field first. Reset should restore the controls and rendered sample together. At 320px a wrapped preview can move the next control under the user's finger. Check the changed state as well as the initial screenshot. If the preview actually writes a shared record, use the [save workflow](../overall/patterns.md) and make the commit explicit.
