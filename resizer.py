# resizer.py
from PIL import Image
from pathlib import Path

def resize_image(in_path: Path, out_path: Path, max_side: int):
    with Image.open(in_path) as img:
        w,h = img.size
        ratio = max_side / max(w,h)
        if ratio >= 1.0:
            img.save(out_path)
            return out_path
        new_size = (int(w*ratio), int(h*ratio))
        resized = img.resize(new_size, Image.LANCZOS)
        resized.save(out_path)
        return out_path

def bulk_resize(folder: Path, out_folder: Path, max_side: int):
    out_folder.mkdir(parents=True, exist_ok=True)
    for p in folder.glob("*"):
        if p.suffix.lower() in [".jpg",".jpeg",".png"]:
            resize_image(p, out_folder/p.name, max_side)
