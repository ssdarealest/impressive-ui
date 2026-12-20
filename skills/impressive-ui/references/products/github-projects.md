# GitHub Projects · What keeps a table legible when every cell is editable?

[GitHub’s table layout documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) · [Interactive sketch](../../assets/examples.html#table)

Look at the boundary between the property header and the first record in the table guide. The header describes an entire vertical strip. Giving every value a permanent input border would double the number of lines running through that strip.

**System** · [Primer typography](https://primer.style/product/primitives/typography/) and [@primer/primitives 11.10.1](https://www.npmjs.com/package/@primer/primitives/v/11.10.1), light theme at a 16px root. Medium body, control size and palette below come from Primer. The row layout and motion are suggested.

| Visual detail | What to look for |
|---|---|
| **Typography** | Medium body uses the system sans at 0.875rem and 1.5 leading, or 14/21px. Try weight 600 on column names and 400 on values. Align due dates with tabular numerals. |
| **Color** | #1F2328 text, #59636E metadata, #F6F8FA header, #D1D9E0 separators and #FFFFFF body. Use #0969DA for the active focus edge. Keep the grid lighter than the metadata. |
| **Spacing** | Primer medium controls are 32px. Add 4px above and below for a 40px row, 12px inline per cell. Reserve the sort arrow’s width in the header before the first sort. |
| **Layout** | Make title the stretch column. Fit dates to the longest localized date. A frozen first column needs an opaque background that matches the current row, including selection. |
| **Components** | Use one border per boundary, square cells and a 6px outer radius. Show the editable inset ring only on the active cell. Keep the row selection fill visible beyond the ring. |
| **Motion** | Try 100ms for the hovered row fill. Reorder in a single frame on sort. A traveling row implies a single moved record even when the entire order changed. |

**In your project**

Compare the resting and editing states with two screenshots stacked. If the first character moves when the input appears, subtract the new border width from padding or use an inset outline. Try the same check at the frozen column seam.

## Interaction notes

Group a project by Status and drag a row from *In progress* into *Done*. GitHub applies the destination group's value to the item. Now drag the view tab along the top. That rearranges the tabs and saves their order automatically. The gestures look alike. They write to different objects.

### Follow the dot

GitHub's [view management guide](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views) shows a blue dot beside the view name. It marks pending changes such as a filter, group or sort. Other people won't see those changes if you leave them unsaved. A rename and a tab reorder save automatically.

| Gesture | What changes | Where feedback belongs in your app |
|---|---|---|
| Sort by due date, then priority | The current ordering | Column header and view indicator |
| Group by status | How items are arranged | View controls |
| Move a row into Done | The status field on that item | Changed row, with a recovery action on failure |
| Rename the view | The view's name | Tab label |

The last column is a design proposal. The key distinction is that discarding a draft view cannot be expected to reverse data edits.

### Try a slice before adding more tabs

GitHub also documents a side panel of field values. Choosing one limits what the current view shows. If a team has 30 owners, a list of owners beside one view can be easier to maintain than 30 saved tabs. On a phone, collapse the list into a labeled filter and keep the active owner visible.

In the sketch, sort the print queue, mark Coast done and discard the sort. The check mark stays with the record as the order resets. For a real team test, open two sessions. In one, sort without saving and then edit a status. Verify the second session receives only the record edit. Repeat with keyboard controls and a rejected update. Return focus to the restored row. [Notion](notion-database-views.md) offers a useful alternative label for shared view changes.
