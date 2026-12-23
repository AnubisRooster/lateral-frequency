# tools

Scripts used to build and maintain the site and its videos. They are working scripts, not a packaged tool: most use absolute paths from the original workspace (`/home/claude/lux`, `/home/claude/lateral-frequency`, `/mnt/user-data/uploads/Downloads`), so adjust the paths at the top before running elsewhere.

Not included on purpose: audio, video and image masters, and `songs.py` (the lyric source for the Lux in Tenebris pages). It holds lyrics for songs that are not released yet, and this repo is public. Keep it privately next to the scripts; its format is `SONGS[key] = [(section, [(latin, english), ...]), ...]`.

## Website
- `lux_pages.py`: builds the Lux in Tenebris album and song pages into a draft folder, reading head, nav and footer from a live page. `LIVE=key1,key2` sets which songs have public videos.
- `publish_lux.py`: copies draft pages into the repo, adds the Albums menu entry on every page, the home card and sitemap entries.
- `go_live.sh`: pull, build, publish, commit and push in one step (argument: comma-separated live song keys).
- `bg3.py`, `iliad_bg.py`: add the Background sections (Messias, Synthetic Revelation, Electric Dreams, Iliad).
- `iliad_tr.py`, `tr_misc.py`: add line-by-line English translations (Greek; Latin, Spanish, Gaelic, Quenya). Each is a dictionary of original line = English, and the script aborts listing any missing line before writing.
- `seo_meta.py`: per-album meta descriptions. `fix_becoming.py`: The Art of Becoming track fixes.

## Video and audio
- `master.py`: loudness-match WAVs to about -14 LUFS with a true-peak limiter.
- `sep.py`, `runsep.sh`, `runseq.sh`: vocal separation. `mkenv.py`: vocal loudness envelope. `emit.py`, `align_lux.py`: align lyric lines to the vocal.
- `render_lux.py`: 1920x1080 lyric video. `short_lux2.py`: 720x1280 Short in the house style (below). `short_lux.py`: the older plain Short layout, retired. `thumb.py`: 1280x720 thumbnail. `art.py`, `art2.py`: cover art. `remux.py`: swap in new audio. `encup.sh`: small 720p encode for upload.

## Shorts house style (from Dec 22 2026)
`short_lux2.py` makes every new Short: a 2.2 second splash title card (series, song title, English title, "sung in Latin" between gold rules), a tinted background with faint arches, slowly rotating light rays and drifting sparkles, the cover art in a gold double frame, a two-line hook that fades in after the splash, timed lyric lines with English, and an end card in the last 4 seconds.

    python3 short_lux2.py KEY AUDIO A B TOP1 TOP2 TAG OUT SONGTITLE SONGENG THEME [stills]

- `KEY` song key (reads `timing_KEY.json`); `AUDIO` full mp3/wav; `A`,`B` start and end seconds of the clip; `TOP1`,`TOP2` hook lines; `TAG` end-card text; `OUT` output mp4; `SONGTITLE`, `SONGENG` titles for the splash.
- `THEME` picks a palette from `PAL` (rose, indigo, teal, amber, sun, violet); add a new tuple for each new song.
- Add `stills` to write `stills2_KEY.jpg` for a look before the full render. Always check the stills first, then render, then normalise: `ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 128k out.mp4`.
- Upload limit used here is about 3.8 MB per file; re-encode at a lower bitrate if a render is larger.
- When a day already has a 9:00 AM Short, schedule extras at 5:00 PM ET.
