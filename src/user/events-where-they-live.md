(events-where-they-live)=

# Events: where they live

You edit a stem's path on the deck during soundcheck, and later open the track
on the laptop. Where are your edits? Short answer: **beside the file, until you
fold them in.**

## Two places, two writers

| Where | Who writes it |
| :--- | :--- |
| in the **`.a3mkv`** file | [A³ Tunes](a3tunes-events.md), on the laptop |
| in the **sidecar**, a small file beside it named `<name>.a3events.json` | [StemDeck](stemdeck-3d-events.md), on the rig |

StemDeck **never writes into the `.a3mkv`**. It saves every edit into the
sidecar, one second after your last change. The deck then plays the file with the
sidecar on top, and so does Tunes when it opens the track.

## What to do

- **Edit on the deck, nothing more?** Nothing. The sidecar travels with the
  library: keep it in the same folder as the `.a3mkv` when you copy or mirror a
  set.
- **Want the edits in the file?** Open the track in Tunes and use
  **Fold sidecar into file** ({ref}`how <a3tunes-events-sidecar>`).
  Do it while **no deck has the set open**.
- **Edit in Tunes, no sidecar?** Ctrl+S writes into the file, and the deck shows
  it.
- **Edit in Tunes while a sidecar exists?** Saving is refused until you fold, so
  the two never disagree.

Tunes' own work (ANALYZE, `a3tunes events`) goes into the `.a3mkv`, not into a sidecar. A sidecar exists only
where a deck has edited the track.

Do not delete the sidecar by hand to "reset" a track: it holds the rig's
edits. A fold moves it into the cache folder `~/.cache/a3/folded/` instead (nothing is deleted), and that file
is yours to keep or remove. For a whole library: `a3tunes fold <folder>`
({ref}`the command <a3tunes-cli-sidecar>`).
