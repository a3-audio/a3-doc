<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-cli)=

# A³ Tunes on the command line

You want to prepare tracks from a terminal, or a whole folder at once. The `a3tunes` package installs two
programs: **`a3tunes-gui`**, the window, and **`a3tunes`**, the command line. This page lists every command
of `a3tunes` with one example. The longer stories are on [Stem separation](stem-separation.md),
[A³ Tunes: prepare a whole library](a3tunes-library.md) and [A³ Tunes: edit events](a3tunes-events.md).
Install the package first: [Install A³ Tunes](a3tunes-install.md).

`a3tunes --help` prints the same list, short.

## The flow

Four commands take a stereo track to a set that plays on StemDeck with its 3D events:

```sh
a3tunes prepare track.flac --out ~/Music/prepared
a3tunes analyze ~/Music/prepared
a3tunes events ~/Music/prepared --rules v5
a3tunes fold ~/Music/prepared
```

1. **`prepare`** sends the track once to your separation server and writes the `.a3mkv`: the original, the
   grid, hot cues and the key first, then the four stems and the 3D events.
2. **`analyze`** asks the server for beats and events (build-up, roll, drop, breakdown) of sets that have
   none yet, and gives a set with stems and a grid but no 3D events its events.
3. **`events`** places the 3D events of every set in the library by a rule set. Sets that have events are
   kept unless you give `--replace`.
4. **`fold`** moves the events from the sidecar into the file.

Each step skips what a set already has, so you can run the flow again after adding tracks.

(a3tunes-cli-sidecar)=

## The sidecar, and when it is folded

The **sidecar** is a small file beside the set, named `<set>.a3events.json`. It holds edits that are not in
the `.a3mkv` itself: StemDeck writes the rig's edits there, and `a3tunes events` and `a3tunes analyze`
write the 3D events and cues they place there as well, never into the file. Decks and Tunes play the set
with the sidecar on top. **Tunes does not fold by itself.** You fold with the **Fold sidecar into file**
button in the window ({ref}`how <a3tunes-events-sidecar>`) or with `a3tunes fold`; both write the events
into the `.a3mkv`, read it back, and only then rename the sidecar. More on
[Events: where they live](events-where-they-live.md).

## Set up the separation server

These four store and test what `prepare` and `analyze` need. How to get a server is on
[Stem separation](stem-separation.md).

### `server set`

Stores the separation server's address (`https://...`).

```sh
a3tunes server set https://sep.example.org
```

### `server check`

Asks the server what it serves: the image version, the GPU and the model sets.

```sh
a3tunes server check
```

### `token set`

Stores the server's token. You type it; it is never echoed.

```sh
a3tunes token set
```

### `token check`

Says where the token is found, never the token itself.

```sh
a3tunes token check
```

`token set --modal` and `token check --modal` do the same for your **Modal** token id and secret, which
`setup` and `prepare --separator-tool` need.

### `setup`

Installs the stem separator program and deploys it to your Modal account: the older route, for
`prepare --separator-tool`.

```sh
a3tunes setup --separator ~/src/a3-stem-separator
```

`--venv <dir>` sets where it is installed, `--tools-dir <dir>` where the setup script lives.

## Make a set

### `prepare`

One upload of a stereo track to the separation server. As soon as the grid is in, it writes
`<dir>/<track>.a3mkv` with the original, the grid, hot cues and the musical key, and fills empty fields and
tags from MusicBrainz and Discogs. Then it adds the four stems and the 3D events (rules v5) from the same job.

```sh
a3tunes prepare track.flac --out ~/Music/prepared
```

| Option | What it does |
| :--- | :--- |
| `--models <set>` | a model set other than the server's default |
| `--endpoint <url>` | this server for this run only |
| `--dry-run` | says what would happen, uploads nothing |
| `--force` | replaces a set that exists |
| `--no-key` | does not look for the musical key |
| `--no-enrich` | does not fill fields and tags from MusicBrainz and Discogs |
| `--separator-tool` | separates with the `stemseparator` program on your Modal account instead of the server (`--tools-dir <dir>` where it lives, `--no-analyze` stops at the written set) |

Exit status **4**: the set is written, its stems are missing; run the same command again to add them.
Exit status **3**: the stems are in, the 3D events are not made; `a3tunes analyze` does the rest.

## Prepare a library

Every command here takes a file or a folder; a folder is searched with its sub-folders for `*.a3mkv`. The
details are on [A³ Tunes: prepare a whole library](a3tunes-library.md).

### `analyze`

Analyses beats, tempo and events (build-up, roll, drop, breakdown) on the separation server, from the four
stems; no new separation. The result is stored in each file. Every set also gets the 3D-events check: a set
with stems and a grid but no events gets them, a set with events is left as it is.

```sh
a3tunes analyze ~/Music/prepared
```

`--force` analyses files again that already have an analysis.

### `events`

Places the 3D events of every set in a library, one set at a time. Events you placed by hand, and the ones
you gave a thumbs-up, are kept. An `.a3mkv`'s events go into its sidecar, never into the file.

```sh
a3tunes events ~/Music/prepared --rules v5
```

| Option | What it does |
| :--- | :--- |
| `--rules v1\|v2\|v3\|v4\|v5` | the rule set; **v3** is the default, v5 reads the stored result of `analyze` ({ref}`the rule sets <a3tunes-library-events>`) |
| `--replace` | redoes the events the rules placed in sets that already have events |
| `--dry-run` | says what it would write, writes nothing |
| `--only <set>` | only the set with exactly this name |
| `--cache <analysis.xml>` | the analysis cache the grids are read from (by default `~/.config/StemDeck/analysis.xml`) |

### `events-stats`

Counts the shots of sets by origin (rules or hand), shape and stem, and how many carry a thumbs-up. No
thumbs-up means not rated, not bad. Writes nothing.

```sh
a3tunes events-stats ~/Music/prepared
```

### `fold`

Folds the sidecar of each set into the file, as the **Fold sidecar into file** button does: checked, read
back, then the sidecar is renamed with `.folded-<date>-<time>` appended. Nothing is deleted. A set without a
sidecar is skipped; one Tunes does not touch is refused with the reason.

```sh
a3tunes fold ~/Music/prepared --dry-run
```

`--dry-run` writes nothing. Exit status 2 only when a set failed. Close the set on every deck first: a deck
that has it open keeps writing a new sidecar.

### `enrich`

Fills the empty genre, label and year from Discogs (a release of the same artist). It never replaces a
value. Without `--apply` it only says what it would write.

```sh
a3tunes enrich ~/Music/prepared --apply
```

`--min-score N` sets how close the match has to be (above 0, up to 1). It needs your Discogs token
({ref}`the Discogs token <a3tunes-discogs>`).

### `add-waveform`

Stores the waveform in files that lack one, so the window draws a track at once. Rewrites each file.

```sh
a3tunes add-waveform ~/Music/prepared
```

`--dry-run` writes nothing; `--columns-per-second N` sets the resolution.

### `add-sections`

Computes the section features of each file from its four stems and the grid it stores.

```sh
a3tunes add-sections ~/Music/prepared
```

`--dry-run` writes nothing.

### `rephase`

Moves a stored grid's bar 1 onto a downbeat just before the start, for grids analysed before that was
counted. Only the grid's first beat changes. Without `--write` it only says what it would move.

```sh
a3tunes rephase ~/Music/prepared --write
```

After a rephase the events sit a bar earlier in time: run `a3tunes events <library> --replace` and check
the events you placed by hand.
