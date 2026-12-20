# Notion · What does “Save for everyone” save?

[Notion’s guide to database views](https://www.notion.com/help/views-filters-and-sorts) · [Interactive sketch](../../assets/examples.html#notion)

A teammate opens a database and finds half the work missing. Nothing was deleted. Someone saved a filter.

Notion's view settings make two distinctions that are easy to lose in a toolbar full of icons. A view owns its layout and visible properties. A person can also try a filter or sort without saving that change for everyone using the view. The sharing choice appears in the act of filtering or sorting.

## Walk through one change

1. Open a table with work from several people. Filter it to your assignments. Notion's help page describes leaving **Save for everyone** unselected to keep this change personal.
2. Decide whether the view itself should now open with this filter for other people. That is the consequence the save label needs to communicate.
3. Switch to a different view of the database. The documentation says views have independent settings. A decision about the first view is scoped to it.

The demo represents two people with counts on the same screen. Filter to two rows and watch the other count stay at three. Save the view, then clear your local filter. The gap between the counts is the important state. The demo uses in-memory values and fixed owners.

## A second decision hides in the detail view

Notion documents a side peek in which the database remains interactive. Table, board, list and timeline views default to it. Gallery and calendar views default to a centered peek. If the job is checking several rows in sequence, the ability to choose the next row while reading the previous one matters. An overlay that makes the underlying list inert removes that advantage.

On narrower screens, keep the selected row ID and return position when switching to a full-page detail. Test a read-only member and a teammate with view-edit rights separately. A personal filter should remain usable even when publication is unavailable. Do not treat hidden properties as access control.

Compare [GitHub Projects](github-projects.md). There, dragging across group boundaries can edit the underlying item even while a view change remains unsaved.
