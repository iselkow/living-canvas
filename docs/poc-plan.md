# living-canvas POC plan

The POC turns a kid's colored-in fish sheet into a fish swimming in an ocean
scene on the Google TV, built in about 8 hours. A phone photographs the sheet,
the Raspberry Pi cuts out the fish, and a web page shown on the TV animates
every fish submitted so far.

- **In scope:** one printable fish sheet, phone capture through a web page,
  processing and web serving on the Pi, one scene (ocean) in a browser on the
  Google TV.
- **Out of scope for now:** more creatures, more scenes, free-form drawings, a
  projector, an iPad kiosk. The sheet and scene registries and the pluggable
  masking step leave room for all of them.

## System

```
 Colored fish sheet ──photo──> Phone (upload page) <──> Raspberry Pi 4 ──polls──> Google TV
                                                        ├─ Flask app (API + pages)    (browser app,
                                                        ├─ Pipeline (OpenCV)           /scene/ocean)
                                                        └─ data/ (photos, PNGs, JSON)
                                                              ^
                                            Laptop (Claude Code + git) ── deploy.sh (rsync over SSH)
```

The Pi is the only server: the phone and the TV are browsers pointed at it, and
the laptop only deploys code to it.

## Progress

- [ ] Phase 0: Fresh Pi setup
- [ ] Dev setup (uv, git, CLAUDE.md reviewed)
- [ ] Phase 1: Fish sheet and pipeline
- [ ] Phase 2: Phone upload page
- [ ] Phase 3: Ocean scene on the Google TV
- [ ] Phase 4: Run on the Pi
- [ ] First run with the kids

## Phase 0: Fresh Pi setup (about 1 hour)

Goal: a headless Pi you reach from the laptop over SSH. Writing a new OS image
wipes the old card.

1. Install Raspberry Pi Imager (2.0) from https://www.raspberrypi.com/software/
2. If you have no SSH key: `ssh-keygen -t ed25519` (public key:
   `~/.ssh/id_ed25519.pub`).
3. Device: Raspberry Pi 4.
4. OS: Raspberry Pi OS Lite (64-bit), under "Raspberry Pi OS (other)".
5. Storage: the SD card (double-check; it is erased).
6. Customise: hostname `living-canvas`, username + password, Wi-Fi + country
   US, time zone America/New_York, SSH with public-key auth (paste the
   `.pub`).
7. Write, eject, insert, power on. First boot takes 2-3 minutes.
8. `ssh <user>@living-canvas.local` (or use the IP from the router's device
   list).
9. Check: `cat /proc/device-tree/model`, `free -h`, `uname -m` (expect
   `aarch64`).
10. `sudo apt update && sudo apt full-upgrade -y && sudo reboot`
11. `sudo apt install -y git rsync curl`
12. Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`, then log
    out and back in (or `source ~/.local/bin/env`). Check: `uv --version`.
    uv lands in `~/.local/bin/uv`; it creates the venv itself, so
    `python3-venv` is not needed.
13. Add a DHCP reservation for the Pi in the router.

**Done when:** SSH logs in without a password, `uname -m` says `aarch64`, and
`uv --version` works.

## Phase 1: Fish sheet and pipeline (about 2.5 hours)

The riskiest phase: do it first, on the laptop, against real photos.

### The sheet

1. `scripts/make_sheet.py` generates from one set of coordinates:
   - `sheets/fish/fish.svg`: Letter page, four ArUco markers (`DICT_4X4_50`,
     IDs 0-3 clockwise from top-left, about 25 mm with a white border), a thick
     fish outline facing right, a name box at the bottom.
   - `sheets/fish/fish_mask.png`: the fish shape white on black, at the fixed
     straightened size (e.g. 1000x1300 px between the markers' inner corners).
2. Register the fish in `app/sheets.json` (marker IDs, mask, name-box rect,
   motion `swim`).
3. Print at 100% scale; color 5-6 test sheets, including messy ones and one
   with a scribbled-over corner.
4. Photograph them in different rooms and light; save to `tests/photos/`.

### The pipeline (`app/pipeline.py`)

1. Load; shrink to about 2000 px on the long side.
2. Detect markers with `cv2.aruco.ArucoDetector`.
3. Missing IDs -> friendly error naming the missing corner.
4. Straighten with `getPerspectiveTransform` + `warpPerspective`.
5. Even out lighting (divide by a heavily blurred copy); boost saturation a
   little.
6. Grow the mask a few px, feather its edge, apply as alpha.
7. Crop to the bounding box; save PNG about 300 px wide; crop the name box.
8. Write JSON: id, sheet, motion, timestamp.

**Done when:** every test photo gives a clean cut-out in `tests/out/`, the
scribbled-corner photo gives the friendly error, and a contact sheet shows them
all.

## Phase 2: Phone upload page (about 1 hour)

No HTTPS needed: the native camera is used through a file upload.

1. `GET /` serves `static/upload.html`: big **Add a creature** button backed
   by `<input type="file" accept="image/*" capture="environment">`.
2. Resize to about 2000 px in a canvas; upload JPEG to `POST /api/upload`.
3. Server runs the pipeline; returns a preview URL or the friendly error.
4. Preview with **Send** / **Retake**; Send calls
   `POST /api/creatures/<id>/publish`.
5. Phone: `http://living-canvas.local:5000` (or the reserved IP), Add to Home
   Screen.

**Done when:** a phone photo shows the cut-out preview within a few seconds,
and a bad photo shows the retry message.

## Phase 3: Ocean scene on the Google TV (about 2 hours)

Build in a laptop browser first, then move to the TV.

1. `static/scene.html` + `static/scene.js`, served at `/scene/<name>`; scene
   settings from `app/scenes.json`. Ocean: water gradient, rising bubbles,
   `requestAnimationFrame`.
2. Every 3 s, `GET /api/creatures?since=<ts>`; load new PNGs.
3. `swim` motion: position, speed, direction, sine bob, flip when heading
   left, name image underneath.
4. Cap at 15-20 creatures; the oldest swims off-screen.
5. No frameworks; small PNGs.
6. TV: install a browser app (e.g. TV Bro), open
   `http://living-canvas.local:5000/scene/ocean`, full screen (IP if `.local`
   fails).
7. Optional 15-minute timebox: `pychromecast` DashCast to cast the page.

**Done when:** Send on the phone puts the fish on the TV within a few seconds,
and 15 fish still move smoothly.

## Phase 4: Run on the Pi (about 30 minutes)

1. `scripts/deploy.sh` rsyncs code to `~/living-canvas` on the Pi (never
   `.venv/`, `data/`, or the `learn/` teaching workspace), then over SSH runs
   `cd ~/living-canvas && ~/.local/bin/uv sync --frozen --no-dev` and
   `sudo systemctl restart living-canvas`. Use the full uv path: a
   non-interactive SSH session may not have `~/.local/bin` on `PATH`.
2. First time, on the Pi: `cd ~/living-canvas && uv sync --frozen --no-dev`,
   then check `.venv/bin/python -c "import cv2; print(cv2.__version__)"`.
   `--frozen` installs exactly what `uv.lock` says (same versions as the
   laptop); `--no-dev` skips pytest. Every locked package has a prebuilt
   aarch64 wheel, so nothing should compile; if something does, stop and
   check `uv.lock` rather than waiting it out.
3. `deploy/living-canvas.service`: `gunicorn -w 2 -b 0.0.0.0:5000
   app.server:app` via
   `ExecStart=/home/<user>/living-canvas/.venv/bin/gunicorn ...` (the venv's
   gunicorn directly, no uv at runtime), `Restart=always`, your user, working
   dir `~/living-canvas`.
4. `sudo cp deploy/living-canvas.service /etc/systemd/system/ && sudo
   systemctl enable --now living-canvas`
5. Logs: `journalctl -u living-canvas -f`
6. Power-cut test: unplug, replug, confirm phone and TV work untouched.

`data/` is skipped by deploys, so creatures survive code updates.

## Time budget

| Step | Hours |
| --- | --- |
| Phase 0: Fresh Pi setup | 1.0 |
| Dev setup and CLAUDE.md | 0.5 |
| Phase 1: Fish sheet and pipeline | 2.5 |
| Phase 2: Phone upload page | 1.0 |
| Phase 3: Ocean scene on the TV | 2.0 |
| Phase 4: Run on the Pi | 0.5 |
| First run with the kids, fixes | 0.5 |
| **Total** | **8.0** |

## After the POC

- More creatures: new sheet + one `sheets.json` line with new marker IDs and a
  motion.
- More scenes: new entry in `scenes.json` (sky, jungle) with its background
  and supported motions.
- Free-form drawings: an `auto_segment` masking step.
- Projector or iPad kiosk: same pages, different screens.
