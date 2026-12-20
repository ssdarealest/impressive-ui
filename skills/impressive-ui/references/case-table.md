# GitHub Projects · Distinguish a view change from a record edit

[Source](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout) · [Try the adaptation](../assets/examples.html#table)

## Observed

In a GitHub Projects table, users can show or hide fields, group records and sort by field values. Moving an item into another group can change the field used for grouping. Two gestures in the same table can have very different consequences.

## Adapt

In a production queue, keep the proof title in the first column. Align due dates, status and owner across rows. Put a sort button inside the relevant column header and update `aria-sort` on the active header. Use a dedicated control for changing an owner. Show a pending state and restore the confirmed value if saving fails.

For narrow screens, prioritize title, due date and status. Make other fields reachable through row details. When cross-column comparison is essential, use a labeled, keyboard-scrollable table region. Offer a keyboard equivalent to moving records by drag.

## Trade-off

Adding every field helps a specialist and slows a reviewer. Choose a deliberate default view and keep personal display preferences separate from shared values. A read-only collaborator can still need sorting.

## Verify

Sort twice and inspect a record to confirm its data is unchanged. Try a failed status update. Check row identity, selection and focus when a sort moves a record and when the last record leaves a group. Test a long owner name and two equal dates.
