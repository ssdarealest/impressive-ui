# Adapting the Liner starter

Use this optional [scoped CSS](../../assets/liner-ui.css) for a Liner-inspired surface. First map product tokens to the roles you need. Keep a separate focus color and preserve chart and status semantics.

## Plain CSS

Load the stylesheet once. Put the attributes on the same element and sync them with the app's theme setting. The default is light. The starter uses local font fallbacks and makes no font requests.

```html
<main data-liner data-lu-theme="dark" data-lu-density="compact">
  <section class="lu-surface" aria-labelledby="expenses">
    <h2 id="expenses">This month's expenses</h2>
    <form id="expense">
      <!-- Insert the existing fields and save handler here. -->
      <button class="lu-primary" type="submit">Save expense</button>
    </form>
  </section>
</main>
```

## shadcn/ui and Tailwind

Check whether the project stores complete CSS colors or individual HSL channels. For complete colors, add the following mapping after the base theme. For `hsl(var(--primary))`, supply three HSL channels or adjust the theme mapping. A hex string cannot serve as HSL channels. Keep generated components intact.

```css
[data-liner][data-lu-theme] {
  --background: var(--lu-surface);
  --foreground: var(--lu-ink);
  --card: var(--lu-raised);
  --card-foreground: var(--lu-ink);
  --popover: var(--lu-panel);
  --popover-foreground: var(--lu-ink);
  --primary: var(--lu-accent);
  --primary-foreground: var(--lu-on-accent);
  --muted: var(--lu-raised);
  --muted-foreground: var(--lu-muted);
  --accent: var(--lu-hover);
  --accent-foreground: var(--lu-ink);
  --border: var(--lu-stroke);
  --input: var(--lu-stroke-strong);
  --ring: var(--lu-focus);
}
```

Here `--accent` handles menu hover and selection. Check the rendered opacity, hover styles, and focus rings. Mount portals inside the themed container or repeat its attributes on the portal root. For app-wide use, set them on the html element. Keep a single source of truth for the dark class, saved preferences, and theme attributes.

## Changing the brand color

For an orange brand, use #FF8A00 for button fills and #18181B for button labels. Use #884000 for accent text on light surfaces and #FFB56A on dark surfaces. Give focus its own color. Preserve error colors and labels. A brighter orange can disappear against white, so use a darker stroke or outline in charts. Measure contrast after overlays are applied.

For multiple products, keep base tokens in a shared theme package and override brand values per app. Test one workflow and compare screenshots before expanding the rollout. To roll back the scoped stylesheet, remove the scope attributes. Revert JSX changes separately.
