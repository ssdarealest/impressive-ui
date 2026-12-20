# GOV.UK error summary · How do the error border and focus outline coexist?

[Design system examples and HTML](https://design-system.service.gov.uk/components/error-summary/) · [Interactive sketch](../../assets/examples.html#errors)

Two rectangles can occupy the same edge. The outer yellow line says where focus is. The inner red line groups the errors. When focus enters a link, the yellow moves to the text and the red frame stays.

**Source** · [GOV.UK Frontend 6.6.0](https://www.npmjs.com/package/govuk-frontend/v/6.6.0), dist/govuk/govuk-frontend.min.css, .govuk-error-summary rules. Values assume a 16px root and default color fallbacks.

| Visual detail | What to look for |
|---|---|
| **Typography** | GDS Transport with Arial fallback. Bold title 21/25px on small screens, 24/30px on larger ones. Summary links use weight 700. Desktop body 19/25px. |
| **Color** | #0B0C0C text, #CA3535 error border, #FFDD00 focus. Focused links switch to dark text on yellow. Keep whitespace inside the frame white. |
| **Spacing** | Small to large, padding changes from 15 to 20px. Title bottom margin follows the same step. Space after the summary grows from 30 to 50px. |
| **Layout** | Keep the title and links on the same inset. At large size the 5px stroke plus 20px padding starts the text 25px from the outer border. Leave space outside for focus. |
| **Components** | 5px solid border and a separate 3px focus outline. The focused link loses its underline and gains a yellow 2px top extension and a dark 4px bottom edge. Hover thickens the underline to at least 3px. |
| **Motion** | These focus rules swap paint immediately. Keep the outline at 0ms in the adaptation. A shaking error box would move the very link someone is trying to read. |

**In your project**

Submit the blank sketch, then Tab once. Compare the frame on both stops. Check a wrapped link at 200% zoom. A parent with overflow hidden can clip the outer 3px even if the summary itself fits.

## Interaction notes

Look at the passport issue date example. Day has **5**, month has **12** and year is blank. A link that goes back to the beginning of “Date” leaves two valid controls between the user and the correction.

The example's summary targets `#passport-issued-year`. The date group has its own error description. This distinction between *what the error describes* and *where correction starts* is easy to lose in a reusable form component.

### How to choose a destination

| Input | Link target in the guidance |
|---|---|
| One text field | The input itself |
| Date with a known invalid part | The first invalid part |
| Grouped date with an ambiguous error | The first field in the group |
| Radio buttons or checkboxes | The first option |

On unsuccessful submission the summary receives focus. Its wording matches the errors by the fields. The design system also calls for an error cue in the document title. A summary and an inline error can share the same text while serving different points in a journey.

### A practical component contract

Keep an error's display text, description ID and focus destination together. Derive the summary and the inline message from the same entry. Preserve any existing help-text association. Avoid a second effect that immediately steals focus from the summary.

The local sketch uses one email field so you can follow the focus handoff. For a stronger test, add a second invalid field to your application, correct only the first, then submit again. Confirm that the second link remains accurate, including behind a sticky header. A network outage needs a retry path. Sending someone back to edit a valid answer would be misleading.
