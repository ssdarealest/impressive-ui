# GitHub Code Search · Make advanced filters legible

[Source](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) · [Try the adaptation](../assets/examples.html#search)

## Observed

GitHub Code Search accepts a plain term that can match file paths or contents. A query can add repository, path and language qualifiers, quoted phrases and Boolean operators. A simple search and a narrow one share an editable representation.

## Adapt

For a photo archive, start with free text. Offer an inline way to add a year or photographer. In a product with a parser, show the equivalent query, such as `harbor year:2025`. In a product with plain text search, keep structured filters separate and visible. Use one canonical state to update results, editable controls and permitted URL parameters.

On a phone, wrap filters under the input. Preserve focus and caret during updates. Provide a labeled remove action for each filter and an explicit way to clear filters while keeping the text.

## Trade-off

Syntax rewards repeat users but can hide available choices from newcomers. Pair it with visible examples or controls. Preserve unfamiliar input when it cannot be parsed. Keep sensitive terms out of shareable URLs.

## Verify

Start with many matches, add a filter with no matches and remove just that filter. Paste a quoted phrase and use Back. Delay the first response until after the second and verify that the latest query wins. Announce the settled result count without stealing focus.
