# GOV.UK error summary · Give every validation error a destination

[Source](https://design-system.service.gov.uk/components/error-summary/) · [Try the adaptation](../assets/examples.html#errors)

## Observed

The design system moves focus to a summary after unsuccessful validation. Its links use the same wording as the corresponding inline errors. A grouped date can point to the precise invalid part, and a radio group points to its first choice.

## Adapt

For account settings, keep one ordered error collection keyed by field ID. Derive summary links, inline messages and invalid states from it. Preserve valid edits. After a failed submit, render the summary with a heading and `tabindex="-1"`, then focus it once. Make each link target the actual control. Use `aria-invalid="true"` and append the error ID to any existing `aria-describedby` value.

For a missing separator, try “Enter an email address with an @ sign.” Clear resolved messages when revalidating. A server outage belongs in a retry message, because changing a correct address cannot fix the network.

## Trade-off

A summary makes dispersed failures navigable. On a single compact inline edit, moving focus away from the only input can interrupt correction. Keep the error beside that input unless the product requires a summary. Avoid competing focus moves and duplicate announcements.

## Verify

Submit two invalid fields by keyboard. Follow both links, fix one field and resubmit. Verify the remaining link and retained values. Simulate a rejected save with valid inputs and check for retry without a success message. Test that a sticky header leaves the focused field visible.
