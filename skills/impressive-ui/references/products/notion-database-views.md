# Notion database views · How does a database fit into a document?

[Notion’s guide to database views](https://www.notion.com/help/views-filters-and-sorts) · [Interactive sketch](../../assets/examples.html#notion)

Compare the [table controls](https://www.notion.com/help/tables) for wrapping a property with the [page typography and width options](https://www.notion.com/help/writing-and-editing-basics). A page can change from Default to Serif or Mono. A single property can wrap independently. This gives a designer two different scales to manage.

**Documented controls** · the following values are a proposed table inside a writing surface.

| Visual detail | What to look for |
|---|---|
| **Typography** | Use the document face for a 30/36px, 700 title. Keep view names and property labels in a 14/20px sans. Let record names reach 500 and keep metadata at 400. Switch the page title to Georgia as a stress test. |
| **Color** | Warm #37352F for primary text, #66635D for property names, #E8E7E4 for grid rules over white. A selected filter can carry #E6F2FF behind #15558D. Keep unrelated properties neutral. |
| **Spacing** | Try 24px between page title and toolbar, 8px between view icon and label, 6px vertical cell padding with a 20px line. A second line should add exactly one line box. |
| **Layout** | Start the view strip and record names on one vertical. Let the table use extra width before widening the paragraphs above it. Keep the owner column stable as titles wrap. |
| **Components** | One fine rule can connect the fields in a row. Put a small tinted fill around the active filter only. For a selected view use a 2px underline directly over the table edge. |
| **Motion** | Use a 120ms fill transition for the filter. When rows disappear, update the grid immediately. Avoid animating row heights during text reflow. |

**In your project**

Set the page in serif, increase text size and wrap the longest name. Inspect whether every owner is still aligned with its first line. In the sketch the two counts are teaching aids. A production table only needs the viewer’s own scope.

## Interaction notes

A teammate opens a database and finds half the work missing. Nothing was deleted. Someone saved a filter.

Notion's view settings make two distinctions that are easy to lose in a toolbar full of icons. A view owns its layout and visible properties. A person can also try a filter or sort without saving that change for everyone using the view. The sharing choice appears in the act of filtering or sorting.

### Walk through one change

1. Open a table with work from several people. Filter it to your assignments. Notion's help page describes leaving **Save for everyone** unselected to keep this change personal.
2. Decide whether the view itself should now open with this filter for other people. That is the consequence the save label needs to communicate.
3. Switch to a different view of the database. The documentation says views have independent settings. A decision about the first view is scoped to it.

The demo represents two people with counts on the same screen. Filter to two rows and watch the other count stay at three. Save the view, then clear your local filter. The gap between the counts is the important state. The demo uses in-memory values and fixed owners.

### A second decision hides in the detail view

Notion documents a side peek in which the database remains interactive. Table, board, list and timeline views default to it. Gallery and calendar views default to a centered peek. If the job is checking several rows in sequence, the ability to choose the next row while reading the previous one matters. An overlay that makes the underlying list inert removes that advantage.

On narrower screens, keep the selected row ID and return position when switching to a full-page detail. Test a read-only member and a teammate with view-edit rights separately. A personal filter should remain usable even when publication is unavailable. Do not treat hidden properties as access control.

Compare [GitHub Projects](github-projects.md). There, dragging across group boundaries can edit the underlying item even while a view change remains unsaved.
