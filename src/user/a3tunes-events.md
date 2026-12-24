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

On **3D**, with the deck standing:

1. Click in a stem's lane. That chooses the stem and moves the playhead to where you clicked.
2. Press **ORBIT**, **CROSS**, **RISE** or **SCAT** (or **O**, **C**, **R**, **S**).

The shot is placed at the playhead, on the nearest beat when **QUANTIZE** is on, with the length set by the
length keys (**-** and **+** change it before the press). Nothing plays, and the new block is selected so
you can move or change it. You do not need REC for this.

If a shot already starts on that beat of that stem, the shot row says **SLOT TAKEN** and nothing is added:
move the playhead by a beat. While the deck **plays**, a press only plays the shot, or with REC armed
records it at the next bar, as on StemDeck.

On the blocks, **NOW** marks the event under the playhead on each stem.

### Height

A shot can move up and down while it runs. The ELEVATION tile (6 in the row below) holds the keys and the RATE pot
for it. Underneath, a shot stores four fields for this: a base height, a depth, a rate and an invert flag. The
keys write them for you; the tile has no BASE or DEPTH pot any more. **RISE** (AZIMUTH **STEADY**) is the same
thing with its own climb: it starts at the shot's home height and climbs to 60 degrees while its depth is unset.

Files saved with height settings carry four extra fields per event. Older versions of Tunes and the decks do not
know them and **drop them the next time they save the track**, so keep to one version while you edit heights.

(a3tunes-events-page)=

## The 3D page

```{figure} pics_user/a3tunes-3d.png
:name: a3tunes-3d-picture
:alt: The 3D page of deck A: the deck select bar with A and B and the < and > keys, four stem lanes with events laid over them, the TOP, SIDE and 3D viewers, the HOTCUES pads, and the workflow row of eight tiles below

From top to bottom: the stem lanes (one event is selected), the three viewers with the hot cue pads, and the workflow row.
```

On **3D**, from top to bottom:

- **The deck select bar**, **A** and **B**, directly under the header. It sits there on the other edit pages too.
  On this page only, each deck's bar also has **<** and **>** keys at its right end
  ({ref}`more <a3tunes-events-prev-next>`).
- **Four stem lanes**, one per stem, across the full width.
- **Three viewers of equal width**, **TOP**, **SIDE** and **3D**, with the **HOTCUES** pads beside them. All
  three show the playhead's state of **all four stems**, each with its **width**, the selected stem's strongest
  and the others pale. A drag in **TOP** sets the azimuth, a drag in **SIDE** the elevation; **3D** only shows
  and takes no touch.
- **The workflow row**, the tiles below, under the viewers.

**On a small display** the page gives height back. At a page height of 1080 px (a 1920 x 1080 window) the
layout is as described. Below that, the tiles' keys get lower by a smooth ramp, not in one step, down to
under half their height, and the stem lanes and the hot cue pads take the height they give up. The deck select
bar keeps its full height. The words on a lowered key stay legible.

(a3tunes-events-prev-next)=

### Previous and next track

The **<** and **>** keys in a deck's select bar load the **previous** or the **next** track of the **whole
library** onto that deck, in the order of the files' paths, as a double click on the track's row does. The
order does not follow the library list's search, filter or sort. There is no wrap-around: **<** is greyed on the
first track and **>** on the last. A deck that is empty, or holds a track from outside the library, takes the
first track with **>** and the last with **<**. They are on the 3D page only. Hold the pointer over a key for its
tooltip.

A deck that **plays** keeps its track: tap **SHIFT** first to load over it ({ref}`Load Lock <a3tunes-load-lock>`).

**While the Auto-DJ runs, the playing deck's keys mix instead of loading.** **>** mixes to the track below the one
that plays, **<** to the one above it, at the next downbeat, as {ref}`MIX NOW <a3tunes-mix-now>` does. Nothing is loaded
over the playing deck.

- They follow the **Auto-DJ's list**: the library list as it is shown, with your search and sort, or the shuffled order
  with **SHUFFLE**. The list goes round: after the last track comes the first.
- If you loaded a track onto the waiting deck yourself, **>** mixes to that one.
- With **REPEAT ONE**, **>** goes on to the next track of the list and repeats that one.
- They are greyed on both decks while a mix runs, and wherever MIX NOW would be greyed.
- On the **waiting** deck they load from the whole library, as described above. That track is then the next one.

(a3tunes-events-row)=

## The 3D workflow row

The tiles run left to right in the order you work: make an event, set where it starts and how long it is, how it
moves around you, how it moves up and down, how wide it sounds, then step to the next one. The badge numbers skip
5, because that tile is gone. Every tile works on the **selected** event, on the stem you chose with the stem keys.
With nothing selected, the length, azimuth and elevation tiles say **(NEW)** in their names: they then set the
defaults for the next shot you place, and nothing in the file changes.

Every change is one undo step (**UNDO** on tile 1, **Ctrl+Z**). If a rig sidecar is on the track, edits are
refused until you fold it ({ref}`below <a3tunes-events-sidecar>`).

| Tile | What it is for |
| :--- | :--- |
| **1 EVENT** | add, mark good, copy, delete, move and undo |
| **2 START POSITION** | where the event starts |
| **3 LENGTH** | how many bars a shot lasts |
| **4 AZIMUTH** | the path around you: circle, cross, scatter, steady |
| **6 ELEVATION** | how the stem moves up and down |
| **7 WIDTH** | how wide the stem sounds during the shot |
| **8 NEXT** | step through the events and listen |
| **HOTCUES** | your eight hot cues, to jump back |

### 1 EVENT

The tile's title names the selected event: stem, kind and bar, for example "Stem 2 · Shot · bar 1.3". With
nothing selected it says "No event selected". There is no row to pick an event type: every event can hold all
the parameters, and the other tiles set them.

- **+ NEW** adds a shot at the playhead, on the nearest beat when **QUANTIZE** is on. The new event is
  selected. If the file refuses it (for example a shot already starts on that beat), the status line says why
  and nothing is added.
- **GOOD** marks the selected event with a **thumbs-up**, and takes it off again when pressed a second time.
  **T** does the same on the 3D page (not while you type in a text field). A marked block gets a **green bar**
  along its top edge, and the key is lit. One undo step. Use it on the shots the rules made and you like: a
  marked shot is **kept like one you placed yourself** when the rules are run again with `--replace`
  ({ref}`what the rules place <a3tunes-events-rules>`). There is no thumbs-down: an event without the mark is
  simply not rated. To see how many of the rules' shots you marked, run `a3tunes events-stats`
  ({ref}`count the thumbs-ups <a3tunes-library-events-stats>`). The mark lives in the `.a3mkv` and in the
  rig's sidecar; a set's loose stem files ({doc}`stem events file </ressources/stem-events>`) cannot carry it.
- **DUPLICATE** copies the selected event and puts the copy **where the original ends**. A width the shot
  has of its own is copied with it.
- **INVERTED** (next to DUPLICATE, for a shot only) puts a copy where the original ends that **runs it
  back**: the stem goes on from where the original ended and comes back to where it began, with no jump at the
  seam. The copy gets a start position holding the original's last pose, and where the copy ends the stem
  returns to what held there before. Copy, positions and width are **one undo step**. It is refused, and
  nothing changes, when another shot already starts where the original ends. What it does depends on the shape:
  - **CIRCLE** runs the same circle the other way round, exactly the original mirrored in time.
  - **STEADY** (a RISE with depth 0) and the **height waves** come back from the height where the original
    ended to the height where it began. A wave that comes back by itself (whole cycles) is kept; one that ends
    off its start (rate 1/2 or 1/4) is given that end as its base and the way back as its depth.
  - **RISE** climbs back the same way. If it ended mid-climb (rate 1/2 or 1/4), its width jumps at the seam,
    because the engine has no way to start a shot already narrowed.
  - **CROSS** runs its jumps backwards, and **SCATTER** repeats its random hits (it cannot run them back).
    Both are jumps by design, so they cannot join smoothly; the copy starts at the original's end and its last
    beat lands where the original began.
- **DELETE** removes the selected event. **SHIFT** and a tap on an event block does the same.
- **◀ BAR** and **BAR ▶**, **◀ BEAT** and **BEAT ▶** move the selected event by a bar or by a beat, or drag the block ({ref}`below <a3tunes-events-drag>`). A
  shot takes its **start position** (the stem's position event on the shot's beat) and its width along, in the
  same undo step. If a position already sits on the target beat, it stays, the start stays behind, and the
  status line says so. DUPLICATE and DELETE leave the start where it is: a position holds until the next one,
  so it is not the shot's alone.
- **UNDO** and **REDO**.

### 2 START POSITION

A small sphere seen from above, with **AZIMUTH** and **ELEVATION** pots beside it.

- Press and drag in the small sphere, or turn a pot, to set where the selected event starts. A drag is one
  undo step.
- **Double-tap a pot** to put it back to 0.
- On a **position** the change moves that position. On a **shot** the start is the position at the shot's
  beat: if one sits there it is changed, if not one is made. The shot stays selected.
- If a **position reset** sits on the shot's beat, START POSITION **replaces it** with a position: a reset
  ignores azimuth and elevation, so changing it would be silent. **UNDO** brings the reset back.
- An elevation **below the horizon** is kept in a shot, including with a height setting: the height wave goes
  no lower than the start. On a **horizontal speaker layout** a position and the same one mirrored below the
  horizon (+30 and -30 degrees) sound the same: you need a speaker below the listener to hear the difference.

### 3 LENGTH

One pot with six detents: **1/4, 1/2, 1, 2, 4 and 8 bars**. A **double-tap** sets 4 bars. Dragging the
block's right end does the same ({ref}`below <a3tunes-events-drag>`). The foot says where
the shot ends ("ends bar 42.1"). A length in a file that lies between two detents shows at the nearer one.

### 4 AZIMUTH

How the stem moves around you. Keys: **CIRCLE ↻**, **CIRCLE ↺**, **CROSS**, **SCATTER**, **STEADY**, a **SPEED**
pot and **NEW SEED**.

- **CIRCLE ↻** and **CIRCLE ↺** circle the stem in opposite directions. SPEED sets the time of one lap.
- **CROSS** jumps the stem on the beat: it starts at a point that is at least 60 degrees from the stem's home
  (the seed picks it), then hops to the opposite side, then to the left and to the right of it.
- **SCATTER** hops to random places on the beat, each at its own random height.
- **STEADY** keeps the start position's azimuth. SPEED is greyed out under it.
- **SPEED** steps through the {ref}`note values <a3tunes-events-notevalues>`. For a circle it is the time of one
  lap, for **CROSS** and **SCATTER** the interval between two hops. A **double-tap** unsets it.
- **NEW SEED** draws a new seed for the random part, another pattern of the same kind. It works on a shot
  that exists; a new shot's seed is drawn when it is added.

The foot names what the shot has ("CIRCLE ↻ · seed 4821").

(a3tunes-events-notevalues)=

#### Speeds in note values

SPEED and RATE are relative to the **bar**, in note values, not to the length of the shot. A long shot
therefore does not move slower than a short one. The set has 19 values, from short to long:

1/32T, 1/32, 1/16T, 1/32., 1/16, 1/8T, 1/16., 1/8, 1/4T, 1/8., 1/4, 1/2T, 1/4., 1/2, 1/2., 1 bar, 2 bars,
4 bars, 8 bars.

**T** is a triplet (2/3 of the length), a **dot** a dotted value (3/2 of the length); 4/4 is assumed. The pots
step through the set and show the value as "1/4", "1/8T", "1/2." or "2 bars". A value that is not set shows
**AUTO** on the deck pads: the shape then plays its own default.

| Shape | AUTO is |
| :--- | :--- |
| **CIRCLE** (ORBIT) | one lap per bar |
| **CROSS** and **SCATTER** | one hop per beat |
| the height wave | one wave across the whole shot |

### 6 ELEVATION

How the stem moves up and down while the shot runs. Keys: **LIFT**, **SWELL**, **HIGH**, **DIVE**, **STEADY**
and a **RATE** pot.

- **LIFT** lifts 30 degrees above the start and back.
- **SWELL** swells 60 degrees above the start and back.
- **HIGH** stays up at 60 degrees.
- **DIVE** goes from 60 degrees down to the floor and back up.
- **STEADY** holds the start's height.
- **RATE** steps through the same {ref}`note values <a3tunes-events-notevalues>` and is the time of one height
  wave. A **double-tap** unsets it: the height is then one wave across the whole shot, the RATE pot's **SHOT**.

Under **SCATTER**, **HIGH** and **STEADY** are greyed out: SCATTER starts every hop at its own random height, so
they would change nothing. With AZIMUTH **STEADY** (RISE), the same values shape its climb. See
[Height](#height).

### 7 WIDTH

One pot, 0 to 360 degrees, for the width of the selected shot's stem **during the shot**.

- Turning the pot writes a **width event at the shot's start** and a **width reset where the shot ends**.
  **A width set in a shot ends with the shot**: after it, the lane's live width counts again. The same holds for
  a width event inside a shot whose reset is missing (an older file): it lasts to the shot's end, unless the
  stem's next width event comes first. A width set outside every shot still holds until a reset. The pair
  follows the shot when you move it, change its length, duplicate it or delete it.
- A **double-tap** (**LANE**) takes both events out again: the shot then has no width of its own and the
  lane's width holds.
- A shot with no width of its own shows its **lane's live width**, marked "LANE", and the foot says "lane W,
  not saved".
- The **W pot on each stem lane** sets only that live width. It records nothing and is **not saved** with
  the file. Use the WIDTH tile for a width that belongs to a shot.

### 8 NEXT

The tile says where you are ("event 3 of 7") and which event **NEXT** takes ("next: Stem 2 · bar 38.1"). **NEXT**
and **PREV** are two keys of the same size.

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

(a3tunes-events-drag)=

## Drag a block on the lanes

You can also change an event on the lane itself, on **3D**. Press a block and drag:

- **Its left end** changes where the shot starts. The end stays where it is, so the shot gets longer or
  shorter at the front.
- **Its right end** changes how long the shot is. The start stays. The length steps through the LENGTH tile's
  values, 1/4 to 8 bars; nothing in between.
- **Its body** moves the whole block, in whole beats, as the BEAT keys do. Hold **Alt** to move it freely, not
  on the beat.

The selected shot shows a grip at each end, so you see where to take hold. A position or a width has no
length of its own (it holds until the next one), so it only moves.

A drag is **one undo step**. The shot's start position and its width pair come along, as with the MOVE keys. If
another event of the same kind already sits on the beat you drop on, nothing changes and the status line says
why. **Escape** during a drag drops it. A shot the rules made counts as yours once you have dragged it, so a
rules re-run leaves it alone. The PLAY strips have no grips: they only show.

(a3tunes-events-rules)=

## What the rules place: v3, v4 and v5

`a3tunes events` places shots for you by rules ({ref}`how to run it <a3tunes-library-events>`). You correct
them by hand here. Your own shots, positions and widths are never touched, and neither is a shot you marked
with the thumbs-up (**GOOD**); only the shots and positions the rules made earlier are redone. The rules name stems by their place: the second is **tops** (hats, snares, rolls), the third is
**music**, as in a set of low, tops, music and vocals.

Whatever the rules place, two things hold. **No shot lands on a silent stem**: a shot is judged over its whole
length, and a stem that is silent for most of it gets none. **The second stem (hats and percussion) never gets
a RISE and holds still in a steady groove**; how it moves is under {ref}`how the stems move
<a3tunes-events-moves>`.

### Rules v4: rolls

v3 is the default. **v4** is v3 plus a **roll finder**. A roll is a run of bars before a landing (a return of
the beat, a gap in the drums, the end of a build-up) in which the tops play a pulse and get **faster step by
step**: quarters, then eighths, then sixteenths. It is 2 to 16 bars long, and a track gets at most 8 bars of
roll per minute.

Each step of a roll becomes shots on the **tops** stem: a **CROSS** with a hop on every quarter for quarters, a
**SCAT** with a hop on every eighth for eighths and on every sixteenth for sixteenths and finer, with the height waving more and faster from eighths on. A step
shorter than half a bar is left alone. Where v4 finds no roll, or the bars carry no attacks, it places exactly
what v3 places. It needs nothing but the stems.

### Rules v5: use the analysis

**v5** is v4 plus the result of [`a3tunes analyze`](a3tunes-library.md#analyse-beats-and-events-on-the-server)
that is stored in the file. A file **without** a stored analysis gets v4, so v5 never leaves a track bare.

The server's events become shots, each on the nearest bar line of **your** grid:

| The server heard | What v5 places |
| :--- | :--- |
| **build-up** | a **RISE** on the **music** stem, as long as the build-up, **at most 8 bars**; it climbs **80 degrees** |
| **roll** | on the **tops** stem, a **SCAT** hopping in **eighths**, as long as the roll (1 to 4 bars); it **lifts 30 degrees** up to the roll's end and falls back at the landing. Where the bars carry attacks, the roll becomes a chain as in v4: CROSS on quarters, then SCAT on eighths, sixteenths and finer |
| **drop** | on the **music** stem, a **one-bar entry**: a **CROSS** at one drop, a **SCAT** at the next, by turns, hopping at the note value the music plays in that bar; the CROSS **swells**. **Never on the drums**: the kick stays put |
| **breakdown** | the **bass** (stem 0) **sinks** gently from 15 degrees to the horizon and back; drums, music and vocals stay |

v5 also moves the **height** with the music, anywhere between the horizon and the zenith:

- **Drop:** the entry's CROSS swells, one wave per 4-bar phrase. A shot shorter than a phrase gets one whole,
  shallower wave (1 bar: 15 degrees).
- **Roll:** the tops lift 30 degrees over the roll and fall back at the landing.
- **Build-up:** the RISE climbs 80 degrees.
- **Breakdown:** the bass starts 15 degrees raised and steps back to the horizon at the end. The width
  narrows a little during the sink.
- Between events nothing moves.
- **Brightness:** where the analysis carries the server's per-beat curves, the **height follows the music's
  brightness**; see {ref}`how the stems move <a3tunes-events-moves>`.

(a3tunes-events-moves)=

### How the stems move

Rules v5 treat each stem by what it does in the music:

- **Vocals are placed, not moved.** Each sung line gets a **place**: the voice is brought into 3D at one
  position and held there. The place starts at the word's **first attack**, and may start **one beat early**
  when that beat is quiet, so the voice is already there when it starts. A short vocal **chop** gets a place of
  its own, **at least 90 degrees** from the one before. A voice never gets a CROSS, SCAT, ORBIT or RISE.
- **The tops (hats and percussion) move only on a genuine roll**: a run of bars that gets denser, rises into
  its landing and does not fall away in the high band. A steady groove, a single dropped hit or a fast hat
  pattern moves nothing. Two more things happen on the tops: in a breakdown where they play single hits,
  they get a place every couple of bars (now and then one lap and back), and where a voice enters after a
  pause, they circle **once in the bar before it and end where the voice's place starts**, a rare lead-in.
- **Sustained passages of the music stem (pads) are panned in one piece.** Where the stem is audible and plays
  slower than eighths, it gets **slow ORBITs** from its first audible beat to its last, with the height
  waving up and back. Each piece **starts where the last one ended**, so nothing jumps inside held sound. A
  short accent inside a pad does not break it. Where the music plays eighths or denser, hops (CROSS, SCAT) may go.
- **The height follows the brightness.** Where the analysis carries the server's per-beat curves, a stem sits
  **low where it is dark and high where it is bright**, measured against its own range over the track and
  averaged over **16 beats (four bars)**, so it never jumps.
  - A sustained passage of the music stem **climbs and sinks with its brightness**, piece by piece, each piece
    starting at the height where the last ended. The old fixed height wave stays only as a small ripple.
  - When the brightness **climbs before a drop** (a build-up: at least half an octave over at least four bars)
    the height is lifted further, **up to 75 degrees**, and never sinks before the drop. The drop's entry brings
    it back to the drop's own brightness.
  - Each vocal place and each place of the tops sits **as high as its stem is bright there**, give or take
    10 degrees.
  - A track whose analysis has no curves keeps the earlier heights exactly.
- **A move's speed is the music's.** A hop or a wave runs at the note value the stem's attacks play, not at a
  fixed speed.
- **No stem moves the same way more than three times in a row**, and a new shot starts away from the stem's home
  and from the position before it.
- **Chained shots keep the 3D on across their seam.** Two shots that follow one another on a stem do not fall
  back to the bed in between. This plays once the StemDeck release that carries it is installed.
- **A hand-made event is never touched by the rules**, and a place never overlaps one.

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
   - only then moves the sidecar out of the library, into the cache folder `~/.cache/a3/folded/`
     ({ref}`the cache <a3tunes-cli-cache>`), named `<key>-<name>.a3events.json.folded-<date>-<time>`.

**Nothing is deleted.** The moved file is your safety copy, and decks ignore it. If
any step fails, the `.a3mkv` is put back as it was and the sidecar stays where
it was. After a fold the note and the button go away and **Ctrl+S** saves into
the file as before.

### A sidecar Tunes does not touch

A sidecar that is **damaged**, from a **newer version**, **of another track**,
or an old shots-only events file is never changed. Tunes shows the file's own
events, the status line says why, and your edits cannot be saved. There is no
Fold button for it.

A track with no sidecar behaves as you expect: edit, Ctrl+S, done. ANALYZE and `a3tunes events` write into the
file too, so the sidecar exists only where the rig has edited the track. To fold a whole library at once, use
`a3tunes fold` ({ref}`on the command line <a3tunes-cli-sidecar>`).
