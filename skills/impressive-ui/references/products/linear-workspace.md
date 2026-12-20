# Linear workspace · Which edges keep a dense workspace aligned?

[Linear’s March 2024 redesign retrospective](https://linear.app/now/how-we-redesigned-the-linear-ui) · [Interactive sketch](../../assets/examples.html#workspace)

In the sidebar alignment illustration, follow the verticals through the icons, then through the text next to them. The icon boxes can align mathematically while the ink inside an arrow still sits too far left. Look at the icon and its neighbor together.

**Design retrospective** · 2024. Linear describes the alignment work and LCH theme generation. The following values are a proposed reconstruction of those relationships.

| Visual detail | What to look for |
|---|---|
| **Typography** | Use a neutral system sans. Try 13/20px at 500 for navigation and 600 for the current view. Set issue IDs at 12/18px with tabular digits. Keep the title baseline aligned to the ID even if a summary wraps. |
| **Color** | Begin with #101113 for the surrounding shell, #191A1D for work, #303136 for fine rules, #F3F4F6 for names and #A1A6AF for IDs. Tint the selected row before adding more borders. Check it in grayscale. |
| **Spacing** | A 16px inset, 16px icon and 8px gap put label starts 40px from the edge. A 20px line with 6px above and below gives a 32px navigation row. Increase target size for touch. |
| **Layout** | Share the content inset across window controls, view header and list. Let each own its height. Put IDs in a consistent column so PR-9 and PR-104 start their titles at the same position. |
| **Components** | Keep the glyph box fixed when nudging a visually asymmetric arrow by 1px. A selected navigation item can use a 6px corner fill. Keep data rows separated by single rules. |
| **Motion** | Try a 120ms background-color change on hover. Remove a host toolbar in one layout pass. Sliding the whole list would move every line of type while the eye is following one issue. |

**In your project**

Toggle the host bar in the sketch with a ruler against the first column. Then compare the shell with [the same company’s public changelog](linear-changelog.md). The 17px reading size there would almost fill this row before any space for controls.

## Interaction notes

A design review for a desktop workspace can start with an odd request. Take out the history buttons and tabs.

Linear’s designers had to do that for the web version of an Electron app. The browser already provides some of that navigation. In the retrospective's environment comparison, look at the top edge in macOS, Windows and the browser. Then look at the sidebar alignment illustration. The useful question is which labels still share an edge after a control disappears.

### The alignment problem

A filter belongs to the current view. An issue property belongs to the selected record. A back button belongs to the environment. Linear describes additional headers for view controls, a side panel for properties, and checks across list, board, timeline and split layouts. Those regions have different lifetimes.

In the sketch, toggle the desktop controls. The project and work list keep the same left inset. The removable row owns its own spacing. A common implementation bug is putting the missing back button's width into the title padding. That leaves a mysterious gap only in the browser.

### The theme problem is separate

The team describes moving from defining 98 individual values per theme to generating values from a base, accent and contrast input. It used LCH for surface relationships. The three inputs are authoring controls. A component still needs to distinguish its panel, label, boundary and focus treatment.

For an existing app, keep those semantic roles. Try the change on a selected sidebar row, a filter above a table and an overlapping dialog. A tint that works on the sidebar can disappear against a raised surface. Verify each pair in the rendered theme before changing the whole palette.

### A review worth running

Capture a list and a split detail view at the same width with a short and a long workspace name. Hide desktop-only navigation. Compare the first text baseline, the start of the row labels and the last visible action. Allow vertical space to be reclaimed. Check the remaining horizontal alignment. On a phone, expose the same destinations through [a disclosure](../overall/disclosure-navigation.md).

This is a reading of the 2024 design process. For the same company's public editorial layout, see [Linear’s release notes](linear-changelog.md).
