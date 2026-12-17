# Integer index drops an axis, slice keeps it; a single channel is grayscale

The user can now predict shapes for `img[0]`, `img[:, 0]`, `img[100:200, :, 0]`
and `img[:, :, 1:3]` on a `(4032, 3024, 3)` photo. They know that an integer
drops its axis, a slice (even one element long) keeps it, missing trailing
axes mean `:`, and slices exclude their end. They explained grayscale
correctly: one number per pixel, so brightness = how much of that channel.

**Evidence:** worked predictions in chat after Lesson 1. At first they took
an integer channel index to mean "no channels", which was corrected.

**Implications:** closes gap (1) from LR-0002. Ready for `mask[:, :, None]` /
`2:3`-style axis-keeping when masks meet 3-channel images (Lesson 6). Gap (2),
aliasing, is basic Python the user already knows; don't re-teach it. Just
point out where a numpy view would corrupt the sheet.
