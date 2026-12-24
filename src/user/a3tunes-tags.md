<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-tags)=

# A³ Tunes: tag your tracks and filter by tag

You have hundreds of tracks and want the ones that are "Deep House, with a Vocal, for the Warm-up".
**Tags** do that. You tag a track once on the **TAGS** page. Later you filter the whole library by tag in
**TAGS** in the library.

## Tag a track

```{figure} pics_user/a3tunes-tags.png
:name: a3tunes-tags-picture
:alt: The TAGS page: tiles for the groups Genre, Components and Situation with the track's tags lit, a +GROUP tile, and at the right THIS TRACK with its four tags, the MY TAGS field, EDIT TAGS and CLEAR ALL TAGS

A set tag is lit. At the right, THIS TRACK lists them; EDIT TAGS... opens the tag editor.
```

1. Load the track on a deck and open **TAGS** (the key after STEM).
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
- **EDIT TAGS...** opens the tag editor: rename, merge, delete and order groups and tags
  ([below](#change-your-groups-and-tags-the-tag-editor)).

If the tiles do not fit the screen, the page **scrolls**.

Text you typed in **MY TAGS** on the STEM page and did not save yet is **not lost** when you tap TAGS: the
TAGS page starts from it, and a tap keeps it.

### Suggestions from Discogs

If the track's **genre** field holds styles from Discogs, for example from **LOOK UP** on the STEM page or
`a3tunes enrich`, the styles the track does not have as tags appear in the Genre tile as **dashed chips**.
Nothing is set by itself. A tap on a dashed chip sets that tag. A style that is new to the vocabulary joins
**Genre** first. Setting up the token is on [the Settings page](a3tunes.md#settings-the-discogs-token).

(a3tunes-tags-editor)=

## Change your groups and tags: the tag editor

```{figure} pics_user/a3tunes-tag-editor.png
:name: a3tunes-tag-editor-picture
:alt: The tag editor: the groups in the left column, the tags of the selected group in the middle with their track counts, and the tags found in the library but not yet a tag at the right

Groups at the left, the tags of the selected group in the middle (with how many tracks use each), the free-text tags still to add at the right.
```

Rename a tag, merge two, delete one, or put your groups in the order you want. On **TAGS**, press
**EDIT TAGS...**. The page has three columns: the **groups**, the **tags of the selected group**, and what
the library holds that is **not yet a tag**. **DONE** or **◀ TAGS** takes you back.

**It changes your files.** A rename, merge or delete is written at once into **every track that has the
tag**, in place, in the track's own tag list. Audio, events, cues and grid are not touched. A track loaded
on a deck takes the new tags and keeps playing. A track that cannot be saved (a rig sidecar is on it, or the
file is damaged) is left as it is: the status line counts those files and names them, and the rest is
changed.

**Undo.** **UNDO** takes back the last step, track files included. It works **only while the editor is open**.
When you press DONE or ◀ TAGS the steps are gone. Files that were refused when the step was made are not
part of it.

| Key | What it does |
| :--- | :--- |
| **RENAME** (group) | renames the group. Its tags stay in it. |
| **▲ ▼** beside a group | moves the group up or down. |
| **DELETE GROUP** | deletes the group **and all its tags**, also from the tracks. |
| **+ NEW GROUP** | adds a group. |
| colour row | the colour of the group's **dot**: one of six, or none. The dot is a small mark beside the group's name and nothing else. A group you never coloured has the colour of its place. |
| **MANUAL**, **A–Z**, **MOST USED** | the order of the group's tags. MOST USED counts your tracks. |
| **RENAME** (tag) | renames the tag in every track that has it. |
| **◀ EARLIER**, **LATER ▶** | moves a tag in its group's manual order. Only while MANUAL is on. |
| **MOVE TO GROUP** | puts the tag into another group. |
| **MERGE INTO …** | folds the tag into another tag **of the same group**. |
| **DELETE TAG** | removes the tag from the tracks and from the list. |
| **+ NEW TAG** | adds a tag to the selected group. |

**Names.** The rules are those of the TAGS page: no comma, at most 64 characters, and a name exists once
across all groups, whatever its case. If you rename a tag to the name of another tag **of the same group**,
Tunes asks and then merges them: every track that had the old name gets the other one. A name that belongs to
a tag in **another group** is refused, and the name box stays open for another name.

**Hold to delete.** A tag or group that **no track uses** goes with one tap. One that tracks use opens a
dialog that says how many tracks lose it. There you hold **HOLD TO DELETE** for **one second**; the key fills
while you hold, and nothing happens if you let go early. For a tag the dialog also offers **SHOW THE n
TRACKS** (it closes the editor and shows them in the library's TAGS view) and **MERGE INTO … INSTEAD**.

**On-screen keyboard.** Names are typed on a keyboard on the screen (shift, numbers, **DEL**, **SPACE**,
**CANCEL**, **OK**), so you need no keyboard at the deck.

**Found in your library, not yet a tag.** The third column lists free-text tags your tracks have that are in
no group. **+ ADD** makes one a tag of the group named under **ADD GOES TO GROUP**. **ADD ALL** adds every one
shown. **HIDE** stops suggesting one; the tracks keep it.

## What changes in your file

- **A tap writes at once.** There is no save step and Ctrl+S is not needed. The tag editor writes at once too.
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

```{figure} pics_user/a3tunes-library-tags.png
:name: a3tunes-library-tags-picture
:alt: The LIVE page with the library's TAGS view: chips grouped by Genre, Components, Situation and My tags, House, Techno and Peak lit, and at the right the rule 'House or Techno and Peak' with two of ten tracks listed

The chips at the left with their counts (a chip with 0 is dimmed). At the right: the rule in words, the count, and the tracks that pass.
```

In the library, the **TAGS** key sits beside **BROWSE** and **PLAYLIST**. Press it. Each group is a column
of chips. Tap chips to narrow the list. A long list **scrolls**.

- **Within a group the chips are "or".** Tap House and Techno: tracks with either.
- **Across groups the chips are "and".** Tap Deep House and Peak: tracks with Deep House and Peak.
- A line states the rule: "Deep House or Melodic and Peak", with "12 of 340 tracks".
- Every chip carries a **number**: the tracks you would have after tapping it. A chip with **0** is
  **dimmed**. It stays tappable.
- **CLEAR** switches every tag off.
- The group **My tags** is built from the free text of all your tracks, so older tags you typed by hand are
  filterable at once, without migrating anything.

While a tag is on, the filter narrows **BROWSE** and **PLAYLIST** too. On those two views the hint line shows "Tags: ..." with the rule and the count, so you
can see why tracks are missing. On **TAGS** itself the rule and the count stand above the table instead. Press **CLEAR** to see the whole library.

```{admonition} Safe to try
:class: tip
Filtering changes nothing in your files. The only write is a tap on a tag on TAGS, and it only changes that
track's `myTags`.
```
