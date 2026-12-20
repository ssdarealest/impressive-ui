# Spotify Desktop · How does artwork set the hierarchy across three dark panes?

[Spotify’s June 2023 desktop walkthrough](https://newsroom.spotify.com/2023-06-20/spotify-desktop-experience-redesign-your-library-now-playing-views-customize/) · [Interactive sketch](../../assets/examples.html#spotify)

The 2023 desktop walkthrough puts a narrow inventory on the left, the collection in the middle and another piece of artwork at the right. Cover size changes the reading order. A thumbnail functions like a row marker. The larger square can hold attention without another large heading.

**Release artwork** · 2023. [Spotify Mix was announced in 2024](https://newsroom.spotify.com/2024-05-22/introducing-spotify-mix-our-new-and-exclusive-font/). The font and values below are a reconstruction for a new library.

| Visual detail | What to look for |
|---|---|
| **Typography** | Choose a broad sans with a strong bold. Set names at 14/20px, secondary artists at 13/18px, current track at 20/24px and collection at 36/38px, weight 800. Check the stems of long titles before tightening tracking. |
| **Color** | Try #000000 in the gutters, #121212 panels, #FFFFFF names and #B3B3B3 metadata. Pull one deep hue from the sleeve for the collection header. Reserve a vivid #1ED760 fill with dark ink for Play. |
| **Spacing** | Start with 8px gutters and 8px panel corners. Give the side panes 16px padding, center 24px. A 48px cover plus a 12px gap creates a 60px text offset for repeated rows. |
| **Layout** | Build the center as the flexible track. At 1100px try 260px for the left and 280px for the right. On compact screens keep the current title in a strip while the collection takes the available width. |
| **Components** | Square sleeve, circular artist portrait and fully rounded play button each have a distinct silhouette. Use a quiet gray fill on the browsed album. A second green fill there would compete with playback. |
| **Motion** | Try 160ms of background-color interpolation behind the collection. Switch the selected row and playing title immediately. Hold the other artwork still until playback changes. |

**In your project**

Change the selected collection twice. The color field should move with the selected collection, while the right sleeve and title stay paired. With motion reduced, change hues instantly. Try a very pale cover and check white type over the brightest part of the field.

## Interaction notes

Play a song, then open a different playlist. Which cover should change?

Spotify’s 2023 desktop redesign gives the two answers different addresses. The middle of the window remains the place to browse. Saved music and podcasts live on the left. The right side follows playback, with information about the current artist or episode. Spotify moved Friend Activity behind an icon near the profile when that space changed jobs.

### Space has a cost

The release describes two resizable sides. Collapsing the library leaves playlist icons. Expanding it makes room for filters and a search restricted to saved items. A search in this panel answers “Did I save this?” Searching the entire catalog would answer a different question.

The right panel has a second use beyond repeating the title. It can carry artist information or, for some podcasts, a transcript. If all your product has for that panel is the same cover and name shown below, give the space back to browsing.

### A small implementation experiment

In the sketch, **First ferry** is playing. Open **Night signals**. The track should stay put until you choose Play. Model the distinction with independent values.

| Event | Browsed collection | Current track |
|---|---|---|
| Open the library | Morning tape | First ferry |
| Select another collection | Night signals | First ferry |
| Start its first track | Night signals | Dusk |

Those names and state fields belong to the sketch. The source is a release walkthrough, so it cannot establish Spotify's internal state model or its current breakpoints.

On a phone, put playback in a compact strip and make the library a destination. Try navigating back, changing the library filter and losing the connection before the second track starts. If the existing audio continues, its title should continue to identify it. Compare [Liner’s start transition](liner-desktop.md) for the moment between a request and confirmed playback.
