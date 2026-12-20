# Resend · Where does the serif give way to the interface?

[Resend homepage](https://resend.com/) · [Interactive sketch](../../assets/examples.html#landing)

The opening promise and the integration instructions use different typefaces. Compare the thick and thin curves in the headline to the tight, even strokes in the next heading. The second heading also moves left. Changing the font alone misses half the composition.

**Measured** · Chrome, 1363 × 936, 20 Dec 2026. Family names are CSS aliases. See also [Resend’s brand guide](https://resend.com/handbook/design/what-are-our-brand-guidelines).

| Visual detail | What to look for |
|---|---|
| **Typography** | domaine at 96/96px, 400, −0.01em for the hero. aBCFavorit at 56/67.2px, 400, −0.05em for the integration heading and 20/26px for a feature title. Inter Website at 18/27px for the introduction and 16/24px for actions. |
| **Color** | #000000 ground, #F0F0F0 general text, #FFFFFF primary action text. #A1A4A5 carries both the explanatory paragraph and the secondary action. The type contrast survives without a chromatic accent. |
| **Spacing** | The hero title has 12px bottom padding. Its two 96px lines occupy a 204px box. The next section heading leaves 8px below. |
| **Layout** | Headline at x125 in a 480px column. The next heading starts at x61 in a 1232px region. The extra 64px hero inset gives the opening illustration room to counterbalance the text. |
| **Components** | Compare the two Get started links. The header uses 14/20px text with 16px horizontal padding. The hero uses 16/24px with 20px padding. Both report a 16px radius. |
| **Motion** | The secondary action declares 200ms for color and background-color with cubic-bezier(.4,0,.2,1). This is a button transition. It says nothing about the illustration’s frame rate. |

**In your project**

Set the same phrase in a local high-contrast serif and the project sans. Adjust the serif size until the intended break survives, then keep the demo labels in the sans. In a narrow layout, align the demo and headline to a single edge. A 64px nested inset would steal a fifth of a 320px screen.

## Interaction notes

A developer arriving on Resend's homepage has two reasonable next actions. Start an account, or find out how much work the integration involves. The opening names developers directly and includes an agent-prompt action. The integration section farther down answers the second question in the visitor's own working language.

### Follow one example through the page

The language choices include Node.js, Python, Go, REST and SMTP. Under Node.js the page also names frameworks. The source example shows the import, a placeholder credential, message fields, an error branch and a returned result. A GitHub link gives the reader somewhere to go when the excerpt runs out.

Later, the page shows a Send control and responses containing an HTTP status and an ID. The sample recipient appears in both the code and the demonstration. That repeated value is a small continuity cue. It connects the code a developer might write with what the product shows afterward. The public page alone does not establish that a particular message was delivered.

### What belongs on the first screen?

For a product with several SDKs, language choice is meaningful. For a URL formatter, a dozen language tabs would hide the only thing a visitor needs to see. The local sketch puts an editable headline beside its resulting path. The service promise, example input and output use the same vocabulary.

Try a title with accents, then punctuation alone. The output should stay readable without showing a fictitious success. On narrow screens, place input before output, wrap the path and keep the complete value available to copy. When a live example requires private data, use a labeled sample pair.

One useful review question is whether a visitor could take the next step using a value they just saw on the page. If every example starts over with unrelated data, connect those examples before adding another feature section.
