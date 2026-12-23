# Release notes

One version is one tag, set on every repository at once: the devices are built and played
together, so they are released together. Each section lists what changed, grouped by device,
newest version first. Each group names the repository the changes live in. To put a version
on a machine, use {doc}`install <../configuration/install>` (`install --update VERSION`).

For how the system got here, the reasoning and the wrong turns included, see
[History](history.md).

## v03.7 (draft, not released)

A³ Tunes sends a track to the separation service **once**: the set is playable as soon as the grid is in, and the
stems follow. It finds the musical key by itself, lets you mark events with a thumbs-up, and lets you change a
shot by dragging its block on the 3D lanes. The 3D event rules got two more rounds of listening: vocals are
placed, drops enter on the music, pads are panned in one piece.

Tunes now keeps **nothing but music in your library folders**: the 3D events, hot cues and levels it makes go into
the `.a3mkv` itself. It plays the library on its own with an **Auto-DJ**, makes a set from four finished stems
(**NEW a3mkv**), and its Ambisonic settings page sets the sharpness and the speakers' static image per output.
**Read this before you update:** Tunes' speakers sound different by default (Static Pan), and the stem knobs on
the rig glide and mute differently ({ref}`details <release-v03-7-feel>`). In Tunes a **playing deck now refuses a new
track** unless you press SHIFT (Load Lock), **SHIFT gives LOOP, IN and OUT a second job** (beat loops), and the **CUE side of the headphones is silent** until you light a
channel's headphone key.

### A3 Tunes (`a3-tunes`)

- **One upload.** A track goes to the separation service once, as the stereo original. The service returns the
  beat grid and hot cues first, and the set is in the library at once, playable, with **stems missing** until
  the stems arrive and are added to the same file (with the 3D events made from them). If the stems step
  fails, the set stays playable; `a3tunes prepare` with the same track and `--out` (or dropping the track
  again) adds them, and exits with 4 meanwhile. A save of a set whose stems are being added is refused for that
  moment. `--separator-tool` still separates with the `stemseparator` program on your Modal account. See
  {doc}`Tunes: prepare a whole library </user/a3tunes-library>`.
- **The musical key is found automatically.** From the original, with libKeyFinder, when the set has none,
  shown as for example **8A (Am)**. A key you set is never overwritten, a failure never stops the chain, and
  `a3tunes prepare --no-key` switches it off. See {ref}`the musical key <a3tunes-library-key>`.
- **Thumbs-up on events.** **GOOD** in tile 1 EVENT (`+ NEW | GOOD | DELETE`), or **T** on the 3D page, marks
  the selected event: its block gets a green bar, one undo step. A marked shot is kept like a hand shot when the
  rules are run again with `--replace`. `a3tunes events-stats <file-or-dir>...` counts the shots by origin,
  shape and stem and how many carry the mark.
- **Drag handles on the 3D EDIT lanes.** Drag a shot's left end to change its start, its right end to change its
  length (in the LENGTH values, 1/4 to 8 bars), its body to move it in whole beats (**Alt**: freely). The
  selected shot shows two grips; positions and widths only move. One undo step, with the start position and
  width pair along; a refusal says why in the status line; **Escape** drops a drag. A rules-made shot you
  drag counts as yours. See {ref}`drag a block <a3tunes-events-drag>`.
- **The page on the rules is corrected and extended** ({ref}`what the rules place <a3tunes-events-rules>`): a
  roll is a SCAT in eighths with a 30 degree lift, a drop enters on the music stem, and only the bass sinks in a
  breakdown.
- **Events, hot cues and levels go into the `.a3mkv`.** ANALYZE and `a3tunes events` write the 3D events, the hot
  cues and the stems' levels into the file, so a copied set carries them. Tunes makes **no sidecar, no `.json`
  file and no lock file in the library**: locks, the levels of loose stem sets and what a fold took in live in the
  cache folder `~/.cache/a3` (or `$XDG_CACHE_HOME/a3`, or `$A3_CACHE_DIR`). Where the rig keeps a sidecar beside a
  set, Tunes still writes into that sidecar. A set open on a deck without one is skipped ("open on a deck, left
  for later"): run it again once the deck has let go. Loose stem sets get events only where the rig already keeps
  an events file beside them. Files an older version left in a library (`*.a3mkv.lock`, `*.a3analysis.json`,
  `*.folded-*`) are no longer used and can be deleted by hand. See {ref}`the cache <a3tunes-cli-cache>`.
- **`a3tunes fold <file-or-dir>... [--dry-run]`** folds the rig's sidecar of every set into its file, as the
  **Fold sidecar into file** button does; a levels file an earlier version left beside a set (`<set>.a3analysis.json`)
  goes in too. What it took in is set aside in the cache folder's `folded/`: nothing is deleted. See
  {ref}`the sidecar and the fold <a3tunes-cli-sidecar>`.
- **NEW a3mkv** on the STEM page makes a set from four finished stems: you name the stems, add an original if you
  have one, and fill in any of the tags. See {ref}`NEW a3mkv <a3tunes-edit>`.
- **Previous and next track on the 3D page.** The deck select bar has **<** and **>** for each deck: they load the
  previous or the next track of the whole library, in path order, without wrapping. See
  {ref}`previous and next <a3tunes-events-prev-next>`.
- **Tooltips can be switched off** in Settings, OUTPUT, Processing, **Hints**.
- **The Ambisonic page.** Settings, OUTPUT, **Ambisonic** sets the order (1st to 3rd) of MAIN, BOOTH and PHONES, the
  **decoder weight** of MAIN and BOOTH (it moved here from Processing; the one you had chosen is kept for both), and
  **Static Pan**: what the speakers play where no 3D event moves a stem. **Your speakers sound different after the
  update:** Static Pan starts as **SIDES** (left on the speakers to the left, right on those to the right), also on
  an existing install. Before, that sound was the front pair, 60 degrees wide: choose **FRONT** to get it back. The
  phones are not affected. See {ref}`Ambisonic <a3tunes-settings>`.
- **MAIN, BOOTH, PHONES and the stem faders use the Core's volume law and glide** (PurestGain), so a fader sweep on
  the laptop feels as it does on the rig. The knobs are drawn as StemDeck's knob.
- **The library's selection stays on its file** when the list changes under it (a search, a sort, a rescan).
- **The Auto-DJ.** **AUTO-DJ** in the library's strip plays the list as it is shown: it follows your search, sort
  and playlist live, goes on from the track that plays, plays a row you pick next, and starts again at the top.
  **REPEAT ALL**, **REPEAT ONE** and **SHUFFLE** are the play modes. The hint line names the next track and its row
  carries a **NEXT** badge. PAUSE holds it; a track a deck refuses is skipped; a deck with unsaved edits is
  waited for. It never moves your mutes, solos or faders: the stems it holds back are dimmed, and switched off in
  the middle of a mix they stay as mutes. See {ref}`AUTO-DJ <a3tunes-auto-dj>`.
- **MIX NOW.** The key left of **AUTO-DJ**, or **M**, mixes the track with the NEXT badge in at the next downbeat instead
  of at the end of the playing one. It blinks until the mix starts and waits for a loop to end. With REPEAT ONE it
  mixes the same track again. See {ref}`MIX NOW <a3tunes-mix-now>`.
- **< and > mix while the Auto-DJ runs.** On the playing deck they mix to the track above or below in the Auto-DJ's
  list, round its ends and in the shuffled order with SHUFFLE. On the waiting deck they load as before. See
  {ref}`previous and next <a3tunes-events-prev-next>`.
- **Load Lock: a playing deck keeps its track.** It is **on by default and changes what LOAD, a double click, Return and
  a drop do**: on a playing deck they are refused, and the status line says so. LOAD is grey with a padlock meanwhile.
  **SHIFT** loads anyway. The Auto-DJ is not held back. A separation that finishes while its original plays
  stays in the library: load the set yourself. Switch it off in Settings, PLAY, **Decks**. See
  {ref}`Load Lock <a3tunes-load-lock>`.
- **Remaining time and end warning.** A deck shows the time remaining large and the elapsed time small; a tap swaps
  them. At 30 seconds the remaining time turns orange, at 10 it blinks on the beat with an orange edge on the
  overview. Both times are set on the new settings page **Decks**. See {ref}`what a deck shows <a3tunes-deck-time>`.
- **A headphone key per channel**, under FILTER, and **F9** and **F10** for A and B: the channel is in the phones
  before its fader, on the CUE side of **MIX**. The keys are off at every start. **This changes your phones if MIX stands
  below MASTER:** the CUE side used to carry both decks, now it carries only the channels with a lit key, and is silent
  with none. With MIX at MASTER nothing changes. See {ref}`the headphone keys <a3tunes-headphone-cue>`.
- **Pitch bend.** Hold **−** or **+** beside the tempo knob, or comma or full stop on the keyboard, and the deck plays
  4 % slower or faster until you let go; 2 or 8 % in Settings, PLAY, **Decks**. A deck that follows by SYNC cannot
  bend; a bend of the leading deck takes it along. See {ref}`the bend keys <a3tunes-pitch-bend>`.
- **BEAT JUMP.** **◂** and **▸** under the hot cue pads, or **Alt+Left** and **Alt+Right**, move the playhead by 1 to 32
  whole beats (16 at first); a tap on the number changes the size, as does Settings, PLAY, **Decks**. A running loop goes
  along, SYNC holds, and 3D events you jump over do not start. A jump out of the track is refused. See
  {ref}`BEAT JUMP <a3tunes-beat-jump>`.
- **Beat loops, half and double.** The number beside **LOOP** is a loop length, 1 to 16 beats (4 at first). With **SHIFT**
  lit, LOOP becomes **BEATS** (a loop of that many beats from the playhead), IN becomes **÷2** and OUT **×2**, down to
  1/4 beat. On the keyboard: **L**, **Alt** and **-**, **Alt** and **+**. **Without SHIFT the three keys work as before**,
  and a loop on a pad stays as it was saved. See {ref}`beat loops <a3tunes-beat-loop>`.
- **Fixed: SYNC and very short loops.** SYNC kept jumping against a loop of a half or a quarter beat. Now it holds
  through it.
- **The polar views on LIVE are domes.** Each deck's stems are seen from above: larger dots are higher, hollow ones below
  the horizon, a tail shows the last 1.4 seconds of a movement, silent stems are faint, and stems at the same place
  share one split dot. The ring in the deck's colour is gone; the frame and the letter name the deck. The 3D page keeps
  its flat views. See {ref}`the polar view <a3tunes-polar-view>`.
- **The overview shows where the lanes are.** The whole track lies in a dark, sunken field, a light frame marks the part
  the lanes show, and the playhead has a dark edge. The GRID page's whole-track view looks the same. See
  {ref}`the overview <a3tunes-overview>`.
- **CUE and PLAY work as on a CDJ.** **PLAY** (green) starts and pauses; **CUE** (orange) sets the cue point while
  paused, and held on the cue point it previews: the deck plays while you hold it and returns on release (PLAY
  while holding plays on). On a playing deck CUE goes back to the cue point and waits. The lamps follow: PLAY is
  steady while it plays and blinks while paused, CUE is steady on the cue point, blinks when paused elsewhere and
  is dark while playing; blinking is one beat on, one beat off, on the other deck's beat while it plays. On the
  keyboard **Space** is PLAY and **X** (held) is CUE. **Fixed:** with **QUANTIZE** off, CUE no longer snaps to the
  beat. See {ref}`transport keys <a3tunes>`.
- **One FILTER knob per channel replaces FX and HP / LP** on Tunes' desk: left is a low-pass (20 kHz down to
  80 Hz), right a high-pass (20 Hz up to 5 kHz), the middle is off and leaves the sound untouched. A double click
  returns it to the middle. The A³ desk and Core keep their FX and HP / LP keys.
- **A new look.** What you press or turn is raised, what you read lies in a dark, sunken field, and LIVE stands on one
  grid of tiles. **QUANTIZE**, **SHIFT**, a stem's **S** and a chosen tag light up neutral instead of orange or green.

### a3-analysis (`a3-analysis`)

- **Vocals are placed.** A sung line gets a place (position and STEADY) at the word's first attack, up to one beat
  early where that beat is quiet; each vocal chop gets a place of its own, at least 90 degrees from the one
  before. A voice never gets a CROSS, SCAT, ORBIT or RISE.
- **Every drop enters on the music stem** with a one-bar movement at the note value the music plays, never on
  the drums.
- **The tops move only on genuine rolls**, with single-hit places in breakdowns and a rare lead-in ORBIT that
  ends where the next voice starts.
- **Sustained passages of the music stem are panned in one piece** as slow ORBITs with a height wave, each piece
  starting where the last one ended.
- **Shots chained on one stem keep the 3D on across their seam.** It plays once the StemDeck release that
  carries it is installed.
- **The height follows the music's brightness** where the analysis carries the per-beat curves: a stem sits low
  where it is dark and high where it is bright (pads climb and sink with it, build-ups lift it up to 75 degrees,
  places sit as high as their stem is bright); without curves the heights stay as they were.
- **The musical key** is detected with libKeyFinder (built into the program).
- **A breakbeat's off-beat kicks no longer move its beats** by half a beat.

### a3-stem-separator (`a3-stem-separator`)

- **A prepare job for the one upload** (API 1.2): the grid and hot cues come first, the stems and the final
  analysis at the end.
- **Per-beat curves.** The analysis of the stems also carries, per beat and per stem, the level, the attacks,
  the brightness, the noisiness and, for the music and vocals stems, the pitch. A³ Tunes uses the brightness to set the height of the 3D events.

### a3-mkv-format (`a3-mkv-format`)

- **The stems' levels live inside an `.a3mkv`** as its `levels.json` attachment, keyed by the file's own audio.
  `a3t add <file> --levels levels.json` stores them; `a3t info` shows a `levels:` line.
- **Locks, loose sets' levels and folded files live outside the library**, in the cache folder `~/.cache/a3` (see
  A³ Tunes above), so a library holds the music and nothing else.
- **A thumbs-up on an event** is stored with it (written only when set).
- **A set with the original alone gets its four stems later**, in one atomic write under the set's lock.

(release-v03-7-feel)=

### a3-stemdeck (`a3-stemdeck`)

- **Pins bumped** to the new `a3-analysis`, so a deck plays chained shots without leaving the 3D at their seam.
- **The stem knobs glide and mute differently.** A stem's knob and a mute now go through the same volume stage as
  the Core's volumes (PurestGain): the knob **glides longer** than the old 20 ms ramp, and a mute reaches exact
  silence within **10 ms** (it was 20) and comes back at the knob's level. The knobs' scale is unchanged, and a knob
  at the top is still bit-exact. This changes how the rig's stem knobs feel under your hand.
- **The Auto-DJ runs through the deck engine's shared runner** (`a3-deck`), the same one A³ Tunes uses. Its
  behaviour on the rig is unchanged.
- **CUE and PLAY** (`CuePlay`, the CUE and PLAY lamps and the beat they blink on) now live in `a3-deck`, where A³ Tunes
  uses them. StemDeck's behaviour is unchanged for now.

### a3-doc (`a3-doc`)

- **A³ Tunes pages updated**: thumbs-up, drag handles, the event rules after rounds 2 and 3, the one upload,
  the musical key and the service's curves; the events, cues and levels that now go into the file, the cache
  folder and `a3tunes fold`; the Auto-DJ, MIX NOW, the previous and next keys, Load Lock, the remaining
  time, the headphone keys, the pitch bend, beat jump, beat loops, the polar view, the overview, the tooltips switch and the Ambisonic page.

## v03.6 (2026-12-20)

A³ Tunes gets a rebuilt 3D editor and an ANALYZE key: one tap sends a track to the analysis service and
leaves it with new 3D events and hot cues. Shots can carry their own width, run back with DUPLICATE
INVERTED and play below the horizon, and the grid's bar 1 is found more reliably (`a3tunes rephase`).
StemDeck takes the same engine fixes. The library page gains a folder tree, a TAGS branch, REFRESH, a column
menu and playlist renaming. Dropping a folder of originals prepares it unattended. All shot speeds are now in
note values relative to the bar, and rules v5 move the height with the music. The old NI-format reader is gone
for good.

### a3-core (`a3-core`)

- **The Core follows every StemDeck host that holds a deck letter**, not
  just one. Before, a second host was treated as a rival ("a second StemDeck
  ... only one may run") and got nothing; that journal line is gone. The host
  followed longest (a remote one before the rig's own) is the *lead*: it gets
  the pointer and `core.device-at`. A host that falls silent for a minute
  empties only the buses it reported (`stemdeck: <host> silent for a minute,
  its buses are empty`); a further host is noted as `stemdeck: also following
  <host>`; a host refused for its letter is dropped. The rig view gains
  `stemdeck.hosts` (`stemdeck.host` still names the lead). The OSC wire
  protocol is unchanged. Not yet tried on the rig: the timing of a takeover,
  how a pro-DJ app reacts when `core.device-at` moves between hosts, and that
  a refused host may be followed briefly before its first deck hello. See
  {ref}`one letter, one deck host <stemdeck-letter-claim>`.
- **A deck letter belongs to the first deck host that reports it.** A second
  host with the same letter is refused (said once in the journal, listed on the
  rig page) and its tempo and bus switches change nothing; a host silent for
  30 s is replaced by the next one with that letter. See
  {ref}`one letter, one deck host <stemdeck-letter-claim>`.
- **The Core receives every deck stream from boot**, without waiting for its
  SAP announcement: a static receive source per deck and stream, rendered from
  the truth. A deck sender that restarts is heard again by itself. Two hosts
  with one letter now mix in that deck's source; StemDeck's "letter taken"
  message is still to come. See {ref}`AES67 streams <aes67-deck-sources>`.

### A3 Tunes (`a3-tunes`)

- **The wheel scrolls, Ctrl + wheel zooms.** On the stem lanes and on the GRID and CUE views the mouse wheel
  (or two fingers up and down on a touchpad) scrolls through the track in time; hold Ctrl to zoom. SHIFT +
  wheel scrolls too. See {doc}`Tunes: edit a track's pages </user/a3tunes-edit>`.
- **ANALYZE names and colours its hot cues by role.** The first cue is **INTRO**, on the beat before the first
  audible sound (pad A); the others are **PHRASE**, **BUILD**, **DROP** and **BREAK**. Colours: INTRO white,
  PHRASE green, BUILD yellow, DROP and PEAK red, BREAK blue, OUTRO violet; a cue without a role is green, and
  a colour you set yourself stays. A cue is drawn the same everywhere: a line and a flag with the pad letter
  in the cue's colour, with the name where there is room.
- **ANALYZE ends by filling in the metadata.** From MusicBrainz and Discogs it fills empty fields only (genre,
  label, album, year, ISRC) and sets MY TAGS from Discogs styles your tag list already has. A failure never
  fails the analysis; without a Discogs token the run says so once. `a3tunes prepare --no-enrich` skips it.
  See {ref}`analyse in the library <a3tunes-analyze-key>`.
- **Settings is a tree of pages.** LIBRARY (Folders, Discogs), OUTPUT (Processing, Speaker layouts, MAIN,
  BOOTH, PHONES) and SEPARATION (Server, Server token, Models and cost, Old path (Modal)) stand on the left,
  the chosen page on the right; the last page is remembered. See {ref}`Settings <a3tunes-settings>`.
- **The library page is much more useful.** **REFRESH** (beside ANALYZE) rescans the library; it also looks
  again when the window comes to the front and when PLAY shows the library, reading only folders whose
  modification time changed (a file edited in place needs REFRESH). **BROWSE** is a real folder tree with
  sub-folders and a **TAGS** branch (a click toggles a tag, tags combine, an active tag is orange). A
  right-click on the table header shows or hides any of 31 columns; the choice is remembered and numbers sort
  as numbers. A double-click on a playlist's name renames it, and **New playlist** goes straight into the
  edit. **ANALYZE** now also stands in the PLAY browser's strip. A track whose file or folder is gone leaves
  the list at once, and comes back with the next rescan; a playlist keeps the entry but does not show it.
  See {doc}`A³ Tunes </user/a3tunes>`.
- **Speeds and rates are in note values.** SPEED and RATE step through 19 values relative to the bar, from
  1/32T to 8 bars (T = triplet, a dot = dotted; 4/4 assumed), shown as "1/4", "1/8T", "1/2." or "2 bars", no
  longer per length of the shot. SPEED is one lap for an ORBIT and the hop interval for CROSS and SCAT; RATE is
  one height wave. Unset shows **AUTO** on the deck pads: ORBIT one lap per bar, CROSS and SCAT one hop per
  beat, the height wave one wave across the whole shot. Files carry the note value, and the format version
  moved. See {ref}`speeds in note values <a3tunes-events-notevalues>`.
- **EDIT > 3D is rebuilt.** The deck select bar (A, B) sits directly under the header. Four stem lanes run
  across the full width; under them three equal viewers, **TOP** (a drag sets the azimuth), **SIDE** (a drag
  sets the elevation) and **3D** (display only), all showing the playhead's state of all four stems, with the
  HOTCUES pads beside them. The workflow row below has new tiles: **1 EVENT** (its title names the event, for
  example "Stem 2 · Shot · bar 1.3"; there is no event-type row any more, since every event can hold all
  parameters; with moves by bar and beat, UNDO and REDO), **2 START POSITION** stacked over **3 LENGTH** (one
  pot with detents 1/4, 1/2, 1, 2, 4 and 8 bars, a double-tap sets 4), **4 AZIMUTH** (CIRCLE ↻, CIRCLE ↺, CROSS,
  SCATTER, STEADY, SPEED, NEW SEED), **6 ELEVATION** (LIFT, SWELL, HIGH, DIVE, STEADY, RATE; HIGH and STEADY are
  greyed under SCATTER), **7 WIDTH** and **8 NEXT** with NEXT and PREV of equal size. The numbers skip 5. See
  {ref}`the 3D page <a3tunes-events-page>`.
- **A width set in a shot ends with the shot.** The WIDTH tile's pot (0 to 360 degrees) writes a width event at
  the shot's start and a reset where it ends; after the shot the lane's live width counts again. A double-tap
  takes both out. The pair follows the shot when it moves, changes length, is duplicated or deleted. A width
  inside a shot whose reset is missing (an older file) also ends with the shot. The lane's **W pot** only sets
  the stem's live width: it records nothing and is not saved with the file, and the hidden panel's width slider
  no longer records either. The files' format is unchanged.
- **Every EDIT viewer shows every stem's width**: TOP, SIDE and 3D. TOP's drag sets the azimuth, SIDE's the
  elevation; 3D is display only.
- **DUPLICATE INVERTED** (tile 1) copies a shot where it ends and runs it back, without a jump at the seam: a
  circle exactly mirrored, STEADY and the height waves back to their start height. A RISE that ends mid-climb
  widens at the seam, and CROSS and SCATTER cannot join smoothly. One undo step; refused when a shot already
  starts where the original ends.
- **MOVE takes the shot's start position along**, in one undo step, with the shot and its width.
- **A start position below the horizon is kept in a shot.** On a horizontal speaker layout it sounds the same
  as the mirrored position above; a speaker below the listener is needed to hear a difference.
- **EDIT on a small display** gives height back to the stem lanes and the hot cue pads below a page height of
  1080 px, on a smooth ramp; 1920 x 1080 is unchanged.
- **Drop a folder of originals and everything runs by itself.** Dragging a folder onto A³ Tunes collects its
  audio files, asks once with the count and the separation cost, and then separates, builds and analyses each
  track unattended: grid, 3D events by rules v5 and hot cues. Sub-folders are kept, sets already in the library
  are skipped, and a failing track never stops the rest. `a3tunes prepare` does the same and gains `--no-analyze`.
  The old event rules are no longer a separate step of the separation. See {doc}`Tunes: prepare a whole library
  </user/a3tunes-library>`.
- **ANALYZE in the library** (and **SHIFT** + ANALYZE to analyse again) runs the analysis service on the
  selected tracks, renews their 3D events by rules v5 (events made by hand are kept) and sets hot cues on free
  pads only: never over an existing cue, on bar lines, 8 at most. It needs the separation service's address
  and token in Settings. The analysis service is a private service for now. A set built without an original
  is ordinary: its ORIGINAL key is greyed. See {ref}`analyse in the library <a3tunes-analyze-key>`.
- **EDIT > 3D has a workflow row** that takes you through a shot from left to right. A hot cue tile sits beside
  the viewers. **LISTEN EVENT** loops the selected event on the deck and plays it. A double tap on a pot gives
  its default back. **DUPLICATE** copies the shot. **NEXT** and **PREV** move the playhead to the next or
  previous event.
- **A shot's height can move while it runs.** The ELEVATION tile's keys and RATE pot set it. Files saved this way carry four extra fields per event; older versions of Tunes and the decks
  drop them when they save the track. See {doc}`Tunes: edit events </user/a3tunes-events>`.
- **A TAGS page, and a tag filter in the library.** Tap tags onto a track on EDIT > TAGS: your own groups,
  plus Discogs-style suggestions from the track's genre field. The library's TAGS view filters by tag. A tag
  is saved in the track's file and nothing else in the file changes. See
  {doc}`Tunes: tag your tracks </user/a3tunes-tags>`.
- **The Discogs token goes in Settings.** A masked field with Show, Save, Remove and **Test token**. The token
  lives in a file only you can read, not in `settings.json`. See {doc}`A³ Tunes </user/a3tunes>`.
- **LOOK UP on the STEM page** fills empty fields (genre, styles, label, album, year) from MusicBrainz and
  Discogs. It never overwrites what you typed. A file opened with empty fields takes them from the original's
  tags.
- **Prepare a whole library from the command line.** `a3tunes add-waveform` stores the waveform,
  `a3tunes add-sections` stores the section analysis, and `a3tunes enrich` fills empty genre, label and year
  from Discogs (a dry run unless you give `--apply`). A file opened in the window without a waveform now gets
  it stored in the file. `a3tunes events --rules v4` selects the newer rules, which find rolls; v3 stays
  the default, so v4 is opt-in. See {doc}`Tunes: prepare a whole library </user/a3tunes-library>`.
- **Saving is much faster.** A save writes the head of the file in place and no longer rewrites the whole
  file. When it has to write a new file, a hard link you made stays a way back.
- **A silent stem keeps a thin baseline** in its waveform lane in every view, and a silent stretch draws the
  zero line instead of a gap.
- **The CUE page**: cue flags and loop bands with handles, names, colours, loop keys and its own undo. Hot
  cues have a name and a colour; a save writes the pads' loops and the cues' names and colours. Decks play
  loops from the pads or with IN, OUT and LOOP, and the strips draw them as a band.
- **STEM and GRID pages.** STEM shows the file's stems, its track fields and the original's tags. GRID shows the
  whole track and a zoomed grid over the waveform. A save takes what is still typed in a field.
- **One SHIFT and one QUANTIZE for the window**, in the header. Shots, hot cues and REC snap to the QUANTIZE
  step. The decks' own SHIFT and QUANT keys are gone. On EDIT, SHIFT and a tap on an event block deletes it.
- **The event lane looks like the PLAY viewer's**: the label stays left of the playhead and counts down the
  bars to come (`2`, `1.4` ... `1.1`, `0.4` ... `0.1`). There is a width pot per stem.
- **LOAD is on the deck.** The library has no LOAD A/B keys any more; use a deck's LOAD key, a double click
  or dragging.
- **Output:** MAIN, BOOTH and PHONES share one JACK client, with an On switch per output.
- **A tag editor.** On EDIT > TAGS, **EDIT TAGS...** renames, merges, deletes and orders groups and tags, and
  gives a group a colour dot. A rename, merge or delete rewrites every affected track in place and the decks
  follow. An on-screen keyboard types the names, and a tag or group that tracks use is deleted with a one-second
  hold. **UNDO** works only while the editor is open. See
  {ref}`change your groups and tags <a3tunes-tags-editor>`.
- **The TAGS page and the library's tag filter scroll**, so no tile or chip is cut off. A **MY TAGS** edit on
  STEM that is not saved yet is no longer lost when you tap TAGS.
- **LISTEN EVENT's loop belongs to the deck** it was started on: selecting the other deck ends it. **START
  POSITION** on a shot replaces a position reset at the shot's beat, so the drag is heard. Paths with umlauts
  and other non-ASCII characters now work on the command line.
- **`a3tunes analyze <file|folder> [--force]`** asks the separation server for beats, downbeats, tempo and
  events and stores them in the `.a3mkv`. A file that has an analysis is skipped. The server needs analyze
  job API 1.1. The library's Status column shows **ANALYZED**. See
  {ref}`analyse beats and events <a3tunes-library-analyze>`.
- **`a3tunes events --rules v5`** is v4 plus the stored analysis: a build-up becomes a RISE on the music stem
  (8 bars at most, climbing 80 degrees), a roll an ORBIT on the tops that laps twice and lifts 30 degrees, a
  drop a CROSS (with a SWELL, one wave per 4-bar phrase) and a SCAT by turns, a breakdown a gentle sink of
  bass and drums from 15 degrees to the horizon. Between events nothing moves. Hand shots are never touched.
  A file with no analysis gets v4. Build-ups are found weakly and rolls are unverified. See {ref}`rules v5 <a3tunes-events-rules>`.
- **ORIGINAL and STEMS switch without a gap** while the decks play: a 10 ms crossfade at the same position,
  nothing reloads, and loop, cue and events stay. Both sets are in memory during the switch. Without an audio
  device Tunes reloads as before. See {doc}`A³ Tunes </user/a3tunes>`.
- **LISTEN EVENT always loops whole bars.** The loop starts on the downbeat at or before the event and
  runs as many bars as it takes to hold the whole event, at least one (a 5-beat event plays 8 beats), so it
  lands back on the one. Near the end of the track it keeps to the whole bars that still fit. See
  {ref}`the 3D workflow row <a3tunes-events-row>`.
- **A file built without an original opens in STEMS.** Library files made with `--no-original` play their
  stems. Its ORIGINAL key is greyed: it is an ordinary
  set, not a fault.
- **`a3tunes rephase <file-or-folder> [--write]`** moves a grid's bar 1 onto a downbeat just before the start
  (see the next group). Dry run unless `--write`. See
  {doc}`Tunes: prepare a whole library </user/a3tunes-library>`.

### a3-analysis (`a3-analysis`)

- **The event rules skip silent stems and keep the hats simple.** No shot lands on a stem below -60 dB on the
  beat; the second stem (hats and percussion) gets only CROSS and SCAT, never ORBIT or RISE. A CROSS starts at
  a seeded random point at least 60 degrees from the stem's home, then hops to the opposite side, left and
  right. See {ref}`what the rules place <a3tunes-events-rules>`.
- **A RISE with a depth of 0 keeps its width.** AZIMUTH STEADY writes a RISE with depth 0 so the stem holds
  still; its width used to narrow to 20 % along the rise curve anyway, so a still stem "breathed". A RISE with
  no depth set narrows as before.
- **A downbeat less than 25 ms before 0 s stays bar 1.** A grid's first beat may now be slightly negative
  (for example -0.006 s) instead of being wrapped a bar later. Tracks whose bar count was one bar late
  (found on one trance track) are fixed when they are analysed again, or with `a3tunes rephase`.
- **Events up to 25 ms before the play position still fire**, so an event on beat 0 of such a grid is not
  skipped.
- **The separator's low and tops stems (space4) count in the section classifier**: the low stem gives the
  floor, the tops give the attacks. The sections StemDeck shows for space4 sets change on about 10 % of
  bars; shots are unchanged.

- **`a3-analysis-dump` shows what the event rules see of a set**, bar by bar, with the shots they would
  place and the four stem slots with their drums and bass roles. Use it to see why a shot lands where it does.
- **Rules v5 move the height with the music** (all heights between the horizon and the zenith): a SWELL on the
  drop's CROSS shots, a 30 degree lift on the roll's ORBIT, an 80 degree RISE on build-ups, and a sink of bass
  and drums from 15 degrees to the horizon in breakdowns. Speeds and rates in event rules are note values.
- **Rules v4** read the attacks per beat, tied to the bars of the section analysis, and **find rolls**: the
  tops follow a roll step by step with CROSS and SCAT shots hopping on quarters, eighths and sixteenths. Where no roll is found they
  place what v3 places. v3 stays the default, so nothing changes until you ask for v4. See
  {ref}`what the rules place <a3tunes-events-rules>`.
- **A shot's height modulation** (base, depth, rate, invert) is part of the event model; RISE is the preset.
  The event panel edits it, one undo step each.
- **Event blocks look clearer.** Blocks are a fifth of the lane, with rows mirrored around the shot row. Where
  blocks overlap, only the one on top keeps its chip, and NOW stays on the top block at the playhead.
- **An `.a3mkv` original can be played as a stem set.** The event panel groups its controls in captioned
  tiles when wide and names the stem.

### a3-stemdeck (`a3-stemdeck`)

- **Pins bumped** to the new `a3-analysis`, `a3-mkv-format` and `a3-library`, so the decks read the
  grid and the sections as described above.
- **Shot speeds in note values** on the decks too: the deck's event editor steps SPEED through the same
  values, and a shot plays its own default (AUTO) where none is set.

### a3-stem-separator (`a3-stem-separator`)

- **An analyze job beside the separation** (service API 1.1). It returns beats, downbeats and tempo from Beat
  This! (MIT code and weights), and events with a confidence from our own feature rules: `build-up`, `roll`,
  `drop` and `breakdown`. It takes the four stems of a set, or the mix alone (events then at 0.7 of their
  confidence). Build-ups are found weakly and rolls are unverified. **Hot cue suggestions** come from CUE-DETR
  (MIT code and weights, ETH DISCO): up to 16 phrase starts, snapped to the beat tracker's downbeats; if the cue
  model fails, `cues` is empty and the result carries a `warnings` entry, beats and events are still returned.
  The server must be deployed with the new image before `a3tunes analyze` or ANALYZE works against it.

### a3-mkv-format (`a3-mkv-format`)

- **A save writes the file head in place.** New files reserve 5 MiB before the first audio block; a metadata
  save overwrites only that head and keeps the old head as `<file>.a3head` until the write is checked. A file
  without the reserve, or whose new head is too big, is rewritten whole as before. `rewriteMetadataWhole`
  always writes a new file, so a hard link stays a way back. The stem source `ni-stems` is retired: it is read
  as `unknown` and no file is written with it.

- **Events carry SPEED and RATE as a fixed note-value text**; the format version moved.

### a3-library (`a3-library`)

- **`SphereView` can show every stem's width** in every view (an option, off by default), used by A³ Tunes'
  EDIT viewers. StemDeck's own sphere looks as before.

### a3-doc (`a3-doc`)

- **New pages for A³ Tunes.** {doc}`Tunes: tag your tracks </user/a3tunes-tags>` and
  {doc}`Tunes: prepare a whole library </user/a3tunes-library>` are new. {doc}`Tunes: edit events
  </user/a3tunes-events>` gains the 3D workflow row and the height settings. {doc}`A³ Tunes </user/a3tunes>`
  gains the overview of its pages, two decks, the mixer, Booth, block size and the Discogs token.

### The whole system

- **StemDeck no longer reads `.stem.mp4` files; it plays `.a3mkv` sets and loose stem files.** A
  `.stem.mp4` file in the library is not listed and raises no error. An `.a3mkv` whose stem source
  was recorded as `ni-stems` opens as before and shows its stem source as `unknown`; the file itself
  is not changed, and no new file is written with that value. Changes in `a3-analysis`,
  `a3-stemdeck` and `a3-mkv-format`.

## v03.5 (2026-12-01)

v03.5 is the version in which **A³ Tunes**, the program that prepares your tracks for StemDeck,
stands on its own. It installs from the A³ apt archive (amd64, suite `forky`), needs **no Python**
on its machine, and computes a track's **events in C++ inside Tunes**: `a3tunes events <library>`
does a whole library in one command. Stems are separated on a **separation server** that you run
or rent: the new image `ghcr.io/a3-audio/a3-stem-separator:03.5` speaks a plain HTTP API (v1) and
runs on your own GPU PC, on a rented GPU host or on Modal; Tunes talks to it from the window
(Settings, SEPARATION) or from the command line (`a3tunes server`, `a3tunes token`, `a3tunes
prepare`). A plain WAV, AIFF or FLAC file opens as an *original only* track, also by dropping it on
the window, and its **Separate stems** key starts a separation. Tunes can play its 3D preview to
**speakers** with the same AllRAD decoder as the Core, on JACK ports of their own, and has a
**speaker layout editor** (IEM's AllRADecoder) for designing a layout. Tunes and StemDeck now use
**one shared JACK client**. On the rig, a deck sends its MAIN, AUX and CUE as three AES67 sessions,
and the deck screen gets a landscape layout with a 3D event editor on its own keys. There was a
`v03.4` tag on the way here; its changes are part of this section.

**Not everything here has been tried on real hardware.** Where these notes say something works, it was tested as the part says; where a check was not run, it is listed below and not described as working.

**Not verified yet.** These were not tried, and nothing in these notes should be read as working in these cases:

- **Separation image:** the published image was pulled from outside, deployed on Modal and
  warmed (the volume keeps the weights), and a track dragged into A³ Tunes was separated on a
  Modal GPU (a 6:56 track took about 5½ minutes, plus about a minute of analysis) and played back
  cleanly. That was one track, from a build of the source tree. Not verified: request limits and
  the cold start as measurements, a separation from the installed package, tracks of other
  lengths, TLS through a proxy. A volume that drops file ownership was not verified on that
  machine.
- **Tunes against a real server:** the client was tested against the API's fixtures and a
  simulated service, and the window against a simulated one; uploads over TLS (PUT over https) are
  not tested.
- **Speaker output and JACK ports:** not tried on real multichannel hardware, real loudspeakers or
  the rig. The client was tested against jack2 with a dummy backend, **not under pipewire-jack**:
  whether a card's sinks count as physical, the port order and the restart behaviour are
  unverified. After a PipeWire restart only the speakers come back, not the phones path. The layout
  editor ran on a virtual X server with software OpenGL, not on a desktop with a window manager and
  a GPU, and whether a layout you design sounds right is untried.
- **Drag and drop from a desktop file manager** and **tooltips on a real desktop**: drops were
  simulated in tests, JUCE's X11 drop path was not exercised, Wayland was not tried.
- **StemDeck with the shared JACK client** on the rig: StemDeck's tests pass, but the app was not
  started against a real JACK.
- **a3-core's package changed** (the zone decoder, bit-exact against a recording and tested, and
  the deck streams) but it was **not installed on the rig**; the deck AES67 sessions were not
  checked there either.
- **arm64** for the new Tunes pieces: the archive carries `a3tunes` for amd64 only, and the C++
  event rules were run on x86-64 only (the bitwise golden tests would show a difference in
  `pow` or `log10` elsewhere).
- **Behaviour changes to know:** the old Python separator route is still reachable only behind
  `a3tunes prepare --separator-tool` and `a3tunes token ... --modal`, and `a3tunes setup` still
  exists; both are planned to go. A Tunes that predates `settings.json` version 2 refuses a newer file and runs on defaults.

### The whole system

- **A³ Tunes joins the system** as a submodule of the umbrella, with the shared libraries it
  stands on: `a3-mkv-format` (the `.a3mkv` reader and writer, named `a3-library` for a short while),
  `a3-analysis` (event rules, levels, 3D editing) and `a3-library` (spatial engine, IEM nodes, the
  speaker decoder, the JACK client). StemDeck and a3-core take the code they used to carry
  themselves from `a3-library` and `a3-analysis`.
- **Stem separation is a service with an HTTP API.** The server (`a3sep-serve`, in the image) and
  Tunes' client are written against one contract, `service/api-v1.md` in a3-stem-separator, with
  38 JSON fixtures that both sides test against; a test in the umbrella compares the two copies of
  the fixtures byte for byte.
- **No Python on the Tunes machine.** Events are prepared inside Tunes (C++, see `a3-analysis`),
  separation goes to the server. The old route through a local Python `stemseparator` and Modal
  is still reachable, but only behind `a3tunes prepare --separator-tool` and
  `a3tunes token ... --modal`, and `a3tunes setup` still exists for now. **These are planned to go**;
  do not build on them.
- **Decks send three AES67 sessions:** MAIN, AUX and CUE, and a stereo deck its own `STEREO`
  session. AUX is **2nd-order B-format, 9 channels**. A deck host's sender runs for every deck
  letter; the Core can host decks itself (the sender loops its multicast back). **a3-core and
  StemDeck belong together**, as in v03.3: update both.
- Every A³ package README now says how to install from the apt archive.

### a3-tunes (`a3-tunes`)

- **Install** from the A³ apt archive: `a3tunes` for suite `forky` (Debian testing, amd64). The
  package depends on the X libraries JUCE loads at run time and on `pipewire-jack`; it works
  without StemDeck. The page is [Install A³ Tunes](https://a3-audio.github.io/a3-doc/user/a3tunes-install.html).
- **Plain audio opens** as an *original only* track: WAV, AIFF or FLAC, recognised by the file's
  header. Such a track is read-only in the window (no events, no recording, no save).
- **Dropped files open.** Files dropped on the window open as tracks. An original-only track shows
  a bar with a **Separate stems** key; it runs the same separation job as `prepare`, off the message
  thread, with a Cancel, and places the result.
- **Settings window:** library folders (add or remove a root), the default model set with the cost
  of a minute for each, where the preview is heard, and the SEPARATION section: server address,
  token, **check connection**, a cost estimate from a price per GPU second, and a one-time notice.
  `settings.json` is at version 4 and reads the older versions; an older Tunes refuses a newer
  file and runs on defaults instead of overwriting it.
- **Separation from the command line:** `a3tunes server set <url>` and `server check` (address,
  image version, device, model sets and their licences); `a3tunes token set` and `token check`
  (the token is read with echo off, kept in an owner-only file, or taken from `A3SEP_TOKEN`, and is
  never printed); `a3tunes prepare` separates on the server and prints the licence of the model
  set it used. The address must be `https://`; plain `http://` is accepted only for loopback and
  private addresses, one rule for the command line and the window. Redirects are never followed and
  certificates are always checked (a libcurl transport).
- **Events in C++:** `a3tunes prepare` prepares a track's events in-process, **without Python or
  ffmpeg**, and `a3tunes events <library>` does it for a whole library: loose stems, NI Stems and
  `.a3mkv` sets, one line a set and a summary, exit code 2 if a set failed. Serial, no `--jobs`.
- **Speaker output:** choose *phones* or *speakers* in Settings; the 3D preview is decoded to the
  chosen speaker layout with the Core's decoder, played on JACK ports of their own named as the
  Core names them, with a playback port to choose for each speaker output. The transport shows
  where the preview goes.
- **Speaker layout editor:** Settings, OUTPUT: new, edit and delete layouts of your own in IEM's
  AllRADecoder editor; a layout is kept only once it reads back, and its name may hold inner dots
  (`Club 5.1`).
- Fixes: the main window owns a `TooltipWindow`; the Settings content keeps its designed width and
  its fields the height of the buttons in a large window.

### a3-analysis (`a3-analysis`)

- **The event rules in C++:** passages (groove, break, build, solo, drum gap, hats alone), bars from
  whole-dB windows, rules v1, v2 and v3, and seeded shots, as StemDeck's Python
  (`prepare_events`, `passages`, `stem_analysis`) found them. Stem **levels** are measured from the
  audio in C++ and the levels cache file is read and written as before. `prepareSet` prepares a
  set's events and reads an events file as strictly as the Python.
- **Held against the Python on three real sets** (the C++ and the Python decode the stems
  themselves): the events files are identical, 18 of 18 comparisons for v1, v2 and v3, fresh and
  with the DJ's hand events, 758 of 758 events equal in every field; 104,952 of 104,952 level and
  bright windows are equal. Known difference: on **16-bit sources** 86.2 % of the windows are
  equal (the events are identical there); the library of 204 `.a3mkv` sets holds none, but a 16-bit
  source is kept at 16 bit by the writer, so one can appear.
- The pins follow `a3-library` (zone decoder, variant walk and writing, JACK client).

### a3-library (`a3-library`)

- **The speaker zone reader and decoder** moved here from a3-core: it reads a Core's zone files and
  decodes to them as the Core does. a3-core's recorded zone output is reproduced **bit for bit**
  (4 files, 196,608 samples, worst difference 0), in a3-core after the move and in a3-library.
- **Speaker variants:** walk and name a zone's variants as a3-core's ZONES page does; save,
  replace and delete a variant of your own; IEM's AllRADecoder editor scaled into a host's room.
  IEM nodes can be built, and their settings applied, with the refusal as an exception naming the
  file.
- **A JACK client with N named output ports**, moved from StemDeck, and zone port names as the Core
  registers them. StemDeck and Tunes share it.

### a3-core (`a3-core`)

- **Decks on the Core:** a deck's AES67 streams are MAIN, AUX (2nd order) and CUE sessions, with
  36 inputs a slot, a `deck-stereo` session for a stereo-output deck in the truth file
  (`a3-osc.json`), and drop-ins so that on a Core the decks send over AES67.
- **Shared code:** a3-core takes the code it shared with StemDeck and Tunes from
  `third_party/a3-library` (IEM sits inside it) and reads and decodes the speaker zones with the
  library's zone reader and decoder (tested bit-exact against a recording, see `a3-library`). IEM
  comes from the a3-audio mirror.
- Install from the apt archive; the script is for a blank Debian 13 only. `reuse lint` passes for
  the files that carry SPDX text as data.
- **Check before you update a rig:** this package changed in the decoder and in the deck
  streams, and it was not installed on the rig (see *Not verified yet*).

### a3-stemdeck (`a3-stemdeck`)

- **`.a3mkv` tracks** are read by the deck through the a3t decoder: stems, grid, cue and events
  come from the file, edits go to its sidecar; the library's BPM column reads the file's grid. The
  deck refuses a stem past the cap before allocating, decodes by growth and caps the levels loop.
  The library drops the artist and album columns. Position and width events of an `.a3mkv`
  (`setpos`, `setwidth`, `resetwidth`) play; RISE narrows from the width in force.
- **3D event editing on the deck:** a 3D event sheet edits a stem's positions, widths and paths;
  one editor path for keyboard, touch and sheet keys; undo and redo; the value encoder turns the
  selected event, EVENT walks every kind, the jog steps the playhead by beats while paused; **one
  REC** for strip, sheet and key.
- **Landscape deck screen:** a layout for a landscape display with label strips, a waveform stack
  and the library; menu layers and cue keys; a SETUP layer that the joystick walks.
- **AES67 per deck:** a deck's unit owns its sender on every letter and every host; MAIN, AUX
  (2nd order, 9 channels) and CUE go out as separate sessions, each with its own SDP session id;
  the Core machine's decks record from the engine; the postinst restarts the decks that run.
- **ORBIT turns clockwise** by default and its glyphs point the way it turns; events end when the
  deck stops.
- **Tools:** `stemdeck-analyse` analyses a whole library the way loading a set does;
  `convert_library` plans and builds a library's conversion to `.a3mkv` with a ledger, takes WAV
  stems (written as FLAC) and FLAC originals, and `convert_place` puts converted sets in place,
  moving the old files aside.
- StemDeck plays through `a3-library`'s shared JACK client, and its spatial engine and sphere view
  come from `a3-library`; the analysis code from `a3-analysis`.

### a3-stem-separator (`a3-stem-separator`)

- **HTTP API v1** (`service/api-v1.md`): nine endpoints, job states, upload in chunks with resume,
  idempotency, error codes with a `transient` flag, downloads with ranges. `a3sep-serve` runs it
  (one worker, a queue, timeouts, a private job folder per server process); `a3sep-warm` fetches
  the weights ahead of time. The weights are never part of the image.
- **The image** (`service/Containerfile`): two stages on a base image pinned by digest, hash-locked
  Python requirements, MSST fetched by commit, a non-root user, a health check against
  `/v1/info`. It is built and smoke-tested on a CPU by `smoke.sh`. The workflow builds, tests and
  publishes it on a `v*` tag: **the `v03.5` tag publishes it as
  `ghcr.io/a3-audio/a3-stem-separator:03.5`.**
- **Modal:** `service/modal_serve.py` runs the published image on Modal. The container imports the
  file again and needs the image name (`A3SEP_IMAGE`); that was fixed on `main` after the tag
  (`9e5c7e9`) and is now set in the image environment, so deploy `modal_serve.py` **from `main`,
  not from the `v03.5` tag**, and set `A3SEP_IMAGE` for `modal deploy` and `modal run`.
- `LocalSeparator` runs the separation body on this machine's device (`auto` takes CUDA if
  present, otherwise the CPU); Modal's function now shares that body.

### a3-mkv-format (`a3-mkv-format`)

- Documentation only: the README is titled with the repository's name and says how to install from
  the apt archive.

### a3-mixer-ui (`a3-mixer-ui`)

- Documentation only: the README says how to install from the apt archive.

### a3-motion-ui (`a3-motion-ui`)

- Documentation only: the README says how to install from the apt archive.

### a3-beat-analyzer (`a3-beat-analyzer`)

- Documentation only: the README says how to install from the apt archive.

### a3-system (`a3-system`)

- **Joined as submodules:** `a3-tunes`, `a3-mkv-format`, `a3-analysis` and `a3-library`, and the pins
  of `a3-core`, `a3-stemdeck` and the rest follow them.
- **CI:** a3-tunes is built on the `forky` line with its own build packages (including
  `libcurl4-openssl-dev`); the Core's build installs `libfftw3-dev`; the StemDeck role installs
  `libswresample-dev`.
- **Installer:** one deck-host drop-in for every deck letter; the sender, the clock and the link
  map come with `stemdeck@.service`, the role writes only the host's path latency and panel
  workspace, and removes a per-letter drop-in of the old kind.
- **Tests:** the separation API fixtures of the server and of Tunes are compared byte for byte (the
  test skips while a pin predates the copy).
- Documentation: install from the apt archive; the separator is the separation service, and
  `a3-pro-dj` is named for what it is.

### a3-doc (`a3-doc`)

- **[Install A³ Tunes](https://a3-audio.github.io/a3-doc/user/a3tunes-install.html)** from the archive and
  **[Stem separation](https://a3-audio.github.io/a3-doc/user/stem-separation.html)**: your own server, a rented GPU host or Modal,
  with the image `03.5`, the models and their licences, and what happens to your track.
- 3D event editing on the deck's own controls and in Tunes, and where events live.
- AES67: a deck's three streams (MAIN, AUX, CUE), the stereo deck's own session, AUX at 2nd order
  and 9 channels.

## v03.3 (2026-11-17)

v03.3 retires the legacy 12-channel AES67 stream `AES67 <host> out`. The Core now sends four
streams, named by role: `AES67 Core MAIN`, `AES67 Core BOOTH`, `AES67 Core REC` and
`AES67 Core PHONES`, and a deck host records from `AES67 Core REC`. Every Core stream has its
own SAP session id. **a3-core and StemDeck have to be updated together:** without the new
a3-core there is no `AES67 Core REC`, and the deck hosts' recorder has no source. Beside this,
a **stereo deck** plays through its channel's analog strip and is moved by A³ Motion like an
analog channel, StemDeck's events (scripted moves) can be prepared from the stems' content and
edited at the playhead, and the audio path runs faster: Block 64, FFTW and a 4 ms deck buffer.

### The whole system

- **The legacy AES67 stream is gone.** The streams are listed in a stream table in
  `a3-osc.json`; the Core sends exactly its own rows (MAIN, BOOTH, REC, PHONES) and re-announces
  them when a layout is saved. The stream reference in a3-doc is rendered from that table.
- **A stereo deck** is a channel's analog input: StemDeck's *Output Stereo* mode sends one
  master pair, a3-core plays it through the channel's analog strip, and A³ Motion moves the
  channel like an analog one.
- **Lower latency:** Block 64 shipped, the headphone decoders and the delay at 2nd order, JUCE's
  FFT on FFTW, and the deck receive buffer at 4 ms (2 and 3 ms gave artifacts at Block 64).
- The hardware repositories carry one folder per board revision under `hardware/pcb/`, and the
  housings are revision v03.2.

### a3-core (`a3-core`)

- **Core streams by role:** `AES67 Core MAIN`, `BOOTH`, `REC` and `PHONES`, each with its own
  SAP session id; the stream table is validated, a bad row or a stream above the
  packet limit is refused alone and said, and the REC bus reaches `AES67 Core REC`.
- **The legacy stream is retired** from the truth and from the receive rule; an unknown AES67
  source is refused.
- **Stereo decks:** each deck slot has its own stereo inputs, told by its links and passed to
  Core with the hello; the deck runs through the channel's analog strip and is controlled as an
  analog channel. The engine crossfades between analog, stereo deck and B-format in 10 ms.
- **A deck always moves fully;** the channel's pot is its AUX-Send, not its 3D.
- **Screencast** can carry the REC bus, with a picture delay and a wait for the push route;
  `A3_SCREENCAST_PUSH` sends the picture to a target instead of listening.
- **Latency:** shipped Block 64, JUCE FFT on FFTW without allocation in the audio callback,
  headphone decoders and delay at 2nd order. A live block change forces its value. The
  configure step refuses a JUCE without the FFT patch.
- **Clock and links:** the clock brakes in time far from the lock instead of a limit cycle;
  a peer that pipewire-jack renamed to `<client>-<id>` is linked, and of a name and its
  renames the newest port is linked.
- Every A³ app opens full screen, StemDeck's decks too; the Core's DNS is the uplink router.
- **STATUS:** the AES67 row says it is the calculated deck-to-Core delay.
- **ABOUT:** `pcb` is a node with one row per board revision folder; only named third parties
  are listed, with versions from REUSE.

### a3-stemdeck (`a3-stemdeck`)

- **Records from `AES67 Core REC`**, not the legacy stream; deck hosts take their
  sender from the stream table, and a malformed deck entry falls back instead of crashing.
- **Output Stereo / B-Format** for a one-deck instance, set in Settings (a change restarts the
  unit); the stereo stream goes out as a 2-channel deck sender.
- **Events:** a set's events (one-shot moves) load, save and record per track and fire in the
  audio path. The **event strip** sits under the rolling waveform, markers show on the overview,
  and pads place an event at the playhead (3D REC) also while the deck stands. A DJ's edit makes
  a prepared event a hand one. Events are edited at the playhead in the one-deck clip settings
  and the two-deck stem popup.
- **`stemdeck-prepare-events`** writes event files for the library from the stems' content:
  grooves, breaks, builds, solos, drum gaps, hats-alone passages; v3 is the default rule set,
  `--explain` and a dry run report what it did, files with events are kept unless `--replace`.
  `compare-events` sets two event files side by side.
- **Motion shapes:** ORBIT is reversible, shown as `>` and `<`; a swipe on a shape pad sets
  direction (sideways) or tempo (up and down); PING jumps as a cross between the speakers and
  reads CROSS; RISE narrows the width as it climbs; one-shots can be a quarter bar long, with a
  beat-related tempo step per stem.
- **QUANTIZE** switch for playhead, cue and loop; a quantized cue takes the playhead with it,
  and a restored cue and loop never move.
- **One-deck screen:** on-screen keyboard (KEYS), space is PLAY, the deck title wraps at the
  playhead in the running waveform.
- A deck host's PipeWire runs 64 samples and its sender asks for 1 ms.

### a3-mixer (`a3-mixer`)

- Hardware: every board revision has a folder of its own under `hardware/pcb/`; the built
  mainboard is rev v0.2, as printed on it (KiCad holds the V03 draft), the shared parts come
  from the `a3-kicad-lib` submodule, and the housing is revision v03.2, unchanged and compatible.

### a3-motion (`a3-motion`)

- Hardware: `pcbs/` is now `pcb/`, one folder per board revision: `v1` (the first boards) and
  `v3_1` (the current board); the old boards are restored from history. Shared parts come from
  `a3-kicad-lib`; the housing is revision v03.2, unchanged and compatible.

### a3-motion-ui (`a3-motion-ui`)

- A channel on a stereo deck is moved like an analog one.

### a3-stem-separator (`a3-stem-separator`)

- No change beyond the README's picture of the A³ setup.

### a3-system (`a3-system`)

- The packages are built with JUCE's FFT patched for FFTW.
- The archive build files arch-all packages per suite and creates the shared pool before
  scanning it.
- The README shows every repository, part and third-party work in one aligned tree, `pcb` as a
  node with one row per board revision.

### a3-doc (`a3-doc`)

- **The AES67 reference** is generated from the truth: the Core's streams by role, who sees
  them, a zone without a sub; the ports table is rendered without the retired stream.
- **The audio signal flow in nine diagrams** (Mermaid in the Sphinx build).
- The stereo deck, StemDeck's Stereo output and how it patches onto `analog_N`, screencast with
  the REC bus.
- StemDeck: prepared events, QUANTIZE, the event file, cue and REC.
- Assembly pages by board revision, the A³ Assembly tree, **Playing A³: DJ knowledge** (from
  a3-pro-dj), Stem Separator, Beat Analyzer and Speaker Setup pages, current pictures of the
  a3-core window.
- Open points settled, the retired return stereo row removed, the booth stream described as a
  possibility, not a home setup.

## v03.2 (2026-10-31)

v03.2 gives the system its final shape and its face. Every repository sits under the one it
belongs to, under its own a3-audio name; the a3-core window opens on **ABOUT**, the project's
own page: the A³ logo, and PUBLISHED — every repository and part with its version and licence,
and every third-party work A³ is built on, with the version and licence its authors set. The
Debian packages of a release are now attached to the release page, and the first piece of the
rig updater is in: the `a3-update` package with a signed, checked install path.

### The whole system


- **Each repository sits under the one it belongs to, at its own name.** The virtual desk is
  its own repository, [a3-mixer-ui](https://github.com/a3-audio/a3-mixer-ui), a submodule of
  a3-mixer as a3-motion-ui is of a3-motion (whose `ui` is now `a3-motion-ui`);
  a3-beat-analyzer is a3-core's submodule, a3-stem-separator a3-stemdeck's and part of the
  release, and a3-prodj joins the umbrella. beat-analyzer, stemdeck and stemseparator moved to
  the `a3-audio` organisation as a3-beat-analyzer, a3-stemdeck and a3-stem-separator; the
  packages keep their names. A checkout follows with `git submodule sync --recursive` and
  `git submodule update --init --recursive`.
- The hardware parts carry their revision (`REVISION`: a board the revision printed on it, the A³ Mixer mainboard rev v0.2; housings v03.2) and the
  firmware is GPL-3.0-or-later; boards and 3D-print files stay CERN-OHL-S-2.0.
- No KiCad or FreeCAD backups or caches in the hardware repositories any more.
- The pro-DJ knowledge — best practice, gear, playing on 3D systems, the movement lab — lives in
  [a3-pro-dj](https://github.com/a3-audio/a3-pro-dj); manufacturer manuals only as links.

### a3-core (`a3-core`)

- **ABOUT** is its own page behind the A³ key and the window opens on it: the logo with
  "Spatial DJ setup", the PUBLISHED tree (system, repositories, pcb/housing/firmware with
  "rev …", a3-kicad-lib under the boards, one third-party node with each author's licence,
  JUCE's version compiled in), the links with Support A³ and the copyright.
- **STATUS** is one page: info and clock as "Label: value" rows; the Core row asks Core's API
  instead of counting quiet seconds; the delay note moved to MONITOR.
- **RIG** folds a3-core's services into one summary line; grey only for a unit that should run.
- The ABOUT tree lists every submodule at any depth; a repository already listed is not shown
  twice.

### a3-mixer (`a3-mixer`)

- Laid out like a3-motion: `firmware/`, `hardware/pcb/`, `hardware/housing/`, and the virtual
  desk as the submodule `a3-mixer-ui`.

### a3-system (`a3-system`)

- The release workflow attaches every built `.deb` with a signed `SHA256SUMS` to the release.
- `a3-update`: a package on every machine with a root helper that installs only signed A³
  release packages (one sudoers line, set once by hand), and the update service Core will call.
- The installer asks for the network once; `install --network` asks again.

## v03.1 (2026-10-31)

v03.1 is the first version without REAPER: A³ Core runs one program, **a3-core**, which
does the audio itself. The whole rig runs on **one clock**: a3-core locks the network's PTP
clock to the Scarlett, so StemDecks on other machines play over AES67 with 6 ms of buffer and
no crackle, and the window **measures the round trip** from input to output instead of only
estimating it. **The a3-core window is rebuilt** for the touch screen: cards on one grid, the
pages AUDIO, SPEAKERS, I/O, CALIBRATION, RIG and STATUS (A³ CORE and ABOUT), light and video
desks under I/O › DEPARTMENTS. Up to four StemDecks (A–D) send B-format and move their own
stems in the room; the desk and the A³ Mixer show the **delay** (BEAT, FEEDBK, COLOR, SPREAD)
on the return's display. StemDeck's stems now come from **stemseparator**, made on your own
computer, not on the rig. Gone: REAPER, its patchbay, QjackCtl, jackd, zita, and the
short-lived A³ Canvas (its content lives on as RIG and ABOUT). Every A³ user unit ships in one
place, the installer asks for the network once, the beat-analyzer keeps time and no longer
meters, and the copyright holder is Raphael Eismann.

### The whole system

- **One truth for OSC.** Every address, port and IP is written once, in `a3-osc.json`,
  shipped by a3-core; the network lives in `~/.config/a3/network.json` on the Core. Core serves
  the joined file; the A³ Mixer, StemDeck and A³ Motion fetch it, and each says with a hash
  which truth it speaks. See {ref}`Where addresses and ports live <osc-truth>`.
- **The vocabulary was straightened:** channels count 1–4 on the wire (were 0–3), `/fx/*` is
  `/filter/*`, the return is the **FX Return** (`/master/fx-return`), the meters are `/vu/n` by
  name. Anything outside the A³ repositories that speaks the old words has to follow.
- **PipeWire replaces jackd** on every machine: 44.1 kHz, the Scarlett drives the graph.
  Audio between machines goes over **AES67** on a second network socket with its own gigabit
  switch, Energy Efficient Ethernet off. See {ref}`the audio network <ports-audio-network>`.
- **Decks A to D.** Four StemDecks, each its own instance, on the Core or on another machine
  (a Raspberry Pi 5 works as a deck host). On a desk channel, **INPUT** picks a deck or **ST**,
  the stereo input.
- **The delay follows the music:** its tempo comes from a live beat clock, else the playing
  MASTER deck, else the playing deck on the loudest channel. A deck's stem AUX goes straight
  into the delay; the FX Return is the delay's master.
- **Total recall:** Core writes the evening down and plays it back at the next start; devices
  answer when Core asks, nobody pushes unasked.
- **One JUCE for every product**, 9.0.3.

### A³ Core (`a3-core`)

- **One program, `a3-core`.** The audio backend (from the archived `a3-engine`,
  with its history) runs channel strips, 3d, the DJ filter, the IEM encoder and decoders and
  the DualDelay; the Python Core is replaced by the same binary. Roles: `core`, `engine`,
  `clock`, `window`, `i3-bar`, `screencast-fanout`; `--headless` runs Core and the engine on a
  laptop without a screen.
- **REAPER, its patchbay and QjackCtl are gone.** The engine makes its own links from the I/O
  map; an upgrade moves the old units aside and never touches REAPER's files.
- **One clock:** `a3-clock.service` steers the PTP hardware clock from the Scarlett (only the
  frequency, ±20 ppm). The deck receivers become a plain FIFO with **6 ms** of buffer: 4 ms
  played clean on the rig, 2 ms crackled.
- **Round trip measured:** a quiet maximum-length sequence over a digital loop, or once over
  an analog test cable, gives the real delay from input to output on the AUDIO page.
- **The a3-core window, rebuilt:** cards on one grid, keys AUDIO, SPEAKERS (SPEAKERS, ZONES),
  I/O (INPUT, OUTPUT, DEPARTMENTS), CALIBRATION (with the FILTER card), RIG and STATUS
  (A³ CORE, ABOUT); a footer with KEYS, MONITOR, the clock's state and Save; the STEMDECK ▾
  workspace switch; an on-screen keyboard. No tooltips. See
  {ref}`Setting up a room <audio-engine-window>`.
- **Speakers in the window:** each zone has its own layout, edited in IEM's AllRADecoder and
  saved as your own variant; a 1 s pink-noise burst per speaker; a headphone EQ for PHONES.
- **RIG** lists every program of the rig with its state, host and version, and starts or
  stops them all; **DEPARTMENTS** adds light and video desks live, no restart.
- **MONITOR** (was OSC MONITOR): traffic, truths, the register and what Core did not
  understand, from Core's HTTP API; the web page is gone.
- **The engine meters** every `/vu` point, decks included (`/vu/37`–`/vu/40`), and Core
  forwards them.
- **Units in one place:** every A³ user unit ships under `/usr/lib/systemd/user`; copies in
  `~/.config` that the package once wrote are moved aside, hand-changed ones stay and are
  named.
- **Two packages:** `a3-core-app` carries the program, `a3-core` the Core machine; both are
  built for a public apt archive.
- **No lag from Core:** one loop per OSC port, the newest position wins, Core off Motion's
  processor core.

### A³ Mixer (`a3-mixer`)

- **Input selectors A B C D ST:** a channel's encoder picks a deck or the stereo input; the
  display shows each deck's meter and marks what plays.
- **The delay on the return display:** four rows BEAT, FEEDBK, COLOR and SPREAD beside the
  FX Return's meter; a push toggles select and edit, **DELAY CUE** puts the return in the
  headphones, TAP sits on strip 4. The virtual desk shows the same.
- **The virtual desk** in StemDeck's look: cards, line meters, a pot travel for a finger,
  StemDeck's workspace switch, full screen.
- **Calibrated pots and faders:** a calibration run takes every control to both ends; dead
  zones are mapped out.
- The channel LEDs have fixed colours, the main VU uses all 32 rows, the displays redraw only
  what changes (needs the new Teensy firmware).
- The desk reads its copy of `a3-osc.json` and asks Core for the state at start, so its lamps,
  pots and delay values are right from the first moment.

### A³ Motion (`a3-motion-ui`)

- **One clip per channel and six action buttons**, A1–A6; the ACTION page writes what you
  set into the action's script (what you see is what you get), and `then` chains buttons.
- **Recording:** ● arms, ▶ starts on the downbeat; pots are recorded by the same recmode as
  the path; a take overdubs and waits for SAVE or DISCARD.
- **Transport:** ❚❚ pauses at once and ▶ goes on, Shift waits for the downbeat, ■ goes back
  to the top.
- **FPV**, a second view for playing the floor: the room with a ship per clip, the guest
  groups on the dance floor, and pilots (OFF, HINT, FLY) that fly figures to the music.
- **The library:** 50 shapes, 70 clips, 71 actions and 14 mood sets.
- **The keyboard is the panel:** PADS has the panel's 44 keys; while the on-screen keyboard
  is up, the panel types.
- **No lag:** trajectories drawn on the graphics card (about 8 to 40 frames a second with four
  clips playing), knobs that follow only the first input of a gesture.
- **Decks:** a channel playing a deck shows the deck and sends no positions; StemDeck moves
  its own stems.
- **EXT follows smoothly:** half or double tempo counts as the same, a real change glides in.
- Motion is pure OSC; addresses, ports and hosts come from `a3-osc.json`. The workspace switch
  STEMDECK ▾ sits where StemDeck has MOTION.

### A³ Motion controller (`a3-motion`)

- The `v03.2` hardware branch is merged into `main`.
- **The key LEDs stay within what USB can supply:** the firmware dims all keys together only
  when their estimated draw goes over a budget, so playing is never dimmed.
- The panel is found by its USB ID; the pots follow the hand and end at 4095; a clockwise
  detent counts up; `host.py --pcb-test` checks a freshly built board.
- A v3 housing that prints on the A1.

### StemDeck (`stemdeck`)

- **One deck per instance**, A to Z, each with its own port, session and unit
  (`stemdeck@A` …); decks follow the MASTER deck.
- **B-format out:** each deck places its four stems in the room itself (one-shots ORBIT,
  PING, RISE, SCAT) and sends B-format, a binaural cue and phones to a3-core, locally or over
  AES67.
- **Stem n plays on channel n or on AUX**; the AUX pots are absolute, the lower encoder turns
  WIDTH.
- **Pro DJ Link like a CDJ-3000:** decks A–D are players 6, 5, 4 and 3; tempo master handed
  on as a CDJ-3000 does.
- **The one-deck screen:** transport band with LOOP, IN and OUT, CUE held + PLAY plays on,
  REPEAT and CONTINUE, track search, key lock (Rubber Band, R2 or R3) per deck.
- **The library:** a set is one to four stereo files; the stems come from stemseparator.
  Loop seams play without a gap, FLAC included.
- **AUTO DJ** hands stems over on downbeats through the desk buses and leaves alone what the
  DJ switched.
- **Recording** onto a USB stick when one is plugged in; a deck host records the Core's REC
  bus.
- StemDeck drives the A³ Motion panel; the workspace switch MOTION ▾ sits where Motion has
  STEMDECK.

### Beat analyzer (`beat-analyzer`)

- **The beat clock only:** the VU meters are gone (a3-core measures them). An old `.env` with
  VU keys still loads; they are named once and ignored.
- Its own Debian package, configured from `~/.config/beat-analyzer` and `conf.d`.
- EXT follows smoothly: tempo and phase from BTrack's beats, an octave lock with hysteresis; a
  tapped tempo holds for 16 bars, then detection takes over.
- JACK blocks of any size, also one that changes while running.

### The installer (`a3-system`)

- **One installer for the whole system:** `install` sets a machine up as Core, StemDeck deck
  host (also on Raspberry Pi OS), Motion or laptop (the whole rig on one machine), at one
  version. It installs from the public archive; `--from-source` builds as before.
- **The network is asked once**, on the first install; `install --network` asks again.
- The dialog is in English.
- The A³ Canvas came and went within the version; the a3-core window's RIG and ABOUT replace
  it.

### Documentation (`a3-doc`)

- **Written for the DJ:** every user page answers how the DJ gets what they want; one name per
  thing (A³ Core the hardware, a3-core the program, ST, AUX-Send, 3d), and a glossary.
- New pages: how A³ sounds, what you need, your first set, StemDeck, the beat analyzer, FPV,
  and setting up a room with a picture of every page of the a3-core window.
- The OSC reference and the ports page are rendered from `a3-osc.json`.
- Current pictures of the desk, StemDeck, A³ Motion and the a3-core window.
- These release notes.

## v03.0 (2026-09-12)

The first version tagged across all repositories at once. From here on `main` is the
integration branch everywhere and versions are tags. The per-hardware-revision branches
(`v03.2`, `dev/v03`) are merged and kept as history.

What came before is told in [History](history.md).
