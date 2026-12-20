# Our World in Data · A date can mean three things

[Life expectancy chart and data notes](https://ourworldindata.org/grapher/life-expectancy) · [Interactive sketch](../../assets/examples.html#data)

The long-run series I reviewed ends in 2023. The metadata lists an update on October 22, 2025 and a next expected update in January 2027. All three dates belong on the same page. Only one describes the last observation.

A dashboard that displays the newest date beside a large number can make years-old data look fresh. This is a placement problem even when every timestamp in the database is correct.

## Read past the line

On the source page, a description explains period life expectancy in terms of one year's mortality rates. That matters because a reader might take the value as a prediction about an actual group of newborns. A short explanation of the measure does more work here than a generic information icon.

The page separates high-level findings, data details and processing notes. The notes identify a change in source around 1950. A continuous line can cross a boundary in how observations were assembled. Keep a route from the chart to that boundary.

## Apply it to response time

The support example displays a median in minutes. June has an 18-minute median and May has 22. The comparison reads four minutes faster. When you switch to May, the example has no April observation. It removes the comparison and explains the gap. It never substitutes zero for April.

In a working product, put **June** next to the median, label the refresh timestamp separately and define whether nights count. Keep the comparison and current period in the same reading order on narrow screens. Give the table and chart the same filters. Change the refresh date without changing the observation period and see if a reader can still tell which month the median describes.

The dates above identify the reviewed snapshot. The linked dataset can be revised.
