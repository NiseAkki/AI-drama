import json
import math
import os
import sys

import numpy as np
from PIL import Image

src_png, out_root = sys.argv[1], sys.argv[2]

# The plugin lays the pet out at `cell`; the window currently remembers a 0.5
# user scale, so this cell gives a 180x336 display.  Frames are stored at
# 480x896 for crisp output.
CELL = (360, 672)
W, H = (480, 896)
MAX_FIT = (448, 860)

PET_ID = "remielle"
PET_NAME = "AI-drama 桌宠"


def make_base_cell(cutout: Image.Image) -> Image.Image:
    rgba = cutout.convert("RGBA")
    alpha = np.asarray(rgba)[:, :, 3]
    ys, xs = np.where(alpha > 10)
    bbox = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    char = rgba.crop(bbox)

    scale = min(MAX_FIT[0] / char.width, MAX_FIT[1] / char.height)
    char = char.resize(
        (max(1, round(char.width * scale)), max(1, round(char.height * scale))),
        Image.LANCZOS,
    )
    cell = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cell.alpha_composite(char, ((W - char.width) // 2, (H - char.height) // 2))
    return cell


def affine_frame(base: Image.Image, sx=1.0, sy=1.0, angle=0.0, dx=0.0, dy=0.0) -> Image.Image:
    """Transform around the bottom centre so the character's baseline stays put."""
    pivot = (W / 2.0, H - 18.0)
    theta = math.radians(angle)
    c, s = math.cos(theta), math.sin(theta)
    # Output -> input inverse of: R * S * (p - pivot) + pivot + (dx, dy)
    # Use homography-free affine coefficients for PIL: input = A * output + b
    a = c / sx
    b = s / sx
    c2 = -s / sy
    d = c / sy
    # Inverse shift
    px, py = pivot
    tx = px - (a * (px + dx) + b * (py + dy))
    ty = py - (c2 * (px + dx) + d * (py + dy))
    return base.transform(
        (W, H),
        Image.AFFINE,
        (a, b, tx, c2, d, ty),
        resample=Image.BICUBIC,
    )


def loop_values(n, fn):
    return [fn(i / n * 2 * math.pi) for i in range(n)]


BASE = make_base_cell(Image.open(src_png))

frames = {}

# idle: a small, calm breathing motion
frames["idle"] = (
    [
        affine_frame(
            BASE,
            sx=1 + 0.003 * (0.5 - 0.5 * math.cos(p)),
            sy=1 + 0.012 * (0.5 - 0.5 * math.cos(p)),
        )
        for p in loop_values(12, lambda x: x)
    ],
    120,
)

# thinking: a slow head/body tilt while pondering
frames["thinking"] = (
    [
        affine_frame(
            BASE,
            sy=1 + 0.005 * (0.5 - 0.5 * math.cos(p)),
            angle=1.0 * math.sin(p),
            dy=-2.0 * (0.5 - 0.5 * math.cos(p)),
        )
        for p in loop_values(12, lambda x: x)
    ],
    150,
)

# tool: a busier, quick working bounce
frames["tool"] = (
    [
        affine_frame(
            BASE,
            sy=1 + 0.006 * abs(math.sin(p)),
            angle=0.7 * math.sin(p),
            dy=-3.0 * abs(math.sin(p)),
        )
        for p in loop_values(10, lambda x: x * 2)
    ],
    90,
)

# review: gentle left/right sway
frames["review"] = (
    [
        affine_frame(
            BASE,
            angle=0.8 * math.sin(p),
            dx=2.5 * math.sin(p),
            sy=1 + 0.003 * (0.5 - 0.5 * math.cos(p)),
        )
        for p in loop_values(12, lambda x: x)
    ],
    160,
)

# waiting: slow, minimal movement
frames["waiting"] = (
    [
        affine_frame(
            BASE,
            sy=1 + 0.008 * (0.5 - 0.5 * math.cos(p)),
            angle=0.4 * math.sin(p),
        )
        for p in loop_values(10, lambda x: x)
    ],
    200,
)

# done: two cheerful little hops
frames["done"] = (
    [
        affine_frame(
            BASE,
            sy=1 + 0.006 * abs(math.sin(p)),
            angle=0.8 * math.sin(p),
            dy=-6.0 * abs(math.sin(p)),
        )
        for p in loop_values(12, lambda x: x)
    ],
    90,
)

os.makedirs(os.path.join(out_root, "anims"), exist_ok=True)
for name, (frame_list, duration) in frames.items():
    dest = os.path.join(out_root, "anims", name + ".webp")
    frame_list[0].save(
        dest,
        save_all=True,
        append_images=frame_list[1:],
        duration=duration,
        loop=0,
        quality=88,
        method=6,
        minimize_size=True,
    )
    print("wrote", dest, os.path.getsize(dest), "bytes")

manifest = {
    "id": PET_ID,
    "displayName": PET_NAME,
    "description": "AI-drama 自定义短发桌宠 / 用户提供的基本形象",
    "cell": list(CELL),
    "animations": {
        "idle": "anims/idle.webp",
        "thinking": "anims/thinking.webp",
        "tool": "anims/tool.webp",
        "review": "anims/review.webp",
        "waiting": "anims/waiting.webp",
        "done": "anims/done.webp",
    },
}
with open(os.path.join(out_root, "pet.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

# A static reference preview at the actual displayed size.
BASE.resize(CELL, Image.LANCZOS).save(os.path.join(out_root, "preview.png"))
print("wrote", os.path.join(out_root, "pet.json"))
