# Stripe Payment Element · Why did a wallet disappear?

[Stripe’s Payment Element layout examples](https://docs.stripe.com/payments/payment-element) · [Interactive sketch](../../assets/examples.html#checkout)

A checkout has an express row at the top and payment choices farther down. After the express row ships, Apple Pay disappears from the lower group. Before filing a bug, look at the whole page.

Stripe documents this behavior when the Express Checkout Element and Payment Element are combined. Wallets such as Apple Pay and Google Pay appear in the express element to avoid duplication. A component screenshot can make a correct page look broken.

## Look at the same choice set three ways

Stripe illustrates horizontal tabs, a vertical accordion with radio buttons, and a vertical accordion without them. These layouts answer different questions about space. A horizontal row keeps fields close to the top. A vertical list gives long names a full line. A radio can help identify the active choice when both the collapsed and expanded headers look similar.

Payment methods can vary with location, amount and currency. A two-tab mockup is an especially weak test if the set changes in production. Try the shortest and longest eligible lists in a test environment. Verify that the active option is still recognizable with color removed.

## A small test at the boundary

The sketch switches instructions between paying online and paying at the venue. It uses local radio inputs and has no provider integration. The USD 48 order stays visible as instructions change.

For an actual checkout, test the express row with and without eligible wallets. Check for a duplicate choice, a gap where a missing row used to be and a final action pushed below the keyboard. Keep payment details in the provider's controls. If a response is interrupted, reconcile the existing attempt before offering another payment.

For a price that changes as the user edits the order, read [Airbnb's totals](airbnb-price-display.md) first.
