# Review checklist

Record each check as passed, needs work, untested, or not applicable. Include evidence. Run relevant project checks and exercise the interface in a browser when possible.

| Check | What to look for |
|---|---|
| Scope | Unrelated screens and portaled dialogs keep the correct theme. URLs, permissions, and existing actions still work. |
| Width and zoom | Test at 320, 360, 768, and 1440px and at 200% zoom. Check for page overflow, clipped diacritics, and covered rows. Give wide tables independent scrolling or a detail view. |
| Keyboard | Tab and Shift+Tab move in a logical order. Focus stays visible. Enter and Space activate the appropriate controls. Escape closes the overlay and restores focus. |
| Touch | Aim for 44 × 44px targets. Verify that nearby targets are easy to distinguish and every hover action has an alternative. |
| Contrast | Aim for 4.5:1 for regular text, 3:1 for large text, and 3:1 for essential control boundaries and focus indicators. Measure blended colors. Test both bright and dark images. |
| Data | Distinguish zero from missing values. Try long names, negative numbers, units, many columns, and localized text. Read each chart in grayscale. |
| States | Reserve space while loading. Offer a useful next step for empty lists, a clear-filters action for empty results, and a retry option for errors. Preserve input after a failed save and announce success. |
| Motion | Disable automatic decorative motion when requested. Pause canvas effects when focus leaves. Check for layout shifts after refresh and tab changes. |
| Regression | Compare before and after screenshots. Run the relevant build, tests, and lint checks. Record the environment, viewport, and actions actually tested. |

## Common problems and fixes

- Every region has a border and shadow. Group content by task and try spacing first.
- Bright brand text disappears on white. Separate the text and fill tokens, then retest hover and focus.
- A floating dialog loses its theme. Check where the portal mounts in the DOM.
- Charts keep stale colors after a theme change. Inspect axes, tooltips, legends, grid lines, and SVG text separately.
- Mobile controls shrink until they are difficult to use. Reorder content by task and preserve touch targets and access to details.

See [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for accessibility criteria. The 44px target is a design goal for this guide.
