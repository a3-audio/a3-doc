<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes)=

# A³ Tunes: prepare and edit tracks

A³ Tunes is standalone software for your notebook; you do not need the A³ hardware rig to use it.

You play stems on StemDeck and want to prepare a track at home: look at its four stems, set hot cues,
place 3D events on each stem, and hear it through a small mixer before it goes on the rig. **A³ Tunes**
is that program. It runs on a laptop (Debian, amd64), without StemDeck, and writes the same `.a3mkv`
files StemDeck plays.

```{figure} pics_user/a3-tunes-window.png
:name: a3tunes-picture
:alt: The A³ Tunes window, LIVE page: two decks side by side, each with its four stems, a polar view and its transport keys; the library below

Deck A left, deck B right. Each deck shows its four stems as lanes with the 3D events laid over the
waveforms, its own polar view, the hot cues and transport keys; the channel strips (gain, EQ, filter, meter)
sit between the decks and the library list below.
```

Install it from the archive: [Install A³ Tunes](a3tunes-install.md).

## The pages

The key row at the top of the window picks the page. At its right end sit the gear (Settings) and the
output pots. The same row holds **SHIFT** and **QUANTIZE** ({ref}`below <a3tunes-shift-quantize>`).

| Key | What it is for | Where it is explained |
| :--- | :--- | :--- |
| **LIVE** | play: both decks, their polar views, the desk and the library | this page |
| **STEM** | the track's fields and its four stems | [A³ Tunes: edit a track's pages](a3tunes-edit.md) |
| **3D** | place events on the stems | [A³ Tunes: edit events](a3tunes-events.md) |
| **GRID** | the beat grid | [A³ Tunes: edit a track's pages](a3tunes-edit.md) |
| **CUE** | hot cues and loops | [A³ Tunes: edit a track's pages](a3tunes-edit.md) |
| **TAGS** | tag the track | [A³ Tunes: tags](a3tunes-tags.md) |

The five edit keys, 3D, GRID, CUE, STEM and TAGS, sit beside LIVE; there is no separate EDIT key. The edit pages work on the **selected** deck's track. A tap on a key that is already lit does
nothing.

## Safe to look, careful to save

Playing, loading, the desk and the polar views never write to your files. Hot cues, loops and the edit pages
change a copy in memory. Ctrl+S (or the page's **SAVE**) is the one step that writes. It saves everything unsaved
on the selected deck's track in one go: events, hot cues, loops and what you changed on STEM, GRID and
CUE. The audio is copied unchanged and the result is read back and compared. If the write fails, the file is
left as it was. TAGS is the exception: a tap there writes at once ({ref}`see tags <a3tunes-tags>`).
If you open another track or close the window with unsaved edits, Tunes asks: save, discard or cancel.

(a3tunes-shift-quantize)=

## SHIFT and QUANTIZE

A touch screen cannot hold a key and tap another, so **SHIFT** is a latch. Tap it once and it is lit for
the **next** press on either deck or any page. That press uses it up. The keyboard's Shift counts as well.
Examples: SHIFT then a hot cue pad deletes that cue; SHIFT then a tap on an event block deletes the event;
SHIFT with a shot key plays the shot now instead of at the next bar; SHIFT then **LOAD** loads onto a deck that
plays ({ref}`Load Lock <a3tunes-load-lock>`); SHIFT turns **LOOP**, **IN** and **OUT** into a loop of so many beats, half
and double ({ref}`beat loops <a3tunes-beat-loop>`).

**QUANTIZE** is one switch for the whole window, with a step beside it (1/4, 1/8 or 1/16). On, hot cues,
loop points, shots and added events land on the nearest beat of the grid, and recorded paths snap to the
step. Off, they land exactly where the playhead is. {ref}`BEAT JUMP <a3tunes-beat-jump>` does not ask it. A track without a grid has no beats to land on.

## LIVE: two decks and the library

Deck A sits left in an orange frame and deck B right in a blue one, as mirror images. The library fills the lower part
of the page. Inside a frame, everything stands in raised tiles:

- **Across the top**: the title, the tempo, the time and the **S|O** switch.
- **On the outer side**: the stem lanes, the overview under them, and four tiles of keys. From the outside inwards they
  are the 3D shots, the hot cue pads with **BEAT JUMP** under them, **PITCH** with the loop keys, and **PLAY**.
- **On the inner side**, next to the other deck: the {ref}`polar view <a3tunes-polar-view>`, and the channel's **FILTER**,
  EQ and fader under it.

What you press or turn is raised; what you read, such as the overview, lies in a dark, sunken field.

**To give the library more room**, drag the divider between the decks and the library. It stops before either gets
too small, and a double click puts it back.

### The library strip

Across the top of the library sit **BROWSE**, **PLAYLIST** and **TAGS**, and a search field.

- **BROWSE** shows a real, expandable **folder tree** with sub-folders: **All tracks**, your folders and your
  playlists. A folder shows only its own files, **All tracks** shows everything. Open folders are remembered;
  folders with no tracks below them are not listed. A **TAGS** branch lists the same groups as the TAGS view
  (your groups, then **My tags**): a click on a tag toggles it like its chip, tags combine, an active tag
  is marked like a selected row, and the hint line says "Tags: ...".
- **PLAYLIST** lists the playlists alone, with the chosen one's tracks beside them. **New playlist** makes
  one and goes straight into the rename edit; you drag tracks from the table onto it. A **double-click on a
  playlist's name** renames it (see below).
- **TAGS** filters the library by tag: [A³ Tunes: tags](a3tunes-tags.md).
- **Search** narrows the table by title, artist and tags as you type.
- **REFRESH** looks at the library folders again. The library also looks again by itself when the window
  comes to the front and when the PLAY page shows the library. These automatic scans read only folders whose
  modification time changed, so **a file edited in place is picked up only by REFRESH**. Scans never touch
  playlists, tags or settings.
- **ANALYZE**, right of REFRESH, in the strip of the library page and of the PLAY browser, runs the
  analysis on the **selected tracks**; it is greyed without a selection. See
  {ref}`analyse in the library <a3tunes-analyze-key>`.

A **right-click on the table header** opens a menu of columns to show or hide: Title, Artist, Length, Status,
Album, Album artist, Genre, Label, Year, BPM, Key, My tags, Rating, Comment, Remixer, Composer, Track no.,
Plays, Hot cues, 3D events, Stems, Stems made by, Loudness, Bitrate, Sample rate, Codec, Date added, File,
Folder, Size and Modified (31). The last visible column cannot be hidden. A click on a column sorts by it;
numbers sort as numbers. The choice is remembered.

(a3tunes-auto-dj)=

### AUTO-DJ: the library plays itself

Three keys sit in the library's strip, left of **REFRESH**: **MIX NOW** ({ref}`below <a3tunes-mix-now>`),
**AUTO-DJ** and the play mode. **AUTO-DJ** mixes from track to track on the two decks, stem by stem, beat-matched,
as a DJ would. It is **off** every time Tunes starts.

```{figure} pics_user/a3tunes-auto-dj.png
:name: a3tunes-auto-dj-picture
:alt: The LIVE page with AUTO-DJ lit, MIX NOW ready to press left of it and the mode key reading REPEAT ALL; the hint "Next: Juna Kestrel - Nightline (Dub)" left of the keys, and that track's row, on deck B, marked NEXT; the stem controls of deck B are dimmed

Deck A plays. The Auto-DJ has loaded the next track onto deck B and named it in the strip; its row carries the
**NEXT** badge beside the deck badge **B**. Deck B's stems are held back: their gain, mute and solo are dimmed.
**MIX NOW** would start the mix at the next downbeat.
```

**What it plays.** The list **as it is shown now**: after your search, filter, sort or playlist, top to bottom.
Change the list while it runs and the Auto-DJ follows (a track that waits on the other deck is swapped for the new
next one once your choice has stood for a second). Only sets with an **original and four stems** are played; other
rows are left out.

**Where it starts.** Press **AUTO-DJ** with nothing playing: the selected row plays first, else the top row. With a
deck playing, it takes that deck over and continues **from that track** down the list. A row you pick while
it runs (a click, the arrow keys) **plays next**; the list goes on below it. A track you load yourself onto the
waiting deck is the next track. At the end of the list it starts again at the top.

**The play mode key** goes round with each press:

| Key reads | What goes on after the track |
| :--- | :--- |
| **REPEAT ALL** | the list, and from its end again from the top |
| **REPEAT ONE** | the same track again |
| **SHUFFLE** | every track once, in an order of its own, before any comes round again |

**What you see.** The hint line in the strip says **Next: Artist - Title**, and that track's row carries a
**NEXT** badge beside its deck badges (**A**, **B**, **AB**). While a mix runs, the AUTO-DJ key reads
**MIX 40 %** and counts up. When the Auto-DJ cannot go on, the hint line says why instead, and the status line
too.

```{figure} pics_user/a3tunes-auto-dj-mix.png
:name: a3tunes-auto-dj-mix-picture
:alt: The LIVE page in the middle of a mix: the AUTO-DJ key reads MIX 40 % and MIX NOW is greyed; the controls of deck A's stems 1 and 2 and of deck B's stems 3 and 4 are dimmed

A mix at 40 %, begun with **MIX NOW**. Stem by stem, deck B takes over: its drums and bass play and deck A's are held
back (dimmed), while A's other and vocals stems play on. The strip already names the track after this one.
```

**What it leaves to you.**

- **PAUSE holds it.** While a deck of the mix is paused, nothing is loaded or mixed ("Auto-DJ holds: deck A is
  paused"); it goes on when the deck plays again.
- **A track the deck refuses is skipped**, with the reason in the status line ("Auto-DJ skipped ..."). If no track
  of the list can be loaded, it switches itself off.
- **A deck with unsaved edits is waited for** ("Auto-DJ waits for deck A: unsaved edits"): save or discard them.
- **Your mutes, solos and faders are never moved.** The Auto-DJ lets a stem through or holds it back at a gate of
  its own. A held stem is **dimmed** beside its lane (its gain, mute and solo) and faint in the polar view, and the deck that waits for its
  turn is silent, in the phones too, until its stems take over.
- **Switched off in the middle of a mix**, the playing deck keeps what you hear: the stems that were held back
  become ordinary **mutes** you can see and undo. No gate stays closed.

(a3tunes-mix-now)=

#### MIX NOW: do not wait for the end

The floor wants the next track now, not in three minutes. Press **MIX NOW**, left of **AUTO-DJ**, or **M** on the
keyboard (on every page, not while you type). The Auto-DJ mixes in the track with the **NEXT** badge at the
playing deck's **next downbeat**. It is the same mix as at the end of a track.

- **The key blinks on the beat until the mix starts.** If the next track is still loading, the mix comes at the
  first downbeat after it is ready.
- **A row you click just before** is the next track, so it is the one that is mixed in.
- **A loop on the playing deck holds the mix back** until you end the loop. The hint line says "Auto-DJ mixes after
  the loop on deck A".
- **With REPEAT ONE** it mixes the same track again. To go on in the list, press **>** on the playing deck.

**MIX NOW is greyed** while the Auto-DJ is off, while a mix runs, while the playing deck is paused, when the list has
no track to play, while the other deck runs a loop, and when the next track would have to be loaded over unsaved
edits on the other deck.

**To mix to the track above or below** in the Auto-DJ's list, use **<** and **>** on the playing deck, on the 3D page
({ref}`previous and next track <a3tunes-events-prev-next>`).

#### Badges and missing files

A track that is on a deck carries that deck's badge, **A** or **B** (**AB** on both), and is drawn dimmed.
Library folders are set in **Settings**, then **LIBRARY** ({ref}`below <a3tunes-settings>`).

A track whose file or folder is gone **leaves the list at once**, also when its whole folder is absent (an
unplugged stick). It comes back with the next rescan once the files are there. A playlist keeps such an entry
in its file but does not show it.

#### Rename a playlist

1. Double-click the playlist's name (or make a **New playlist**, which opens the edit at once).
2. Type the new name; the on-screen keyboard is there for the touchscreen.
3. **Enter** or **OK** keeps it, **Esc** or **CANCEL** leaves the old name.

A name is refused when it is empty, not valid as a file name, or already used by another playlist. The
playlist's file moves with its entries.

(a3tunes-analyze-key)=

### Analyse in the library

Select tracks on the library page and press **ANALYZE**. Tunes sends each one to the separation server, one
set after the other and one run at a time, and the status line follows. A set that already holds an analysis
is skipped; **SHIFT** and ANALYZE analyses it again (as `a3tunes analyze --force`).

For each set it analysed, Tunes then finishes the job:

- **The analysis is stored** in the set: beats, downbeats, tempo and events.
- **The 3D events are made again by rules v5**, as `a3tunes events --rules v5 --replace` does. **Events you
  made by hand stay**; only shots the rules made earlier are redone. See
  {ref}`what the rules place <a3tunes-events-rules>`.
- **Hot cues are suggested on free pads only.** A pad that holds a cue is never touched, moved or renamed. The
  first cue is **INTRO**, on the beat before the first audible sound (pad A, not on a bar line); the others
  are named **PHRASE**, **BUILD**, **DROP** and **BREAK**, and land on the set's nearest bar line, never within 4 bars of a cue the set holds, suggestions keep 8 bars
  apart, and at most the free pads of A to H are used (8 at most). When pads run short, drops come first, then
  phrase starts, then breakdowns, then build-ups.
- **The musical key is found** when the set has none, from the original, and written as for example
  **8A (Am)**. A key you set is never overwritten; see {ref}`the musical key <a3tunes-library-key>`.
- **The set's metadata is filled in last.** Tunes asks MusicBrainz and Discogs and fills only the fields that
  are empty: genre, label, album, year and ISRC. Discogs styles that your tag list already has become the set's
  **MY TAGS**. A failed lookup never fails the analysis. Without a Discogs token, the run says so once, not per
  set; see {ref}`the Discogs token <a3tunes-discogs>`. `a3tunes prepare --no-enrich` skips this step.
- **Events, hot cues and the stems' levels are written into the `.a3mkv`**, so a copied set carries them;
  nothing is made beside it in the library. Where the rig keeps a **sidecar** beside the set, they go into that
  sidecar instead, as the rig's own edits do. A sidecar that is damaged, from a newer version or of another
  track is left alone and the set gets neither. A set that is open on a deck, without a sidecar, is left for
  later: run ANALYZE again once the deck has let go. Before you save edits to a set with a sidecar, fold the
  sidecar into the file ({ref}`when the rig has edited the track <a3tunes-events-sidecar>`).

ANALYZE needs the **separation server's address and token** in Settings ({ref}`SEPARATION <a3tunes-settings>`),
and the set must be a five-track file (original and four stems). A set built **without an original** is
fine: its four stems are sent like any other's.

```{note}
The analysis service is a **private service for now**. There is no public server to point Tunes at; you
need one set up for you.
```

### Put a track on a deck

Three ways, all the same result **as long as the deck does not play** ({ref}`a playing deck keeps its track
<a3tunes-load-lock>`):

1. Double-click a row, or press **Return** on it. It goes to the selected deck.
2. Highlight a row and press **LOAD** under a deck. It goes to that deck.
3. Drag a row onto a deck.

A file dropped anywhere on the window opens on the selected deck: the first WAV, AIFF, FLAC or `.a3mkv` among them.
Loading never changes the file, with one exception: a file with no stored waveform gets it written once, at
the first load ([prepare a whole library](a3tunes-library.md) does that beforehand). A plain WAV, AIFF or
FLAC opens as an **original-only** track: it plays, but 3D events, cues and edits are read-only and the
window says so. A bar over the strip offers **Separate stems...**, which needs a separation server
([Stem separation](stem-separation.md)).

(a3tunes-load-lock)=

#### Load Lock: a playing deck keeps its track

One wrong press must not cut off the track the floor hears. While a deck plays, Tunes **refuses every load onto it**:
**LOAD**, a double click, **Return**, a dragged row, a dropped file, and **<** and **>** on the 3D page. Nothing
changes, and the status line says "Deck A plays: SHIFT + LOAD loads anyway".

- **You see it before you press.** **LOAD** is grey with a small padlock while its deck plays.
- **SHIFT loads anyway.** Tap **SHIFT**, then **LOAD** (or any of the other ways); it is used up by that load. The
  keyboard's Shift, held, does the same. With SHIFT on, LOAD looks normal again.
- **A paused deck loads as always.**
- **The Auto-DJ is not held back.** It mixes and loads on by itself, as before.
- **Separated stems wait for you.** When a separation finishes while its original still plays on the selected deck,
  the new set does not replace it. The status line says it is in the library: load it yourself when it suits you.

Load Lock is **on** by default. Switch it off in **Settings**, **PLAY**, **Decks**; then a load replaces a playing
track at once.

### What a deck shows

Each deck has a header (letter, title, tempo, time and bar), its four stem lanes with the events laid over
the waveforms, and the overview underneath. A deck's keys act on that deck; the keyboard acts on the **selected**
one. A click in a deck's header or strip selects it.

```{figure} pics_user/a3tunes-stems-overview.png
:name: a3tunes-stems-overview-picture
:width: 70%
:alt: Deck A's four stem lanes with bar numbers, the flag of hot cue D and the events on stem 3, the G, W, M and S controls at their right, and under them the overview with the flags A to F, the played part dimmed, the playhead and a light frame round it

The four stems with their controls (**G** gain, **W** width, **M** mute, **S** solo), and the overview under them. The
light frame in the overview is the part the lanes show; pad **F** holds a loop, with a line at each end.
```

(a3tunes-overview)=

**Where am I in the track?** The **overview** shows the whole track across the full width, in a dark, sunken field. The
part already played is dimmed.

- **The playhead** is a light line with a dark edge, so you find it on a loud passage too.
- **The light frame** marks the part of the track that the lanes above show. Zoom the lanes (Ctrl and the mouse wheel)
  and it gets narrower or wider. Scroll them with the wheel and it moves away from the playhead: you look ahead while
  the deck plays on.
- **Hot cues and loops** have the colours of their pads.
- **A click** jumps there.

The [GRID page](a3tunes-edit.md) shows its track in the same field, with the zoomed part in an orange frame.

(a3tunes-deck-time)=

**How long is it still playing?** The large time in the header, with a minus sign, is the **time remaining**. It is
real time at the tempo you play, so it changes when you turn the tempo knob. The small time under it is the
elapsed time. A tap on the time **swaps the two**, on both decks, and the choice is remembered. Hold the pointer over
it for the track's whole length.

**The end warning** tells you when to have the next track ready:

| Time left | What you see |
| :--- | :--- |
| **30 seconds** | the remaining time turns **orange** |
| **10 seconds** | it **blinks on the beat**, and the overview gets an orange edge that blinks with it |

- On a **paused** deck the time stays orange and nothing blinks.
- While a **loop** runs there is no warning, because the end comes no nearer. End the loop, and it is back.

The large time and both warning times are set in **Settings**, **PLAY**, **Decks**; 0 switches a stage off.

```{figure} pics_user/a3tunes-keys.png
:name: a3tunes-keys-picture
:width: 70%
:alt: The four tiles of deck A: the shot keys with RISE lit and counting, the hot cue pads A to F in colour with their times over the BEAT JUMP keys, PITCH with the tempo knob, KEY, LOOP, IN and OUT, and PLAY with SYNC, MASTER, CUE, PAUSE and the locked LOAD

Deck A's keys while it plays, from the outside in: the 3D shots, the hot cue pads over **BEAT JUMP**, **PITCH** with the
loop keys, and **PLAY**. **LOAD** is grey with a padlock, because the deck plays. Deck B has the same tiles, mirrored.
```

Of the four tiles under the overview, these two hold the transport:

- **PLAY** (green), **CUE** (orange), **SYNC**, **MASTER** and **LOAD**. SYNC makes this deck
  follow the other one's tempo and phase, and needs a grid on both decks. MASTER says which deck leads.
  Pressing MASTER on the master turns it off. PLAY and CUE work as on a CDJ:
  - **PLAY** starts and pauses the deck; its key reads **PAUSE** while the deck plays. It is steady while the deck plays and blinks while it is paused.
  - **CUE**, with the deck paused, sets the cue point at the playhead: on the nearest beat with **QUANTIZE** on,
    exactly there with it off. The playhead goes to the cue point.
  - **CUE**, with the deck paused on the cue point, **held**, plays the deck for as long as you hold it (to
    listen); on release it goes back to the cue point and waits. Press **PLAY** while holding CUE and the deck
    plays on; the release then leaves it playing.
  - **CUE** while the deck plays goes back to the cue point and waits there.
  - **The CUE lamp** is steady on the cue point, blinks when the deck is paused anywhere else, and is dark while
    the deck plays; while you hold CUE it is steady. A blinking PLAY or CUE is one beat on, one beat off: on the other deck's beat while that
    deck plays, otherwise on this track's own tempo.
  - **On the keyboard**, **Space** is PLAY and **X** (hold it) is CUE, both for the selected deck.
- **PITCH**: the tempo knob between the bend keys **−** and **+**, the range key (±8, ±16, ±50 %), **KEY** (key
  lock), **LOOP** with its number of beats, **IN** and **OUT** ({ref}`loops <a3tunes-loops>`). The knob is 0 % straight up, clockwise is faster; a double click puts it back to
  0 %. A new track starts at 0 %. The BPM and the percentage stand in the header, beside the title. While SYNC
  follows, the knob and the bend keys are greyed.

(a3tunes-pitch-bend)=

#### Beatmatch by ear: the bend keys

Both tracks run at the same tempo, but the kicks do not meet. **Hold +** and the deck plays 4 % faster until you let
go; **hold −** and it plays 4 % slower. On release it plays exactly the tempo it had before, and the beat stays where
you pushed it. The knob and the BPM do not move.

1. Switch **SYNC** off and bring both decks to the same BPM with the tempo knob.
2. Hold **+** on the deck that is behind, or **−** on the one that is ahead.
3. Let go when the kicks meet. A short tap moves the beat a little, a long hold a lot.

- **On the keyboard**, hold **comma** (slower) or **full stop** (faster) for the selected deck, not while you type.
- **How much**: 2, 4 or 8 %, in **Settings**, **PLAY**, **Decks**.
- **With SYNC**, the deck that follows cannot bend: its keys are greyed. Pressing SYNC while you hold a bend key ends
  the bend. If you bend the deck that leads, the follower goes along and the beats stay together.

**SYNC is on and the beats still do not meet?** Then one track's grid is slightly off. You can correct it by ear only
with SYNC off, and only for this mix. The lasting repair is the grid itself, on the
[GRID page](a3tunes-edit.md).

#### STEMS or ORIGINAL

In each deck's header, the **S|O** switch chooses **STEMS** or **ORIGINAL**. A file with no stems
plays ORIGINAL only. A file built **without an original** is the other way round: it opens in STEMS, and
**ORIGINAL is greyed** (its tooltip says "Built from its stems: this set has no original"). That is an
ordinary set, not a fault.

**The switch has no gap while the deck plays.** The deck fades from one set to the other in **10 ms**
(441 frames) at the same position. Position, loop, cue and grid stay, and your events are not reloaded.
It costs memory: the deck holds **both sets** until the fade is over, so a long track needs more RAM for a
moment (the decoded audio is about 170 MB per stem for an 8-minute track). If **no audio device is running**,
Tunes reloads the track instead, as before. A switch waits until the last one's memory is freed, and while
you scratch.

### Hot cues and loops

- An empty pad sets a cue at the playhead. With **QUANTIZE** on it lands on the nearest beat of the
  grid; without a grid, or with QUANTIZE off, exactly where the playhead is.
- A set pad shows its time. Pressing it jumps there and plays at once, also when the deck is stopped.
  Letting go does nothing. A pad that holds a loop starts the loop instead.
- To remove a cue: tap **SHIFT**, then the pad. There is no DELETE key on LIVE.
- On the keyboard, **Alt+1** to **Alt+8** are the pads A to H of the selected deck, and **Alt+Delete** arms
  the delete for the next pad, like SHIFT. Cues show as markers above the lanes: a line with a flag in the cue's colour and the pad letter.

Cues and pad loops live in the track only after a save (**Ctrl+S**). Until then they are kept in this
session.

(a3tunes-loops)=

#### Loops: IN, OUT and LOOP

- **IN** marks a loop's start at the playhead. **OUT** ends the loop there, and it runs.
- **LOOP** ends a running loop, and starts the last one again from its start when pressed again. It is lit while a
  loop runs.
- **To keep a loop**, press an empty pad while it runs, or make one on the CUE page
  ([edit a track's pages](a3tunes-edit.md)). A loop that is on no pad is not saved.

Loops need a track with stems.

(a3tunes-beat-loop)=

#### Beat loops: 4 beats in one press

You want to hold the break for a bar, and there is no time to hit IN and OUT. The number beside **LOOP** is the length of a
**beat loop**. A tap on it steps through 1, 2, 4, 8 and 16 beats. It starts at 4, counts for both decks and is
remembered. It is lit while the running loop is that long.

```{figure} pics_user/a3tunes-beat-loop.png
:name: a3tunes-beat-loop-picture
:width: 55%
:alt: The hot cue pads with BEAT JUMP, PITCH and PLAY while SHIFT is on: the loop keys read BEATS, divided by 2 and times 2; BEATS and the 4 beside it are lit

A loop of 4 beats runs and **SHIFT** is on: **LOOP** reads **BEATS**, **IN** halves the loop and **OUT** doubles it. At the
left, under the pads, **BEAT JUMP** with its size of 16 beats.
```

Tap **SHIFT**, and the three loop keys change their words and their job for the next press:

| Key | With SHIFT | What it does |
| :--- | :--- | :--- |
| **LOOP** | **BEATS** | a loop of that many beats from the playhead, on the nearest beat with **QUANTIZE** on. The track does not jump. |
| | | **While a loop runs**, it gets that length. If it already has it, the loop ends. |
| **IN** | **÷2** | the running loop half as long, down to 1/4 beat |
| **OUT** | **×2** | the running loop twice as long |

- **The loop's start stays** where it is, and the beat runs through. If the playhead is behind the new, shorter end, it
  goes on inside the loop on the same beat.
- **A loop saved on a pad stays as it was.** Press the pad again and it has its old length.
- **Past the track's end** no loop is made or lengthened; the status line says so. BEATS needs a beat grid and is grey
  without one.
- **SYNC holds** through loops of a half and a quarter beat too. When such a loop ends, the deck that follows falls
  back into the beat.
- **On the keyboard**, for the selected deck, on every page: **L** is the beat loop, **Alt** and **-** is ÷2, **Alt** and
  **+** is ×2 (**Alt** and **=** too, and the number pad's keys). No SHIFT is needed, and holding a key acts once.

(a3tunes-beat-jump)=

#### BEAT JUMP: skip ahead or back in time

The break is too long, or you want the last 16 beats once more. The **BEAT JUMP** tile under the hot cue pads has three
keys: **◂**, the size, **▸**. An arrow moves the playhead back or forward by that many beats, as soon as you touch it, and
the beat runs through.

- **The size**: a tap on the number steps through 1, 2, 4, 8, 16 and 32 beats. It starts at 16, counts for both decks
  and is remembered. It is also in **Settings**, **PLAY**, **Decks**.
- **Always whole beats of the track's grid**, from where the playhead is. **QUANTIZE** makes no difference.
- **A paused deck stays paused.** It only moves.
- **A running loop goes along**, and the playhead keeps its place in it. A loop saved on a pad stays on the pad as it was.
- **With SYNC** the beats stay together, whichever deck you jump.
- **3D events you jump over do not start.** A shot that is running plays to its end.
- **Out of the track is refused**: if the playhead or the running loop would go before the start or past the end, nothing
  moves and the status line says why.
- **Without a track or a beat grid** the three keys are grey.
- **On the keyboard**, **Alt+Left** and **Alt+Right** jump the selected deck, on every page, not while you type. Holding
  the key jumps once.

(a3tunes-polar-view)=

## The polar view: where each stem is

Each deck on LIVE has a polar view of its own: a **dome seen from above**, with you in the middle. **F** is the front, **L**
and **R** are left and right, **B** is behind you, and there is a tick every 30 degrees. The frame round the deck and the
letter in the corner say which deck it is.

```{figure} pics_user/a3tunes-polar.png
:name: a3tunes-polar-picture
:width: 70%
:alt: The polar views of decks A and B side by side: on A a violet dot with a light ring nearer the middle and a dotted line to the edge; on B an orange dot with a light ring at the left and a long tail behind it round the back; on both a dot at the front split in two colours and a red dot with the arc of its width

On **A** the vocals, selected, rise: the dot is larger and nearer the middle, with the dotted line down to its place on
the horizon. On **B** the drums, selected, circle on ORBIT and leave a tail. On both, two stems share the place at the
front: one dot in two colours.
```

| What you see | What it means |
| :--- | :--- |
| a dot at the edge | the stem is level with your ears; nearer the middle it is higher |
| a **larger** dot | the stem is higher. A dotted line runs down to its place on the horizon. |
| a **hollow** dot | the stem is below the horizon; nearer the middle it is lower |
| an arc with two small ends | how wide the stem is |
| a **tail** | where the stem was in the last 1.4 seconds. A stem that stands still has none, and a hot cue, a loop or a beat jump cuts it. |
| **one dot split in colours** | several stems at the same place, a slice for each |
| a **faint** dot | the stem is silent: muted, left out by another stem's solo, or held back by the Auto-DJ |
| a **light ring** | the selected stem, the one the shot keys act on |

The dots follow what the deck really plays: **ORBIT** circles, **CROSS** jumps, **RISE** climbs, and a position event
moves its stem as the playhead passes it. This is the same movement the encoders get and StemDeck's stem viewer shows.

The polar view on LIVE only shows; you record a path on the 3D page ([edit events](a3tunes-events.md)). Its views, from
above, from the side and tilted, are flat diagrams without tails.

### The shot keys

The outermost tile under each deck's overview has the keys for 3D shots on its stems: **ORBIT**, **CROSS**, **RISE**,
**SCAT**, with a length and a direction. On the keyboard: **O C R S** fire the shots, **- +** change the length,
**Left Right** set the direction, **Up Down** the speed, and **1** to **4** choose the stem. SHIFT plays a
shot now instead of at the next bar. On LIVE a shot is heard. Placing shots in the file is done on 3D
([edit events](a3tunes-events.md)).

## The desk

```{figure} pics_user/a3tunes-desk.png
:name: a3tunes-desk-picture
:width: 70%
:alt: The two channels side by side: for each FILTER over the headphone key, GAIN, HI, MID and LOW, and the volume fader beside its meter; the headphone key of channel B is lit

Channel A plays with its fader at the top. Channel B comes in: its LOW is turned down, its FILTER a little to the right (high-pass),
its fader part of the way up, and its headphone key is lit.
```

Per deck, under its polar view: **GAIN**, **HI / MID / LOW**, **FILTER**, and a volume fader with its meter. Under
FILTER sits the channel's **headphone key** ({ref}`listen before you mix <a3tunes-headphone-cue>`). Each stem has its
own controls beside its lane: a gain knob (**G**), a width knob (**W**), mute (**M**) and solo (**S**). A double click on
a knob or fader puts it back: the EQ and FILTER to the middle, W to its default width, the rest to the top.
Everything starts at the top (0 dB) with the EQ flat and the filter off, so a track plays at the level it has.

**FILTER** is one knob for the channel, with the middle as off:

- **Turn it left** for a low-pass: the cutoff falls from 20 kHz down to 80 Hz.
- **Turn it right** for a high-pass: the cutoff rises from 20 Hz up to 5 kHz.
- **In the middle** (within 2 % of the travel to either side) the filter is off, and the sound passes
  untouched, bit for bit. A double click returns the knob to the middle.
- It cuts 12 dB per octave and has no resonance. Going from one side to the other passes through the dry sound.

This differs from the A³ desk and Core, where **FX** switches the filter on and **HP / LP** chooses the side.

The four stem gains and their mute keys move the way the rig's do: a stem's gain
glides the same way as the volumes on A³ Core and StemDeck, and a mute reaches exact silence within 10 ms.

### Main, Booth and Phones

At the right end of the key row sit four pots, on every page. The first three have a meter beside them:

| Pot | What it sets |
| :--- | :--- |
| **MAIN** | the mix, on the speakers and on the MASTER side of the phones |
| **BOOTH** | the booth output, on channels of its own |
| **PHONES** | the level of everything in the headphones |
| **MIX** | what the headphones carry: **CUE** (left), **MASTER** (right), or a blend of the two |

MAIN, BOOTH and PHONES use the same law and the same glide as A³ Core's volumes: the top is 0 dB, the bottom is silence,
and a double click goes back to the top. The meter beside each reads that output itself (bar: average level, line: peak, red from
-6 dBFS). **MAIN** and **BOOTH** are greyed while they have no speaker layout to play. The phones always play, also
beside the speakers. **MIX** starts at MASTER, a double click puts it back there, and its position is remembered.

(a3tunes-headphone-cue)=

### Listen before you mix: the headphone keys

You want to hear the next track in your headphones while the floor hears the one that plays. Each channel has a key
with a **headphone** on it, under **FILTER**. Lit (light grey), the channel is on the CUE side of the
phones. It is not the deck's orange **CUE** key, which sets and plays the cue point.

1. Leave the next deck's **fader down** and start the deck.
2. Press its **headphone key**.
3. Turn **MIX** towards **CUE**: you hear that deck alone. Turn it towards **MASTER** to hear it against the mix.
4. Bring the fader up when it fits, and switch the headphone key off.

- **What you hear:** the channel **before its fader**. GAIN, EQ and FILTER are heard, the fader is not, and neither is
  MAIN.
- **Both keys** may be lit: then you hear both decks.
- **No key lit: the CUE side is silent**, as on a DJ mixer. If your phones are silent, look at MIX and at these keys
  first. With MIX at MASTER the keys change nothing.
- **The speakers never change.** The keys and MIX are for the phones only; Main and Booth do not hear them.
- **On the keyboard**, **F9** is channel A and **F10** channel B, on every page.
- **The keys are off every time Tunes starts.**
- **With the Auto-DJ**, the deck that waits stays silent in the phones too, also with its key lit, until its stems
  come in.

(a3tunes-settings)=

## Settings

The **gear** key at the right end of the key row (or **Ctrl+,**) opens the Settings window. It is its own
window. On the left is a tree of pages under four headings, **LIBRARY**, **PLAY**, **OUTPUT** and **SEPARATION**; the
page you choose is on the right. The window opens on the page you used last. Every change is saved at once.
Closing the window only hides it.

| Heading | Pages | What they hold |
| :--- | :--- | :--- |
| **LIBRARY** | **Folders**, **Discogs** | the library folders (**Add folder**, **Remove**, **Rescan**); the Discogs token ({ref}`below <a3tunes-discogs>`) |
| **PLAY** | **Decks** | **Load Lock** ({ref}`on or off <a3tunes-load-lock>`); the **large time**, REMAIN or ELAPSED, and when it turns orange and blinks, in seconds before the end ({ref}`the end warning <a3tunes-deck-time>`); the size of the **pitch bend**, 2, 4 or 8 % ({ref}`the bend keys <a3tunes-pitch-bend>`); **Beat jump**, 1 to 32 beats ({ref}`BEAT JUMP <a3tunes-beat-jump>`) |
| **OUTPUT** | **Processing**, **Ambisonic**, **Speaker layouts**, **MAIN**, **BOOTH**, **PHONES** | block size, the 3D preview at start and the tooltips (**Hints**, {ref}`below <a3tunes-tooltips>`); the order and decoder weight of each output, and the Static Pan; the layouts; each zone's speaker layout, subwoofer and crossover; the headphone curve |
| **SEPARATION** | **Server**, **Server token**, **Models and cost**, **Old path (Modal)** | the stem separation server: its address, token, model set and cost estimate. See [Stem separation](stem-separation.md). |

```{figure} pics_user/a3tunes-settings-decks.png
:name: a3tunes-settings-decks-picture
:width: 70%
:alt: The Settings window: the tree of pages on the left with Decks selected, on the right Load Lock, Large time, Orange at, Blinks at, Pitch bend and Beat jump

**PLAY**, **Decks** as it comes: Load Lock on, the remaining time large, orange at 30 and blinking at 10 seconds, a
pitch bend of 4 % and a beat jump of 16 beats.
```

### OUTPUT: speakers, booth and phones

MAIN and BOOTH each decode the 3D field for a **speaker layout**. In each chapter you choose the layout
(**Default** is the one shipped with A³ Core), switch the **Subwoofer** on or off, and set the **Crossover**
(20 to 300 Hz) where the layout has a sub. **PHONES** plays the binaural pair, with a headphone curve or none.

The Booth takes the mix **before MAIN**, as on A³ Core, so MAIN does not change it. BOOTH uses the booth zone
of its layout, or MAIN's layout when it has none.

Each of MAIN, BOOTH and PHONES plays on a JACK client of its own, and **routing is PipeWire's**: Tunes
has no device or channel choice and links nothing. Connect the ports in PipeWire. A zone whose layout cannot
be read keeps what it played, or stays silent, and the Settings window says why.

**New...**, **Edit...** and **Delete...** under *Speaker layouts* make and change layouts of Tunes' own.
A³ Core's layouts are only ever a starting point: they are not changed or deleted. Without any layout on
the machine, MAIN and BOOTH are silent and the phones play.

### Ambisonic: how sharp the image is

```{figure} pics_user/a3tunes-settings-ambisonic.png
:name: a3tunes-settings-ambisonic-picture
:width: 70%
:alt: Settings, OUTPUT, Ambisonic: an order and a decoder weight for MAIN and BOOTH, an order for PHONES, the Static Pan keys SIDES, MONO and FRONT with SIDES lit, and the lines Bus, Normalisation and Channel order

MAIN at the 3rd order with the in-phase weight, BOOTH at the 2nd with max-rE; PHONES has an order and no weight.
Static Pan is SIDES. Below it the bus: 3rd order, SN3D, ACN.
```

**Settings**, **OUTPUT**, **Ambisonic** sets an **order** (1st, 2nd or 3rd) for each of MAIN, BOOTH and PHONES. The
order is how finely the 3D field is described. At the 3rd order, the default and what the layouts are made for, a
sound comes from a narrow spot. A lower order keeps it in the same direction but spreads it wider, over more
speakers, and the computer has less to do. PHONES has an order but no weight: IEM's binaural decoder has filters of its own for each order. MAIN and BOOTH also have a **decoder weight** each (basic, max-rE,
in-phase), which trades a sharp image in the middle of the room for an even one across it; the page says what the
chosen one does. The decks are rendered once, at the highest order of the outputs that are on, shown under **Bus**;
an output at a lower order uses only its part of that. A³ Core and StemDeck stay at the 3rd order.

**Static Pan**, on the same page, is what the speakers play while no 3D event moves a stem. It is one choice for MAIN
and BOOTH; the phones always play plain stereo then.

- **SIDES** (the default): left on the speakers to the left, right on those to the right, front and back alike.
- **MONO**: left and right together, the same on every speaker.
- **FRONT**: a stereo pair at the front, 60 degrees wide.

A mono sound is equally loud over the full-range speakers in all three.

At the foot of the page, three read-only lines state what the 3D bus is made of: **Bus** (the highest order in
use, with its channel count), **Normalisation** (SN3D) and **Channel order** (ACN). They are facts, not choices.

```{note}
**After an update, the speakers sound different.** Before Static Pan, what no 3D event moved always played as the
front pair, 60 degrees wide. It now plays as **SIDES** unless you choose otherwise, also on an existing install:
choose **FRONT** for the sound you had. The decoder weight has moved here from the **Processing** page. The one
weight you had chosen for both zones is kept, and MAIN and BOOTH can now differ. The phones are not affected.
```

(a3tunes-tooltips)=

### Tooltips

**Settings**, **OUTPUT**, **Processing**, **Hints**: **Show tooltips** switches the hover hints on keys and fields
on or off. It is on by default; the change applies at once, and the status line says "Tooltips are on" or
"Tooltips are off". The choice is remembered.

### Block size

**Settings**, **OUTPUT**, **Block** sets the audio block: 64, 128, 256 or 512 frames, 128 by default.
A short block is less delay and more load. 64 is marked as over budget with two decks. The choice is
applied at once, the way A³ Core sets its block on PipeWire, and the line under the box says what the
device actually runs ("In effect: 128 frames (2.9 ms)"), or why it does not.

```{admonition} Do not run it next to A³ Core
:class: warning
The block is a PipeWire setting for the whole machine, and Tunes sets it every time it starts. On a
machine where A³ Core is playing, that would move Core's block as well. Use Tunes on a laptop.
```

## Tags

Tag a track on TAGS, then filter the library by tag. See [tag your tracks and filter by tag](a3tunes-tags.md).

(a3tunes-discogs)=

## Settings: the Discogs token

**Settings**, **LIBRARY**, **DISCOGS** holds the token A³ Tunes uses to ask Discogs for a track's genre,
label, album, year and styles. It is optional: LOOK UP also asks MusicBrainz.

You need a **personal access token** from your own Discogs account (its developer settings). Then:

1. Paste it into the field. It shows dots. **Show** displays what you typed; a token that is already saved is
   never shown.
2. **Save** keeps it. The field empties.
3. **Test token** asks Discogs whether it works. It takes a few seconds and the window stays usable.
4. **Remove** deletes the saved token.

**Where it is kept.** In `~/.config/a3-tunes/discogs.token`, in a folder only you can open, in a file only
you can read (mode 0600). Tunes refuses to read it if others can. It is written through a temporary file, so
a crash cannot leave half a token. It is not in `settings.json`. LOOK UP on the STEM page and `a3tunes enrich`
read the same file. The token goes only to Discogs.

If the environment variable `DISCOGS_TOKEN` is set when Tunes starts, it wins over the saved file.

The line under the buttons says what is going on:

| Status line | Meaning |
| :--- | :--- |
| **No token** | nothing is saved and `DISCOGS_TOKEN` is not set |
| **Token saved** | a usable file exists. It has not been tested. |
| **Token from DISCOGS_TOKEN (it overrides a saved one)** | the environment variable is in use |
| **Asking Discogs ...** | a test is running (up to 20 seconds) |
| **Token works** | Discogs accepted the token |
| **Token invalid or refused: ...** | Discogs said no, or the file is empty or readable by others. The reason names the file, never the token. |
| **Token not tested: ...** | Discogs could not be reached or was busy. Try again; the token may be fine. |

A token with spaces or an empty field is not saved, and the status line says so.

## Events and the command line

The 3D editor, what the rig's edits do to a track, and how to save are on
[A³ Tunes: edit events](a3tunes-events.md). The STEM, GRID and CUE pages are on
[A³ Tunes: edit a track's pages](a3tunes-edit.md).

To prepare a whole folder from the command line (waveforms, sections, genre from Discogs, 3D events), see
[A³ Tunes: prepare a whole library](a3tunes-library.md).
