# Image shape order and uint8 wrapping understood; channels-vs-range corrected

The user predicted `(4032, 3024, 255)` for a portrait photo: they got rows-first
right, but confused the channel count with the value range (0-255). The real
`(4032, 3024, 3)` corrected that. They explained `bright_wrong.png` correctly:
uint8 wraps per channel, while saturating arithmetic clamps at 255.

**Evidence:** Lesson 1 exercise, `learn/exercises/01_explore.py`.

**Implications:** two gaps are still open after Lesson 1: (1) why a single
channel displays as grayscale (answered "no clue"), and (2) numpy views and
aliasing (`red_only = img` changed `img`; worked around it by reloading).
Both matter for masks: a mask is a single-channel image, and in-place edits
on a crop view will hit the original sheet. Check them in Lesson 2's warm-up.
