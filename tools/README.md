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
- `render_lux.py`: 1920x1080 lyric video. `short_lux.py`: 720x1280 Short. `thumb.py`: 1280x720 thumbnail. `art.py`, `art2.py`: cover art. `remux.py`: swap in new audio. `encup.sh`: small 720p encode for upload.
