# Apple MacBook Air · Why is the product name smaller than the promise?

[MacBook Air product page, Design section](https://www.apple.com/macbook-air/) · [Interactive sketch](../../assets/examples.html#apple)

The product name works like a caption above the line you remember. The name and the promise share a weight. Scale and the crop of the hardware do the separating.

**Measured** · Chrome, 1363 × 936, 20 Dec 2026, opening product block.

| Visual detail | What to look for |
|---|---|
| **Typography** | SF Pro Display, weight 600. Name 28/32px with +0.196px tracking, marketing line 64/70px with normal tracking, section heading 56/60px. Body stack starts with SF Pro Text at 17/25px, 400, −0.374px. |
| **Color** | White canvas, #1D1D1F copy. #0071E3 fills Buy behind white text. #0066CC is the darker blue used for text links on white. |
| **Spacing** | The name starts at y765. Its 32px line and an 8px gap put the large line at y805. There is 14px below that line. Keep these gaps distinct from the surrounding expanse of white. |
| **Layout** | A 1180px text region starts at x84. A 980 × 469px product image starts at x184. Both rectangles share a center axis while the image has 100px of extra inset per side. |
| **Components** | Buy measures 73 × 45px. Its 17/21px label has 11px vertical and 21px horizontal padding with a computed 980px radius. A fully rounded end is the transferable detail. |
| **Motion** | Buy reported a 0s transition. For a separate size comparison, try a 150ms outline-color change around the selected sample. Leave the silhouettes still. That timing is a proposal. |

**In your project**

Draw a center guide through the product image and copy block. Switch variants and compare the bottom edges and apparent scale. Preserve the ratio between objects even when their combined width must shrink. Use system-ui on platforms without the named fonts and recheck the line break.

## Interaction notes

Look at the order of the product views. First, two open laptops show different work on their displays. A back-to-back view brings the profiles together. The size labels and separate augmented reality links follow. Later, the page uses a backpack and an airplane seat to put the machines in everyday spaces.

The paired images answer “how different are these?” The environmental shots answer “where will this fit?” A row of isolated cutouts, each scaled to fill its own box, can answer neither.

### Changing the finish changes less of the picture

The finish selector lists Sky Blue, Silver, Starlight and Midnight. The page's image descriptions repeat a sequence of front and top, side, and matching cable for each finish. Holding the angle steady makes a subtle material change easier to inspect. The product page establishes the sequence. It does not specify the CSS scale used in the sketch.

### A print-shop comparison you can measure

The sketch uses A4 and A3 sheets. At the same scale, an A4 sheet drawn 150px wide implies an A3 width of approximately 212px, from `150 × 297 / 210`. The larger sheet has about twice the area. Two equal thumbnails labeled A4 and A3 would leave that difference to the imagination.

On a phone, shrink the pair together and preserve the baseline. Move the controls below when the labels no longer fit. A separate detail view can zoom into the ink or paper texture. Label it as a close-up so people don't use it to judge size.

Try changing selection without rescaling either sheet. Check that dimensions, price and pressed state agree, then hide the images and try the choice again. If the product distinction is a recurring charge, compare [Airbnb’s change of price basis](airbnb-price-display.md) instead.
