"""
Guesses

shape: 
says 3024x4032
3024 columns, 4032 rows, it's color
therefore shape: (4032, 3024, 255)

dtype: uid8

center bgr: blue-ish. guess is (255, 50, 0)
"""

import cv2
from pathlib import Path

HEIGHT = 4032
WIDTH = 3024

HEIGHT_MIDPOINT = int(HEIGHT / 2)
WIDTH_MIDPOINT = int(WIDTH / 2)

current_dir = Path(__file__).resolve().parent

base_dir = Path(__file__).resolve().parent.parent.parent
image_path = str(base_dir / "tests/photos/IMG_5443.jpeg")
img = cv2.imread(image_path)
print(img.shape)
print(img.dtype)

center_pixel = img[HEIGHT_MIDPOINT, WIDTH_MIDPOINT]
print(f'center_pixel bgr: {center_pixel}')

top_left_quarter = img[0:HEIGHT_MIDPOINT, 0:WIDTH_MIDPOINT]
quarter_out_path = str(current_dir / "out/quarter.jpg")
cv2.imwrite(quarter_out_path, top_left_quarter)

red_only = img.copy()
red_only[:,:,0] = 0
red_only[:,:,1] = 0
red_only_out_path = str(current_dir / "out/red_only.jpg")
cv2.imwrite(red_only_out_path, red_only)

red_channel_out_path = str(current_dir / "out/red_channel.png")
cv2.imwrite(red_channel_out_path, img[:,:,2])

# Explanation for grayscale: I have absolutely no clue

cv2.imwrite(
    str(current_dir / "out/bright_wrong.png"),
    img + 100
)

cv2.imwrite(
    str(current_dir / "out/bright_right.png"),
    cv2.add(img, 100)
)

# Explanation for the brights: since uint8 wraps at 255, the "wrong" version wraps any pixel that's too bright in any channel all the way around.
# The "right" version keeps that channel maxed at 255

cv2.imwrite(
    str(current_dir / "out/changed.jpg"),
    cv2.imread(image_path, cv2.IMREAD_COLOR_RGB | cv2.IMREAD_IGNORE_ORIENTATION)
)

# The BGR version was unchanged (which shows me it was saved in BGR), but the RGB inverts the red and blue