<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-edit)=

# A³ Tunes: edit a track's pages

A track you bought or separated is rarely right as it comes: the title is missing, the analysis found
half time, a hot cue sits a beat late. The edit keys have a page for each of these. This page covers **STEM**,
**GRID** and **CUE**. The 3D events are on [edit events](a3tunes-events.md), tags on
[tags](a3tunes-tags.md). How the pages fit together is on [A³ Tunes](a3tunes.md).

All of them work on the **selected** deck's track. Load the track on a deck on LIVE first, then tap the
page's key.

(a3tunes-edit-prev-next)=

## Previous and next track

The deck select bar (**A** and **B**) sits under the header on every edit page. At the right end of each deck's
bar are two keys, **<** and **>**: they load the **previous** or the **next** track of the **whole library**
onto that deck, in the order of the files' paths, as a double click on the track's row does. The order does not
follow the library list's search, filter or sort. There is no wrap-around: **<** is greyed on the first track
and **>** on the last. A deck that is empty, or holds a track from outside the library, takes the first track
with **>** and the last with **<**. Hold the pointer over a key for its tooltip.

## What is safe

- **A page changes a copy in memory.** The file is written only by **SAVE** on the page or **Ctrl+S**.
  Both save every unsaved edit of the track in one step: these pages, the hot cues and loops, and the 3D
  events.
- **The audio is never touched.** A save copies the audio packet for packet into a new file, checks it, and
  only then replaces the old one. If anything fails, the old file stays as it was.
- **REVERT** (on STEM and GRID) goes back to what the file holds. **UNDO** and **REDO** step through your
  edits on GRID and CUE.
- **A file Tunes cannot change is shown, not edited.** A plain WAV, AIFF or FLAC (original only) or a
  damaged file shows the page and no key works.
- **A rig sidecar blocks the save.** While a deck's sidecar sits beside the track, saving is refused until
  you fold it ({ref}`how <a3tunes-events-sidecar>`).
- If you open another track or close the window with unsaved edits, Tunes asks: save, discard or cancel.

## STEM: the file's fields and stems

```{figure} pics_user/a3tunes-stem.png
:name: a3tunes-stem-picture
:alt: The STEM page: the four stems of the track as rows on the left with stem 2 selected, the track's fields in blocks in the middle, the original tags on the right, and the RENAME, COLOUR, SAVE, REVERT and LOOK UP keys and the NEW a3mkv key along the bottom

Stems on the left (stem 2, Bass, is selected), the TRACK fields in the middle, ORIGINAL TAGS at the right, the keys on the bar below.
```

Three columns:

- **STEMS OF THIS FILE.** One row per stem: its number, its label in the stem's colour, its stored
  waveform. A tap selects the row.
- **TRACK.** Every field of the track in two columns, in blocks: the main fields, **CREDITS** and **DJ**.
  Among them are title, artist, album, genre, label, year, ISRC, key, BPM, rating, colour, gain and your own
  free tags (**MY TAGS**). A field takes what you typed when you press Return or leave the field. A value the
  format does not allow is refused: the field goes back and the status line says why.
- **ORIGINAL TAGS.** The tags the original audio file carried, as stored, read-only.

The keys:

| Key | What it does |
| :--- | :--- |
| **RENAME** | the selected stem's label opens for typing in its row |
| **COLOUR** | a menu of the palette's colours for the selected stem, or the default |
| **SAVE** | writes the edits into the file. Lit while there is something to save. |
| **REVERT** | back to what the file holds |
| **LOOK UP** | asks MusicBrainz and Discogs for genre, label, album and year |
| **NEW a3mkv** | makes a new set from four finished stem files, see below. Works with no track loaded too. |

**LOOK UP** runs only when you press it. The answer comes as a menu of matches with a score. Taking one
fills only the fields that are **still empty**, into the page, unsaved. Nothing is replaced. **REVERT**
takes it back. Discogs needs your token: [the Discogs token](a3tunes.md#settings-the-discogs-token).

The tempo shown on STEM is the grid's: one value, shared with GRID.

(a3tunes-new-a3mkv)=

### NEW a3mkv: a set from four finished stems

**NEW a3mkv** (in the SET section of the keys) makes a new set from four stem files you already have, so
loose stems become something A³ plays.

```{figure} pics_user/a3tunes-new-a3mkv.png
:name: a3tunes-new-a3mkv-picture
:alt: The NEW a3mkv dialog: four stem rows with a label field and CHOOSE each, the optional original, the target folder and all track fields

Four stems, each with its own label. The original (the mix) is optional. The track fields on the right are
the same as on this page.
```

- **Stems.** Choose each of the four files (WAV, AIFF or FLAC), or press **FOLDER** for a folder that holds
  exactly four audio files. A stem's label starts as its file name. You decide what the four are: type any
  label, now or later with **RENAME**.
- **Original.** Add the mix as **ORIGINAL** if you have it. Its tags fill the fields that are still empty.
  Without one, the set gets a silent original.
- **Track fields and target.** Fill in the fields you want and pick the library folder. The file is named
  `<Artist> - <Title>.a3mkv`.
- **CREATE** checks every file first: all at 44.1 kHz and exactly as long, and the name not yet taken. If
  anything is off, it names the file and the numbers and writes nothing. Nothing is resampled, cut, padded
  or overwritten.

The new set is selected in the library, not loaded on a deck. It has no grid, key, cues or 3D events until
you run **ANALYZE**. Nothing but the new `.a3mkv` is written into the library folder.


## GRID: the beat grid

```{figure} pics_user/a3tunes-grid.png
:name: a3tunes-grid-picture
:alt: The GRID page: the whole track with the zoomed part framed, a large zoomed waveform with orange beat lines and numbered bars, the BPM, SHIFT and BAR 1 keys below it, and an info box with method, tempo, first beat and state

The whole track on top with the zoomed part framed, the zoomed waveform with its beat lines and bar numbers, then the grid keys and the info box.
```

SYNC, QUANTIZE, hot cues and loops all lean on the grid, so check it before you cue. The page shows the
whole track with the zoomed part framed, then a big zoomed waveform with the grid's beat lines over it and
the bars numbered along the top. A click in the waveform moves the playhead. The mouse wheel (or two fingers on a touchpad) scrolls through the track; hold Ctrl while you turn it to zoom. An info
box states the method, the tempo, the first beat and whether there is something to save.

| Section | Keys | What they do |
| :--- | :--- | :--- |
| **BPM** | the BPM field, **.01** either way, **TAP**, **×2**, **÷2** | set the tempo. TAP takes the tempo of your taps. ×2 and ÷2 fix an analysis that found half or double time. |
| **SHIFT** | **BEAT** either way, **10ms** either way | move the whole grid |
| **BAR 1** | **SET 1 HERE**, **BAR** either way | say which beat is the one of a bar: here at the playhead, or a bar earlier or later |
| | **UNDO**, **REDO** | one step per key. TAPs in a row are one step. |
| **TRACK** | **SAVE**, **REVERT** | as on STEM |

A grid edit reaches the deck at once, before you save. You hear the new grid on SYNC and QUANTIZE
straight away. If you leave without saving, the file keeps its old grid.

## CUE: hot cues and loops

```{figure} pics_user/a3tunes-cue.png
:name: a3tunes-cue-picture
:alt: The CUE page: the zoomed waveform with the flags of pads D, E and F on it, the CUE and LOOP keys, a list of the eight pads A to H with six cues set and pad E selected, and the box of the selected pad with name, colour, type, IN, OUT, length and ON PRESS

The flags of pads D, E and F on the waveform, the eight pads as a list (A to F are set, pad E is selected), and the box of the selected pad at the bottom.
```

The page shows the deck's pads **A to H**. The waveform carries each set pad's marker, a line with a flag in the cue's colour that shows the pad letter (and the name where there is room), and each
loop as a band between two handles. Drag a flag to move the cue (its loop moves with it), or a handle to
move a loop's edge. A drag is one undo step. With **QUANTIZE** on, every time you set lands on the nearest
beat.

Below it, a list of the eight pads (name, time, bar, and "cue" or the loop's length; a tap selects), and a
box for the selected pad: **NAME**, **COLOUR**, **TYPE** (**CUE** or **LOOP**), **IN**, **OUT**, **LENGTH**
and **ON PRESS**. ON PRESS says what a press on LIVE does: **JUMP AND PLAY** for a cue, **START LOOP** for a
loop.

| Section | Keys | What they do |
| :--- | :--- | :--- |
| **CUE** | **SET AT PLAYHEAD**, **BAR** and **BEAT** either way | put the selected pad's cue at the playhead, or nudge it. A loop moves with its cue. |
| **LOOP** | **IN**, **OUT** | the loop's start and end at the playhead. OUT on a plain cue makes a loop from it. |
| | the length stepper and its two arrows | the length **MAKE LOOP** gives, halved or doubled |
| | **MAKE LOOP** | the selected cue becomes a loop of the length shown |
| | **×2**, **÷2** | the selected loop twice or half as long |
| | **DELETE** | the selected pad's cue **and** its loop go |
| | **UNDO**, **REDO** | the page keeps its own history, which starts afresh with each track |
| **TRACK** | **SAVE** | as on STEM |

Cues and loops show on the decks on LIVE as soon as you edit them. They are in the file after a save. A loop
shorter than a 1/16 note on the grid is refused. A loop made with IN and OUT on LIVE is a temporary loop and is not
saved: put it on a pad here to keep it.
