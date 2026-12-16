import sys

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

src, mask_path, model_path, out = sys.argv[1:5]
crop = tuple(int(v) for v in (sys.argv[5].split(",") if len(sys.argv) > 5 else "150,0,1150,1000".split(",")))

image = Image.open(src).convert("RGB")
mask = Image.open(mask_path).convert("L")
x0, y0, x1, y1 = crop
image_c = image.crop(crop)
mask_c = mask.crop(crop)

IMAGE_SIZE = 512
img_512 = image_c.resize((IMAGE_SIZE, IMAGE_SIZE), Image.LANCZOS)
mask_512 = mask_c.resize((IMAGE_SIZE, IMAGE_SIZE), Image.LANCZOS)
img_arr = np.asarray(img_512, dtype=np.float32) / 255.0
mask_arr = (np.asarray(mask_512, dtype=np.float32) / 255.0 > 0.3).astype(np.float32)

masked = img_arr * (1.0 - mask_arr[..., None])
inp = np.concatenate([masked, mask_arr[..., None]], axis=2)
inp = np.transpose(inp, (2, 0, 1))[None].astype(np.float32)

session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
result = session.run(None, {session.get_inputs()[0].name: inp})[0]
result = np.clip(result[0].transpose(1, 2, 0), 0.0, 1.0)
result_img = Image.fromarray((result * 255.0 + 0.5).astype(np.uint8), "RGB")
result_img = result_img.resize(image_c.size, Image.LANCZOS)

# Feather only the mask edge so untouched pixels stay byte-identical.
mask_full = mask.crop(crop)
feather = mask_full.filter(ImageFilter.GaussianBlur(2.0))
orig_arr = np.asarray(image_c, dtype=np.float32)
new_arr = np.asarray(result_img, dtype=np.float32)
alpha = (np.asarray(feather, dtype=np.float32) / 255.0)[..., None]
comp = orig_arr * (1.0 - alpha) + new_arr * alpha

full = image.copy()
full.paste(Image.fromarray(np.clip(comp + 0.5, 0, 255).astype(np.uint8), "RGB"), (x0, y0))
full.save(out, quality=94)
print("saved", out)
