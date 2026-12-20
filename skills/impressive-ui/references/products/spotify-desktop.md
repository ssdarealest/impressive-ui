# Spotify Desktop · The album you opened and the song you hear

[Spotify’s June 2023 desktop walkthrough](https://newsroom.spotify.com/2023-06-20/spotify-desktop-experience-redesign-your-library-now-playing-views-customize/) · [Interactive sketch](../../assets/examples.html#spotify)

Play a song, then open a different playlist. Which cover should change?

Spotify’s 2023 desktop redesign gives the two answers different addresses. The middle of the window remains the place to browse. Saved music and podcasts live on the left. The right side follows playback, with information about the current artist or episode. Spotify moved Friend Activity behind an icon near the profile when that space changed jobs.

## Space has a cost

The release describes two resizable sides. Collapsing the library leaves playlist icons. Expanding it makes room for filters and a search restricted to saved items. A search in this panel answers “Did I save this?” Searching the entire catalog would answer a different question.

The right panel has a second use beyond repeating the title. It can carry artist information or, for some podcasts, a transcript. If all your product has for that panel is the same cover and name shown below, give the space back to browsing.

## A small implementation experiment

In the sketch, **First ferry** is playing. Open **Night signals**. The track should stay put until you choose Play. Model the distinction with independent values.

| Event | Browsed collection | Current track |
|---|---|---|
| Open the library | Morning tape | First ferry |
| Select another collection | Night signals | First ferry |
| Start its first track | Night signals | Dusk |

Those names and state fields belong to the sketch. The source is a release walkthrough, so it cannot establish Spotify's internal state model or its current breakpoints.

On a phone, put playback in a compact strip and make the library a destination. Try navigating back, changing the library filter and losing the connection before the second track starts. If the existing audio continues, its title should continue to identify it. Compare [Liner’s start transition](liner-desktop.md) for the moment between a request and confirmed playback.
