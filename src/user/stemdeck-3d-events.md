(stemdeck-3d-events)=

# StemDeck: draw a stem's path in 3D

You hear a stem sit in the wrong place in the room, or you want the vocal to
swing wide on the drop. Put it where you want it, or draw the way it travels,
right on the deck. This page shows how.

```{note}
This is for **`.a3mkv` sets** (the files [A³ Tunes](a3tunes-events.md) makes).
A set of loose stem files or an NI Stems file cannot keep positions, widths
and paths; the sheet says so ([below](#stemdeck-3d-events-loose)).
```

![StemDeck's 3D event sheet: a stem's path in the sphere, the view keys, the stem keys 1 to 4, the WIDTH slider, REC, SNAP, DELETE PATH, UNDO and REDO](pics_user/stemdeck-3d-sheet-standing.png)

(stemdeck-3d-events-open)=

## Open it, close it

1. Load a set on the deck. Its events show as markers on the waveform.
2. **Tap a marker** of the stem you want. It gets an outline: it is selected.
3. **Tap the same marker again.** The 3D event sheet opens on that marker's stem.

**CLOSE**, or a third tap on the marker, shuts it again and the library comes
back. Opening and closing change nothing you hear.

The sheet covers the band (the overview, pitch, BPM, KEY, the on-screen volume
faders, the meters) and the library. The waveforms, the event strips, both
decks with PLAY and CUE, and the mixer stay where they are and keep working, so
you still see and play the track while the sheet is open. One sheet is open at a
time: opening the other deck's closes the first.

```{note}
On the one-deck screen the second tap does not open the sheet yet; it only
selects the marker again. Use the two-deck screen for now.
```

## What is on the sheet

| Key | What it does |
| :--- | :--- |
| **1 2 3 4** | pick the stem you work on. It is drawn in full in the sphere; the other three are pale |
| **TOP**, **SIDE**, **3D** | the view of the sphere: from above, from the side, or tilted |
| **START** and **PATH** | read-outs: where the stem starts (two angles) and how long its path is |
| **WIDTH** | how far the stem spreads left and right |
| **REC** | arms recording (lit red) |
| **SNAP** | puts recorded points on the beat grid. Each press moves on: OFF, 1/4, 1/8, 1/16, OFF |
| **DELETE PATH** | clears the path, keeps the start |
| **UNDO**, **REDO** | step back and forward |
| **CLOSE** | shuts the sheet |

The header says which stem and which event: `STEM 2 · POS SET · BAR 2.1`. If
the stem has no position yet at the playhead it says `NO POS SET`; your first
touch in the sphere makes one at the playhead. The beat, the event type and the
stem's shot (shape, bars) are not edited here: use the strip and the clip
settings, as before.

## Set where a stem starts

With the deck **standing**:

- **Touch the sphere.** The stem's dot goes there. START shows the angles. The
  event stays on its beat.
- **Drag WIDTH.** The stem spreads wider or narrower.

## Record a path

![The sheet while recording: REC is red, the dashed path grows, PATH says REC 8 PTS](pics_user/stemdeck-3d-sheet-rec.png)

1. Play the deck and press **REC** on the sheet (it turns red).
2. **Drag in the sphere.** The stem follows your finger in the room, and the
   dashed path grows. PATH counts the points.
3. Let go to stop. Drag the **WIDTH** slider the same way to record the width.

Rules, so nothing moves by accident while you play:

- **Playing without REC, the sphere and the slider only show.** A stray touch
  changes nothing.
- **Standing, a touch always sets the start**, REC or not.
- One drag is **one undo step**, however long it was.
- REC turns off when you close the sheet. Closing while your finger is still
  down ends the drag cleanly.

### Snap to the beat

With **SNAP** on 1/4, 1/8 or 1/16, the points you record fall on that part of
the beat grid, so the path moves in steps. Dots along the selected path show
where those beats are. The blob itself is not pulled to a dot: the grid is in
time, not in space.

## Take it back

- **UNDO** and **REDO** on the sheet, or from the keyboard: **Z** and **X** on
  deck A, **M** and **,** (comma) on deck B. These keys sit under each hand, the
  way D/L play and S/K cue do. (This binding is provisional and may change.)
- **DELETE PATH** is one step, and UNDO brings the path back.

(stemdeck-3d-events-loose)=

## When the sheet says no

| The sheet says | Why, and what to do |
| :--- | :--- |
| `POSITIONS AND WIDTHS NEED AN .A3MKV` ... | the set is loose stems or an NI Stems file. Its events file keeps shots only. REC, SNAP, DELETE PATH and the slider stay dark, and a touch edits nothing. Make an `.a3mkv` of it in A³ Tunes |
| `NO GRID` | events sit on beats, so the set needs a beat grid first |
| `NO TRACK` | load a set |

## It saves itself

One second after your last change, StemDeck writes your events into a small file
**beside** the `.a3mkv`. It never writes into the `.a3mkv` itself. You do not
press save. To get those edits back into the `.a3mkv`, see
[Events: where they live](events-where-they-live.md).
