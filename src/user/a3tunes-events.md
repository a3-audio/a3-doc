(a3tunes-events)=

# A³ Tunes: edit events

You prepared a set on the laptop and want to place stem positions, widths and
paths where you can see the whole track. This page is about that, and about
what Tunes does when the rig has already edited the same track.

Tunes opens an `.a3mkv` and shows its events on the waveform strips: shots, and
the 3D positions, widths and paths. For the same edits on the deck itself, see
[StemDeck: draw a stem's path in 3D](stemdeck-3d-events.md).

## The editor

- **Stem keys.** One row of keys picks the stem you work on, exactly one lit.
  That stem is drawn in full in the sphere and its markers are outlined; the
  other stems are pale.
- **Sphere.** Touch or drag in it to set a start or, with REC armed, record a
  path while the track plays. It has the same TOP, SIDE and 3D views as the deck.
- **Keys.** **Space** plays and pauses, **R** arms REC, **Ctrl+S** saves,
  **Ctrl+Z** undoes, **Ctrl+Y** or **Ctrl+Shift+Z** redoes.

Standing, a touch sets the start; playing with REC on, a drag records a path.
That is the same rule as on the deck.

### Place a shot at the playhead

On **EDIT**, with the deck standing:

1. Click in a stem's lane. That chooses the stem and moves the playhead to where you clicked.
2. Press **ORBIT**, **CROSS**, **RISE** or **SCAT** (or **O**, **C**, **R**, **S**).

The shot is placed at the playhead, on the nearest beat when **QUANTIZE** is on, with the length set by the
length keys (**-** and **+** change it before the press). Nothing plays, and the new block is selected so
you can move or change it. You do not need REC for this.

If a shot already starts on that beat of that stem, the shot row says **SLOT TAKEN** and nothing is added:
move the playhead by a beat. While the deck **plays**, a press only plays the shot, or with REC armed
records it at the next bar, as on StemDeck.

On the blocks, **NOW** marks the event under the playhead on each stem.

### Height: BASE, DEPTH, RATE, INVERT

The height tile (6 in the row below) makes a shot move up and down while it runs. It has three pots and a key. A
shot you have selected takes the change; with nothing selected they set the defaults for the next shot you place.

- **BASE** is the height the movement is centred on, in degrees from the horizon (0 to 90).
- **DEPTH** is how far it swings up and down around that height, in degrees.
- **RATE** is how fast the swing goes, in steps of 1/4, 1/2, 1, 2 and 4 cycles per shot. SCAT keeps its random height.
- **INVERT** swings the other way round, so two stems on the same rate move against each other.

A **dimmed** pot shows the shape's own value: you have not set it. A bright pot shows a value you set.
**Double-tap a pot** to give the shape's own value back (RATE goes back to x1). The curve above the pots draws the
stem's height across the shot. **RISE** is the same thing with presets: it starts at the shot's home height and
climbs to 60 degrees at rate 1.

Files saved with height settings carry four extra fields per event. Older versions of Tunes and the decks do not
know them and **drop them the next time they save the track**, so keep to one version while you edit heights.

## The 3D workflow row

On **EDIT**, **3D**, a row of tiles sits under the stem lanes. They run left to right in the order you
work: make an event, set where it starts, how long it is, how it moves, how fast, how high, then step to the
next one. The last tile holds your hot cues. Every tile works on the **selected** event, on the stem you
chose with the stem keys. With nothing selected, the length, motion, speed and height tiles say **(NEW)** in
their names: they then set the defaults for the next shot you place, and nothing in the file changes.

Every change is one undo step (**UNDO** in the toolbar, **Ctrl+Z**). If a rig sidecar is on the track,
edits are refused until you fold it ({ref}`below <a3tunes-events-sidecar>`).

| Tile | What it is for |
| :--- | :--- |
| **1 EVENT** | choose a type, add, copy or delete an event |
| **2 START POSITION** | where the event starts |
| **3 LENGTH** | how many bars a shot lasts |
| **4 MOTION** | ORBIT, CROSS, RISE, SCAT; direction and seed |
| **5 SPEED** | how fast the motion runs |
| **6 HEIGHT** | how the stem moves up and down |
| **7 NEXT** | step through the events and listen |
| **HOTCUES** | your eight hot cues, to jump back |

### 1 EVENT

The three keys on top choose the **type** of the next event:

- **SHOT**: the stem moves in a shape.
- **POS**: the stem sits at a position.
- **WIDTH**: how wide the stem's pair opens.

- **+ NEW** adds one of that type at the playhead, on the nearest beat when **QUANTIZE** is on. A new
  position or width starts from where the stem is at that moment, so nothing jumps. The new event is
  selected. If the file refuses the new event (for example a shot already starts on that beat), the status line says why and nothing is added.
- **Double-tap POS or WIDTH** adds that type's **reset** at the playhead instead: a position reset (the
  stem goes back home) or a width reset.
- **DUPLICATE** copies the selected event and puts the copy **where the original ends**, so two copies
  run one after the other. The copy is marked as yours.
- **DELETE** removes the selected event. **SHIFT** and a tap on an event block does the same.

The foot of the tile says what is selected: "Stem 3 · bar 34.1" (bar, then beat).

### 2 START POSITION

A small sphere seen from above, with **AZIMUTH** and **ELEVATION** pots beside it.

- Press and drag in the small sphere, or turn a pot, to set where the selected event starts. A drag is one
  undo step.
- **Double-tap a pot** to put it back to 0.
- On a **position** the change moves that position. On a **shot** the start is the position at the shot's
  beat: if one sits there it is changed, if not one is made. The shot stays selected.
- If a **position reset** sits on the shot's beat, START POSITION **replaces it** with a position: a reset
  ignores azimuth and elevation, so changing it would be silent. **UNDO** brings the reset back.
- To record a path while the track plays, arm REC as before ([The editor](#the-editor)).

### 3 LENGTH

The arrows step the shot's length. The keys **1/4, 1/2, 1, 2, 4, 8** set it in bars. The foot says where it
ends ("ends bar 42.1").

### 4 MOTION

**ORBIT**, **CROSS**, **RISE**, **SCAT** pick the shape. **REVERSE** runs it the other way round. **NEW SEED**
draws a new seed for the shot's random part. The foot names what you have ("ORBIT · forward · seed 4821").

### 5 SPEED

The big pot sets how fast the shape runs, in steps from 1/4 to 4. **1/2x** and **2x** halve or double it. A
double-tap on the pot goes back to x1.

### 6 HEIGHT

BASE, DEPTH, RATE and INVERT, as described [above](#height-base-depth-rate-invert).

### 7 NEXT

The tile says where you are ("event 3 of 7") and which event **NEXT** takes ("next: Stem 2 · bar 38.1").

- **NEXT** selects the next event in the file's order, and **PREV** the one before it. With nothing selected,
  NEXT takes the first and PREV the last. At either end it stays put.
- **The playhead moves with the selection**, to the event's beat. So you can walk through a track event by
  event and look at each one.
- **LISTEN EVENT** (under the hot cue pads) loops the selected event on the selected deck and plays it. The
  key then reads **STOP LISTENING**; press it again to stop. While it listens, **NEXT** and **PREV** move the
  loop to the next event. It needs a beat grid; without one it says so. The loop always covers whole bars:
  it starts on the downbeat at or before the event and runs as many bars as it takes to hold the whole event,
  at least one. A 5-beat event plays 8 beats, so the loop lands back on the one. The event itself is not
  changed.

The listen loop **belongs to the deck it was started on**. If you select the other deck, the loop ends on the
first one, and the key no longer reads STOP LISTENING. Listening uses the deck's loop. When you stop, a loop
you had on a hot cue comes back.

### HOTCUES

Eight pads, A to H, in two columns of four. A set pad shows its name or time. Press it to jump there and
play. An empty pad sets a cue at the playhead. **SHIFT** and a pad deletes that cue. The pads are the same
cues as on LIVE. Use them to jump back to a part you are working on and listen again. Cues are saved with
**Ctrl+S**, like events.

(a3tunes-events-rules)=

## What the rules place: v3, v4 and v5

`a3tunes events` places shots for you by rules ({ref}`how to run it <a3tunes-library-events>`). You correct
them by hand here. Your own shots, positions and widths are never touched; only shots the rules made earlier
are redone. The rules name stems by their place: the second is **tops** (hats, snares, rolls), the third is
**music**, as in a set of low, tops, music and vocals.

### Rules v4: rolls

v3 is the default. **v4** is v3 plus a **roll finder**. A roll is a run of bars before a landing (a return of
the beat, a gap in the drums, the end of a build-up) in which the tops play a pulse and get **faster step by
step**: quarters, then eighths, then sixteenths. It is 2 to 16 bars long, and a track gets at most 8 bars of
roll per minute.

Each step of a roll becomes shots on the **tops** stem: a **CROSS** at x1 for quarters, a **SCAT** at x2 for
eighths and at x4 for sixteenths and finer, with the height waving more and faster from eighths on. A step
shorter than half a bar is left alone. Where v4 finds no roll, or the bars carry no attacks, it places exactly
what v3 places. It needs nothing but the stems.

### Rules v5: use the analysis

**v5** is v4 plus the result of [`a3tunes analyze`](a3tunes-library.md#analyse-beats-and-events-on-the-server)
that is stored in the file. A file **without** a stored analysis gets v4, so v5 never leaves a track bare.

The server's events become shots, each on the nearest bar line of **your** grid:

| The server heard | What v5 places |
| :--- | :--- |
| **build-up** | a **RISE** on the **music** stem, as long as the build-up, **at most 8 bars** |
| **roll** | an **ORBIT** on the **tops** stem at **speed 2**, as long as the roll, at most 4 bars |
| **drop** | on the **tops** stem, by turns: a **CROSS** of 1 bar, then a **SCAT** of 4 bars, then a CROSS again |
| **breakdown** | nothing |

- Only events with a **confidence of 0.5 or more** count.
- **Your hand shots are never touched**, and nothing is placed within 2 beats of one on the same stem.
- A v4 shot that is in the way of a v5 shot on the same stem is replaced; other shots stay.
- Nothing is placed past the end of the track or without a beat grid.
- The same track and the same analysis give the same shots every time.

### What to expect

The analysis is a first guess, not a verdict:

- **Build-ups are found weakly.** Expect misses and wrong starts.
- **Rolls are not verified** against real tracks yet.
- The thresholds were tuned on **two tracks**. A genre far from those may fool them.

Run `a3tunes events` with `--dry-run` first, open the tracks you will play, and delete what you do not like.
The shots are marked as made by the rules, so a re-run with `--replace` redoes only those.

(a3tunes-events-sidecar)=

## When the rig has edited the track

If a deck has edited the track, its changes are in a small events file beside
the `.a3mkv` (the **sidecar**; the whole story is in
[Events: where they live](events-where-they-live.md)). Tunes shows the track
**with** the sidecar's edits on top, so you see what the deck plays. The status
line says:

> rig edits (sidecar) included: ...; to save, Fold sidecar into file

A **Fold sidecar into file** button appears next to Play.

### Why saving is refused

While a sidecar exists, **Ctrl+S is refused** and the status line says why. Your
edits stay on screen, unsaved. Two files must not both claim to be the truth,
so first you fold the sidecar into the file, then you save.

### Fold sidecar into file

1. Make sure **no deck has this set open**. The deck would keep writing a new
   sidecar.
2. Press **Fold sidecar into file**. A dialog says what will happen. **Cancel**
   changes nothing.
3. **OK.** Tunes does these steps in this order:
   - writes the events you see (the rig's and yours), plus the sidecar's grid
     and cue corrections, into the `.a3mkv`;
   - reads the file back and checks it;
   - only then renames the sidecar to `<name>.a3events.json.folded-<date>-<time>`.

**Nothing is deleted.** The renamed file is your backup, and decks ignore it. If
any step fails, the `.a3mkv` is put back as it was and the sidecar stays where
it was. After a fold the note and the button go away and **Ctrl+S** saves into
the file as before.

### A sidecar Tunes does not touch

A sidecar that is **damaged**, from a **newer version**, **of another track**,
or an old shots-only events file is never changed. Tunes shows the file's own
events, the status line says why, and your edits cannot be saved. There is no
Fold button for it.

A track with no sidecar behaves as you expect: edit, Ctrl+S, done.
