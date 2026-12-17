# living-canvas

Kids color printed template sheets. A phone photo of a sheet becomes a cut-out
creature, and the creature comes alive in an animated scene on the Google TV.
The first scene is the ocean (fish). Later: more creatures and more scenes
(sky, jungle, ...).

**The plan is `docs/poc-plan.md`.** Read it before starting a phase, work one
phase per session, and tick off its checkboxes as work completes so the next
session knows where things stand.

## Architecture

- **Raspberry Pi 4** (64-bit Raspberry Pi OS Lite, Debian 13 "Trixie") runs one
  Flask app under gunicorn on port 5000. Hostname `living-canvas.local`.
- **Phone:** upload page at `/`. File input with `capture="environment"`,
  client-side resize to about 2000 px JPEG, `POST /api/upload`, preview, then
  `POST /api/creatures/<id>/publish`.
- **Pipeline (OpenCV):** ArUco markers (`DICT_4X4_50`) -> perspective warp to
  the sheet's fixed size -> lighting normalization -> saturation boost -> mask
  applied as alpha -> crop -> PNG about 300 px wide + JSON metadata.
- **Scene page:** `/scene/<name>` (first: `/scene/ocean`). Full-screen canvas,
  shown in a browser app on the Google TV. Polls
  `GET /api/creatures?since=<ts>` every 3 s.
- **Laptop (macOS)** is the dev machine. The Pi is a deploy target only.

## Key concepts (keep these data-driven)

- **Sheet:** a printable SVG + its mask PNG + marker IDs + name-box rectangle +
  default motion. Registry: `app/sheets.json`. Adding a creature = new files in
  `sheets/<name>/` + one registry entry. No code changes.
- **Scene:** a background and the motions it supports. Registry:
  `app/scenes.json`.
- **Motion:** a reusable behaviour (`swim`, `crawl_bottom`, `drift_pulse`, ...)
  implemented once in the scene JS and chosen by data, never by species.
- **Masking is pluggable:** `template_mask` now; `auto_segment` later for
  free-form drawings. Everything downstream of the mask stays the same.

## Stack and conventions

- Python 3.13 (uv), Flask, gunicorn, `opencv-python-headless`, numpy, Pillow.
- Frontend: plain HTML/CSS/JS. No frameworks, no build step. Older Google TV
  browsers are slow, so keep the scene light (small PNGs, simple drawing).
- Use `cv2.aruco.ArucoDetector` (the OpenCV >= 4.7 API). Older tutorials use
  removed functions.
- Printable sheets live in `sheets/`, not `templates/` (Flask reserves that).
- `data/` holds runtime data (uploads, creatures). Never commit it, never deploy
  over it. Keep original photos so pipeline improvements can reprocess them.
- `learn/` is the teaching workspace (`/teach`): lessons, notes, exercises.
  Not app code; never deployed.
- Pipeline failures return a friendly, specific message (e.g. which corner
  marker is missing), never a stack trace.

## Commands

- Dependencies are managed with uv: `pyproject.toml` + committed `uv.lock`,
  Python pinned by `.python-version` (3.13, matching the Pi's Trixie system
  Python). Add a package with `uv add <pkg>` (dev-only: `uv add --dev <pkg>`).
- Setup: `uv sync`
- Run locally: `uv run flask --app app.server run --host 0.0.0.0 --port 5000`
  (open `http://<laptop-ip>:5000` on the phone, same Wi-Fi)
- Tests: `uv run pytest`
- Pipeline check: run on every photo in `tests/photos/`, write cut-outs and a
  contact sheet to `tests/out/` for visual review.
- Deploy: `scripts/deploy.sh` rsyncs to `$PI_HOST:~/living-canvas` (excluding
  `data/`, `.venv/`, `.git/`, `tests/out/`, `.scratch/`, `learn/`), runs `uv sync --frozen --no-dev`
  on the Pi, and restarts the `living-canvas` systemd service.
  `PI_HOST` defaults to `<user>@living-canvas.local`.

## Agent skills

### Issue tracker

Issues live as local markdown files under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`), recorded as a `Status:` line in each issue file. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` + `docs/adr/` at the repo root, created as needed. See `docs/agents/domain.md`.
