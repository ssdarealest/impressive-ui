# GitHub Command Palette · How can scope, input and selection share one small panel?

[GitHub’s keyboard walkthrough](https://docs.github.com/en/get-started/accessibility/github-command-palette) · [Interactive sketch](../../assets/examples.html#commands)

The walkthrough places the current location at the upper left of the palette. A scope crumb and a result name may be identical strings. Give one a fixed address above the list. Give the other the full row that receives focus.

**System** · [Primer typography](https://primer.style/product/primitives/typography/) and [@primer/primitives 11.10.1](https://www.npmjs.com/package/@primer/primitives/v/11.10.1), light theme at a 16px root. See [Action List guidance](https://primer.style/product/components/action-list/guidelines/). This dialog is an adaptation using Primer colors.

| Visual detail | What to look for |
|---|---|
| **Typography** | Try 12/18px at 600 for scope, 16/24px at 400 for input, 14/21px at 400 for actions. Set shortcut labels at 12px in ui-monospace and align them to the end. |
| **Color** | Use #FFFFFF panel over a translucent #1F2328 backdrop. #59636E scope, #1F2328 action and #DDF4FF selected fill. A #0969DA focus ring must remain distinct from hover. |
| **Spacing** | Start with 8px to the list edge and 8px row padding. Reserve 16px for an icon and 8px to its label. Leave the slot empty on rows without a glyph. |
| **Layout** | Try a 448px maximum width. Keep the search area at the top and let only long results scroll when height permits. The last column should give up shortcut hints before the action name disappears. |
| **Components** | A single raised dialog holds the list. Use 6px corners on the highlighted row and no resting borders between sibling commands. A shortcut keycap can use a 1px #D1D9E0 edge. |
| **Motion** | Fade the surface in over 100ms. Apply keyboard focus and active-row fill instantly. Sliding selection indicators can lag during repeated Down presses. |

**In your project**

Filter from ten actions to one. Watch the input baseline. If it moves downward, the dialog is vertically centering itself around a shrinking list. Anchor its top instead. Check the open panel with a virtual keyboard.

## Interaction notes

Two repositories can both have an issue numbered 42. A palette that shows only “42” forces the user to infer where it will go.

In GitHub's walkthrough, the current location appears at the upper left of the palette. The text field can narrow or broaden that scope. The location is an editable part of the search, even before anyone types a query.

### Trace a change of scope

- Highlight a repository suggestion and use Tab to include it in the scope.
- In repository scope, `/` searches files. The `#` prefix searches issues and pull requests, with more resource types available in some scopes.
- With the caret at the beginning, Backspace on Windows or Linux, or Delete on Mac, removes the last scope segment. Enter follows a destination. The platform modifier plus Enter can open it in another tab.

A keyboard shortcut can collide with the browser or an editor. GitHub documents alternative bindings and customization. The shortcut is one entrance to the feature.

### How much of this should a smaller product borrow?

For an editor with only two commands, keep the workspace in the heading and offer a plain filter followed by two buttons. That is what the sketch does. Tab moves to a button in this example. GitHub gives Tab a different job in its scoped palette. A developer adding keyboard support needs to choose the interaction model before assigning keys.

For a multi-project palette, test identically named destinations in two projects and announce a scope change. For a compact dialog, filter to zero matches, press Escape, reopen from the launcher and pick an action using Tab and Enter. Check the software keyboard leaves a route to dismiss it. Compare [ordinary navigation links](../overall/disclosure-navigation.md) when the list is short and stable.
