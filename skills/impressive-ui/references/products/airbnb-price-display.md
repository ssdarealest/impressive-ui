# Airbnb pricing · Why does the price read as a link underneath the photo?

[Airbnb’s April 2025 pricing announcement](https://news.airbnb.com/total-price-display-is-now-standard-globally) · [Interactive sketch](../../assets/examples.html#airbnb)

In the [2023 media guide, page 11](https://news.airbnb.com/wp-content/uploads/sites/4/2023/05/Airbnb-2023-Summer-Release-Media-Guide.pdf#page=11), locate the heart over the upper right, the portrait near the lower left and the five dots near the bottom center. Below the image the rating sits opposite the location. The underlined total closes the stack.

**Release artwork** · 2023. The breakdown sits over a dimmed result with a close control on the left and amounts on the right. The 2025 announcement updates the pricing policy. The following CSS values are proposals.

| Visual detail | What to look for |
|---|---|
| **Typography** | Try a rounded humanist sans at 15/19px. Give the place and amount weight 600, dates and host 400. Set the breakdown at 16/22px with tabular numerals. Underline the entire price phrase with a 3px offset. |
| **Color** | #222222 for place and price, #686868 for dates and #DDDDDD for the subtotal rule on white. Use a local dark scrim behind white photo controls when the image is bright. |
| **Spacing** | 12px from crop to place, 2px between secondary lines and 8px before the price. Within the breakdown, 16px line gaps and a longer 24px break around the total separate arithmetic from the answer. |
| **Layout** | Try a 20:19 crop with 12px corners. Give the title a flexible column and rating its natural width. In the breakdown align every amount to the same end edge, including the final total. |
| **Components** | Keep the radius on the image. Leave text on the page. A 24px heart can sit inside a 44px target. Keep a visible underline even if the amount wraps onto its own line. |
| **Motion** | For a sheet, try a 12px upward entrance over 200ms ease-out and a 140ms scrim fade. Keep the image stationary. The offline inline disclosure opens immediately and needs no scrim. |

**In your project**

Use a portrait crop and a bright sky crop. Check each overlay on both. Then replace the rate with a six-digit localized total. If the underline intersects the next line, increase line-height before reducing price size.

## Interaction notes

Consider two five-night stays. One costs $28 a night plus a $20 fee. The other costs $31 a night with no fee. The first wins on the nightly rate and loses on the trip total, $160 against $155. The first calculation comes from Airbnb's 2023 example. The second listing is invented to expose the reversal.

### Read the two releases together

The [2023 Summer Release media guide, page 11](https://news.airbnb.com/wp-content/uploads/sites/4/2023/05/Airbnb-2023-Summer-Release-Media-Guide.pdf#page=11) shows a Bangkok result. The display setting is on. Beneath the photo, host and dates, the total is underlined. Activating it opens a price breakdown over the dimmed results. The five nights and service fee reconcile to the amount on the card. The visitor can inspect the arithmetic without losing the listing.

Airbnb's [original rollout](https://news.airbnb.com/airbnb-is-introducing-total-price-display-and-updating-guest-checkout) also names the map, filter and listing page. In April 2025 the company announced that displaying the total with fees in search became standard worldwide. Its footnotes describe regional differences in tax inclusion. Copying the old toggle into a current design would miss the most interesting part of the change.

### Try to break the comparison

The local example uses a flat illustrative fee and USD before taxes. Change the number of nights while the breakdown is open. Check the summary and the itemized lines against the same calculation. For a production booking flow, carry the selected dates, guest count, currency and tax basis into the displayed quote. Use that same basis for ordering and filtering.

With a $157 trip budget in the example above, only the second option qualifies. If both cards survive the filter, check whether the filter still uses nightly rates. A change in typography cannot fix the wrong comparison.

Keep the amount and its basis together on a phone. Give the total a keyboard-operable disclosure. Preserve the previous result and scroll position when the breakdown closes. See [Stripe](stripe-payment-element.md) for the next decision, choosing a payment method.
