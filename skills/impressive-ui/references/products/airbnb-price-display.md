# Airbnb · When the cheaper night costs more

[Airbnb’s April 2025 pricing announcement](https://news.airbnb.com/total-price-display-is-now-standard-globally) · [Interactive sketch](../../assets/examples.html#airbnb)

Consider two five-night stays. One costs $28 a night plus a $20 fee. The other costs $31 a night with no fee. The first wins on the nightly rate and loses on the trip total, $160 against $155. The first calculation comes from Airbnb's 2023 example. The second listing is invented to expose the reversal.

## Read the two releases together

The [2023 Summer Release media guide, page 11](https://news.airbnb.com/wp-content/uploads/sites/4/2023/05/Airbnb-2023-Summer-Release-Media-Guide.pdf#page=11) shows a Bangkok result. The display setting is on. Beneath the photo, host and dates, the total is underlined. Activating it opens a price breakdown over the dimmed results. The five nights and service fee reconcile to the amount on the card. The visitor can inspect the arithmetic without losing the listing.

Airbnb's [original rollout](https://news.airbnb.com/airbnb-is-introducing-total-price-display-and-updating-guest-checkout) also names the map, filter and listing page. In April 2025 the company announced that displaying the total with fees in search became standard worldwide. Its footnotes describe regional differences in tax inclusion. Copying the old toggle into a current design would miss the most interesting part of the change.

## Try to break the comparison

The local example uses a flat illustrative fee and USD before taxes. Change the number of nights while the breakdown is open. Check the summary and the itemized lines against the same calculation. For a production booking flow, carry the selected dates, guest count, currency and tax basis into the displayed quote. Use that same basis for ordering and filtering.

With a $157 trip budget in the example above, only the second option qualifies. If both cards survive the filter, check whether the filter still uses nightly rates. A change in typography cannot fix the wrong comparison.

Keep the amount and its basis together on a phone. Give the total a keyboard-operable disclosure. Preserve the previous result and scroll position when the breakdown closes. See [Stripe](stripe-payment-element.md) for the next decision, choosing a payment method.
