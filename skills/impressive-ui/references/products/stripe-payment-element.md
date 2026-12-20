# Stripe Payment Element · What makes a hosted field belong to the checkout?

[Stripe’s Payment Element layout examples](https://docs.stripe.com/payments/payment-element) · [Interactive sketch](../../assets/examples.html#checkout)

Compare the curves at the edge of a payment method and the first field below it. The gap, border weight and label position often reveal an embedded surface more readily than the logo does.

**API example** · [Elements Appearance API](https://docs.stripe.com/elements/appearance-api). The values in its variables example are configurable inputs. Individual merchants choose their own themes.

| Visual detail | What to look for |
|---|---|
| **Typography** | The example supplies Ideal Sans, system-ui, sans-serif. Stripe recommends at least 16px for mobile inputs. Try 16/24px for values and 14/20px at 500 for external labels. Test the fallback before loading an optional font. |
| **Color** | Example variables map #0570DE to primary, #FFFFFF to background, #30313D to text and #DF1B41 to danger. Supply resolved colors for those variables. Keep selection and error colors distinct. |
| **Spacing** | The example uses a 2px spacingUnit. That is a scale input. For the surrounding form, try 6px from label to field, 12px between related fields and 24px between sections. |
| **Layout** | Compare tabs with stacked accordion rows using the same content. Match the outer form’s text start to the embedded label. Check field alignment again when a selected method reveals extra details. |
| **Components** | A 4px borderRadius feeds tabs and inputs in the example. Use the supported appearance rules for a selected tab or focused input. In a separate mock, an inset ring can thicken without moving the label. |
| **Motion** | For the host controls, try a 120ms border-color transition with immediate focus. Let the embedded form own its height. A second animation around it can leave a visible gap as fields expand. |

**In your project**

Place a native contact field above the payment block. Compare the two labels, first typed glyph, corner radius and error baseline. Change one variable at a time. The offline choice list demonstrates selection geometry without loading Stripe.

## Interaction notes

A checkout has an express row at the top and payment choices farther down. After the express row ships, Apple Pay disappears from the lower group. Before filing a bug, look at the whole page.

Stripe documents this behavior when the Express Checkout Element and Payment Element are combined. Wallets such as Apple Pay and Google Pay appear in the express element to avoid duplication. A component screenshot can make a correct page look broken.

### Look at the same choice set three ways

Stripe illustrates horizontal tabs, a vertical accordion with radio buttons, and a vertical accordion without them. These layouts answer different questions about space. A horizontal row keeps fields close to the top. A vertical list gives long names a full line. A radio can help identify the active choice when both the collapsed and expanded headers look similar.

Payment methods can vary with location, amount and currency. A two-tab mockup is an especially weak test if the set changes in production. Try the shortest and longest eligible lists in a test environment. Verify that the active option is still recognizable with color removed.

### A small test at the boundary

The sketch switches instructions between paying online and paying at the venue. It uses local radio inputs and has no provider integration. The USD 48 order stays visible as instructions change.

For an actual checkout, test the express row with and without eligible wallets. Check for a duplicate choice, a gap where a missing row used to be and a final action pushed below the keyboard. Keep payment details in the provider's controls. If a response is interrupted, reconcile the existing attempt before offering another payment.

For a price that changes as the user edits the order, read [Airbnb's totals](airbnb-price-display.md) first.
