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

### Height: HEIGHT, DEPTH, RATE, INVERT

The shot settings have a fourth section, **HEIGHT**, with three pots and a key. They make a shot move up and down
while it runs. A shot you have selected takes the change; with nothing selected they set the defaults for the
next shot you place.

- **HEIGHT** is the height the movement is centred on, in degrees from the horizon (0 to 90). **AUTO** leaves
  the shape's own height.
- **DEPTH** is how far it swings up and down around that height, in degrees. **AUTO** keeps the shape's own swing.
- **RATE** is how fast the swing goes, in steps of 1/4, 1/2, 1, 2 and 4 cycles per shot. SCAT keeps its random height.
- **INVERT** swings the other way round, so two stems on the same rate move against each other.

**RISE** is the same thing with presets: it starts at the shot's home height and climbs to 60 degrees at rate 1.
The readout under the pots names the one you touched last ("HEIGHT 35", "DEPTH AUTO", "RATE 2"). Turning a pot to 0
sets 0; there is no way back to AUTO except placing a new shot.

Files saved with height settings carry four extra fields per event. Older versions of Tunes and the decks do not
know them and **drop them the next time they save the track**, so keep to one version while you edit heights.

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
