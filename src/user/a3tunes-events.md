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
