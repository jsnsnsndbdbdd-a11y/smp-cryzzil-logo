"""Собирает ресурспак с логотипом SMP CryzZIl для TAB.

Логотип режется на 3 горизонтальные полосы по 9 px: в шрифте Minecraft
высота строки 9 px, поэтому полосы, поставленные на соседние строки,
склеиваются в одно изображение 206x27 без швов.

Ширина полосы не может быть больше 256 px: глифы пакуются в атлас
шрифта 256x256 (FontTexture.SIZE), слишком широкий глиф туда не влезает
и рисуется как «квадратик-заглушка».
"""
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "logo.png"
PACK = ROOT / "pack"
DIST = ROOT / "SMP-CryzZIl-Logo.zip"

WIDTH = 206
ROWS = 3
ROW_H = 9
HEIGHT = ROWS * ROW_H  # 27

# ---------- изображение ----------
im = Image.open(SRC).convert("RGBA")
arr = np.asarray(im)
alpha = arr[..., 3]
ys, xs = np.where(alpha > 0)
im = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
print("cropped:", im.size)

# ресайз с предумножением альфы, чтобы не было тёмной каймы
a = np.asarray(im).astype(np.float32)
rgb = a[..., :3] * (a[..., 3:4] / 255.0)
pre = Image.fromarray(np.dstack([rgb, a[..., 3]]).clip(0, 255).astype(np.uint8), "RGBA")
small = pre.resize((WIDTH, HEIGHT), Image.LANCZOS)
s = np.asarray(small).astype(np.float32)
al = s[..., 3:4]
out_rgb = np.where(al > 0, s[..., :3] / np.maximum(al / 255.0, 1e-6), 0.0)
logo = Image.fromarray(np.dstack([out_rgb.clip(0, 255), al]).astype(np.uint8), "RGBA")
print("scaled:", logo.size)

# ---------- структура пака ----------
if PACK.exists():
    shutil.rmtree(PACK)
tex = PACK / "assets" / "minecraft" / "textures" / "font"
font = PACK / "assets" / "minecraft" / "font"
tex.mkdir(parents=True)
font.mkdir(parents=True)

strips = []
for i in range(ROWS):
    strips.append(logo.crop((0, i * ROW_H, WIDTH, (i + 1) * ROW_H)))


def glyph_advance(image):
    """Повторяет BitmapProvider.getActualGlyphWidth: правый непрозрачный столбец + 1 (+1 запас)."""
    a = np.asarray(image)[..., 3]
    cols = np.where((a > 0).any(axis=0))[0]
    return int(cols.max()) + 2


# Полосы обрезаются в шрифте по правому непрозрачному столбцу, поэтому
# у них получается разная ширина (197 / 205 / 206) — строки центрировались
# бы по-разному и логотип разъехался бы по горизонтали. Невидимый пиксель
# (alpha=1) в правом столбце уравнивает ширину всех трёх глифов.
for i, strip in enumerate(strips):
    if np.asarray(strip)[0, WIDTH - 1, 3] == 0:
        strip.putpixel((WIDTH - 1, 0), (255, 255, 255, 1))

advances = [glyph_advance(s) for s in strips]
print("glyph advances:", advances)
assert len(set(advances)) == 1, "полосы должны иметь одинаковую ширину глифа"

for i, strip in enumerate(strips):
    name = f"smp_logo_{i + 1}.png"
    strip.save(tex / name, optimize=True)
    print("strip", name, strip.size)

mcmeta = {
    "pack": {
        "description": "SMP CryzZIl — логотип для TAB",
        "min_format": 75,
        "max_format": 75,
    }
}
(PACK / "pack.mcmeta").write_text(json.dumps(mcmeta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

providers = [
    {"type": "reference", "id": "minecraft:include/space"},
    {"type": "reference", "id": "minecraft:include/default", "filter": {"uniform": False}},
    {"type": "reference", "id": "minecraft:include/unifont"},
]
for i in range(ROWS):
    providers.append({
        "type": "bitmap",
        "file": f"minecraft:font/smp_logo_{i + 1}.png",
        "ascent": 7,
        "height": ROW_H,
        "chars": [chr(0xE000 + i)],
    })
(font / "default.json").write_text(
    json.dumps({"providers": providers}, ensure_ascii=True, indent=2) + "\n", encoding="utf-8"
)

# ---------- zip ----------
if DIST.exists():
    DIST.unlink()
with zipfile.ZipFile(DIST, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted(PACK.rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(PACK).as_posix())

sha1 = hashlib.sha1(DIST.read_bytes()).hexdigest()
print("zip:", DIST, DIST.stat().st_size, "bytes")
print("sha1:", sha1)

# превью на тёмном фоне
prev = Image.new("RGBA", (WIDTH + 32, HEIGHT + 32), (22, 22, 26, 255))
prev.alpha_composite(logo, (16, 16))
prev.resize((prev.width * 3, prev.height * 3), Image.NEAREST).save(ROOT / "preview.png")
