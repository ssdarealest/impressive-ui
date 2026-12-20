# Linear Changelog · How does a 580px column hold a wide release page?

[December 3, 2026 entry](https://linear.app/changelog/2026-12-03-linear-documents) · [Interactive sketch](../../assets/examples.html#linear)

The back link sits near the left edge of the window. The title, image and first paragraph start 306px farther in. That empty strip does real work. It keeps site navigation outside the reading column.

**Measured** · Chrome, 1363 × 936, dark appearance, 20 Dec 2026. The source above is a single entry.

| Visual detail | What to look for |
|---|---|
| **Typography** | Inter Variable. Title 32/36px, weight 590, tracking −0.022em. Subhead 24/31.92px at 590, −0.012em. Body 17/27.2px at 400. The tighter face ends where sustained reading begins. |
| **Color** | #08090A canvas, #F7F8F8 title and body links, #D0D6E0 paragraphs, #8A8F98 metadata. The title is the brightest large shape before the image. |
| **Spacing** | 48px from the bottom of the title box to the image and another 48px from image to prose. A later subheading has a 56px top margin. |
| **Layout** | The title starts at x384, y210. A 580 × 326px frame at y294 fills the centered text measure. Prose resumes at y668. The back link starts at x78. |
| **Components** | 8px media corners. The Share button is 79 × 24px with 8px horizontal padding, fully rounded ends and a 15/24px label. The back link is 14/24px. |
| **Motion** | Declared CSS varies by target. The back link changes color in 120ms. Share transitions its border in 160ms with cubic-bezier(.25,.46,.45,.94). Article links declare 250ms for color, decoration color and background. |

**In your project**

Try a screenshot with tiny text. Keep the full frame for context and offer a full-size view. Then try a short fix without a screenshot. Remove the media slot and its two margins together. Preserve the title weight if the local variable font supports it, otherwise compare 600 at the same wrap.

## Interaction notes

Open the December 3 entry and skim only the headings. Linear Documents gets the lead, an image of the document home and a list of uses. Farther down, a dry-run feature for automations gets its own explanation. Team-scoped access fits into a much shorter section.

Now compare that page with [the December 17 launch](https://linear.app/changelog/2026-12-17-orbit-launches). There, headings distinguish work a visitor can opt into, preview features and something still to come. The next step differs between sections. Reading only the first button would give a misleading picture of availability.

### Where the visual rhythm changes

On the [changelog index](https://linear.app/changelog), look at the November 12 entry about bringing a provider key. The main explanation includes who can enable it, where to go and how billing is split. Below that, the fixes use short area labels and individual descriptions. Someone scanning for one bug can pass over the setup guidance.

A common release template asks for an image, summary and call to action on every item. That gives a corrected filename the same weight as a new workflow. It also creates pressure to invent art for changes that are best expressed in one line.

### A useful editing pass

Take one release and strip each item to the decision it changes. A new capability needs a recognizable example and an entry point. A rollout needs an availability label. A fix needs the affected surface and the behavior that changed. A migration deadline belongs by the version and should remain visible when the rest is collapsed.

The sketch experiments with a disclosure for small fixes. That choice is ours. Try linking directly to an individual fix and opening it on a phone. If the item cannot be found without manually expanding several sections, keep the list visible or expand the linked section on arrival.

For Linear's in-app layout, see [the workspace redesign](linear-workspace.md).
