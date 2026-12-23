# Lateral Frequency — website playbook

Source for **https://lateralfrequency.com**, the official site of the band Lateral Frequency (Latin and progressive/symphonic metal, trip-hop) and its second group, It's AIght. The site hosts every release with full lyrics, English translations, a short background on each song, and links to listen.

This file is the working manual: how the site is built, how to add or change content, the design rules, and the YouTube, SEO and promotion routines that go with it. Follow it step by step and a new release goes from files on disk to live, indexed and promoted.

---

## 1. At a glance

| Item | Value |
|---|---|
| Live site | https://lateralfrequency.com (GitHub Pages, repo `AnubisRooster/lateral-frequency`, branch `main`) |
| Domain | lateralfrequency.com, registered at Porkbun; `CNAME` file in the repo root must never be deleted or edited |
| HTTPS | Enforced in GitHub Pages settings (Settings > Pages > Enforce HTTPS) |
| Tech | Static HTML + one `style.css`. No framework, no build step on the server, no JavaScript dependencies beyond a small inline menu script and GoatCounter |
| Analytics | GoatCounter, https://anubisrooster.goatcounter.com/ (script tag in every page head) |
| Channel | https://www.youtube.com/@latfreq |
| Listen links | Spotify `3L8AAhcbyk3xNSW5IElnuA`, Apple Music `1867208838`, TIDAL `72740771`, YouTube `@latfreq`, plus Amazon Music on release pages |
| Distribution | DistroKid |
| AI music tool | Suno (profile `@latfreq`; It's AIght is a separate artist profile) |

About 430 pages: roughly 15 album pages, 2 single pages, ~350 song pages, plus home, About, Poems, Latin index and the "More songs" (It's AIght) section.

---

## 2. Repository layout

Everything is flat in the repo root.

```
CNAME                 custom domain, do not touch
README.md             this file
index.html            home page: hero, album cards grid, JSON-LD MusicGroup
about.html            band bio
style.css             the only stylesheet (versioned with ?v=N in every page)
favicon.ico, img/     logo, icons (icon-96.png, icon-180.png), album covers and card images
robots.txt            allows all, points to the sitemap
sitemap.xml           every page, one <url><loc> each (rebuild when pages are added)
<album>.html          album page (e.g. nolo.html, iliad.html, lux-in-tenebris.html)
<album>-NN-<slug>.html  song page, NN = zero-padded track number
shield.html, foundation.html   single pages
latin.html            "Latin with translations" index
poems.html, poem-NN-*.html     poems section
more.html, more-*.html, aight-*.html   It's AIght ("More songs")
```

Image conventions in `img/`:
- `<album>.jpg` full cover (used as `og:image` and on the album page)
- `<album>-card.jpg` smaller card for the home page grid
- `icon-96.png`, `icon-180.png`, `favicon.ico` come from the silver-and-ivory logo

File naming: lowercase, hyphens, no punctuation. Slug = title lowercased with every non-alphanumeric run turned into `-` (apostrophes drop: "Andromache's Lament" becomes `andromache-s-lament`). Track numbers are two digits.

---

## 3. Design system

The look is deliberately simple: dark, warm, classical. Do not add decorative images, emojis, or new fonts.

**Colors** (CSS variables in `style.css`):
- `--bg #0e0d12` page background
- `--fg #ece6d8` ivory text
- `--mut #a39c8c` muted text (durations, translations, background paragraphs)
- `--gold #c9a45c` headings, links, section tags
- `--line #2c2933` hairlines

**Type:** Cinzel (500/700) for headings and the brand name; EB Garamond for body at 19px / 1.55. Loaded from Google Fonts in every `<head>`. Main column is 820px max.

**Logo:** silver-and-ivory radial mark, used as the favicon, the 40px round brand mark in the nav, the YouTube avatar, and on the home page. Keep the same file everywhere; bump the `?v=` query on icon links if it changes.

**Components** (all in `style.css`; reuse, don't invent):
- `.bar` / `.menus` / `.panel`: top navigation with `<details name="menu">` dropdowns (Albums, Singles, Songs) plus plain links for Poems and About. `aria-current="page"` marks the current page, `class=on` marks the open group.
- `.grid` + `.card`: album cards on the home page.
- `article`, `.n` (Track N), `.sub` (italic subtitle), `.band` (small muted line), `.tag` (gold uppercase section label such as VERSE 1, CHORUS).
- `.v`: lyric block for English-only songs (lines separated by `<br>`).
- `.s` with `<p lang="..">` + `<p class="en">`: two-column original / English translation grid. Collapses to one column under 600px.
- `.btn`: outlined gold buttons for listen links.
- `.pn`: previous / next track links at the bottom of a song page.
- `.video` + iframe: responsive 16:9 YouTube embed.
- `footer`: Spotify, Apple Music, TIDAL, YouTube, About.

**Accessibility and polish rules:** one `<h1>` per page; menus are keyboard-operable and close on Escape; reduced-motion media query is respected; text contrast stays at or above the palette above; never convey meaning by color alone.

**Tone of copy:** plain, specific, literary. No hype words, no emojis, no hashtags in page copy. Do not advertise "AI" in headlines or YouTube tags (the artist has asked for this). It is fine to be honest about it on the About page.

---

## 4. Page templates

Every page shares the same head, nav and footer. Copy an existing page of the same type and change only the content. Good starting points:
- album page: `art-of-becoming.html` or `lux-in-tenebris.html`
- song page, English: `becoming-01-going-home.html`
- song page, with translation: any `nolo-NN-*.html`, `messias-NN-*.html` or `iliad-NN-*.html`

### Head (required on every page)
- `<title>` Song pages: `<Song> lyrics — Lateral Frequency`. Album pages: `<Album> — lyrics and listening links | Lateral Frequency`
- `<meta name="description">` 150–160 characters, unique per page, mentions the album, the language/translation and "lyrics"
- `<link rel="canonical">` absolute URL of this page
- Open Graph: `og:title`, `og:description`, `og:url`, `og:image` (the album cover, absolute URL), `og:type website`; `twitter:card summary_large_image`
- Fonts link, `style.css?v=2`, icon links, GoatCounter script
- JSON-LD: songs use `MusicRecording` with `inAlbum` (`MusicAlbum`) and `byArtist` (`@id` https://lateralfrequency.com/#band); album pages use `MusicAlbum` with a `track` list; the home page carries the `MusicGroup` with `sameAs` links to Spotify, Apple Music, TIDAL and YouTube

### Song page body
```html
<article>
  <p class="n">Track 3</p>
  <h1 style="text-align:center">Song Title</h1>
  <p class="sub">from the source text or short subtitle</p>
  <p class="tag">Background</p>
  <p class="bg" style="color:#a39c8c;font-style:italic;font-size:18px;line-height:1.65;margin:0 0 26px">55–85 words on the story or text behind the song.</p>
  <p class="tag">Verse 1</p>
  <!-- English-only: -->
  <p class="v">Line one<br>Line two<br>Line three<br>Line four</p>
  <!-- Foreign language: -->
  <div class="s"><p lang="la">Latin line<br>Latin line</p><p class="en">English line<br>English line</p></div>
  ...more tags and blocks...
</article>
<div style="text-align:center"> listen buttons (.btn) + optional <div class="video"> embed </div> </div>
<div class="pn"><a href="prev.html">← Previous</a><a href="next.html">Next →</a></div>
<footer>...</footer>
```
Section tag names follow the songbook: Verse 1, Pre-Chorus, Chorus, Bridge, Outro, etc. Repeated choruses are written out each time, in sung order.

### Album page
Hero image (cover), title, one-paragraph description and a short background, the listen buttons, an optional YouTube playlist embed, then an ordered list (`<ol>`) of tracks linking to the song pages. Mention the language and that translations are included where relevant.

### Languages and `lang` codes
`la` Latin, `grc` Ancient Greek, `es` Spanish, `gd` Scottish Gaelic, `qya` Quenya, `en` English (the `.en` paragraph). Put the correct `lang` attribute on the original-language paragraph.

---

## 5. Content rules (non-negotiable)

1. **Every foreign-language song gets an English translation next to the original**, line by line, in the `.s` grid. No exceptions. This applies to Latin, Greek, Spanish, Gaelic, Quenya and anything added later.
2. **Translations are literal first.** If the source lyric is odd, invented or ungrammatical, translate what is there and add a one-line note under the lyrics (for example "Quenya is Tolkien's invented Elvish; these lyrics use it loosely, so the English is approximate"). Never silently "fix" the lyric.
3. **Every song and album gets a Background section** (55–85 words) that is factually accurate about its source: a Bible passage, Homer's Iliad book, a Philip K. Dick novel, Gibran's *The Prophet*, Marcus Aurelius, and so on. Verify facts (dates, character names, plots) by search before writing. Where a song is not tied to a specific source, say so plainly rather than inventing one.
4. Handle sensitive subjects gently in backgrounds; stay with what the lyric says.
5. Lyrics must match the song as sung (the Suno or songbook version), exactly, with repeats expanded in order. If a lyric is not ready, show "Lyrics not posted yet" and the page still exists.
6. Only Lateral Frequency material sits in the main nav. It's AIght releases live under **Songs > More songs** (`more.html`, `more-*.html`, `aight-*.html`). Satire and country belong to It's AIght, not here.
7. Do not publish a page for a release before its public date. Use the staged-publish routine in section 9.
8. Keep the page footers and listen links identical across pages; if a streaming URL changes, change it everywhere (search and replace across all pages).

---

## 6. How to add a new album

1. **Collect:** final track order and titles, lyrics exactly as sung, language(s), durations, cover art (square, at least 1024px), release date, streaming links (Spotify, Apple Music, TIDAL, Amazon, YouTube).
2. **Images:** put `img/<slug>.jpg` (cover, ~1000px, JPEG quality ~90) and `img/<slug>-card.jpg` (card) in the repo.
3. **Pages:** create `<slug>.html` and `<slug>-NN-<track>.html` for every track from the templates above. If you generate pages with a script, read the head, nav and footer from a current live page so they never drift (this is how the Lux pages are made).
4. **Translation:** for non-English songs add the `.s` grid with `lang` and the `.en` column.
5. **Background:** write the album background and one per song (rule 3 above).
6. **Navigation:** add the album to the Albums dropdown (`<div class="panel two">`) on **every** page. The newest album goes at the top of the list. Do this with a script, not by hand: find the string `<div class="panel two">` in each `.html` and insert the new `<a href="<slug>.html">Title</a>` after it, skipping pages that already contain it.
7. **Home page:** add a `.card` to the grid in `index.html` and an `album` entry in the JSON-LD.
8. **Latin index:** if the album has Latin songs, add it to `latin.html`.
9. **Sitemap:** add a `<url><loc>https://lateralfrequency.com/<page>.html</loc></url>` for every new page.
10. **SEO meta:** set unique meta descriptions (section 10).
11. **Preview** locally (section 8), then publish (section 7).
12. **After it is live:** submit URLs to Search Console, upload the videos, announce (sections 9–12).

To add a single song to an existing album, create the page, add it to that album's track list and JSON-LD, fix the previous/next links on its neighbours, add it to the sitemap, and update the album description's track count.

---

## 7. Publish and verify

```bash
cd lateral-frequency
git pull -q                         # always first; other edits may exist
# ...edit files...
git add -A
git commit -m "Short, specific message"
git pull -q --rebase
git push -q
```
GitHub Pages rebuilds in roughly 45–90 seconds and serves with `max-age=600`, so a browser may show the old page for up to 10 minutes. Verify with curl instead of the browser:

```bash
sleep 45
curl -s https://lateralfrequency.com/<page>.html | grep -c '<expected string>'
```
Check at least: the new page returns 200, shows the new text, the nav includes the new album, and `sitemap.xml` lists it.

Rules: never delete `CNAME`; never force-push; commit generated and hand edits separately when possible so reverts are easy; do not commit audio, video or lyric source files to this repo (it is a public site).

---

## 8. Local preview and checks

Screenshot a page with headless Chrome (works without a display):

```bash
google-chrome --headless --no-sandbox --disable-gpu \
  --screenshot=/tmp/page.png --window-size=900,1000 file://$PWD/<page>.html
```
Check at 900px wide and at ~400px wide (translation grid collapses to one column). Things to look for: nav renders and dropdowns open, gold section tags, translation columns line up, no stray `?` placeholders, no broken `&` or quote characters, Background paragraph present exactly once.

Useful sanity greps before pushing:
```bash
grep -L 'rel="canonical"' *.html                      # pages missing canonical
grep -c 'class="bg"' <song-page>.html                  # exactly 1 on song pages that have a background
grep -L 'class="en"' <foreign-language pages>.html     # foreign pages missing a translation
grep -n '>?<\|<br>?' *.html                            # untranslated placeholders
```
Also run a link check (every internal `href` resolves to a file) and confirm `sitemap.xml` entries all exist.

---

## 9. Staged releases (the Lux in Tenebris pattern)

New material is announced in a drip, not all at once. The Lux in Tenebris schedule is the model:

- Full lyric videos publish at **8:00 AM ET**, Shorts at **9:00 AM ET**, one song per week-ish, in story order (Magnificat Dec 17 2026, In Principio Dec 25, Vidimus Stellam Jan 6 2027, then Aqua Viva, Beati, Lux Mundi, Pater Noster weekly).
- Each song's **website page goes live the same morning its video does**. Until then it is not in the repo. Pages are generated into a draft folder, and a publish step copies only the released songs into the repo, adds menu entries, the home card and sitemap entries, then commits and pushes.
- The publish step is idempotent (running it again with a longer "live" list adds only the new songs). Schedule it for the release morning as a scheduled task so it needs no manual action.
- Later batches (the next set of songs) need explicit approval before any audio is downloaded or processed.

---

## 10. SEO checklist

Done once, then maintained:
- **Domain and HTTPS:** custom domain, HTTPS enforced, `www` redirect handled by GitHub Pages.
- **Search Console:** domain property for lateralfrequency.com verified by DNS TXT at Porkbun; sitemap `https://lateralfrequency.com/sitemap.xml` submitted. After adding pages: Search Console > URL inspection > request indexing for the new album and the first few song pages (daily quota applies; prioritise album pages, then singles).
- **Bing Webmaster Tools:** import from Search Console (needs the owner to sign in).
- **robots.txt:** `User-agent: *`, `Allow: /`, `Sitemap:` line.
- **Sitemap:** regenerate whenever pages are added or removed. Every canonical URL, no duplicates.
- **Per page:** unique `<title>` and meta description; canonical; Open Graph and Twitter card; JSON-LD (`MusicGroup`, `MusicAlbum`, `MusicRecording`); one `<h1>`; descriptive alt text on images.
- **Titles that match searches:** people search "<song title> lyrics" and "<song title> English translation". Song titles include the word *lyrics*; Latin and other foreign songs mention *translation* in the description. Put the English title in parentheses where the title is Latin.
- **Internal linking:** each song links to its album, previous and next track; the album links to every track; the home page links to every album; the Latin index links to every Latin song.
- **Backgrounds** double as unique on-page text, which is what lets song pages rank beyond bare lyrics. Keep them accurate and in your own words.
- **Structured profile links:** the `sameAs` list in the home JSON-LD ties the site to Spotify, Apple Music, TIDAL and YouTube.
- **Backlinks that matter:** link to the site from the YouTube channel About tab and every video description, the Spotify for Artists profile, Suno profile, Reddit profile, Bandcamp-style profiles, and anywhere the band is listed.
- **Measure:** GoatCounter for visits and referrers, Search Console for impressions, queries and indexing; look at both weekly.

Meta description style: one sentence on what it is, one on what the visitor gets. Example: "Iliad: 27 songs by Lateral Frequency setting Homer's Iliad to music, book by book. Full lyrics and listening links."

---

## 11. YouTube channel playbook (@latfreq)

**Principles:** the channel is Lateral Frequency only. Anything that is not Lateral Frequency (satire, country, It's AIght) stays off this channel. Look and feel match the website: silver-and-ivory logo as avatar, dark warm banner, gold-and-ivory type. Goal is audience growth, not ad revenue.

### Channel setup
- Avatar: the silver-and-ivory logo. Banner: dark, same palette, band name and a one-line tagline.
- About tab: a two-sentence description with the band's genres, the languages used, and the website link; links row: lateralfrequency.com, Spotify, Apple Music, TIDAL.
- Channel keywords and default upload settings: not for kids, category Music, AI-content disclosure set to Yes (altered/synthetic content) on every upload, comments on.
- **No `#AI` tags on videos or in titles.** Keep tags to genre, language, subject and artist.
- Featured video and a channel trailer pointing at the newest release; sections for Albums (playlists), Shorts and Latest.

### Full lyric videos
- **Format:** 1920x1080, 30 fps, dark cover-art backdrop (blurred), gold-and-ivory text, Latin (original) with the English line under it; title card with the song name and English title.
- **Pipeline:** isolate the vocal stem from the master audio, build a loudness envelope from the vocals, force-align the lyric text to that envelope to get per-line timings, render frames with the lyric text, encode once with the master audio. Do a screenshot check of a few frames at full size before a full render.
- **Audio:** use the lossless WAV from Suno (not the MP3). Master to about **-14 LUFS integrated** with a true-peak limiter near -1 dBFS, 48 kHz, so it matches YouTube's playback level and does not sound thin or crushed.
- **Title:** `<Song Title> (<English Title>) | Lateral Frequency | Lyric Video` — keep the pattern the same across the catalogue.
- **Description (first two lines are what shows in search):**
  1. One sentence on what the song is and which album/story it comes from, with the website link to that song's page.
  2. A short background (the same text as the website Background).
  3. Listen links: Spotify, Apple Music, TIDAL, website. Then the lyrics with translation (or "Full lyrics and translation: <song page URL>").
  4. Credits line and the album playlist link.
- **Tags (about 15):** artist name, album name, song title, genre terms (progressive metal, symphonic metal, trip hop, cinematic), language terms (Latin lyrics, Latin song, Latin with English translation), subject terms (for example Gospel of Luke, Magnificat, Homer Iliad), "lyric video", "lyrics with translation". Do not use `#AI`.
- **Thumbnail:** 1280x720, cover-art backdrop darkened, song name in large ivory letters, English title in gold, a small descriptor line (for example "LATIN SACRED · LYRICS + TRANSLATION"). Keep the same layout across songs so the channel looks like a set.
- **Settings per upload:** not made for kids, altered-content disclosure Yes, category Music, add to the album playlist, enable end screen (next song + subscribe), chapters only if the song has distinct sections.
- **Scheduling:** upload as Private, set the visibility to Scheduled at the release time (8:00 AM ET), set the premiere option off. A scheduled video can be replaced before it goes live without losing the schedule if you upload before the date.
- **Replacing a video after it is live:** upload the corrected version first, set its title/description/tags/thumbnail, make it public, then delete the old one (confirm before deleting). Redirect nothing; just update the website embed.

### Shorts
- **Format:** 720x1280, 30 fps, 15–45 seconds. Shorts built around the **chorus** pick up the most attention, so cut on the strongest chorus and open on the hook within the first second.
- **Layout (house style from Dec 22 2026, `tools/short_lux2.py`):** a 2.2 second splash title card (series, song title, English title, "sung in Latin"), a tinted background with rotating light rays and drifting sparkles, the cover art in a gold double frame, a two-line hook after the splash, the sung line in large type with the English underneath, and an end card in the last 4 seconds. Each new song gets its own colour theme. Look at stills first, then render, then loudness-normalise to -14 LUFS.
- **Extras on a busy day:** if a day already has a 9:00 AM Short, schedule the extra at 5:00 PM ET.
- **Link to the full video:** besides the description link, set the Short's Related video in Studio once the full video is public (the picker only lists public videos).
- **Title:** `<Hook line or song name> | <Song Title> #Shorts`; keep titles under 60 characters. Description: one line, the full-video link, the website link, listen links.
- **Publish at 9:00 AM ET**, an hour after the full video, and link the Short to the full video in the description.
- Keep the same audio level as the full video.

### Playlists and organisation
- One playlist per album, in track order, with the same description pattern as the website album intro and the album page link. A playlist per language (Latin) helps discovery.
- Pin a comment on each video with the website lyric page link.
- Retitle older uploads so the series is consistent (for example numbered parts in a series).

### Growth routine (weekly)
1. Publish one video and one Short on schedule.
2. Check the last 28 days of YouTube Studio analytics: impressions, click-through rate, average view duration, returning viewers, traffic sources. Double down on the formats with the best average view duration, not just views.
3. A/B the thumbnail or title on any video with high impressions but low click-through.
4. Reply to comments within a day; heart and pin the best ones.
5. Add the new video to the right playlist and to the end screen of the previous video.
6. Cross-post the Short (see section 12).

---

## 12. Promotion plan

Genres that perform: cinematic Latin/choral, concept albums built on well-known texts (Bible, Homer, Philip K. Dick, Gibran, Marcus Aurelius), and shorts around the chorus. Lead with the story (the "why" behind the song), then the music.

- **Release-day routine:** website page live → full video 8:00 AM ET → Short 9:00 AM ET → post to each channel below with a link to the website song page (it carries lyrics and translation, which is what people look for).
- **Reddit** (account `AnubisRooster`): follow each subreddit's self-promotion rules; share where the *subject* fits, not just the genre. Examples: Latin-language and sacred-music communities for the Latin albums, classics communities for the Iliad album, PKD communities for Synthetic Revelation and Electric Dreams. Post with context (the story, the language, the translation) rather than a bare link. Keep the account profile bio and links pointing to the website and channel.
- **Suno profile** (`@latfreq`): bio lists the website, YouTube, Spotify, Apple Music and TIDAL; each published song description includes the lyric page link.
- **Spotify for Artists:** keep the artist bio, photos and "Artist's Pick" current; use Canvas where available; add the website to the About links. Curate an artist playlist in album order.
- **DistroKid:** release to all stores; keep release dates consistent with the website schedule; do not buy paid extras without a decision. Spotify/Apple profile claims go through the DistroKid and platform artist tools. If a release stays "processing" for more than a week, contact support.
- **X / Instagram / TikTok:** create accounts when ready; post the Shorts natively (do not link-drop), with the same hook-first edit. The site and YouTube channel are the home base; social drives traffic back to them.
- **Wikipedia:** do not create a page for the band; it will be deleted without independent coverage. Aim for coverage elsewhere first.
- **Playlisting and press:** submit the strongest single to relevant independent playlists and to niche blogs/podcasts in the sacred, cinematic and progressive scenes. Use the website's per-song background as the press kit.
- **Email/QR:** add a QR code to the website on any printed material.
- **Cadence:** one release beat per week is better than a big dump; consistency beats volume.

---

## 13. Analytics and review loop

Weekly (15 minutes):
- GoatCounter: top pages, referrers (YouTube, Reddit, Google), countries.
- Search Console: new pages indexed, top queries, pages with impressions but no clicks (fix title and description).
- YouTube Studio: see section 11.
- Spotify for Artists: listeners vs streams. Remember that heavy repeat streams from a small group (family playlists) inflate stream counts; judge growth by *listeners*, followers and saves.

Monthly: refresh the home page lead copy, retire dead links, review the sitemap for orphaned pages, update the About page, and re-read this file so it still matches reality.

---

## 14. Accounts, access and safety

- The owner signs in personally to: GitHub, Porkbun, Google/Search Console, YouTube Studio, Spotify for Artists, DistroKid, Suno, Reddit, GoatCounter. Assistants never enter, store or repeat passwords.
- Do not commit credentials, tokens or private files to this repo. The repo is public.
- Anything that spends money, sends messages on the owner's behalf, creates accounts, or deletes content needs explicit approval first. Deleting files or videos always needs confirmation and uses the least destructive option (private/unlisted before delete).
- Keep personal files out of the working folder. Operate only inside the project directory; never run broad destructive commands.

---

## 15. Tools

Build, translation, audio and video scripts are in [`tools/`](tools/README.md). The unreleased lyric source (`songs.py`) is kept out of this public repo.

---

## 16. Quick reference

**New song page:** copy a sibling page, change title/description/canonical/og/JSON-LD, add Background, add lyrics (with translation if foreign), fix prev/next, add to album list and sitemap.

**Add to the Albums menu on every page:** insert the `<a>` right after `<div class="panel two">` in each page that lacks it.

**Publish:** `git pull -q` → edit → `git add -A && git commit` → `git pull -q --rebase` → `git push -q` → wait ~45 s → `curl` to verify.

**Release morning:** pages live (8:00) → video public (8:00) → Short public (9:00) → post to Reddit/social with the song-page link → request indexing in Search Console.

**YouTube per-upload checklist:** title pattern, description with links and background, 15 tags (no `#AI`), thumbnail, not for kids, altered-content Yes, playlist, end screen, schedule, pinned comment with lyrics link.

**House rules in three lines:** every foreign line has its English next to it; every song and album has an accurate Background; nothing goes public, gets deleted or gets posted on the owner's behalf without approval.
