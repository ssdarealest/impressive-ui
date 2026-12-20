# Choosing a visual direction

Use this when the brief says “polish,” “premium,” “less generic,” or “like this screenshot.” Keep the project’s typography, spacing and component conventions where they already work. The following are starting points for a new surface. Pick by task.

## Find the source of the problem

Cover the logo and read the first screen. What identifies the product? Where does the eye stop? Can a visitor predict the result of the primary action? Inspect the first screen again with the longest real value. Fix the earliest failure.

| Symptom | First experiment | Stop when |
|---|---|---|
| Looks like a template | Replace one stock illustration or benefit card with a real artifact, sample calculation or interactive result. | The content reveals what this particular product does. |
| Every section shouts | Remove one level of containers. Align related headings and labels. Give a single element the largest type. | You can trace the reading order in grayscale. |
| Feels cheap | Normalize optical alignment, number widths, icon weight, image crops and text baselines. | Two neighboring instances feel like the same component with different content. |
| Looks empty | Test an actual dataset. Give a new account a useful first action and an example of the outcome. | Empty and filtered states have distinct recovery paths. |
| Crowded on phones | Rank fields by what must remain comparable. Collapse one low-priority group at a time. | Primary evidence, action and a route to details all fit. |
| Busy after interaction | Keep dimensions stable, reserve feedback space and remove motion unrelated to input or status. | A second action never requires chasing a moving control. |

## Four compositions for the same print studio

Use the same content in each comparison. A print titled *First Ferry* is available in two sizes. One proof is waiting for approval.

### Editorial storefront

**Decision.** Does this print belong in my space? Lead with a large, accurately cropped image and a short title. Keep measurements and a size choice beside the print. Try a serif headline at `clamp(2.25rem, 5vw, 4.5rem)` with compact sans-serif labels. Choose a paper-toned canvas and a single ink color drawn from the work. Repeat the image edge alignment on the caption.

On phones, place the image and purchase controls in reading order. Keep variant differences visible. If the image fails, preserve dimensions, title, size and price. Avoid a full-screen introduction ahead of the work.

### Working queue

**Decision.** Which proof needs review first? Use a stable title column, tabular dates, a status label and a specific row action. Try 14–16px text in relative units, a 44–52px row and an 8px gap between related controls. Let whitespace separate tool groups. Use a thin rule only at a meaningful boundary. Echo the row alignment in the selected item's details.

On phones, let title and due date share a line when possible. Place the status and action below. Keep sorting visible after a selection. An oversized feature banner delays a repeated task here.

### Focused review

**Decision.** Can I approve this exact revision? Put revision and status next to a large proof. Offer a comparison with the previous version and an explicit choice to approve or request changes. Use a quiet surround that does not tint the artwork. Carry the revision number from the heading into confirmation copy.

On phones, preserve the comparison position when switching revisions. Keep a route back to the queue. Test an update arriving while the viewer is open. Never silently approve a newer revision than the one displayed.

### Interactive product introduction

**Decision.** Can the studio prepare my file? Show an example source and its resulting crop. Use the actual tool's handles, rulers or measurements as the visual identity. Pair a short benefit with a working sample before describing features. Use one accent for the selected crop and reinforce it with a labeled outline.

On phones, stack the source and result or offer a labeled switch with a common scale. Use a static, labeled example when processing is unavailable. Clearly distinguish a demo from a real upload.

## Translating a screenshot

1. Measure outer gutters, column proportions, text sizes, recurring gaps and alignment. If the capture scale is unknown, record relationships and label pixel values as estimates.
2. Separate repeatable rules from content. A green record sleeve may be artwork. It gives little evidence about the product’s primary button color.
3. Look for the closest existing tokens and components. Map each visible role to a project role before adding CSS. Use a supplied asset or one the project can use.
4. Rebuild structure first. Compare at the same viewport, font load state, zoom, data and theme. Fix geometry before adjusting color, shadow and motion.
5. For missing widths or states, propose a behavior and mark it as an inference. A still image cannot establish focus order, hover behavior or the result of a failed request.

## Final visual pass

Compare two states side by side, such as loaded and refreshing. Check the first and last row, the longest label and the primary action. Remove a decorative treatment temporarily. Keep it if it improves orientation, expresses something specific about this product, or explains an interaction. If the design still feels interchangeable, revisit the content and composition before adding more effects.
