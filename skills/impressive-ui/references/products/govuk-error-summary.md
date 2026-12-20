# GOV.UK · An error link can skip two valid fields

[Design system examples and HTML](https://design-system.service.gov.uk/components/error-summary/) · [Interactive sketch](../../assets/examples.html#errors)

Look at the passport issue date example. Day has **5**, month has **12** and year is blank. A link that goes back to the beginning of “Date” leaves two valid controls between the user and the correction.

The example's summary targets `#passport-issued-year`. The date group has its own error description. This distinction between *what the error describes* and *where correction starts* is easy to lose in a reusable form component.

## How to choose a destination

| Input | Link target in the guidance |
|---|---|
| One text field | The input itself |
| Date with a known invalid part | The first invalid part |
| Grouped date with an ambiguous error | The first field in the group |
| Radio buttons or checkboxes | The first option |

On unsuccessful submission the summary receives focus. Its wording matches the errors by the fields. The design system also calls for an error cue in the document title. A summary and an inline error can share the same text while serving different points in a journey.

## A practical component contract

Keep an error's display text, description ID and focus destination together. Derive the summary and the inline message from the same entry. Preserve any existing help-text association. Avoid a second effect that immediately steals focus from the summary.

The local sketch uses one email field so you can follow the focus handoff. For a stronger test, add a second invalid field to your application, correct only the first, then submit again. Confirm that the second link remains accurate, including behind a sticky header. A network outage needs a retry path. Sending someone back to edit a valid answer would be misleading.
