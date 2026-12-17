# Teaching notes

## Preferences
- The user writes all the code. Teacher explains, sets small tasks, reviews, and may run their code to show results. Short API snippets are fine; no full solutions unless asked.
- SWE, fluent in Python/numpy: skip language basics, go straight to image concepts.
- Plain-Python mechanics (e.g. `.copy()` aliasing): just fix them and move on. Only teach the image-specific consequence (e.g. slices are views, so editing a crop changes the full sheet).
- Lessons short, tied to this repo, against the user's own photos.
- Building Phase 1 live through the lessons is welcome; reordering plan steps is fine.

## Workspace layout
- Teaching workspace is `learn/` (kept out of the repo root). Exercises the user writes go in `learn/exercises/`; real Phase 1 code goes in its real place (`scripts/`, `app/`).
- `GLOSSARY.md` (teaching glossary) not created yet: add terms only once the user uses them correctly.

## Planned arc (adjust to evidence)
1. Images are arrays: shape (h, w, c), `[y, x]` indexing, BGR, uint8 + overflow, EXIF orientation, HEIC gotcha.
2. ArUco markers: generate, print a test page, detect in a photo, draw corners, corner order. (Pull this early so real photos exist.)
3. Coordinate spaces: page mm, photo px, straightened px. Start `make_sheet.py`: markers placed from one coordinate set.
4. `make_sheet.py` part 2: fish outline + name box in SVG, the same shape rasterized as `fish_mask.png`.
5. Perspective warp: marker inner corners to straightened rectangle (homography).
6. Masks to alpha: dilate, feather (blur), BGRA, crop to bounding box, resize.
7. Lighting normalization (divide by blur) + saturation (HSV).
8. Pipeline wrap-up: friendly errors, JSON metadata, contact sheet over `tests/photos/`.

## Session log
- 2026-12-17: workspace created; Lesson 0001 (images are arrays) done, with shape/indexing follow-ups (LR-0002, LR-0003).
