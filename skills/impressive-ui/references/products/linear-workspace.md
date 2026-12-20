# Linear · Remove the window controls and check what moves

[Linear’s March 2024 redesign retrospective](https://linear.app/now/how-we-redesigned-the-linear-ui) · [Interactive sketch](../../assets/examples.html#workspace)

A design review for a desktop workspace can start with an odd request. Take out the history buttons and tabs.

Linear’s designers had to do that for the web version of an Electron app. The browser already provides some of that navigation. In the retrospective's environment comparison, look at the top edge in macOS, Windows and the browser. Then look at the sidebar alignment illustration. The useful question is which labels still share an edge after a control disappears.

## The alignment problem

A filter belongs to the current view. An issue property belongs to the selected record. A back button belongs to the environment. Linear describes additional headers for view controls, a side panel for properties, and checks across list, board, timeline and split layouts. Those regions have different lifetimes.

In the sketch, toggle the desktop controls. The project and work list keep the same left inset. The removable row owns its own spacing. A common implementation bug is putting the missing back button's width into the title padding. That leaves a mysterious gap only in the browser.

## The theme problem is separate

The team describes moving from defining 98 individual values per theme to generating values from a base, accent and contrast input. It used LCH for surface relationships. The three inputs are authoring controls. A component still needs to distinguish its panel, label, boundary and focus treatment.

For an existing app, keep those semantic roles. Try the change on a selected sidebar row, a filter above a table and an overlapping dialog. A tint that works on the sidebar can disappear against a raised surface. Verify each pair in the rendered theme before changing the whole palette.

## A review worth running

Capture a list and a split detail view at the same width with a short and a long workspace name. Hide desktop-only navigation. Compare the first text baseline, the start of the row labels and the last visible action. Allow vertical space to be reclaimed. Check the remaining horizontal alignment. On a phone, expose the same destinations through [a disclosure](../overall/disclosure-navigation.md).

This is a reading of the 2024 design process. For the same company's public editorial layout, see [Linear’s release notes](linear-changelog.md).
