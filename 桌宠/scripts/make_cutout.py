import sys

import cv2
import numpy as np
from PIL import Image

src_rgb_path, orig_cutout_path, remove_mask_path, out_png, preview_jpg = sys.argv[1:6]

rgb = np.array(Image.open(src_rgb_path).convert("RGB"))
bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
H, W = bgr.shape[:2]

orig = np.array(Image.open(orig_cutout_path).convert("RGBA"))
orig_alpha = orig[:, :, 3]
remove = np.array(Image.open(remove_mask_path).convert("L"))
remove = (remove > 127).astype(np.uint8) * 255

# Start from the old cutout's confident areas, but leave the edited hair region
# and a band around every foreground edge for GrabCut to reclassify.
gc = np.full((H, W), cv2.GC_PR_FGD, np.uint8)
k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
remove_dilated = cv2.dilate(remove, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
fg = cv2.erode((orig_alpha > 127).astype(np.uint8) * 255, k9)
bg = cv2.erode((orig_alpha <= 127).astype(np.uint8) * 255, k9)
gc[bg > 127] = cv2.GC_BGD
gc[fg > 127] = cv2.GC_FGD
# Never trust old foreground seeds inside/near removed hair.
gc[(remove_dilated > 127) & (gc == cv2.GC_FGD)] = cv2.GC_PR_FGD

# Explicit thigh seeds (the first cutout lost the legs because skin/background
# colours are close).  The image is 1184x1760 at this stage.
for x0, y0, x1, y1 in [
    (430, 1710, 555, 1752),
    (680, 1710, 780, 1752),
]:
    gc[y0:y1, x0:x1] = cv2.GC_FGD
# Gap between the thighs and the outside area beside them are background.
gc[1700:1758, 610:640] = cv2.GC_BGD
gc[1700:1758, 300:340] = cv2.GC_BGD
gc[1700:1758, 860:900] = cv2.GC_BGD

bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)
cv2.grabCut(bgr, gc, None, bgd, fgd, 7, cv2.GC_INIT_WITH_MASK)
alpha = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

# Light cleanup, without eating the thin hair edges.
alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))

# The legs are skin on a similar-coloured background.  Fill them from the warm
# skin colour in the lower centre instead of trusting GrabCut there.
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)
yy, xx = np.mgrid[0:H, 0:W]
skin = (((h >= 4) & (h <= 16) & (s >= 48) & (v >= 70)) & (yy >= 1660) & (yy < 1760) & (xx >= 250) & (xx <= 950))
skin = skin.astype(np.uint8) * 255
skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
contours, _ = cv2.findContours(skin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
leg_mask = np.zeros_like(skin)
for contour in contours:
    if cv2.contourArea(contour) > 1500:
        cv2.drawContours(leg_mask, [contour], -1, 255, -1)
alpha = np.maximum(alpha, leg_mask)

rgba = np.dstack([rgb, alpha])
Image.fromarray(rgba, "RGBA").save(out_png)
bg_gray = Image.new("RGBA", (W, H), (128, 128, 128, 255))
Image.alpha_composite(bg_gray, Image.fromarray(rgba, "RGBA")).convert("RGB").save(preview_jpg, quality=92)
print("saved", out_png, "alpha pixels", int((alpha > 127).sum()))
