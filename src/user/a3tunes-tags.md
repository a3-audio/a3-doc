<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-tags)=

# A³ Tunes: tag your tracks and filter by tag

You have hundreds of tracks and want the ones that are "Deep House, with a Vocal, for the Warm-up".
**Tags** do that. You tag a track once on the **EDIT** page. Later you filter the whole library by tag in
**TAGS** in the library.

## Tag a track

1. Load the track on a deck and open **EDIT**, then **TAGS** (the tab after STEM).
2. Tap a tag to set it. Tap it again to clear it. A set tag is lit.

The tags come in **groups**. A new install has three:

| Group | Tags it starts with |
| :--- | :--- |
| **Genre** | House, Deep House, Tech House, Techno, Melodic, Afro, Disco, Breaks, Electro, Ambient, Downtempo, Acid, Tribal, Minimal, Dub, Latin |
| **Components** | Vocal, Bassline, Piano, Percussion, Acid line, Strings, Pads, Arp, Big drop, Clap roll |
| **Situation** | Warm-up, Build, Peak, Closing, Sunrise, Sunset, Peak hour, Chill, Lounge, Bridge |

Each group is a tile and says how many of its tags the track has ("2 set"). On the right, **THIS TRACK**
lists everything the track has. A tap on a tag there clears it.

### Your own tags and groups

- **+ tag** at the end of a group adds a tag to that group. Type the name and press Return. The new tag is
  set on the track at once.
- **+ GROUP** adds a group. A name has no comma, is at most 64 characters, and exists only once: a tag
  cannot sit in two groups. "My tags" is taken (see below).
- **MY TAGS** is a free-text field. Type tags separated by commas and press Return, or leave the field.
  Whatever you type there that is not in a group stays free text.
- **CLEAR ALL TAGS** clears every group tag of this track. The free text stays.
- **EDIT TAGS...** is shown but does nothing yet. You cannot rename or delete a tag or group in Tunes yet.

### Suggestions from Discogs

If the track's **genre** field holds styles from Discogs, for example from **LOOK UP** on the STEM page or
`a3tunes enrich`, the styles the track does not have as tags appear in the Genre tile as **dashed chips**.
Nothing is set by itself. A tap on a dashed chip sets that tag. A style that is new to the vocabulary joins
**Genre** first. Setting up the token is on [the Settings page](a3tunes.md#settings-the-discogs-token).

## What changes in your file

- **A tap writes at once.** There is no save step and Ctrl+S is not needed.
- Only the track's `myTags` is rewritten. Audio, events, cues and grid are not touched.
- The library's row for the track updates right away.
- Tags are plain names in the file, so the library search, and the **MY TAGS** field on the STEM page, see
  the same tags.
- The **list of groups and tags** (the vocabulary) is **not** in your tracks. It is one file, `tags.json`,
  next to the library index (by default in `~/.local/share/a3-tunes`). If it is missing, the defaults above
  come back. If it cannot be read, Tunes says so and uses the defaults without overwriting it.
- Tags can be written only on an **`.a3mkv`** file. If the page is read-only, the file is another format,
  or a rig sidecar sits on the track: fold it first ([A³ Tunes: edit events](a3tunes-events.md)).

## Filter the library

In the library, the **TAGS** key sits beside **BROWSE** and **PLAYLIST**. Press it. Each group is a column
of chips. Tap chips to narrow the list.

- **Within a group the chips are "or".** Tap House and Techno: tracks with either.
- **Across groups the chips are "and".** Tap Deep House and Peak: tracks with Deep House and Peak.
- A line states the rule: "Deep House or Melodic and Peak", with "12 of 340 tracks".
- Every chip carries a **number**: the tracks you would have after tapping it. A chip with **0** is
  **dimmed**. It stays tappable.
- **CLEAR** switches every tag off.
- The group **My tags** is built from the free text of all your tracks, so older tags you typed by hand are
  filterable at once, without migrating anything.

While a tag is on, the filter narrows **BROWSE** and **PLAYLIST** too. The hint line shows "Tags: ..." so you
can see why tracks are missing. Press **CLEAR** to see the whole library.

```{admonition} Safe to try
:class: tip
Filtering changes nothing in your files. The only write is a tap on EDIT, TAGS, and it only changes that
track's `myTags`.
```
