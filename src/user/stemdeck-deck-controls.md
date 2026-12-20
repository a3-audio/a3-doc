(stemdeck-deck-controls)=

# StemDeck: the 3D editor on the deck's own controls

On a CDJ-like deck you do not want to reach for the screen every time you
place a shot or step to the next event. This page says which key, encoder or
wheel does what in the 3D editor, so your hands stay on the deck and the
display is for looking.

```{note}
**This is a prototype.** The controls described here are built in StemDeck and
tested on a PC with a keyboard ([below](#stemdeck-deck-controls-keyboard)). The
deck hardware itself is a prototype, and how its panel board is wired to these
functions is still the maintainer's work. Where a control is not built yet, the
page says so. **Touch stays complete**: anything you cannot reach on a key, you
can still do on the screen.
```

The deck is CDJ-like in its layout only. Where the docs name CDJ or Pro DJ
Link, see [trademarks](../ressources/trademarks.md).

The editor works on **`.a3mkv` sets**, like the
[3D event sheet](stemdeck-3d-events.md) this page builds on. Read that page
first if you have never opened the sheet.

(stemdeck-deck-controls-screen)=

## The screen

The deck's screen is wide (1024 x 600). From top to bottom:

1. a strip of eight names over the **eight keys above the display**,
2. the four waveforms, one per stem,
3. the library, or the 3D event sheet in its place,
4. a strip of eight letters over the **eight keys below the display**.

The eight columns are the same width on screen as the keys are apart on the
deck, so each name sits over its own key.

## The eight keys above the display: layers

The top keys switch the layer the body of the screen shows. The names are
**DECK, LIBRARY, STEMS, 3D, FX, CLIPS, SYNC, SETUP**.

| Key | Today |
| :--- | :--- |
| **LIBRARY** | the library. This is where the screen starts |
| **3D** | opens the 3D event sheet on the stem you are editing |
| the other six | **dim, and they do nothing yet** |

A layer shows as lit once its key has taken effect, so the strip always says
what the screen shows. Opening or closing the sheet any other way (the
marker's second tap, the EVENT push) moves the mark too.

Pressing the key of the layer you are already in does nothing. **3D** is not a
toggle: use **LIBRARY** to go back.

## The eight keys below the display: cues A to H

The lower strip shows the letters **A to H**. **This is display only for
now.** The deck has one cue point and no hot cues yet, so the keys are not
bound and the letters carry no colour.

## The 3D block

Ten keys, plus SHIFT, for the editor:

| Key | What it does |
| :--- | :--- |
| **STEM 1** to **STEM 4** | pick the stem you edit. Its markers are the ones EVENT walks, and the shot keys fire on it |
| **ORBIT**, **CROSS**, **RISE**, **SCAT** | fire that shot on the edited stem |
| **REC** | arms recording |
| **UNDO** | one step back |

**A shot is quantised.** It starts on the next bar, so it lands in time without
you hitting the beat. **Hold SHIFT** and it starts **now** instead.

**SHIFT + UNDO** is **redo**.

**REC is one switch for the whole deck.** The same REC is lit on the event strip
and on the sheet. While REC is armed and the deck plays, a shot you fire is
recorded, and so is a path you draw on the sphere. Closing the sheet leaves REC
armed.

## The two encoders

### EVENT: which event

| Action | What it does |
| :--- | :--- |
| **turn** | step through the edited stem's events, in beat order, every kind (shots, positions, widths, resets). It stops at the first and the last one; it does not wrap around |
| **push** | open the 3D sheet on the edited stem, or close it |
| **SHIFT + turn** | **nudge** the selected event by one beat. Each beat is one undo step |

### WERT: the value of that event

WERT is "value". It changes what the selected event has.

| Action | What it does |
| :--- | :--- |
| **turn** | change the **focused value** one step |
| **push** | move the focus to the next value of this event |
| **SHIFT + turn** | the same, in finer steps where there are finer steps |

Which values an event has depends on its kind:

| Event | Values, in the order push cycles them |
| :--- | :--- |
| a shot | **LENGTH**, then **SPEED** |
| a width | **WIDTH** |
| a position, a reset | none: nothing to turn |

**The screen names the focused value.** On the sheet it is the line under the
START and PATH read-outs. The value WERT turns has a ► in front and a frame
around it: `► WIDTH 60°` for a width, or LENGTH and SPEED side by side for a
shot, with the ► on the one that is live. `VALUE –` means this event has
nothing to turn.

Steps:

- **LENGTH and SPEED** step through fixed sets: lengths
  from 1/4 bar to 8 bars, speeds in {ref}`note values <a3tunes-events-notevalues>` from 1/32T to 8 bars, one value a turn.
  SHIFT turns them the same, because nothing lies in between.
- **WIDTH** moves **5 degrees** a click, **1 degree** with SHIFT, between 0
  and 360.

A burst of turns is **one undo step**. After about half a second without a
turn, the next turn starts a new step. Pushing WERT also ends the step.

Selecting another event puts the focus back on that event's first value.

## The joystick: menus and library only

The joystick is for the library and the menus. **It does not point on the
sphere.** The sphere stays touch, so a path you record is always a path you
drew with a finger.

| Move | What it does |
| :--- | :--- |
| **up, down** | scroll the library. It stops at the first and last set. The further you push, the faster it repeats |
| **push** | load the highlighted set, like a double tap on it |
| **left, right** | **nothing yet.** There is no focus between keys to move |

A set loads onto the first deck that is not playing. On the one-deck screen it
loads onto this deck, and it does so even while this deck is playing, as a
double tap does.

## The jog: the playhead while you edit

While **the deck is paused, a set is loaded and the 3D sheet is open**, the
jog **moves the playhead** instead of scratching:

| Action | What it does |
| :--- | :--- |
| **turn** | step the playhead beat by beat. One detent is one step |
| **SHIFT + turn** | step by a bar |

The step is one beat. With **SNAP** on, the sheet's SNAP step is used instead:
1/4 is a beat, 1/8 half a beat, 1/16 a quarter of a beat. The playhead lands on
those lines, so a shot you fire next with REC armed is recorded exactly there. A set without a beat grid
steps half a second a click, and the sheet says `NO GRID`.

The jog **never changes an event**. To move an event, use SHIFT + EVENT.

The jog works as before while the deck plays, with the sheet closed, and in
Grid Adjust.

## Touch

The screen stays complete. On the sheet, by touch:

- the **sphere**: set where a stem starts, and draw a path while REC is armed,
- the view keys **TOP, SIDE, 3D**,
- the stem keys **1 to 4**,
- **WIDTH**, **SNAP**, **DELETE PATH**, **UNDO**, **REDO**, **REC** and **CLOSE**,
- the marker taps that open the sheet.

The keys are written out in [the sheet's page](stemdeck-3d-events.md#what-is-on-the-sheet).
The layer names on the top strip can be tapped as well. The cue letters at the
bottom cannot.

## What is not built yet

- the six other layers: DECK, STEMS, FX, CLIPS, SYNC, SETUP. There is **no
  SETUP layer**. Settings are not reachable by touch on the wide screen yet
- the cues: the lower keys are not bound, and the letters are display only
- the joystick's left and right
- hardware: the deck is a prototype. Which board pin is which key is the
  maintainer's work, and how finely the jog reads has not been tried

(stemdeck-deck-controls-keyboard)=

## Without the hardware

Every function above also has a key on a PC keyboard, so you can learn the
editor or try it without the deck. These keys are for development and may
change.

| Key | Does |
| :--- | :--- |
| **D** / **L** | PLAY on deck A / deck B |
| **S** / **K** | CUE on deck A / deck B (held) |
| **1 2 3 4**, **7 8 9 0** | mute stem 1 to 4 of deck A, deck B |
| **F1** to **F4** | STEM 1 to 4 (the edited stem) |
| **O**, **C**, **R**, **T** | shots ORBIT, CROSS, RISE, SCAT. **SHIFT** = now |
| **A** | REC |
| **Z** / **M** | undo on deck A / deck B |
| **X** / **,** (comma) | redo on deck A / deck B |
| **SHIFT + Z**, **SHIFT + M** | redo as well |
| **G** / **H** | EVENT turn: one event back / on |
| **SHIFT + G**, **SHIFT + H** | nudge the selected event one beat back / on |
| **E** | EVENT push: open or close the sheet |
| **-** / **+** | WERT turn: one step down / up. **SHIFT** = fine |
| **V** | WERT push: the next value |
| **arrow keys** | the joystick. A held arrow repeats |
| **Enter** | the joystick's push |
| **Page Up** / **Page Down** | jog one step back / on, while the sheet is open and the deck is paused. **SHIFT** = a bar |
| **F5** to **F12** | the eight layer keys, left to right (F6 is LIBRARY, F8 is 3D) |

Keys that name no deck (shots, F1 to F4, A, G, H, E, -, +, V, the jog) act on
the deck whose sheet you opened or closed last, deck A at the start. On the
one-deck screen they act on the one deck.

None of the keys work while you type in the search box. While the library
list itself has the keyboard (after you click into it), its own arrow and
Enter handling takes over from the simulated joystick.

On a US keyboard `+` needs SHIFT, so it arrives as a fine step; the keys were
tested in the software and not yet on every keyboard layout.

## Where things are saved

Nothing about this page changes where your events go: the deck writes them
into a small file beside the `.a3mkv`, a second after your last change. See
[Events: where they live](events-where-they-live.md).
