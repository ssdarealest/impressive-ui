# Our World in Data · How can a chart carry a serif title and dense labels?

[Life expectancy chart and data notes](https://ourworldindata.org/grapher/life-expectancy) · [Interactive sketch](../../assets/examples.html#data)

Zoom in on the year ticks and then the source note. Both recede to gray. The big change in voice occurs once, between the title and everything needed to interpret the plot.

**Measured** · Chrome, 1363 × 936, 20 Dec 2026, life expectancy grapher.

| Visual detail | What to look for |
|---|---|
| **Typography** | Playfair Display 25/30px at 600 for the title. Lato 15/19.29px at 400 for the description, 12/16px for SVG years, 13/15.6px for country labels. The country picker heading uses uppercase Lato 12/16px at 900 with 1.2px tracking. |
| **Color** | White canvas, #2D2E2D title, #5B5B5B description and year fills. The picker heading is #767676 and the sort text #4E4E4E. The muted button surface is #F2F2F2. |
| **Spacing** | A 4px break separates the 30px title line and description. The country rows use 9px vertical padding, 16px on the left and 8px on the right. |
| **Layout** | The title spans 925px from x51. Its description stops at 860px wide. A 33px gap after the title region separates the 278px control rail at x1009. |
| **Components** | A 232 × 32px sort control and a 32px square button share a baseline, 8px gap and 4px corner radius. The column has room for both without consuming the plotting area. |
| **Motion** | The timeline button reported a 0s transition. For a scrubber, redraw values directly with the pointer. Avoid animated number rollovers that leave axes and labels on different dates. |

**In your project**

Shrink the test chart until the last point label and rail compete. Move the rail under the plot before reducing the 12px ticks. In the compact sketch compare the heading to the supporting note. The large duration is a sample statistic in place of a full graph.

## Interaction notes

The long-run series I reviewed ends in 2023. The metadata lists an update on October 22, 2025 and a next expected update in January 2027. All three dates belong on the same page. Only one describes the last observation.

A dashboard that displays the newest date beside a large number can make years-old data look fresh. This is a placement problem even when every timestamp in the database is correct.

### Read past the line

On the source page, a description explains period life expectancy in terms of one year's mortality rates. That matters because a reader might take the value as a prediction about an actual group of newborns. A short explanation of the measure does more work here than a generic information icon.

The page separates high-level findings, data details and processing notes. The notes identify a change in source around 1950. A continuous line can cross a boundary in how observations were assembled. Keep a route from the chart to that boundary.

### Apply it to response time

The support example displays a median in minutes. June has an 18-minute median and May has 22. The comparison reads four minutes faster. When you switch to May, the example has no April observation. It removes the comparison and explains the gap. It never substitutes zero for April.

In a working product, put **June** next to the median, label the refresh timestamp separately and define whether nights count. Keep the comparison and current period in the same reading order on narrow screens. Give the table and chart the same filters. Change the refresh date without changing the observation period and see if a reader can still tell which month the median describes.

The dates above identify the reviewed snapshot. The linked dataset can be revised.
