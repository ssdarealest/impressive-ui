# Stripe Payment Element · Keep the active choice close to its requirements

[Source](https://docs.stripe.com/payments/payment-element) · [Try the adaptation](../assets/examples.html#checkout)

## Observed

Stripe documents a Payment Element with horizontal tabs or vertically stacked choices. The component handles method-specific inputs and validation. Available methods can vary with customer context, including currency and location.

## Adapt

For a ticket checkout, let the provider render the supported methods. Keep the order, total and currency legible beside or just above the final action. Use a vertical arrangement when translated method names crowd the row. Present method-specific guidance where the selected option expands. Keep the selected label visible.

While a submission is pending, prevent repeat activation and indicate progress. Distinguish incomplete input, a declined attempt, an unresolved result and confirmed success. When the result is unknown, check the existing status before offering another attempt. Leave payment credential handling to the provider.

## Trade-off

A compact horizontal row works for a few short names. A vertical list stays legible with longer labels but can push the total away. Avoid duplicating wallet controls or displaying unavailable options. A decorative custom form can obscure provider feedback.

## Verify

In a test environment, switch methods by keyboard, simulate a decline and interrupt a pending request. Confirm that the displayed amount agrees with the order, the user sees the correct next step and repeated activation cannot create duplicate submissions. Check the narrow layout with longer method names.
