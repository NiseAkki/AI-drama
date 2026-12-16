"""Build the hair-removal mask for the provided 1184x1760 character image.

The source image has a low side ponytail and long side locks.  This mask keeps
the bangs/top hair and removes hair below the desired chin-length bob line,
plus the ponytail and its hair band.  Coordinates are for the 1184x1760 copy
in ../source/character-base.jpg.
"""
import sys

import cv2
import numpy as np
from PIL import Image

src, out_mask = sys.argv[1], sys.argv[2]
cut_chin = int(sys.argv[3]) if len(sys.argv) > 3 else 500

rgb = np.array(Image.open(src).convert("RGB"))
bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)
H, W = h.shape

# Pink hair is mainly hue 160-179/0-7.  Other warm hues (skin, cardigan, beige
# background) are deliberately excluded.
hair = (((h >= 158) | (h <= 7)) & (s >= 22) & (v >= 65)).astype(np.uint8) * 255
roi = np.zeros((H, W), np.uint8)
roi[30:700, 230:1000] = 255
hair = cv2.bitwise_and(hair, roi)
hair = cv2.morphologyEx(hair, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
hair = cv2.morphologyEx(hair, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))

yy, xx = np.mgrid[0:H, 0:W]
remove = np.zeros((H, W), np.uint8)
# Left/centre hair is cut to a bob at the chin line.
remove[(yy >= cut_chin) & (xx < 670)] = hair[(yy >= cut_chin) & (xx < 670)]
# Right side: remove the ponytail from just under the tie.
remove[(yy >= 438) & (xx >= 670)] = hair[(yy >= 438) & (xx >= 670)]

# Blue/grey hair band at the back of the head (not pink enough for hair mask).
tie = np.array([[675, 398], [738, 398], [748, 450], [680, 452]], np.int32)
cv2.fillPoly(remove, [tie], 255)

remove = cv2.morphologyEx(remove, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
remove = cv2.dilate(remove, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
Image.fromarray(remove).save(out_mask)
print("wrote", out_mask, "pixels", int((remove > 0).sum()))
