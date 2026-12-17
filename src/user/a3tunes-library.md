<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-library)=

# A³ Tunes: prepare a whole library

You have a folder of `.a3mkv` files and want them ready before the gig: waveforms stored, sections
analysed, genre, label and year filled in, 3D events placed. Four commands of `a3tunes` do that, for one
file or a whole folder (`events` takes a library folder). Install the program first: [Install A³ Tunes](a3tunes-install.md). Making the `.a3mkv` from an
audio file is [Stem separation](stem-separation.md).

## The order

Run them in this order. Each one skips what a file already has, so you can run it again later.

1. `a3tunes add-waveform`: the waveform, so the window draws a track at once.
2. `a3tunes add-sections`: the section analysis of the track.
3. `a3tunes enrich`: genre, label and year from Discogs.
4. `a3tunes events`: the 3D events, from what the stems do ({ref}`below <a3tunes-library-events>`).

Every command takes **a file or a folder**. A folder is searched with all its subfolders for `*.a3mkv`.
Links are ignored. Files are handled one by one in path order, and each line says what happened to one
file. The last line counts them.

```{admonition} Dry run first
:class: tip
`add-waveform` and `add-sections` take `--dry-run`: they do all the work except writing, and say what
they would add. `enrich` is a dry run **unless you give `--apply`**. Do the dry run on the whole folder,
read the list, then run it for real.
```

## What the lines say

| Word | Meaning |
| :--- | :--- |
| `ok` | written and checked |
| `would add` / `would fill` | dry run: this is what would be written |
| `skipped` | nothing to do (it already has it, or `enrich` found a genre) |
| `nothing found` | `enrich` only, see below |
| `refused` | the file cannot be used for this command; the reason is in brackets |
| `failed` | the write or the Discogs request went wrong; the reason is in brackets |

The command ends with exit status 0 when nothing was refused or failed, and 2 otherwise. Press **Ctrl+C**
to stop: the file in progress is left as it was, and the run says `interrupted`.

## Store the waveform

```sh
a3tunes add-waveform ~/Music/prepared --dry-run
a3tunes add-waveform ~/Music/prepared
a3tunes add-waveform ~/Music/prepared/track.a3mkv
```

**What changes in the file.** The waveform of the track is stored in the `.a3mkv`. Files that have one
are skipped.

**What it costs.** Adding the waveform rewrites the whole file, which takes a few seconds for a track.
The same happens by itself when you **load** a file without a waveform in A³ Tunes: it stores the waveform
once. The first load of such a file therefore pays that rewrite, and later loads do not. Running
`add-waveform` over the library beforehand moves the wait out of the gig.

It stops with a message if a folder holds more than 20,000 files; run it on a smaller folder.
A track longer than six hours is refused.

`--columns-per-second N` sets the resolution (1 to the format's maximum, 150 by default). Leave it alone
unless you know why.

## Analyse the sections

```sh
a3tunes add-sections ~/Music/prepared --dry-run
a3tunes add-sections ~/Music/prepared
```

**What changes in the file.** The section features of the track are stored in it. They are computed from
the file's own four stems and from the **beat grid stored in the file**. Files that already have them
are skipped.

**Needs a grid.** A file with no beat grid is `refused` with "no beat grid stored in the file". The same
for a file that is not a five-track file (original and four stems). Set the grid in A³ Tunes (or analyse
the track), save, and run the command again.

**What it costs.** It reads all four stems of every track, so it takes longer per file than the
waveform. No timing has been measured for this page; run the dry run on one file to see. The dry run
does the full analysis, so it costs the same time as the real run.

## Fill genre, label and year from Discogs

```sh
a3tunes enrich ~/Music/prepared
a3tunes enrich ~/Music/prepared --apply
a3tunes enrich ~/Music/prepared --apply --min-score 0.9
```

**What it does.** For a track with **no genre**, it looks up a release of the same artist on Discogs. It
then fills what is **empty**: the **genre** from the release's *styles* (Techno, Acid and so on, not
Discogs's coarse "Electronic"), and the **label** and the **year**. It **never replaces** a value that is
already there. A track that has a genre is `skipped` and no request is made for it.

The artist is the artist field of the file. If that is empty, what stands before the first ` - ` in the
title is taken as the artist ("Artist - Title").

**Without `--apply` nothing is written.** It prints what it would fill, with the release it matched in
square brackets. Read that list: a wrong match is easier to catch here than in the library.

**`--min-score N`** is how close the match has to be, above 0 and up to 1. The default is 0.85. Raise it to
get fewer, safer matches. Lower it if too much says `nothing found`.

**What it costs.** One Discogs request per track that has no genre, and **1.1 seconds** between requests,
the limit Discogs allows with a token. A folder of 500 such tracks takes about ten minutes. It runs on the
internet: the laptop must be online.

### The Discogs token

`enrich` needs a personal Discogs token (from your Discogs account, under developer settings). Give it
one of two ways:

- the environment variable `DISCOGS_TOKEN`, or
- a file `~/.config/a3-tunes/discogs.token` holding only the token. It must belong to you and be readable
  by you only: `chmod 600 ~/.config/a3-tunes/discogs.token`. Otherwise Tunes refuses to read it.

The token is never printed. Keep it out of anything you share: do not put it in a script, a library
folder or a screenshot. If Discogs refuses the token, the run stops at once.

:::{admonition} `a3tunes token set` is not for this
:class: note
`a3tunes token set` stores the **separation server's** token. It does not store the Discogs token.
:::

### When it says "nothing found"

| What it says | What to do |
| :--- | :--- |
| `nothing found (no release of <artist>)` | Discogs has no release of that artist at this score. Check the artist and title in the file, or lower `--min-score`, or fill the genre by hand. |
| `nothing found (the release has nothing this track lacks)` | The match is fine, but genre, label and year are all there already, or Discogs has none to offer. Nothing to do. |
| `skipped (no artist and title to look up)` | The file has no artist and no ` - ` title. Fill them in first. |

Only fields that are **empty** are filled. If a track is wrong, fix it by hand: `enrich` will not
overwrite it.

(a3tunes-library-events)=

## Prepare the 3D events

```sh
a3tunes events ~/Music/prepared --dry-run
a3tunes events ~/Music/prepared
a3tunes events ~/Music/prepared --only "Song" --rules v4
```

**What it does.** For every set in the library it measures the stems bar by bar and places 3D shots on
them by rules, so a track arrives with events you can then correct by hand in the
[editor](a3tunes-events.md). Sets are handled one at a time, and each line says what happened to one set.
The last line counts them.

**What changes in the file.** For an `.a3mkv` the events go into its **sidecar** beside it
(`<name>.a3events.json`), **never into the file itself**, the same place the rig keeps its edits
([where events live](events-where-they-live.md)). Open the track in Tunes and fold the sidecar if you want
them in the file.

**What it never touches.**

- **Hand events.** Shots, positions and widths you or the rig placed are kept. Only the shots the rules
  made earlier are redone.
- A set that **already has events** is `kept` and skipped, unless you give `--replace`.
- A damaged or newer file, a sidecar of another track or a set with **no beat grid** is left alone, and the
  line says why.

**Options.**

| Option | What it does |
| :--- | :--- |
| `--dry-run` | does the work and says what it would write; writes nothing |
| `--replace` | redo the prepared shots of sets that already have events |
| `--only <set>` | only the set with exactly this name |
| `--rules v1\|v2\|v3\|v4` | the rule set, below. Default **v3**. |
| `--cache <analysis.xml>` | the analysis cache the grids are read from. By default `~/.config/StemDeck/analysis.xml`. |

**The rule sets.** They are versions, not levels: a later one is not "better" for every track.

| Rules | What they look at |
| :--- | :--- |
| **v1** | the track's length only. No measuring. |
| **v2** | where each stem sounds, bar by bar. Shots are cut so a stem's shot does not outlast its sound. |
| **v3** | **the default.** v2, plus roles (drums and bass) and the gaps in the drums. A short rest inside a stretch of sound does not end the sound. |
| **v4** | reads the **attacks per beat**. For now it gives **exactly the same shots as v3**: it is opt-in and meant for trying out as it grows. |

If you run it again with another `--rules`, give `--replace`, or the sets that have events are kept.

The command ends with exit status 0 when no set failed, and 2 otherwise. **Ctrl+C** stops between sets; a
set is written whole or not at all.

Loose stem files, not in an `.a3mkv`, get the events file `<name>.a3events.json` beside their first stem.

### See what the rules see: `a3-analysis-dump`

When a track gets shots you did not expect, look at what the rules measured. `a3-analysis-dump` prints, for
each set, a table with one line per bar (the section of the bar, the **attacks per beat** and the **level**
of each of the four stems) and then the shots the rules would place. It is a dry run: **it writes
nothing**.

```sh
a3-analysis-dump ~/Music/stems --cache ~/.config/StemDeck/analysis.xml --match "Song" --rules v4
```

`--match <text>` picks the sets whose first stem file's name contains the text, `--rules` is as above (default v3). It reads
folders of loose stem files and needs the grid in the analysis cache; a set with no grid prints "no grid: nothing to
dump". The section letters are G groove, U build, D drop, B breakdown.

It is a development tool of the `a3-analysis` source, not part of the `a3tunes` package: you build it from a
checkout with `cmake --build build --target a3-analysis-dump`. If you only want events, you do not need it.

## Safe by design

- Dry run first, on the whole folder.
- `enrich` writes only with `--apply`, and only into empty fields.
- `events` writes only the sidecar, keeps your hand events, and skips sets that already have events.
- Every written file is checked right after writing. If the check fails, the line says `failed`.
- Run it again at any time: what is done is skipped.
- Make a copy of the folder before the first big run, as with any batch edit of files you care about.
