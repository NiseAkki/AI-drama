import sys

import cv2
import numpy as np
from PIL import Image

src = sys.argv[1]
out = sys.argv[2]

rgb = np.array(Image.open(src).convert("RGB"))
bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
h, w = bgr.shape[:2]

mask = np.zeros((h, w), np.uint8)
rect = (int(w * 0.02), int(h * 0.005), int(w * 0.96), int(h * 0.99))
bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)
cv2.grabCut(bgr, mask, rect, bgd, fgd, 5, cv2.GC_INIT_WITH_RECT)

alpha = np.where(
    (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0
).astype(np.uint8)
k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, k3)
alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, k3)

rgba = np.dstack([rgb, alpha])
Image.fromarray(rgba, "RGBA").save(out)
ys, xs = np.where(alpha > 127)
print("saved", out)
print("fg pixels", int((alpha > 127).sum()), "of", h * w)
print("bbox", int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
