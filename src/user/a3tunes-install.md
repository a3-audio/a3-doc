<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(a3tunes-install)=

# Install A³ Tunes from the archive

You want to prepare tracks on your laptop for StemDeck, and you run Debian. This page
installs **A³ Tunes** from the A³ package archive, the same archive and key as the other
A³ packages. What it does is on [A³ Tunes: prepare and edit tracks](a3tunes.md); events are on
[A³ Tunes: edit events](a3tunes-events.md)
and [Stem separation](stem-separation.md).

```{admonition} Status, 2026-12-08
:class: warning
- **amd64 only.** The archive carries `a3tunes` for suite `forky` (Debian testing, amd64). The
  `trixie` suite (Raspberry Pi OS, arm64) has no `a3tunes` yet: arm64 later.
- **The GUI is not tested in the public CI.** The project's own runs build and test it, with a
  display. The public CI builds the package and runs the command-line and unit tests; it does not
  start `a3tunes-gui`.
- **Not yet tried by hand:** dropping a file from your desktop file manager onto the window, and
  playing audio through JACK on a real machine. The two-deck window, the mixer, the Booth and the
  block size are new and have not been tried on a real screen or an interface with four or more
  outputs either. If any of it fails for you, the project wants to know.
```

## What you need

- Debian testing on amd64 (suite `forky`). The archive address and key are the ones in
  [Installing A³ Core](../configuration/core.md).
- A desktop session for the window. `pipewire-jack` comes with the package.
- Tunes works **without StemDeck** installed, and installing it does not touch StemDeck's files.

## Add the archive

Skip this if the A³ archive is already on the machine (from the installer or the A³ Core
script). Run it as root:

```sh
apt install -y wget gnupg ca-certificates
wget -qO /usr/share/keyrings/a3-audio.gpg https://a3-audio.github.io/a3-system/KEY.gpg
```

Then the source, in `/etc/apt/sources.list.d/a3-audio.sources`:

```text
Types: deb
URIs: https://a3-audio.github.io/a3-system
Suites: forky
Components: main
Signed-By: /usr/share/keyrings/a3-audio.gpg
```

The same as one line, if you prefer a `.list` file (use one form, not both):

```text
deb [signed-by=/usr/share/keyrings/a3-audio.gpg] https://a3-audio.github.io/a3-system forky main
```

## Install

```sh
sudo apt update
sudo apt install a3tunes
```

This installs three programs and a menu entry:

| Name | What it is |
| :--- | :--- |
| `a3tunes-gui` | the window: library, two decks, event editor, 3D sphere, mixer. Menu entry **A3 Tunes** |
| `a3tunes` | the command-line tool, for preparing tracks |
| `a3t` | the tool for the `.a3mkv` file format itself |

The version is the current one in the archive; `apt policy a3tunes` shows it. Update with
`sudo apt update && sudo apt install a3tunes`.

## First run

1. Start **A3 Tunes** from the menu, or run `a3tunes-gui`.
2. Open **Settings...** (top right, or **Ctrl+,**) and press **Add folder...** to add the folder
   with your tracks. Tunes scans it, lists what it finds, and remembers the folder.
3. Double-click a track to open it. An `.a3mkv` shows its stems and events.
4. To open a single file, drop it on the window: WAV, AIFF, FLAC (the original only) or
   `.a3mkv`. A folder dropped on the window is refused with a note: add folders in Settings.
   Tunes plays and separates **44.1 kHz** only.

On the command line:

```sh
a3tunes --help
```

`a3tunes prepare` makes the `.a3mkv` from an audio file, with the stems from a separation
server; `add-waveform`, `add-sections`, `enrich`, `server` and `token` are the other commands. The three
that prepare a library are on [A³ Tunes: prepare a whole library](a3tunes-library.md). How to get a
server, and what has and has not been tested, is on [Stem separation](stem-separation.md).

## Remove it

```sh
sudo apt remove a3tunes
```

Your library, the `.a3mkv` files, any `*.a3events.json` sidecars the rig made, your settings in
`~/.config/a3-tunes` and the cache folder `~/.cache/a3` (locks, loose sets' levels, sidecars a fold set aside;
see {ref}`the cache <a3tunes-cli-cache>`) stay as they are. Delete them by hand if you want them gone.
