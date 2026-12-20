# Choosing between precedents

A product name is a poor design brief. “Make it like Linear” could mean a narrow, dated article or a dense app window. Ask what the person is trying to keep in view. Then compare the two closest examples.

## Can browsing interrupt the current task?

[Liner](../products/liner-desktop.md) gives a playback entry point room for an oversized title and pending feedback. In [Spotify's desktop release](../products/spotify-desktop.md), the center can change while a side panel describes the current track. Both decisions make sense in the same app at different times.

For a learning platform, a returning student may need one **Continue lesson** action. A student researching a term during playback needs a searchable lesson list that leaves the current audio alone. Use different state for the lesson being inspected and the lesson being heard.

**Check.** Open another lesson, lose the connection, return. Which title describes the sound still coming from the speakers?

## Who owns a change?

[Notion](../products/notion-database-views.md) offers an explicit way to save a filter for everyone. [GitHub Projects](../products/github-projects.md) has a draft view indicator, yet moving an item across groups can immediately change a field. A single unsaved badge cannot explain every action on the screen.

On a shared queue, keep three kinds of state separate.

| State | Typical action | Can a teammate see it? |
|---|---|---|
| Personal view | Filter to my work | No |
| Published view | Save a filter for the team | Yes, in that view |
| Record | Reassign a ticket | Yes, wherever the ticket is visible |

This table describes a suggested contract for a new product. Check the existing permission and persistence model before applying it.

**Check.** Open the same queue in two sessions. Change each kind of state in turn. Undo a view edit and confirm the record stays intact.

## What has to stay constant for a fair comparison?

[Apple](../products/apple-macbook-air.md) uses paired devices to show relative size. [Airbnb](../products/airbnb-price-display.md) changed the default price shown during search. [Our World in Data](../products/our-world-in-data.md) separates the observation period from the date the dataset changed.

These are three versions of a comparison problem. Keep the scale constant for physical products, the fee basis constant for prices and the period constant for measurements. A small difference in one of these can reverse a decision.

**Check.** Construct a pair that changes order if a fee or date is omitted. Check the result card, sort order, filter and detail view against that pair.

## Does the person know what they want to find?

[Disclosure navigation](disclosure-navigation.md) exposes a short list of destinations. The [GitHub palette](../products/github-command-palette.md) lets someone change scope from the keyboard. [Code Search](../products/github-code-search.md) gives people a language for specifying a match.

For a documentation site, keep common destinations visible, offer a searchable jump to a known article and reserve query syntax for users who need to distinguish a filename from a mention. An input labeled “Search” cannot explain all three modes by itself.

**Check.** Try two destinations with the same title in different workspaces. Can you predict the destination before pressing Enter?

## What should the visitor see before committing?

[Resend](../products/resend.md) shows integration code. [Storybook](../products/storybook-controls.md) lets someone test valid component states. [GOV.UK](../products/govuk-register-to-vote.md) lets a visitor discover they can leave without applying. A demo, an inspector and a service start page have different successful outcomes.

When a visitor is evaluating something, use a realistic specimen. When a visitor is configuring it, keep the preview reversible. When starting costs time or requires information, make it possible to choose a different route.

**Check.** Give a newcomer a reason to back out. Does the page offer an honest next step?

## Where does a problem live?

[GOV.UK's date error](../products/govuk-error-summary.md) has a precise correction target. [Stripe's wallet placement](../products/stripe-payment-element.md) can only be understood by looking at both payment regions. A correct component can still be confusing when the full page is assembled.

**Check.** Reproduce the problem in the complete flow. Try correcting just one invalid value. Check for duplicate instructions, a second focus change or an action that already exists elsewhere.

## What can disappear without breaking the hierarchy?

In [Linear's workspace](../products/linear-workspace.md), desktop-only navigation can disappear in a browser. In [its changelog](../products/linear-changelog.md), a reader may skip an entire feature story to find a fix. Give shared elements a stable place and put exceptional content in a region that can come and go.

**Check.** Remove the optional region. Look for an unexplained gap, an orphaned heading or focus that moved into hidden content.
