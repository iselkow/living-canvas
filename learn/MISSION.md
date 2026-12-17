# Mission: Image processing with OpenCV, by building living-canvas Phase 1

## Why
Build Phase 1 of `docs/poc-plan.md` myself: the fish sheet generator and the
photo-to-cut-out pipeline. Then the kids' colored fish swim on the TV, and I
understand every step well enough to debug it, tune it, and extend it to new
creatures and free-form drawings.

## Success looks like
- I wrote `scripts/make_sheet.py`, and it produces `sheets/fish/fish.svg` + `fish_mask.png` from one set of coordinates.
- I wrote `app/pipeline.py`, and it turns every photo in `tests/photos/` into a clean cut-out PNG, with a friendly error for a missing corner marker.
- Without looking it up, I can explain: image shape/dtype/BGR, how ArUco detection finds corners, the three coordinate spaces, what a homography does, and how a mask becomes alpha.
- When a cut-out looks wrong, I can say which pipeline stage to inspect and why.

## Constraints
- Personal side project; short sessions.
- Professional SWE, fluent in Python and numpy. Spend no time on language basics.
- I write the code. The teacher explains, sets small tasks against my own photos, and reviews.
- OpenCV 5.1 (`opencv-python-headless`), numpy 2.5, Python 3.13 via uv.

## Out of scope
- ML-based segmentation (`auto_segment` comes later).
- Camera calibration, 3D pose estimation, video.
- Phases 2-4 (upload page, scene, Pi deploy) except where they touch the pipeline.
