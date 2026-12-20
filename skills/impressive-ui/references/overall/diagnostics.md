# Check a rendered page

Use [inspect-ui.js](../../scripts/inspect-ui.js) on a development or test page you can inspect. It is a browser expression with no dependencies. It reads the rendered DOM once and returns counts and up to eight structural selectors per category. It does not click, mutate the page, transmit anything, or include page text or field values in its report. Run it on demand. Reading geometry can be expensive on large pages.

## Two ways to run it

- **DevTools.** Open the local app, reproduce the state, review the script, and evaluate the whole expression in the browser console. Resize the viewport and repeat. Use the returned selector in the Elements panel to locate a candidate.
- **Existing Playwright test.** Resolve the script relative to the installed skill directory. Pass that directory as `UI_SKILL_DIR` or substitute its path. Use an existing page fixture with representative data. Keep your app's current runner and configuration.

```js
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { test, expect } from '@playwright/test'

const probe = readFileSync(join(process.env.UI_SKILL_DIR, 'scripts/inspect-ui.js'), 'utf8')

for (const width of [320, 768, 1440]) {
  test('orders at ' + width, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 })
    await page.goto('/orders') // uses the project's configured baseURL
    await expect(page.getByRole('heading', { name: 'Orders' })).toBeVisible()
    await page.evaluate(() => document.fonts.ready.then(() => true))
    const report = await page.evaluate(probe)
    console.log(report)
    expect(report.overflowPx).toBe(0)
  })
}
```

Use the page's own settled-state signal when a heading loads before the data. Repeat with an open menu and the longest realistic labels. A screenshot alone cannot run the probe. Record keyboard, DOM, zoom, network and assistive technology behavior as unverified until exercised.

## Interpret the result

| Signal | Confirm by hand | Typical repair |
|---|---|---|
| `overflowPx` | Measure page width and check both edges at the reported viewport. | Let a grid track shrink, wrap a toolbar or localize scrolling to a named comparison table. |
| `outsideViewport` | Inspect ancestors. A translated drawer or child of the culprit may appear here. | Repair the first constraint causing overflow. Avoid globally hiding overflow. |
| `nameToCheck` | Inspect the computed accessible name in the accessibility tree. | Attach a visible label, or a meaningful name to an icon action. |
| `missingAlt` | Decide what the image contributes in context. | Describe informative images. Use empty alt for decorative ones. |
| `clippedLabel` | Check text at zoom and whether truncation is intentional. | Wrap the label, resize the control or give keyboard and touch access to the full value. |

Treat the last four counts as leads. The script examines light DOM in the current document, with a geometry and visibility filter. It skips descendants of nested scrollers for overflow attribution. It does not traverse frames or shadow roots, implement accessible name computation, detect every clipped descendant, measure contrast, or simulate navigation. Review positive and negative results manually. A clean report cannot establish accessibility conformance.

## Report a reproducible issue

**Blocks submission** · Settings on Chromium at 320px, long account name, keyboard input.

**Observed.** Tab reaches Save beyond the right edge. The document is 364px wide. The toolbar has a nonshrinking title and two actions.

**Change.** Let the title wrap and move the actions to a second row when their measured widths no longer fit. Preserve action order.

**Retest.** At the same width, confirm zero page overflow, visible focus and a successful save. Repeat at 200% zoom and with the save request rejected. This is an illustrative finding. Substitute actual observations for your project.
