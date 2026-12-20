# GitHub Command Palette · The location is part of the query

[GitHub’s keyboard walkthrough](https://docs.github.com/en/get-started/accessibility/github-command-palette) · [Interactive sketch](../../assets/examples.html#commands)

Two repositories can both have an issue numbered 42. A palette that shows only “42” forces the user to infer where it will go.

In GitHub's walkthrough, the current location appears at the upper left of the palette. The text field can narrow or broaden that scope. The location is an editable part of the search, even before anyone types a query.

## Trace a change of scope

- Highlight a repository suggestion and use Tab to include it in the scope.
- In repository scope, `/` searches files. The `#` prefix searches issues and pull requests, with more resource types available in some scopes.
- With the caret at the beginning, Backspace on Windows or Linux, or Delete on Mac, removes the last scope segment. Enter follows a destination. The platform modifier plus Enter can open it in another tab.

A keyboard shortcut can collide with the browser or an editor. GitHub documents alternative bindings and customization. The shortcut is one entrance to the feature.

## How much of this should a smaller product borrow?

For an editor with only two commands, keep the workspace in the heading and offer a plain filter followed by two buttons. That is what the sketch does. Tab moves to a button in this example. GitHub gives Tab a different job in its scoped palette. A developer adding keyboard support needs to choose the interaction model before assigning keys.

For a multi-project palette, test identically named destinations in two projects and announce a scope change. For a compact dialog, filter to zero matches, press Escape, reopen from the launcher and pick an action using Tab and Enter. Check the software keyboard leaves a route to dismiss it. Compare [ordinary navigation links](../overall/disclosure-navigation.md) when the list is short and stable.
