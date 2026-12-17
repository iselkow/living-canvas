# OpenCV image processing Resources

Note: docs.opencv.org blocks automated fetching (Cloudflare), but opens fine in
a browser. The installed library's docstrings (`print(cv2.imread.__doc__)`)
come from the same source and are the quickest primary reference.

## Knowledge

- [OpenCV-Python Tutorials (index)](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
  The official tutorial series. Use for: the core operations, one page each.
- [OpenCV: Basic Operations on Images](https://docs.opencv.org/4.x/d3/df2/tutorial_py_basic_ops.html)
  Pixel access, shape, dtype, ROI slicing, splitting channels. Use for: Lesson 1.
- [OpenCV: imgcodecs (imread / imwrite)](https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html)
  Loading flags, BGR default, EXIF orientation handling. Use for: loading phone photos.
- [OpenCV: Detection of ArUco Markers](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html)
  Marker dictionaries, `generateImageMarker`, `ArucoDetector`, corner order. Use for: markers lesson, `make_sheet.py`.
- [OpenCV: Geometric Transformations of Images](https://docs.opencv.org/4.x/da/d6e/tutorial_py_geometric_transformations.html)
  `getPerspectiveTransform` + `warpPerspective`. Use for: straightening the sheet.
- [OpenCV: Morphological Transformations](https://docs.opencv.org/4.x/d9/d61/tutorial_py_morphological_ops.html)
  Dilate/erode with kernels. Use for: growing the mask.
- [OpenCV: Changing Colorspaces](https://docs.opencv.org/4.x/df/d9d/tutorial_py_colorspaces.html)
  BGR to HSV. Use for: the saturation boost.
- [NumPy: Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html)
  Slicing, ellipsis, boolean masks. Use for: crops, channel selection, mask-based assignment.
- [NumPy: Data types](https://numpy.org/doc/stable/user/basics.types.html)
  Fixed-width ints and overflow. Use for: why `uint8` arithmetic wraps.
- [PyImageSearch: Detecting ArUco markers with OpenCV and Python](https://pyimagesearch.com/2020/12/21/detecting-aruco-markers-with-opencv-and-python/)
  Clear walkthrough with pictures. **Uses the pre-4.7 API** (`cv2.aruco.detectMarkers`), so use it for the ideas and the official docs for the calls.

## Wisdom (Communities)

- [OpenCV Forum](https://forum.opencv.org/)
  Official, maintainers answer there. Use for: "why does detection fail on this photo" questions, with the image attached.
- [r/computervision](https://www.reddit.com/r/computervision/)
  Broader CV community. Use for: approach critique (e.g. template mask vs. segmentation later).

## Gaps

- A good primary source on lighting normalization by "divide by blurred copy"
  (flat-field / background division). Find one before that lesson.
