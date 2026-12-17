(signal-flow)=

# Audio signal flow

The audio path of the whole rig, block by block, as read on the rig on 2026-11-10. Each block is drawn as one
or more small diagrams, each of which can be read alone.

**Legend.** Diagrams flow left to right. The colour of a block says which part of the system it belongs to,
in the colours of the original A³ signal-flow drawing. Black lines are audio; red dashed lines are control
(OSC) or clock (PTP, SAP announcements); a black dashed line is an audio path that is not linked or could not
be verified. Framed groups are machines. A label with **(?)** marks something that could not be verified;
each one is listed under *Open points* at the end. "Live" means read on the rig on 2026-11-10 with
`pw-link -l`, `pw-top -b`, `pw-metadata -n settings` and `cat` of configs (read-only). Port names are
exactly as PipeWire/JACK show them.

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  K1["<b>Decks · channels</b><br/>sources, strips"]:::in
  K2["<b>PA</b><br/>main"]:::pa
  K3["<b>Booth</b>"]:::booth
  K4["<b>Phones</b><br/>cue"]:::ph
  K5["<b>I/O</b><br/>Scarlett, AES67"]:::io
  K6["<b>Control</b><br/>OSC, clock"]:::osc
  K7["<b>Other</b><br/>engine, rec, analysis"]:::hw
  K1 ~~~ K2 ~~~ K3 ~~~ K4 ~~~ K5 ~~~ K6 ~~~ K7
  A1[" "]:::hw -->|"audio"| A2[" "]:::hw
  C1[" "]:::hw -.->|"control · clock"| C2[" "]:::hw
  U1[" "]:::hw -.->|"audio, not verified"| U2[" "]:::hw
  linkStyle 7 stroke:#ea6b66,stroke-width:2px
```

---

## 1. Rig overview

Three machines carry audio: a3nuc1 (Core engine, deck A, the Scarlett), a3motionV02 (deck B) and
a3nuc2 (deck C). Decks B and C reach the Core as AES67 streams on the audio network (192.168.9.0/24);
the Core sends one stream back for them (`AES67 Core REC`) that the deck hosts receive for
their recorders. Controllers only send OSC. The overview is drawn in five parts; the Scarlett and
StemDeck-A appear in both of the first two, once where audio leaves them and once where it arrives.

**1a. Into the engine on a3nuc1 (Core + deck A · 192.168.9.10)**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  SRC["Analog sources (?)"]:::in
  SCARI["<b>Scarlett 18i20 3rd Gen</b><br/>USB on a3nuc1"]:::io
  SDA["<b>StemDeck-A</b>"]:::in
  ENG["<b>a3-engine</b>"]:::hw
  SRC --> SCARI
  SCARI -->|"capture 1-8"| ENG
  SDA -->|"JACK, 41 links"| ENG
```

**1b. Out of the engine on a3nuc1, into the room**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  ENG["<b>a3-engine</b>"]:::hw
  SDAR["<b>StemDeck-A</b>"]:::in
  BAN["beat-analyzer"]:::hw
  TXZ["<b>AES67 Core</b><br/>MAIN / BOOTH /<br/>REC / PHONES<br/>(senders)"]:::io
  SCARO["<b>Scarlett 18i20 3rd Gen</b><br/>USB on a3nuc1"]:::io
  PA["PA main 4.1 (?)"]:::pa
  HP["Headphones (?)"]:::ph
  ARC["Analog recorder (?)"]:::hw
  ENG --> SDAR
  ENG --> BAN
  ENG --> TXZ
  ENG -->|"main 1-5,<br/>phones 9-10,<br/>rec 11"| SCARO
  SCARO --> PA
  SCARO --> HP
  SCARO --> ARC
```

**1c. Decks B and C into the Core**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph N3["a3motionV02 · deck B · 192.168.9.23"]
    direction LR
    SDB["<b>StemDeck-B</b><br/>(?) stopped at read time"]:::in
    TXB["<b>aes67-deck-b</b><br/>sender, 41 ch"]:::io
  end
  subgraph N2["a3nuc2 · deck C · 192.168.9.20"]
    direction LR
    SDC["<b>StemDeck-C</b>"]:::in
    TXC["<b>aes67-deck-c</b><br/>sender, 41 ch"]:::io
  end
  subgraph N1["a3nuc1 · Core · 192.168.9.10"]
    direction LR
    RXB["<b>AES67 deck B</b><br/>receiver"]:::io
    RXC["<b>AES67 deck C</b><br/>receiver"]:::io
    ENG["<b>a3-engine</b>"]:::hw
  end
  SDB -->|"(?)"| TXB
  SDC -->|"41 links"| TXC
  TXB -->|"RTP multicast"| RXB
  TXC -->|"RTP multicast"| RXC
  RXB --> ENG
  RXC --> ENG
```

**1d. The Core (a3nuc1 · 192.168.9.10) back to the decks and the booth**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  ENG["<b>a3-engine</b>"]:::hw
  TXZ["<b>AES67 Core</b><br/>MAIN / BOOTH /<br/>REC / PHONES<br/>(senders)"]:::io
  subgraph N2["a3nuc2 · deck C · 192.168.9.20"]
    direction LR
    RXO2["<b>AES67 Core REC</b><br/>receiver"]:::io
    SDC["<b>StemDeck-C</b>"]:::in
  end
  subgraph N3["a3motionV02 · deck B · 192.168.9.23"]
    direction LR
    RXO3["<b>AES67 Core REC</b><br/>receiver"]:::io
    SDB["<b>StemDeck-B</b><br/>(?) stopped at read time"]:::in
  end
  BTH["<b>Booth (?)</b><br/>no receiver found"]:::booth
  ENG --> TXZ
  TXZ -->|"AES67 Core REC,<br/>RTP multicast"| RXO2
  TXZ -->|"AES67 Core REC,<br/>RTP multicast"| RXO3
  TXZ -.->|"AES67 Core BOOTH"| BTH
  RXO2 -->|"rec_L/R"| SDC
  RXO3 -.->|"(?) deck B stopped"| SDB
```

**1e. Control and clock**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  CTL["<b>Controllers</b><br/>Mixer · desk · Motion UI<br/>pro-DJ apps"]:::osc
  subgraph N1["a3nuc1 · Core + deck A · 192.168.9.10"]
    direction LR
    CORE["<b>a3-core</b><br/>Core (OSC)"]:::osc
    ENG["<b>a3-engine</b>"]:::hw
  end
  N2["<b>a3nuc2</b><br/>deck C · 192.168.9.20"]:::hw
  N3["<b>a3motionV02</b><br/>deck B · 192.168.9.23"]:::hw
  CTL -.->|"OSC :9000"| CORE
  CORE -.->|"OSC :9004"| ENG
  CORE -.->|"PTP grandmaster<br/>(ptp4l)"| N2
  CORE -.->|"PTP grandmaster<br/>(ptp4l)"| N3
  linkStyle 0,1,2,3 stroke:#ea6b66,stroke-width:2px
```

Sources: live `pw-link -l`/`pw-top` on a3nuc1, a3nuc2, a3motionV02; `ip -br a` on each; truth
`a3-osc.json` (`hosts`, `aes67_streams`, `listeners`); `systemctl --user is-active` on each host.

---

## 2. One StemDeck deck (one-deck `-bformat` instance, `StemDeck-<X>`)

Four stereo stems pass their stem knob (the "pre-mute block"), then each stem is split into a moving
share (IEM StereoEncoder at the stem's pose) and a steady share (a SteadyBed of four fixed sources),
summed to 3rd-order B-format. The instance exposes exactly 43 output ports (B-format, AUX, cue,
phones) and two inputs (`rec_L/R`); it has no stereo buses.

**2a. Stems into the moving and the steady share**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  FILE["<b>Stem file</b><br/>.a3mkv or loose stems"]:::in
  PLAY["<b>Player</b><br/>4 stereo stems (8 ch)"]:::in
  KNOB["<b>Stem knob</b> (gain)<br/>= pre-mute block"]:::in
  MOT["<b>DeckMotion</b><br/>one-shots, deck 3D"]:::osc
  SENC["<b>Per stem:</b><br/>IEM StereoEncoder<br/>(az / el / width)"]:::in
  SBED["<b>SteadyBed</b><br/>MultiEncoder,<br/>4 bed sources"]:::in
  FILE --> PLAY
  PLAY --> KNOB
  KNOB -->|"moving share<br/>g·x"| SENC
  KNOB -->|"steady share<br/>(1-g)·x"| SBED
  MOT -.->|"pose, g"| SENC
  linkStyle 4 stroke:#ea6b66,stroke-width:2px
```

**2b. The sum to the B-format outputs**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  SENC["<b>Per stem:</b><br/>IEM StereoEncoder"]:::in
  SBED["<b>SteadyBed</b>"]:::in
  MSUM["<b>Main sum</b><br/>order 3 SN3D,<br/>16 ch"]:::in
  MUTE["<b>Stem MUTE</b><br/>after the encoder<br/>(R5)"]:::in
  OBF["bformat_1..16"]:::in
  SENC --> MSUM
  SBED --> MSUM
  MSUM --> MUTE
  MUTE --> OBF
```

**2c. AUX send and recorder**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  KNOB["<b>Stem knob</b> (gain)<br/>= pre-mute block"]:::in
  AUXS["<b>Per-stem</b><br/><b>AUX send</b><br/>0..1"]:::in
  ABUS["<b>AUX bus</b> 16 ch<br/>encoder out + steady<br/>via aux bed"]:::in
  OAUX["aux_1..16"]:::in
  IREC["rec_L / rec_R<br/>(inputs)"]:::hw
  RECF["<b>Recorder</b><br/>24-bit FLAC"]:::hw
  KNOB --> AUXS
  AUXS --> ABUS
  ABUS --> OAUX
  IREC --> RECF
```

**2d. Stem cue**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  KNOB["<b>Stem knob</b><br/>(gain)"]:::in
  CUES["<b>Per-stem</b><br/><b>CUE switch</b><br/>(pre-mute)"]:::ph
  CBED["<b>Cue bed</b><br/>3rd-order sum"]:::ph
  OCUE["cue_1..9<br/>(2nd order)"]:::ph
  PDEC["<b>Binaural-</b><br/><b>Decoder</b><br/>(standalone<br/>use)"]:::ph
  OPH["phones_L /<br/>phones_R<br/>(not linked<br/>on rig)"]:::ph
  KNOB --> CUES
  CUES --> CBED
  CBED -->|"ACN 0..8<br/>only"| OCUE
  CBED --> PDEC
  PDEC --> OPH
```

Sources: `a3-stemdeck/Source/DeckSpatial.h` (stems pre-mute, g·x / (1-g)·x, R5, cue = first 9 ACN, aux
bus, phones decoder), `Outputs.h` (`outputs::oneDeck::layout`, 43 ports, `portName`),
`SpatialLaw.h` (`order = 3`, `bformatChannels = 16`, `stemsPerDeck = 4`), `SteadyBed.h`,
`StemDeckPlayer.h` (pre-mute block, cue send pre-mute), `Recorder.h`, `DeckLinks.h`; live a3nuc1/a3nuc2
(`phones_*` unlinked). The two-deck StemDeck's five stereo buses (1-4 + AUX, `Buses.h`) are the legacy
mode and are not drawn.

---

## 3. Deck-to-Core transport

Deck A is a local JACK client linked straight to the engine. Decks B and C each run a PipeWire
`module-rtp-sink` with 41 channels (MAIN1-16, AUX1-16, CUE1-9) in the PTP group, announced by SAP;
the Core's `module-rtp-sap` turns every session matching `~^AES67 deck ` into a 41-port receiver with a
4 ms buffer, whose ports `engine.json` links onto the engine's deck slot.

**3a. Deck A, local, and deck D**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph HA["a3nuc1 · deck A (local)"]
    direction LR
    SA["<b>StemDeck-A</b><br/>bformat_1..16<br/>aux_1..16<br/>cue_1..9"]:::in
  end
  subgraph HCORE["a3nuc1 · Core"]
    direction LR
    EA["<b>a3-engine</b><br/>deckA_1..16<br/>deckA_aux_1..16<br/>deckA_cue_1..9"]:::hw
    ED["<b>a3-engine</b><br/>deckD_* (?)<br/>mapped to StemDeck-D,<br/>not running"]:::hw
  end
  SA -->|"41 JACK links"| EA
```

**3b. Decks B and C onto the network**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph HB["a3motionV02 · deck B"]
    direction LR
    SB["<b>StemDeck-B</b><br/>(?) stopped"]:::in
    TB["<b>aes67-deck-b</b><br/>'AES67 deck B'<br/>41 ch S24BE<br/>ptime 0.25 ms<br/>sess.latency 1 ms"]:::io
  end
  subgraph HC["a3nuc2 · deck C"]
    direction LR
    SC["<b>StemDeck-C</b><br/>bformat · aux · cue"]:::in
    TC["<b>aes67-deck-c</b><br/>'AES67 deck C'<br/>41 ch S24BE<br/>ptime 0.25 ms<br/>sess.latency 1 ms"]:::io
  end
  subgraph HCORE["a3nuc1 · Core"]
    direction LR
    RB["<b>AES67 deck B</b><br/>receive_MAIN1..16<br/>AUX1..16 · CUE1..9<br/>sess.latency 4 ms"]:::io
    RC["<b>AES67 deck C</b><br/>receive_MAIN1..16<br/>AUX1..16 · CUE1..9<br/>sess.latency 4 ms"]:::io
  end
  SB -->|"(?) 41 links"| TB
  SC -->|"41 links"| TC
  TB -->|"RTP<br/>239.69.150.245:5004"| RB
  TC -->|"RTP<br/>239.69.150.246:5004"| RC
```

**3c. How the Core finds the streams (SAP)**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  TB["<b>aes67-deck-b</b><br/>(deck B)"]:::io
  TC["<b>aes67-deck-c</b><br/>(deck C)"]:::io
  SAPG["<b>SAP/SDP</b><br/>239.255.255.255:9875"]:::osc
  RB["<b>AES67 deck B</b><br/>(Core receiver)"]:::io
  RC["<b>AES67 deck C</b><br/>(Core receiver)"]:::io
  TB -.->|"announce"| SAPG
  TC -.->|"announce"| SAPG
  SAPG -.->|"rule<br/>~^AES67 deck"| RB
  SAPG -.->|"rule<br/>~^AES67 deck"| RC
  linkStyle 0,1,2,3 stroke:#ea6b66,stroke-width:2px
```

**3d. Receivers onto the engine's deck slots**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph HCORE["a3nuc1 · Core"]
    direction LR
    RB["<b>AES67 deck B</b><br/>receive_MAIN1..16<br/>AUX1..16 · CUE1..9"]:::io
    RC["<b>AES67 deck C</b><br/>receive_MAIN1..16<br/>AUX1..16 · CUE1..9"]:::io
    EB["<b>a3-engine</b><br/>deckB_1..16<br/>deckB_aux_1..16<br/>deckB_cue_1..9"]:::hw
    EC["<b>a3-engine</b><br/>deckC_1..16<br/>deckC_aux_1..16<br/>deckC_cue_1..9"]:::hw
  end
  RB -->|"MAIN→deckB_n<br/>AUX→deckB_aux_n<br/>CUE→deckB_cue_n"| EB
  RC -->|"MAIN→deckC_n<br/>AUX→deckC_aux_n<br/>CUE→deckC_cue_n"| EC
```

Sources: live `pw-link -l` on a3nuc1 and a3nuc2; live `~/.config/pipewire/pipewire-aes67.conf` (a3nuc1),
`pipewire-aes67-deck-C.conf` (a3nuc2), `pipewire-aes67-deck-B.conf` (a3motionV02); template
`a3-stemdeck/tools/pipewire-aes67-deck.conf.in` (`sess.latency.msec = 1`, 41 channels); live
`engine.json` `io.jack` (deckA-D maps); truth `aes67_streams.deck` (group base .244, step 1);
`a3-doc/src/ressources/aes67.md`.

---

## 4. Core engine inputs and channel strips

Four channels (N = 4 on the rig); each selects one source: its analog pair or a deck slot. Analog
goes through the stereo strip and is encoded at the channel's position (moving band) plus the shared
steady bed; a deck's 16 B-format channels go through the 16-channel deck strip and are added to the
bus directly. AUX sends feed `enc_fx` and the beat-synced DualDelay, whose output is the FX Return.

**4a. Inputs of `a3-engine` into the channel strips**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  AN["analog_1..8<br/>(Scarlett<br/>capture 1-8)"]:::in
  ANX["analog_9..12<br/>(not linked)"]:::in
  DKB["deckX_1..16<br/>(B-format)<br/>X = A..D"]:::in
  SEL["<b>ChannelSelect</b><br/>per channel: analog pair<br/>or deck k<br/>(channel.source)"]:::in
  CST["<b>ChannelStrip</b><br/>TRIM → 3-band EQ<br/>→ DJ filter → 3D band<br/>(Isolator3) → VOLUME"]:::in
  DST["<b>DeckStrip</b> 16 ch<br/>TRIM → EQ<br/>→ SVF filter → VOLUME"]:::in
  AN -->|"pairs 1/2, 3/4,<br/>5/6, 7/8<br/>→ ch 1-4"| SEL
  DKB --> SEL
  SEL -->|"analog"| CST
  SEL -->|"deck k"| DST
```

**4b. Channel strips into `enc_main` and the phones taps**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  CST["<b>ChannelStrip</b>"]:::in
  DST["<b>DeckStrip</b>"]:::in
  AEB["<b>AmbiEncoderBus</b><br/>IEM MultiEncoder,<br/>order 3"]:::in
  EMAIN["<b>enc_main</b><br/>16 ch"]:::pa
  EPH["<b>enc_phones</b><br/>(block 6)"]:::ph
  CST -->|"moving, at<br/>azimuth/elevation"| AEB
  CST -->|"steady →<br/>bed sources"| AEB
  AEB --> EMAIN
  DST -->|"16 ch post-VOLUME,<br/>added directly"| EMAIN
  CST -->|"pre-VOLUME /<br/>post-VOLUME taps"| EPH
  DST -->|"pre-VOLUME /<br/>post-VOLUME taps"| EPH
```

**4c. AUX sends and the FX Return**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  CST["<b>ChannelStrip</b>"]:::in
  DST["<b>DeckStrip</b>"]:::in
  DKA["deckX_aux_1..16"]:::in
  DST2["<b>2nd DeckStrip</b><br/>on the channel's controls,<br/>VOLUME at unity"]:::in
  EFX["<b>enc_fx</b>"]:::in
  DDL["<b>IEM DualDelay</b>, 2nd order<br/>BEAT · FEEDBK · COLOR · SPREAD"]:::in
  RET["<b>FX Return</b><br/>× RETURN"]:::in
  CST -->|"× AUX send"| EFX
  DST -->|"× AUX send"| EFX
  DKA --> DST2
  DST2 --> EFX
  EFX --> DDL
  DDL --> RET
```

Sources: `a3-core/PROGRAM.md` (Plan 4a: Channels, Buses, FX Return, delay page, Orders), `src/a3-engine/Engine.h`
(graph comment), `ChannelStrip.h`, `DeckStrip.h`, `AmbiEncoderBus.h`; live `engine.json` (`channels 4`,
`analogPairs [1,2,3,4]`, `analogInputs 12`, `filterKind svf`); live `pw-link -l` (only `analog_1..8` linked).
A deck channel ignores positions, 3D, FREQ and Q (PROGRAM.md), except one on a deck in stereo mode, which
plays through the analog strip and takes them as an analog channel does. Block 6 shows what happens to the
taps into `enc_phones`.

---

## 5. Core spatial mixing and outputs

`enc_main` plus the FX Return feeds three decoders: main and booth (IEM SimpleDecoder, AllRAD 4.1,
3rd order) and rec (IEM BinauralDecoder, 2nd order). Main and booth pass MASTER/BOOTH, then the
calibration trim and gate; every output port goes both to the Scarlett (where mapped) and to its own
AES67 stream.

**5a. Bus, decoders, gains**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  EMAIN["<b>enc_main</b><br/>order 3, 16 ch"]:::pa
  RET["<b>FX Return</b>"]:::in
  BUS["<b>main bus</b><br/>= enc_main + FX Return"]:::pa
  DMAIN["<b>SimpleDecoder main</b><br/>tops ±45°, ±135°,<br/>sub on ch 1 (150 Hz)"]:::pa
  DBOOTH["<b>SimpleDecoder booth</b><br/>same 4.1 layout"]:::booth
  DREC["<b>BinauralDecoder rec</b><br/>(2nd order)"]:::hw
  MAS["<b>MASTER</b><br/>(master.volume)"]:::pa
  BOO["<b>BOOTH</b><br/>(master.booth)"]:::booth
  TMAIN["<b>trim main</b><br/>−30 dB + gate"]:::pa
  TBOOTH["<b>trim booth</b><br/>−30 dB + gate"]:::booth
  TREC["<b>trim rec</b><br/>0 dB, never gated"]:::hw
  EMAIN --> BUS
  RET --> BUS
  BUS --> DMAIN
  BUS --> DBOOTH
  BUS --> DREC
  DMAIN --> MAS
  DBOOTH --> BOO
  MAS --> TMAIN
  BOO --> TBOOTH
  DREC --> TREC
```

**5b. Output ports, Scarlett and streams**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  TMAIN["<b>trim main</b>"]:::pa
  TBOOTH["<b>trim booth</b>"]:::booth
  TREC["<b>trim rec</b>"]:::hw
  PMAIN["main_sub,<br/>main_top_1..4"]:::pa
  PBOOTH["booth_sub,<br/>booth_top_1..4"]:::booth
  PREC["rec_L, rec_R<br/>(block 7)"]:::hw
  SCAR["<b>Scarlett 18i20</b><br/>outputs"]:::io
  SMAIN["<b>AES67 Core MAIN</b><br/>5 ch SUB,T1-T4<br/>239.69.200.1"]:::io
  SBOOTH["<b>AES67 Core BOOTH</b><br/>5 ch · 239.69.200.2"]:::io
  NOB["booth speakers (?)"]:::booth
  PA["PA main 4.1 (?)"]:::pa
  TMAIN --> PMAIN
  TBOOTH --> PBOOTH
  TREC --> PREC
  PMAIN -->|"playback 1-5<br/>(sub, T1-T4)"| SCAR
  PMAIN --> SMAIN
  PBOOTH --> SBOOTH
  PBOOTH -.->|"no analog<br/>output linked"| NOB
  SCAR --> PA
```

Sources: `PROGRAM.md` (Outputs, Orders, Gate), `Engine.h`, `Engine.cpp` `decode()` (busMain += busFx;
main/booth/rec from busMain); `data/spatial/main.decoder.json` and `booth.decoder.json` (loudspeakers at
az 45, −45, −135, 135, el 0, on decoder channels 2-5; imaginary ±90° el), `main.parameters.json`
(`swMode 1`, `swChannel 1`, low/high pass 150 Hz), `variant.json` ("Default 4.1"); live `engine.json`
(`trimsDb` main −30, booth −30, phones 0, rec 0; `spatial` both `/usr/share/a3-engine/spatial`); live
`pw-link -l` (main → `playback_AUX0..4`, booth only → `rtp-sink-core-booth`); live a3nuc1
`pipewire-aes67.conf` (Core senders: 5/5/2/2 ch, ptime 0.5 ms, sess.latency 3 ms, S24BE).

---

## 6. Cue and phones path

The phones bus collects each channel's pre-VOLUME tap (when its CUE is on) and post-VOLUME tap,
weighted by the CUE↔MIX knob, the delay's output (with RETURN on the mix side, and as a PFL when the
return's cue is on), and every deck's 9-channel stem cue. One 2nd-order BinauralDecoder renders it;
the headphone EQ is off on the rig.

**6a. What goes into `enc_phones`**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph DECKS["StemDeck-A..D"]
    direction LR
    SCUE["<b>cue_1..9</b><br/>cued stems, ACN 0..8,<br/>pre-mute"]:::ph
  end
  CHPRE["channel<br/>pre-VOLUME tap"]:::in
  CHPOST["channel<br/>post-VOLUME tap"]:::in
  DDL["<b>DualDelay</b><br/>output"]:::in
  WSC["× cueWeight (CUE↔MIX),<br/>on a channel or not"]:::ph
  WCUE["× cueWeight"]:::ph
  WMIX["× mixWeight"]:::ph
  WRET["× (RETURN × mixWeight<br/>+ cueWeight<br/>if aux-return.cue)"]:::ph
  EPH["<b>enc_phones</b><br/>order 3; decoder<br/>reads ACN 0..8"]:::ph
  SCUE -->|"deckX_cue_1..9, local<br/>or AES67 CUE1..9"| WSC
  CHPRE -->|"channel.cue on"| WCUE
  CHPOST --> WMIX
  DDL --> WRET
  WSC --> EPH
  WCUE --> EPH
  WMIX --> EPH
  WRET --> EPH
```

**6b. The phones decoder and gains**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  EPH["<b>enc_phones</b>"]:::ph
  BDEC["<b>BinauralDecoder</b><br/><b>phones</b><br/>2nd order,<br/>KU100 HRIR<br/>phonesHeadphoneEq<br/>off"]:::ph
  PHV["<b>PHONES</b><br/>(master.<br/>phones-volume)"]:::ph
  PHT["<b>trim phones</b><br/>0 dB + gate"]:::ph
  PPH["phones_L,<br/>phones_R"]:::ph
  EPH --> BDEC
  BDEC --> PHV
  PHV --> PHT
  PHT --> PPH
```

**6c. Phones outputs**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  PPH["phones_L,<br/>phones_R"]:::ph
  SCAR["<b>Scarlett 18i20</b>"]:::io
  SPH["<b>AES67 Core PHONES</b><br/>2 ch · 239.69.200.4"]:::io
  HP["Headphones (?)"]:::ph
  PPH -->|"playback 9-10"| SCAR
  PPH --> SPH
  SCAR --> HP
```

Sources: `Engine.h` (enc_phones and phones lines), `Engine.cpp` (`addStemCues`, cue/mix/returnCue weights),
`PROGRAM.md` (Stem cue R13, Orders: headphone decoders 2nd order, KU100 data), `EngineConfig.h`
(`phonesHeadphoneEq` "off" or an IEM headphone model); live `engine.json` (`phonesHeadphoneEq: "off"`,
phones → `system:playback_9/10`); live `pw-link -l` (`phones_L/R` → `playback_AUX8/9` and
`rtp-sink-core-phones`); truth (`channel.cue`, `master.phones-mix`, `master.phones-volume`, `aux-return.cue`).

---

## 7. REC path

`rec_L/R` (the binaural rec decoder, block 5) fans out to five places: the Scarlett, StemDeck-A's
recorder, the beat-analyzer's tempo input (left only) and the `AES67 Core REC` stream (the one the deck
hosts receive for their recorders). The legacy 12-channel stream `AES67 <host> out` that used to carry REC is
gone; `rec_L/R` reach the REC sender like every other Core stream, through the stream table.

**7a. On a3nuc1**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  PREC["<b>a3-engine</b><br/>rec_L / rec_R"]:::hw
  SCAR["<b>Scarlett 18i20</b><br/>out 11"]:::io
  ARC["Analog recorder (?)"]:::hw
  SDA["<b>StemDeck-A</b><br/>rec_L/R → FLAC"]:::in
  BAN["beat-analyzer:bpm_1"]:::hw
  TXR["<b>rtp-sink-core-rec</b><br/>'AES67 Core REC'<br/>2 ch · 239.69.200.3<br/>sess.latency 3 ms"]:::io
  PREC -->|"L and R both<br/>onto playback 11"| SCAR
  SCAR --> ARC
  PREC --> SDA
  PREC -->|"rec_L only"| BAN
  PREC --> TXR
```

**7b. To the deck hosts**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  TXR["<b>rtp-sink-core-rec</b><br/>'AES67 Core REC'"]:::io
  subgraph HC["a3nuc2"]
    direction LR
    RXC["<b>AES67 Core REC</b><br/>receive_L/R<br/>sess.latency 12 ms"]:::io
    SDC["<b>StemDeck-C</b><br/>rec_L/R → FLAC"]:::in
  end
  subgraph HB["a3motionV02"]
    direction LR
    RXB["<b>AES67 Core REC</b><br/>(receiver)"]:::io
    SDB["<b>StemDeck-B</b><br/>rec_L/R"]:::in
  end
  TXR -->|"RTP multicast"| RXC
  TXR -->|"RTP multicast"| RXB
  RXC --> SDC
  RXB -.->|"(?) StemDeck-B<br/>stopped"| SDB
```

Sources: `pw-link -l` on a3nuc1 as read on 2026-11-17 (`rec_L/R` → `StemDeck-A:rec_L/R`, `playback_AUX10`,
`beat-analyzer:bpm_1`, `rtp-sink-core-rec:send_L/R`); the deck hosts' links as `a3-stemdeck/data/links-aes67.json`
now names them (`AES67 Core REC:receive_L/R` → `StemDeck:rec_L/R`; not yet read live after the change);
`PROGRAM.md` (beat-analyzer link, P39); live `engine.json` (`rec_L`, `rec_R` → `system:playback_11`);
`a3-stemdeck/tools/pipewire-stemdeck-aes67.conf.in` (rule `~^AES67 Core `, 12 ms);
`a3-stemdeck/Source/Recorder.h`.

---

## 8. Clock and sync

One sample clock: the Scarlett drives a3nuc1's graph; `a3-core --role clock` steers the audio port's
PTP hardware clock to it, ptp4l on the Core serves it as grandmaster, and the deck hosts' PipeWire
graphs are driven by `PTP0-Driver` from their PTP-locked clocks. The beat clock (BTrack on the rec
signal) and StemDeck's Pro DJ Link are tempo, not sample clock.

**8a. On a3nuc1: the Scarlett drives the graph and is measured**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  SCAR["<b>Scarlett 18i20</b><br/>(ALSA driver)<br/>quantum 64<br/>@ 44100 Hz"]:::io
  PROF["<b>pw-profiler -J</b><br/>(10 ms records)"]:::hw
  CLK["<b>a3-clock</b><br/>--role clock<br/>LOCKED"]:::osc
  G1["engine, StemDeck-A,<br/>receivers, senders<br/>follow the Scarlett"]:::hw
  SCAR -.->|"driver clock<br/>records"| PROF
  PROF -.-> CLK
  SCAR -.->|"drives graph"| G1
  linkStyle 0,1,2 stroke:#ea6b66,stroke-width:2px
```

**8b. On a3nuc1: the clock steers PTP**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  CLK["<b>a3-clock</b><br/>--role clock<br/>LOCKED"]:::osc
  PHC["<b>PHC</b><br/>/dev/ptp0<br/>on enp5s0"]:::osc
  PTPM["<b>ptp4l@enp5s0</b><br/>MASTER<br/>free_running"]:::osc
  CLK -.->|"clock_adjtime<br/>ADJ_FREQUENCY"| PHC
  PHC -.-> PTPM
  linkStyle 0,1 stroke:#ea6b66,stroke-width:2px
```

**8c. Sample clock to the deck hosts**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  subgraph N1["a3nuc1"]
    direction LR
    PTPM["<b>ptp4l@enp5s0</b><br/>MASTER<br/>free_running"]:::osc
  end
  subgraph N2["a3nuc2 / a3motionV02"]
    direction LR
    PTPS["<b>ptp4l@enp5s0</b><br/>/ ptp4l@eth0"]:::osc
    PTPD["<b>PTP0-Driver</b><br/>clock.system.ptp0<br/>resync 1.5 ms<br/>quantum 64 @ 44100"]:::osc
    DECK["aes67-deck-c / -b,<br/>StemDeck-C,<br/>AES67 Core REC<br/>receiver"]:::hw
  end
  PTPM -.->|"PTP 224.0.1.129<br/>:319/:320"| PTPS
  PTPS -.-> PTPD
  PTPD -.->|"drives graph"| DECK
  linkStyle 0,1,2 stroke:#ea6b66,stroke-width:2px
```

**8d. Tempo** (all on a3nuc1 except StemDeck, which runs on a3nuc2 / a3motionV02)

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  RECL["<b>a3-engine</b><br/>rec_L"]:::hw
  BAN["<b>beat-analyzer</b><br/>(BTrack)"]:::hw
  SDT["<b>StemDeck</b><br/>Pro DJ Link<br/>(tempo master option)"]:::in
  CORE["<b>Core</b><br/>tempo follower"]:::osc
  ENGD["<b>engine</b><br/>DualDelay tempo"]:::in
  PDJ["Pro DJ Link<br/>network"]:::osc
  RECL -->|"bpm_1 (audio)"| BAN
  BAN -.->|"/beat"| CORE
  SDT -.->|"/stemdeck/deck/tempo"| CORE
  CORE -.->|"/delay/bpm<br/>(?) inputs"| ENGD
  SDT -.->|"prolink<br/>:50000-50002"| PDJ
  linkStyle 1,2,3,4 stroke:#ea6b66,stroke-width:2px
```

Sources: `PROGRAM.md` ("The one clock: --role clock", "Block on PipeWire"); live a3nuc1
`$XDG_RUNTIME_DIR/a3/clock.json` (`master scarlett-ptp`, `health locked`, `frequencyPpm 14.37`,
`errorNs 594`) and `/run/a3/ptp-state.json` (`MASTER`); live `pw-top` (a3nuc1: Scarlett input node drives
at quantum 64, PTP0-Driver idle; a3nuc2 and a3motionV02: PTP0-Driver drives at 64); live
`pw-metadata` (all three: `clock.rate 44100`, `clock.quantum 64`, `force-quantum 0`); live
`pipewire-stemdeck-aes67.conf` (PTP0-Driver, `resync.ms 1.5`); `pgrep ptp4l` on the deck hosts; live
`20-a3-profiler.conf`; truth (`ptp4l.event/general`, `beat`, `stemdeck.tempo`, `delay.bpm`,
`prolink.*`, `clockmode`); `CLAUDE.md` (beat-analyzer clock modes 0/1/2).

---

## 9. Control paths that move audio parameters (OSC, not audio)

Every controller talks only to Core (`core.osc`, UDP 9000); Core passes what the engine needs on
`engine.osc` (loopback 9004) and switches StemDeck instances on `stemdeck.osc` (7780 + deck − 1).
Positions only move analog channels; a deck's movement is StemDeck's own.

**9a. Commands**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  MIX["<b>A³ Mixer</b>"]:::osc
  DESK["<b>desk</b><br/>pro-DJ apps"]:::osc
  MOT["<b>Motion UI</b>"]:::osc
  CORE["<b>Core</b><br/>:9000"]:::osc
  ENG["<b>a3-engine</b>"]:::hw
  SDK["<b>StemDeck-A..D</b>"]:::in
  MIX -.->|"gain, eq, volume, aux-send,<br/>cue, filter, master.*"| CORE
  DESK -.->|"same words,<br/>channel.stem.push"| CORE
  MOT -.->|"azimuth, elevation,<br/>3d, filter freq/q"| CORE
  CORE -.->|"engine.osc :9004: strips,<br/>positions, channel.source,<br/>delay.*, engine.open"| ENG
  CORE -.->|"stemdeck.osc 7780 + k−1:<br/>stemdeck.3d, bus switches"| SDK
  linkStyle 0,1,2,3,4 stroke:#ea6b66,stroke-width:2px
```

**9b. What comes back**

```mermaid
flowchart LR
  classDef in fill:#fffc31,stroke:#000,stroke-width:1px,color:#000
  classDef pa fill:#f0a30a,stroke:#000,stroke-width:1px,color:#000
  classDef booth fill:#fa6800,stroke:#000,stroke-width:1px,color:#000
  classDef ph fill:#60a917,stroke:#000,stroke-width:1px,color:#000
  classDef io fill:#00d9c0,stroke:#000,stroke-width:1px,color:#000
  classDef osc fill:#bf1363,stroke:#000,stroke-width:1px,color:#fff
  classDef hw fill:#fff,stroke:#000,stroke-width:1px,color:#000
  ENG["<b>a3-engine</b>"]:::hw
  CORE["<b>Core</b><br/>:9000"]:::osc
  MIX["<b>A³ Mixer</b>"]:::osc
  MOT["<b>Motion UI</b>"]:::osc
  ENG -.->|"engine.hello,<br/>deck audio state"| CORE
  ENG -.->|"/vu bundles →<br/>core.vu-relay :9003"| CORE
  CORE -.->|"/vu, lamps, relays"| MIX
  CORE -.->|"/vu, relays"| MOT
  linkStyle 0,1,2,3 stroke:#ea6b66,stroke-width:2px
```

Sources: truth `a3-osc.json` (`listeners`, `routes`, `addresses`: `channel.*`, `master.*`,
`channel.azimuth/elevation/3d` from motion, `channel.source`, `aux-return.delay.*`, `engine.open`,
`engine.hello`, `engine.deck-audio`, `stemdeck.3d`, `stemdeck.bus`); `PROGRAM.md` (positions on
`engine.osc` 9004; deck channel ignores positions/3D/FREQ/Q; /vu meters).

---

## Latency budget

| Stage | Value | Kind | Source |
|---|---|---|---|
| PipeWire block, all three hosts | 64 frames @ 44.1 kHz = 1.45 ms | configured | live `pw-metadata`, `engine.json` `blockSize 64` |
| Core digital round trip (Scarlett S/PDIF loop) at Block 64 | 212 samples = 4.8 ms | measured (2026-11-06) | `PROGRAM.md` "Block on PipeWire" |
| same at Block 128 (before) | 343 samples = 7.8 ms | measured | `PROGRAM.md` |
| Deck sender (B, C) | `sess.latency.msec` 1 ms, packet 0.25 ms | configured | live deck-B/C confs, template |
| Core deck receiver | `sess.latency.msec` 4 ms (2 and 3 ms crackled at Block 64) | configured | live a3nuc1 conf, `PROGRAM.md` |
| Deck → Core, calculated | 7.3 ms | calculated, assumes a 3 ms sender | `PROGRAM.md` STATUS row |
| Core senders (MAIN/BOOTH/REC/PHONES, `out`) | `sess.latency.msec` 3 ms, packet 0.5 ms | configured | live a3nuc1 conf |
| Deck host receive of `AES67 Core REC` | `sess.latency.msec` 12 ms | configured | live a3nuc2 / a3motionV02 conf |
| Deck → Core end to end, Core → booth | — | not measured | — |

---

## Open points

1. **Deck B audio**: `stemdeck@B` was inactive on a3motionV02 at read time (sender `a3-aes67-deck@B` and
   `stemdeck-aes67` active). Its links into `aes67-deck-b` and from `AES67 Core REC` are assumed to
   match deck C's.
2. **Deck D**: `engine.json` maps `deckD_*` to a local `StemDeck-D` on a3nuc1; no such client ran, and
   which host would play deck D was not checked.
3. **What is plugged into the Scarlett**: the port mapping is verified (capture 1-8 → analog_1..8;
   out 1-5 main, 9-10 phones, 11 rec, 12 round-trip loop), but the PA, headphones, analog recorder and
   analog sources behind them are not.
4. **Booth**: no analog output is linked (`booth_*` only to `AES67 Core BOOTH`), and neither deck host
   receives any `AES67 Core *` stream. The booth zone is sent as a stream; which receiver plays it is up
   to the installation.
5. **Deck internals**: whether a one-deck instance applies a deck fader, and whether MUTE also acts on
   the AUX and cue buses (the cue is pre-mute by design), was not checked in code.
6. **Core's tempo follower**: which inputs it uses for `/delay/bpm` (`/beat` from the analyzer, deck
   tempo, or both) was not read.
7. **analog_9..12**: the engine has 12 analog inputs, only 1-8 are linked. The stale `return stereo`
   row was removed from `aes67.md`.
8. **rec on one output**: `rec_L` and `rec_R` both go to Scarlett out 11 (L+R summed), verified live
   and in `engine.json`; the maintainer corrects this in the engine configuration.
9. **Small source drifts**: the live round-trip loop is channel 12/12 (`PROGRAM.md` names 11 as the
   default); `PROGRAM.md`'s 7.3 ms deck-to-Core calculation assumes a 3 ms sender while the shipped and
   live sender is 1 ms; `PROGRAM.md` puts MASTER after the decoder, `Engine.h` before (linear gain, no
   audible difference).
10. **Mermaid syntax**: no Mermaid CLI is installed locally (`mmdc` absent; adding it would be a new
    dependency); the diagrams were checked by rendering them in a browser with Mermaid 11.
