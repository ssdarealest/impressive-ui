# GitHub Command Palette · Make frequent actions searchable

[Source](https://docs.github.com/en/get-started/accessibility/github-command-palette) · [Try the adaptation](../assets/examples.html#commands)

## Observed

GitHub's documentation shows an overlay for navigation and actions. The current location scopes suggestions. Typing narrows the choices, and a command such as switching the theme can lead to a set of options. Users can customize keyboard shortcuts that conflict with other software.

## Adapt

For a proofing workspace, put a visible “Find a command” button near the current project. Start with a short, permission-aware list of available actions. Show the project in the dialog heading. Distinguish operations with verbs such as “Use compact rows” and “Open print history.” Keep a no-results message near the input and leave the query editable.

Use the product's tested dialog primitive. For a short list, a labeled search field followed by native buttons supports Tab and Enter without a custom selection model. Keep Escape, a visible close action and return focus to the trigger. If a selection navigates to another route, move focus to the destination heading. In a longer list, use a tested combobox implementation for arrow navigation. Avoid global key bindings that interrupt text entry.

On a phone, limit the dialog to available height and keep results scrollable above the keyboard. Maintain a touch route to every action.

## Trade-off

Search helps experienced users reach a known command. It provides little orientation to a first-time visitor. Keep common actions visible in their original places. A visible [navigation disclosure](case-navigation.md) fits a small hierarchy of destinations.

## Verify

Open by keyboard, filter to zero matches, press Escape and confirm the launcher regains focus. Reopen and select a command with Tab and Enter. Verify the underlying view changes and the dialog closes. Check the same flow with touch, long localized labels and a restricted account.
