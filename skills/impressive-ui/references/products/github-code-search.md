# GitHub Code Search · Why did this file match?

[GitHub’s code search syntax reference](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) · [Interactive sketch](../../assets/examples.html#search)

Imagine searching for `checkout` and finding a file whose contents never mention checkout. On GitHub a bare term can match the path. A result under `src/checkout/` may be perfectly correct and still look broken if the result row hides the path.

## Three searches that deserve different evidence

| Query | What can match | Useful emphasis in a results list |
|---|---|---|
| `checkout` | Path or file contents | Show the matching path segment or an excerpt. |
| `content:checkout` | Text in a file | Put the matched line near the file name. |
| `path:checkout` | A file's location | Keep the distinguishing folders visible. |

GitHub also supports quoted phrases and Boolean conditions. Changing `"add item"` into two separate terms alters the request. Turning every space into a new filter chip can silently break a query.

The matching rules come from the reference. The display choices in the last column are recommendations for a new search surface. The documentation alone cannot establish the current ranking algorithm.

## What to keep when space runs out

For an archive, show the title and the one attribute that explains inclusion. In the sketch, search for **Pier**, then limit the year to 2025. The year explains the empty result. Removing it should leave **Pier** intact. The sketch has a plain text field and a year control. It implements no GitHub syntax.

On a phone, wrap structured filters below the input and give each a touch-accessible removal action. Test a pasted phrase, Back and a delayed response for the previous query. If the input says one thing and the results describe another, check the [request ordering example](../overall/patterns.md). For searching within a location, compare the [command palette](github-command-palette.md).
