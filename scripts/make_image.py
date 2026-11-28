"""Vẽ ảnh bài đăng 1080x1080 theo mẫu Vietlott Bình Dương.

Dùng:  python3 scripts/make_image.py spec.json out.jpg

spec.json (mọi trường là chữ, để trống thì bỏ qua dòng đó):
{
  "kicker":  "TỐI NAY · THỨ BẢY 28/11 · 18H",   # dòng nhỏ trên cùng
  "title":   "POWER 6/55",                       # tên sản phẩm / chủ đề
  "label":   "JACKPOT 1 HƠN",                    # dòng vàng trên số lớn
  "big":     "51,8 TỶ",                          # số lớn (ngắn, <= 8 ký tự)
  "unit":    "ĐỒNG",                             # đơn vị dưới số lớn
  "box1":    "Mega 6/45 · Chủ nhật 29/11",       # ô viền: dòng đậm
  "box2":    "Jackpot hơn 24 tỷ đồng",           # ô viền: dòng thường
  "theme":   "red"                               # red | blue | green
}
Chân ảnh luôn là "Vietlott Bình Dương" và "Hãy chơi có trách nhiệm".
Không có câu về độ tuổi (theo yêu cầu chủ page).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "..", "fonts")
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

THEMES = {
    "red": ((150, 18, 36), (18, 24, 60)),
    "blue": ((14, 60, 150), (10, 18, 50)),
    "green": ((10, 110, 70), (10, 30, 40)),
}
GOLD = (255, 204, 64)
WHITE = (255, 255, 255)
SOFT = (235, 225, 235)
W = H = 1080


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(d, text, path, size, max_w):
    """Thu nhỏ cỡ chữ cho vừa bề ngang."""
    while size > 20:
        f = font(path, size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return font(path, size)


def center(d, text, y, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)


def render(spec, out):
    top, bottom = THEMES.get(spec.get("theme", "red"), THEMES["red"])
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a * (1 - t) + b * t) for a, b in zip(top, bottom)))
    for x, y, r in [(90, 120, 38), (990, 170, 30), (120, 930, 26), (980, 900, 40), (860, 80, 18), (200, 60, 14)]:
        d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD, width=4)

    maxw = W - 160
    if spec.get("kicker"):
        center(d, spec["kicker"], 95, fit(d, spec["kicker"], BOLD, 40, maxw), SOFT)
    if spec.get("title"):
        center(d, spec["title"], 165, fit(d, spec["title"], BOLD, 96, maxw), WHITE)
    if spec.get("label"):
        center(d, spec["label"], 320, fit(d, spec["label"], BOLD, 52, maxw), GOLD)
    if spec.get("big"):
        center(d, spec["big"], 385, fit(d, spec["big"], BOLD, 200, maxw), GOLD)
    if spec.get("unit"):
        center(d, spec["unit"], 610, fit(d, spec["unit"], BOLD, 56, maxw), GOLD)
    if spec.get("box1") or spec.get("box2"):
        d.rounded_rectangle([110, 715, 970, 835], radius=28, outline=WHITE, width=3)
        if spec.get("box1"):
            center(d, spec["box1"], 735, fit(d, spec["box1"], BOLD, 40, 820), WHITE)
        if spec.get("box2"):
            center(d, spec["box2"], 785, fit(d, spec["box2"], REG, 36, 820), SOFT)
    center(d, "Vietlott Bình Dương", 885, font(BOLD, 44), WHITE)
    center(d, "Hãy chơi có trách nhiệm", 960, font(REG, 32), SOFT)
    img.save(out, quality=90)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        render(json.load(fh), sys.argv[2])
    print("saved", sys.argv[2])
