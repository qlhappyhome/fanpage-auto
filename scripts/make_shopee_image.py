"""Vẽ ảnh 4:5 (1080x1350) cho fanpage Shopee Collect.

Dùng:  python3 scripts/make_shopee_image.py spec.json out.jpg

spec.json:
{
  "bg":     "saigon-hoang-hon.jpg",   # file trong shopee/backgrounds/ hoặc "gradient"
  "theme":  "cam",                    # gradient: cam | hong | tim | xanh (bỏ qua nếu dùng ảnh)
  "kicker": "HỤT DEAL BLACK FRIDAY?", # dòng nhỏ trên cùng
  "sub":    "ĐỪNG LO, SẮP CÓ",        # dòng thứ hai
  "big":    "12.12",                  # chữ/số nổi bật, chữ 3D (<= 7 ký tự)
  "title":  "SINH NHẬT SHOPEE",       # tiêu đề dưới số
  "line":   "Sale mở màn từ 01/12",   # dòng mô tả ngắn
  "emoji_row": "🛒 ✨ 🔥"              # (bỏ trống) – font không vẽ emoji màu
}
Chân ảnh: "Shopee Collect · Săn deal thông minh".
"""
import json
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from big3d import render_big3d  # noqa: E402
from styles import sparkles  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BOLD = os.path.join(REPO, "fonts", "DejaVuSans-Bold.ttf")
BLACK = os.path.join(REPO, "fonts", "Montserrat-Variable.ttf")
BG_DIR = os.path.join(REPO, "shopee", "backgrounds")
W, H = 1080, 1350
ORANGE = (238, 77, 45)
FOOTER = "Shopee Collect  ·  Săn deal thông minh"
THEMES = {
    "cam": ((255, 140, 60), (238, 77, 45), (150, 30, 20)),
    "hong": ((255, 120, 170), (230, 60, 120), (120, 20, 70)),
    "tim": ((150, 100, 255), (100, 50, 200), (40, 20, 100)),
    "xanh": ((40, 200, 190), (20, 140, 170), (10, 60, 90)),
}
BIG_STOPS = {
    "photo": [(0.0, (255, 140, 70)), (0.5, ORANGE), (1.0, (200, 40, 20))],
    "gradient": [(0.0, (255, 252, 220)), (0.45, (255, 220, 90)), (0.6, (250, 180, 40)), (1.0, (255, 210, 80))],
}


def F(size):
    return ImageFont.truetype(BOLD, max(int(size), 12))


def fit(d, text, size, max_w):
    f = F(size)
    while d.textlength(text, font=f) > max_w and size > 14:
        size -= 2
        f = F(size)
    return f


def center(d, text, y, size, fill, stroke=3, stroke_fill=(90, 30, 0)):
    f = fit(d, text, size, W - 120)
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    bb = d.textbbox((0, 0), text, font=f)
    return bb[3] - bb[1]


def gradient_bg(theme, rng):
    top, mid, bot = THEMES.get(theme, THEMES["cam"])
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        a, b, k = (top, mid, t / 0.5) if t < 0.5 else (mid, bot, (t - 0.5) / 0.5)
        d.line([(0, y), (W, y)], fill=tuple(int(x + (z - x) * k) for x, z in zip(a, b)))
    # bong bóng & vòng tròn trang trí
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for _ in range(14):
        r = rng.uniform(30, 160)
        x, y = rng.uniform(-50, W + 50), rng.uniform(-50, H + 50)
        ld.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rng.randint(12, 40)))
    layer = layer.filter(ImageFilter.GaussianBlur(4))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def render(spec, out):
    rng = random.Random(str(spec))
    bg = spec.get("bg") or "gradient"
    if bg != "gradient" and os.path.exists(os.path.join(BG_DIR, bg)):
        img = Image.open(os.path.join(BG_DIR, bg)).convert("RGB").resize((W, H))
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for y in range(640):
            od.line([(0, y), (W, y)], fill=(40, 10, 0, int(140 * (1 - y / 640))))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
        mode = "photo"
    else:
        img = gradient_bg(spec.get("theme", "cam"), rng)
        mode = "gradient"
    d = ImageDraw.Draw(img)
    y = 70 if mode == "photo" else 330
    if spec.get("kicker"):
        y += center(d, spec["kicker"], y, 52, (255, 255, 255)) + 22
    if spec.get("sub"):
        y += center(d, spec["sub"], y, 40, (255, 238, 210), 2) + 18
    if spec.get("big"):
        img = sparkles(img, rng, (80, y, W - 80, y + 260), n=12)
        render_big3d(img, spec["big"], W / 2, y, BLACK, 230, W - 140,
                     outline=(255, 255, 255) if mode == "photo" else (150, 20, 10),
                     depth_color=(120, 30, 0) if mode == "photo" else (90, 10, 5),
                     reflect=False, stops=BIG_STOPS[mode])
        d = ImageDraw.Draw(img)
        y += 270
    if spec.get("title"):
        y += center(d, spec["title"], y, 54, (255, 255, 255), 3, (120, 30, 0)) + 22
    if spec.get("line"):
        center(d, spec["line"], y, 36, (255, 245, 225), 2)
    f = F(36)
    tw = d.textlength(FOOTER, font=f)
    pill = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle([(W - tw) / 2 - 30, H - 110, (W + tw) / 2 + 30, H - 45],
                                           radius=32, fill=ORANGE + (235,) if mode == "photo" else (255, 255, 255, 235))
    img = Image.alpha_composite(img.convert("RGBA"), pill).convert("RGB")
    ImageDraw.Draw(img).text(((W - tw) / 2, H - 100), FOOTER, font=f,
                             fill=(255, 255, 255) if mode == "photo" else ORANGE)
    img.save(out, quality=88)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        render(json.load(fh), sys.argv[2])
    print("saved", sys.argv[2])
