<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes)=

# A³ Tunes: prepare and edit tracks

You play stems on StemDeck and want to prepare a track at home: look at its four stems, set hot cues,
place 3D events on each stem, and hear it through a small mixer before it goes on the rig. **A³ Tunes**
is that program. It runs on a laptop (Debian, amd64), without StemDeck, and writes the same `.a3mkv`
files StemDeck plays.

```{figure} pics_user/a3-tunes-window.png
:name: a3tunes-picture
:alt: The A³ Tunes window with two decks side by side, the sphere and the desk between them

PLAY page: deck A left, deck B right, the sphere and the desk in the middle. Each deck shows its four
stems as lanes, with the events laid over the waveforms.
```

```{admonition} Status, 2026-12-08
:class: warning
This page describes version 03.5+48 of the archive. The window, the mixer and the Booth were built and
tested by the project on a development machine. They have **not yet been tried by hand on a real
screen with a real audio device**, and the Booth has not been heard on an interface with four or more
outputs. If something here does not match what you see, the project wants to know.
```

Install it from the archive: [Install A³ Tunes](a3tunes-install.md).

## The pages

The row of tabs at the top picks the page.

| Page | What it is for |
| :--- | :--- |
| **SOURCE**, **BROWSE**, **PLAYLIST**, ... | the library: your folders, the tracks in them, and the keys that load a track into deck A or B |
| **PLAY** | both decks at once: strips, hot cues, the sphere with all eight stems, the desk |
| **EDIT** | one deck's editor: sphere beside the strip, the event panel underneath |

## Two decks

Deck A sits left and deck B right. Each has a header with the track, the time and the tempo, a row of
eight **hot cue pads A to H**, its four stem lanes and, underneath, the whole track as a slim overview.
The transport row and the shot keys across the top act on the **selected** deck; a click in a deck's
header or strip selects it. The hot cue pads work on their own deck whether it is selected or not.

### Hot cues

- An empty pad sets a cue at the playhead. With **QUANTIZE** on it lands on the nearest beat of the
  grid; without a grid, or with QUANTIZE off, exactly where the playhead is.
- A set pad shows its time. Pressing it jumps there and plays at once, also when the deck is stopped.
  Letting go does nothing.
- **DELETE** is a toggle. While it is lit, the next press on a set pad removes that cue.
- On the keyboard, **Alt+1** to **Alt+8** are the pads and **Alt+Delete** is DELETE.
- Cues show as flags above the lanes with a thin line through them, and are saved with **Ctrl+S**.

## The sphere

On PLAY the sphere in the middle shows all eight stems, four per deck, each where its deck's events put
it. A ring tells the decks apart (A blue, B white). The blobs follow what the deck really plays:
**ORBIT** circles, **CROSS** jumps, **RISE** climbs, and a position event moves its blob as the playhead
passes it. This is the same movement the encoders get and StemDeck's stem viewer shows. The sphere on
PLAY only shows; recording a path is done on EDIT.

## The desk

Per deck: **GAIN**, **HI / MID / LOW**, **FILTER** (with **FX** on and off and **HP / LP**), four stem
faders with a mute key each, and a volume fader with its meter. The processing is the same as on the A³
desk, from the shared A³ library. A double click on any control puts it back: the EQ to the middle, the
rest to the top. Everything starts at the top (0 dB) with the EQ flat and the filter off, so a track
plays at the level it has.

### Main, Booth and Phones

At the right end of the tab row sit three pots with a meter beside each, on every page:

| Pot | What it sets |
| :--- | :--- |
| **MAIN** | the mix on the speakers, or on the headphone pair while the phones play |
| **BOOTH** | the booth output, on channels of its own |
| **PHONES** | the headphone pair, **after** MAIN |

All three use the same law as A³ Core: the top is 0 dB, the bottom is silence, and a double click goes
back to the top. The meter beside each reads that output itself (bar: average level, line: peak, red at
0 dBFS). **BOOTH** is greyed unless the Booth plays; **PHONES** is greyed while the speakers play.

### The Booth

The Booth takes the mix **before MAIN**, as on A³ Core, so MAIN does not change it. It has its own
decoder, so a booth made of several speakers gets the 3D field decoded for them. In **Settings**, then
**OUTPUT**:

- **Booth** switches it on. It works beside the phones and beside the speakers.
- **Booth layout**: *Default* uses the speaker layout's own booth zone, or its main zone when it has
  none; beside the phones it is the pair of Main summed. Any other layout on the machine can be chosen,
  and **Edit...** opens the layout editor on it.
- **Booth channels**: right after Main's outputs, or from a channel you pick.

Tunes needs an audio device with enough outputs for Main and the Booth together. If there are too few,
or the channels overlap with Main's, it says "Booth not used" with the reason, and plays on as before.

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

## Events

The editor, what the rig's edits do to a track, and how to save are on
[A³ Tunes: edit events](a3tunes-events.md).

To prepare a whole folder from the command line (waveforms, sections, genre from Discogs), see
[A³ Tunes: prepare a whole library](a3tunes-library.md).
