# Storybook Controls · Where should a component preview stop inheriting styles?

[Storybook’s Controls example](https://storybook.js.org/docs/essentials/controls) · [Interactive sketch](../../assets/examples.html#controls)

Look at the prop names in the Controls example and then at the component in the canvas. The tool needs a stable voice even when the thing it renders switches to a different theme. That means deciding which side owns the font reset.

**Source** · [Storybook core 8.6.20](https://www.npmjs.com/package/@storybook/core/v/8.6.20), dist/theming/index.cjs. The following theme constants belong to that version. Arrangement, line heights and motion are proposed.

| Visual detail | What to look for |
|---|---|
| **Typography** | The base stack starts with Nunito Sans, the code stack with ui-monospace. Small steps are 12, 14 and 16px with weights 400 and 700. Try 14/20px for labels and 12/18px for type metadata. |
| **Color** | The light app ground is #F6F9FC, default text #2E3438, secondary accent #029CFD. Keep bright blue to small indicators. Choose a darker foreground for small links. Give the preview its own white ground. |
| **Spacing** | Allow 24px around the specimen, 8px around dense controls and 12px between property name and input. Hold specimen padding constant when changing the component’s own density. |
| **Layout** | Separate a canvas from a property table below it. On wide screens align names and editors in two columns. On narrow screens put labels above fields. A long enum should wrap inside its own cell. |
| **Components** | App and input radii are 4px. Keep this geometry in the tool even if the component is fully rounded. Use a divider to distinguish the control shelf from a white specimen. |
| **Motion** | Change prop values in one frame, 0ms. Give a hover tint 100ms if needed. A transition on the preview wrapper can conceal the duration of the component under review. |

**In your project**

Put a long name in the sketch, then toggle compact mode. Check the specimen bounds separately from the controls. In an actual component explorer, compare the same story in isolation to catch inherited font, line-height or color.

## Interaction notes

In Storybook's button example, the variant is represented by a string. A free text input follows naturally from the type. It also permits a designer to type a value the button cannot render.

The documentation narrows the domain to two choices, `primary` and `secondary`, and uses a radio control. It is a small before-and-after with a useful lesson for any configuration screen. The storage type tells you less about the right control than the set of valid values.

### A review exercise for an inspector panel

| Property | What to ask | Sketch or project treatment |
|---|---|---|
| Title | Can any customer text appear here? | Keep free text. Test diacritics, blank values and a long unbroken name. |
| Density | Are there exactly two states? | A labeled checkbox is enough for the sketch. Offer named choices if a third density is introduced. |
| Width | Is every number meaningful? | Use bounds and a visible unit. Include exact entry if the work requires it. |
| Preview mode | Does switching discard work? | Preserve the draft and expose Reset separately. |

Storybook shows arguments driving the component in a live preview. The table above is an application exercise. It makes no claim that a particular reset or persistence policy comes from Storybook.

Try entering a long title in the sketch and changing density without blurring the field first. Reset should restore the controls and rendered sample together. At 320px a wrapped preview can move the next control under the user's finger. Check the changed state as well as the initial screenshot. If the preview actually writes a shared record, use the [save workflow](../overall/patterns.md) and make the commit explicit.
