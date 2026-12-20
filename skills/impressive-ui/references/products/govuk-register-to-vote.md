# GOV.UK registration · What gives a plain start button its visual weight?

[Registration service entry page](https://www.gov.uk/register-to-vote) · [Interactive sketch](../../assets/examples.html#start)

There is no panel around the introduction. The strong rectangle comes after the reading, where a change of color, weight and silhouette can all point at the same action.

**Measured** · Chrome, 1363 × 936, 20 Dec 2026. Compare the service with the [layout guidance](https://design-system.service.gov.uk/styles/layout/) and [responsive spacing scale](https://design-system.service.gov.uk/styles/spacing/).

| Visual detail | What to look for |
|---|---|
| **Typography** | GDS Transport. H1 48/50px, 700. Prose 19/25px, 400. The action sits between them at 24/24px, 700. Use Arial or your own licensed sans for a separate service. |
| **Color** | #0B0C0C text and #1A65A6 links on white. The main action uses white text over #0F7A52. Compare the small area of green with the area occupied by underlined links. |
| **Spacing** | Title top y547, first paragraph y627. The intervening 30px is 10px larger than the 20px bottom margin on a paragraph. The spacing guide’s step 6 reduces to 20px on small screens. |
| **Layout** | The page used 960px from x194. The primary 630px region and a 300px rail are separated by 30px. Match the observed text measure before adopting a framework’s current maximum. |
| **Components** | Start now measured 158 × 43px with square corners. Padding is 8px above, 10px either side and 7px below. Include the arrow when judging optical centering. |
| **Motion** | The button reported a 0s transition. In an adaptation switch the fill and bottom edge immediately on press. Keep the text aligned and show focus without a fade. |

**In your project**

Try adding a paragraph and a second supporting link. The body should still read as one continuous column. Keep the button at its content width on desktop, then test the widest translated verb at phone width.

## Interaction notes

The first useful outcome on this page may be leaving it. Someone who wants to check their registration gets a route to a local office. Someone who needs an anonymous registration gets a separate route before reaching the main action.

### Read from the top down

The opening list distinguishes registering, opting out of the open register and updating personal details. Then come alternative paths and a Welsh-language link. Inside the online section, a short explanation of when to register again and an approximate duration sit above **Start now**.

The page puts the National Insurance number guidance *after* the start action. It also explains that a person can continue without that number. A checklist that made every requested item look mandatory would change the meaning of the service.

This study concerns the sequence of information on the linked page. For the service's current requirements, refer to GOV.UK itself.

### Transfer the distinction

For a studio membership form, place the required induction status before the start button. If a membership number only speeds up lookup, say so near the field. A returning applicant looking for a draft needs a way to retrieve it. Treat the draft route as a separate action only if the service supports it.

In the sketch, choose a studio, go back and return. The choice should survive. At a narrow width, check where the first action falls after translation. Read the page aloud through the start link and ask whether it makes a useful document sound compulsory. For a failure after submission, see [GOV.UK's error summary](govuk-error-summary.md).
