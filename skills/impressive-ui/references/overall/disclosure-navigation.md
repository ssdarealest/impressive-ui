# W3C disclosure navigation · Reveal a group of destinations

[Source](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) · [Try the adaptation](../../assets/examples.html#navigation)

## Observed

The W3C example uses disclosure buttons and lists of links for site navigation. Escape closes an open group and returns focus to its controller. Moving focus outside the navigation also dismisses it. The example describes optional arrow keys and explicitly calls for testing with assistive technologies.

## Adapt

For a compact documentation header, keep the current section and a “Browse guides” button on the same baseline. Open an in-flow list directly below it. Link the button to the list with `aria-controls`, mirror visibility in `aria-expanded` and use `hidden` for a collapsed list. Keep ordinary anchors and browser link behavior. Give the current page `aria-current="page"` when applicable.

Use a single source of open state for click, keyboard and dismissal. Focus should stay on the trigger when it opens. The next Tab lands on the first link. Escape from inside the group restores focus to the button. When someone tabs out, close without dragging focus back.

On a phone, let labels wrap and expand the list in flow. If a full navigation bar replaces the disclosure at a breakpoint, ensure a focused link remains reachable and old hidden copies leave the tab order.

## Trade-off

A disclosure adds one action to reach every hidden page. Keep high-frequency destinations visible when space permits. Use an application menu only when you implement its full keyboard behavior. A modal drawer also needs focus containment and an exit path.

## Verify

Open with Enter, follow a link and check the destination. Return and repeat with Space, Tab and Escape. Test focus leaving the region, keyboard focus across a resize, touch without hover and a long label at 200% zoom. Inspect the accessibility tree for expanded state, names and link order.
