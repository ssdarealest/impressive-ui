# GitHub Code Search · How do you separate a file path from a matched line?

[GitHub’s code search syntax reference](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) · [Interactive sketch](../../assets/examples.html#search)

GitHub’s syntax guide shows that a query can match the path or file contents. That distinction needs two visual treatments. A path has segments, while a code excerpt has a baseline, indentation and a gutter.

**System** · [Primer typography](https://primer.style/product/primitives/typography/) and [@primer/primitives 11.10.1](https://www.npmjs.com/package/@primer/primitives/v/11.10.1), light theme at a 16px root. The colors are published tokens. The result composition and timing are proposals.

| Visual detail | What to look for |
|---|---|
| **Typography** | Set the path in a system sans at 14/21px, weight 600 on the filename, 400 on ancestors. Set the excerpt in ui-monospace at 13/20px. Give line numbers the same leading even if their size drops to 12px. |
| **Color** | #0969DA link, #59636E directory and gutter, #1F2328 code. Try Primer’s #FFF8C5 neutral highlight under matched glyphs on #FFFFFF. Keep the code dark enough to read through the change. |
| **Spacing** | 12px between heading and snippet, 16px before the next result. Reserve 4ch for line numbers and 12px for the gap. Match marks have zero horizontal padding so indentation survives. |
| **Layout** | Use a flexible path row above a separately scrollable code region. Let directory segments wrap after slashes. Preserve code whitespace and line up the first code glyph across rows. |
| **Components** | Use a mark element for the exact span. For a path-only hit put it on the filename or directory itself. Test a mark against both a white surface and a #F6F8FA snippet. |
| **Motion** | Replace the highlight immediately, 0ms. A fading previous match briefly marks a second, incorrect range. If results take time, show activity outside the snippet. |

**In your project**

Search for a word that appears only in a filename. Then put it into a line with four leading spaces. Compare the first code column before and after highlighting. The photo archive sketch demonstrates the same highlight on a shorter title.

## Interaction notes

Imagine searching for `checkout` and finding a file whose contents never mention checkout. On GitHub a bare term can match the path. A result under `src/checkout/` may be perfectly correct and still look broken if the result row hides the path.

### Three searches that deserve different evidence

| Query | What can match | Useful emphasis in a results list |
|---|---|---|
| `checkout` | Path or file contents | Show the matching path segment or an excerpt. |
| `content:checkout` | Text in a file | Put the matched line near the file name. |
| `path:checkout` | A file's location | Keep the distinguishing folders visible. |

GitHub also supports quoted phrases and Boolean conditions. Changing `"add item"` into two separate terms alters the request. Turning every space into a new filter chip can silently break a query.

The matching rules come from the reference. The display choices in the last column are recommendations for a new search surface. The documentation alone cannot establish the current ranking algorithm.

### What to keep when space runs out

For an archive, show the title and the one attribute that explains inclusion. In the sketch, search for **Pier**, then limit the year to 2025. The year explains the empty result. Removing it should leave **Pier** intact. The sketch has a plain text field and a year control. It implements no GitHub syntax.

On a phone, wrap structured filters below the input and give each a touch-accessible removal action. Test a pasted phrase, Back and a delayed response for the previous query. If the input says one thing and the results describe another, check the [request ordering example](../overall/patterns.md). For searching within a location, compare the [command palette](github-command-palette.md).
