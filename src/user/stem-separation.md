<!-- SPDX-FileCopyrightText: 2026 Raphael Eismann and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
(stem-separation)=

# Stem separation

You have a track and want its four stems: low, tops, music, vocals. **A³ Tunes** makes them on a
**separation server** that you run or rent. This page shows how to get one and how to point Tunes
at it. The older command-line route is described in [A³ Stem Separator](stem-separator.md).

```{admonition} Status, 2026-12-01
:class: warning
Checked so far: the published image `ghcr.io/a3-audio/a3-stem-separator:03.5` can be pulled with
`podman pull` from outside, it deploys on Modal, and `warm` fetches the three `space4` models into
the volume (a second run finds all three present). A first real run from the Tunes window worked:
a track of 6:56 minutes was dragged in and separated on Modal, which took about five and a half
minutes, the analysis took about one minute more, then the four stems played back cleanly and a
speaker layout could be created. That is one run on one track, so read the times as a first
measurement, not as a promise: the separation ran a little faster than the track plays.

**Not checked yet:** request limits and the cold start on Modal as separate measurements, a
separation from the installed package (the first run used a build from the source tree), tracks
of other lengths, and TLS through a proxy. Treat those parts of the recipes below as the intended
way, not as a tested one.
```

## What happens to your track

1. Tunes uploads **one track**, once, as the stereo original, to the server address you entered. A³ does
   not receive it.
2. The server first returns the **beat grid and hot cue suggestions**. Tunes writes the set at once, with the
   original, the grid and the cues, so you can **play it while the stems are still being made**. It shows
   **stems missing** until they arrive.
3. When the server is done, it returns four stems as 24-bit FLAC files. Tunes adds them to the same set and
   makes the 3D events from them. If this step fails, the set stays playable and
   `a3tunes prepare` with the same track and `--out` adds the stems; dropping the track again does the same
   in the window.
4. The server deletes the track and its stems after you have downloaded them, or one hour after the
   separation at the latest.

While it is processed, the **privacy and data terms of whoever runs the server** apply. On Modal or
any other provider, those are that provider's terms. Modal stores uploads above 2 MiB in its own
storage in the US; see Modal's terms for retention.

## Models and their licences

The default model set is **space4**. It uses model weights published for non-commercial use:
DrumSep is licensed CC BY-NC-SA 4.0, and SCNet is trained on MUSDB18-HQ (research use). **Check
each model's terms before you use its stems commercially.** You can choose another model set or
attach your own models on your server. The image holds no model weights; the server downloads them
from their original hosts.

## Who runs the server

| You have | Use |
| :--- | :--- |
| A PC with an NVIDIA GPU | [Your own PC](#stem-separation-own) |
| A rented GPU machine that takes a container image (a dedicated server, an hourly GPU cloud) | [A rented GPU host](#stem-separation-own) |
| A Modal account | [Modal](#stem-separation-modal) |

Tunes needs no Python and no Docker: it only talks to the server's address. Docker (or podman) and
the Modal client are needed only on the machine where you set the server up.

(stem-separation-own)=

## Your own GPU PC or a rented GPU host

The host needs an NVIDIA GPU with a recent driver (R580 or newer, not yet verified), the NVIDIA
container toolkit, docker or podman, 16 GB RAM and about 20 GB of disk.

```
VERSION=03.5
TOKEN=$(openssl rand -hex 32); echo "$TOKEN"
docker volume create a3sep-weights
docker run -d --name a3sep --restart unless-stopped --gpus all \
  -p 127.0.0.1:8000:8000 -v a3sep-weights:/weights -v a3sep-data:/data \
  -e A3SEP_TOKEN="$TOKEN" ghcr.io/a3-audio/a3-stem-separator:$VERSION
docker exec a3sep a3sep-warm --set space4
```

- `echo "$TOKEN"` prints the token once: you enter it in Tunes below. Use the image's version
  number, never `latest`.
- `a3sep-warm` fetches the model weights once, so the first track does not wait for them.
- With podman, use `--device nvidia.com/gpu=all` instead of `--gpus all`.
- The token goes into the server only through the environment (`A3SEP_TOKEN`). To keep it out of
  your shell history, write `A3SEP_TOKEN=...` into a file only you can read and pass
  `--env-file that-file` instead of `-e`. Without a token the server does not start.
- **Your own PC:** that is all. In Tunes the address is `http://127.0.0.1:8000`.
- **A rented host:** the image speaks plain HTTP, so put a TLS proxy in front, for example Caddy
  with only ports 80 and 443 open, and use its `https://` address in Tunes:

  ```
  sep.example.org {
      request_body { max_size 40MB }
      reverse_proxy 127.0.0.1:8000
  }
  ```

Tunes accepts plain `http://` only for `localhost` and private addresses (192.168.x.x and the
like). Anything else must be `https://`.

(stem-separation-modal)=

## Modal

Modal runs the same image on a rented GPU and bills it per second while it runs. The deploy is a
Python script, so run it from any machine with the Modal client (not the Tunes machine, unless you
want to). You need the file `service/modal_serve.py` from
[a3-stem-separator](https://github.com/a3-audio/a3-stem-separator).

```
pip install modal && modal setup
modal secret create a3-separator A3SEP_TOKEN=$(openssl rand -hex 32)
A3SEP_IMAGE=ghcr.io/a3-audio/a3-stem-separator:03.5 modal deploy service/modal_serve.py
A3SEP_IMAGE=ghcr.io/a3-audio/a3-stem-separator:03.5 modal run service/modal_serve.py::warm --model-set space4
```

- The secret holds the token. To see it, run the `openssl rand -hex 32` part on its own first,
  note the result and put that value into the command; you need it in Tunes.
- `modal deploy` prints the server address, of the form
  `https://<workspace>--a3-stem-separator-serve.modal.run`.
- `warm` fetches the model weights once into a Modal volume; the volume keeps them. Both commands
  need `A3SEP_IMAGE`, because the script reads it when the file is loaded, also for `modal run`.
- The deployment is limited to **one container**, because the server keeps its jobs in memory and
  a second container would not know the first one's jobs.

## Point Tunes at the server

In the GUI: **Settings**, **SEPARATION**. Enter the server address and the token, then press
**Check connection**. A working connection reports the image version, the GPU and the model sets.

On the command line:

```
a3tunes server set https://sep.example.org
a3tunes token set
a3tunes server check
a3tunes token check
```

`token set` asks for the token and does not echo it. `server check` shows what the server offers,
never the token. `token check` tells you where the token was found.

Then prepare a track:

```
a3tunes prepare track.flac --out ~/Music/prepared
```

`prepare` also takes `--models <set>` (a model set other than the default), `--endpoint <url>`
(use this server for this run only), `--dry-run` (show what would happen, upload nothing), `--force`,
`--no-enrich` (do not fill genre, label and year) and `--no-key` (do not look for the musical key; see
{ref}`the musical key <a3tunes-library-key>`). It ends with exit status 4 when the set is written but its stems are
missing: run the same command again.

`--separator-tool` separates with the `stemseparator` program on your own Modal account instead of the
server, as before; give it `--tools-dir` if the program lives elsewhere.

## What it costs

Tunes shows an **estimate** only: **the provider's bill is what counts.**

- **Your own PC:** nothing per track.
- **A dedicated or hourly GPU host:** the host's own price, whether or not you separate anything.
- **Modal:** per GPU second. One track costs the separation itself plus the time the GPU container
  is up while the file uploads, its cold start, the idle time before it shuts down and, once,
  fetching the weights if you did not run `warm`. Tunes' estimate for Modal leaves upload time
  and idle time out.

The estimate assumes about 0.3 GPU seconds per second of audio for each model pass (a figure that
has **not been measured** yet), and Tunes replaces it with its own measurement once your server has
run some jobs. Prices are not given here: take them from your provider.

## Updating Tunes or the server

Tunes and the server image talk **API v1**. Tunes accepts a server with API major version 1 and a
minor version at least as new as the one it was built for. Otherwise it refuses and tells you
which image version to run, for example "run image 03.5 or newer".

- **Update the server image** (a new `VERSION` in the lines above): safe within API v1. New model
  sets, fields and endpoints are minor additions; Tunes keeps working.
- **Update Tunes first:** if the server is older than that Tunes needs, Tunes says so. Update the
  image.
- A change that would break Tunes gets a new path (`/v2/`). The image then serves `/v1/` beside
  it for at least one A³ release, so you have that long to update Tunes.

Tunes records the image version in the track's metadata.

## Troubleshooting

| Symptom | What to do |
| :--- | :--- |
| The server rejected the token | The token in Tunes differs from the server's `A3SEP_TOKEN`. `a3tunes token set` |
| Plain `http://` refused | Only localhost and private addresses may use it. Put a TLS proxy in front |
| The server is warming up | It is fetching the model weights. Wait, or run `a3sep-warm` / `warm` once beforehand |
| The server is busy | Its queue is full. Tunes retries; try again later |
| Too long | The server separates tracks up to 20 minutes |
