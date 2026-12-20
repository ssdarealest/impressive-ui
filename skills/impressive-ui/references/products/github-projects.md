# GitHub Projects · Two drags, two different writes

[GitHub’s table layout documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) · [Interactive sketch](../../assets/examples.html#table)

Group a project by Status and drag a row from *In progress* into *Done*. GitHub applies the destination group's value to the item. Now drag the view tab along the top. That rearranges the tabs and saves their order automatically. The gestures look alike. They write to different objects.

## Follow the dot

GitHub's [view management guide](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views) shows a blue dot beside the view name. It marks pending changes such as a filter, group or sort. Other people won't see those changes if you leave them unsaved. A rename and a tab reorder save automatically.

| Gesture | What changes | Where feedback belongs in your app |
|---|---|---|
| Sort by due date, then priority | The current ordering | Column header and view indicator |
| Group by status | How items are arranged | View controls |
| Move a row into Done | The status field on that item | Changed row, with a recovery action on failure |
| Rename the view | The view's name | Tab label |

The last column is a design proposal. The key distinction is that discarding a draft view cannot be expected to reverse data edits.

## Try a slice before adding more tabs

GitHub also documents a side panel of field values. Choosing one limits what the current view shows. If a team has 30 owners, a list of owners beside one view can be easier to maintain than 30 saved tabs. On a phone, collapse the list into a labeled filter and keep the active owner visible.

In the sketch, sort the print queue, mark Coast done and discard the sort. The check mark stays with the record as the order resets. For a real team test, open two sessions. In one, sort without saving and then edit a status. Verify the second session receives only the record edit. Repeat with keyboard controls and a rejected update. Return focus to the restored row. [Notion](notion-database-views.md) offers a useful alternative label for shared view changes.
