import os, json, base64, datetime
from io import BytesIO
from PIL import Image

OUT_DIR = "imgs/exports"

def ensure_dirs():
    os.makedirs(OUT_DIR, exist_ok=True)

def timestamp():
    return datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

def save_png_from_b64(b64_png: str, prefix: str) -> str:
    ensure_dirs()
    img_bytes = base64.b64decode(b64_png)
    path = os.path.join(OUT_DIR, f"{prefix}_{timestamp()}.png")
    Image.open(BytesIO(img_bytes)).save(path)
    return path

def save_json(obj, filename="copy.json") -> str:
    ensure_dirs()
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    return path
