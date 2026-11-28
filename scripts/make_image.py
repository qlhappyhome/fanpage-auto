"""Vẽ ảnh bài đăng cho fanpage Vietlott Bình Dương.

Dùng:  python3 scripts/make_image.py spec.json out.jpg

spec.json (mọi trường là chữ; để trống thì bỏ dòng đó):
{
  "product": "power",                            # power | mega | lotto | general
  "kicker":  "TỐI NAY · THỨ BẢY 28/11 · 18H",    # dòng nhỏ trên cùng
  "label":   "JACKPOT 1 HƠN",                    # dòng trên số lớn
  "big":     "51,8 TỶ",                          # số nổi bật (ngắn, <= 8 ký tự)
  "unit":    "ĐỒNG",                             # dòng dưới số lớn
  "box1":    "Bộ số kỳ #01429: 14 18 24 28 34 55 | 32",   # dòng phụ đậm
  "box2":    "Mega 6/45 Chủ nhật 29/11 · Jackpot hơn 24 tỷ", # dòng phụ thường
  "title":   "TIN VIETLOTT"                      # chỉ dùng cho product=general
}

- power / mega / lotto: dùng ảnh nền anh Hùng tạo (vietlott/backgrounds/*.jpg),
  logo sản phẩm đã có sẵn trên nền nên không in tên sản phẩm.
- general: nền tự vẽ (cho tin chung, Max 3D, Keno... chưa có ảnh nền riêng).
Chân ảnh luôn có "Vietlott Bình Dương · Hãy chơi có trách nhiệm".
Không có câu về độ tuổi (theo yêu cầu chủ page).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from big3d import black_font, render_big3d  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..")
BOLD = os.path.join(REPO, "fonts", "DejaVuSans-Bold.ttf")
REG = os.path.join(REPO, "fonts", "DejaVuSans.ttf")
BLACK = os.path.join(REPO, "fonts", "Montserrat-Variable.ttf")  # chữ số Jackpot dày, hiệu ứng 3D
BG_DIR = os.path.join(REPO, "vietlott", "backgrounds")

# Vùng trống để in chữ (tỉ lệ theo khung ảnh) và màu chữ cho từng nền.
LAYOUTS = {
    # Power: nền xanh dương
    "power": {
        "bg": "power.jpg",
        "area": (0.33, 0.30, 0.74, 0.77),   # x0, y0, x1, y1
        "main": (12, 45, 120), "accent": (205, 20, 35), "soft": (30, 60, 110),
        "outline3d": (150, 10, 20), "depth3d": (95, 5, 12),
        "footer_y": 0.905, "footer_color": (255, 255, 255), "footer_x": 0.50, "pill": (10, 40, 120, 200),
    },
    # Mega: nền đỏ
    "mega": {
        "bg": "mega.jpg",
        "area": (0.20, 0.30, 0.76, 0.80),
        "main": (140, 10, 20), "accent": (200, 20, 30), "soft": (100, 35, 35),
        "outline3d": (150, 10, 20), "depth3d": (95, 5, 12),
        "footer_y": 0.905, "footer_color": (255, 255, 255), "footer_x": 0.45, "pill": (130, 10, 20, 200),
    },
    # Lotto: nền xanh lá
    "lotto": {
        "bg": "lotto.jpg",
        "area": (0.22, 0.30, 0.78, 0.80),
        "main": (10, 85, 35), "accent": (205, 20, 35), "soft": (25, 70, 40),
        "outline3d": (150, 10, 20), "depth3d": (95, 5, 12),
        "footer_y": 0.905, "footer_color": (255, 255, 255), "footer_x": 0.50, "pill": (10, 80, 30, 200),
    },
}
FOOTER = "Vietlott Bình Dương  ·  Hãy chơi có trách nhiệm"


def font(path, size):
    return ImageFont.truetype(path, max(int(size), 12))


def fit(d, text, path, size, max_w):
    while size > 14:
        f = font(path, size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, size)


def draw_centered(d, cx, y, text, f, fill, shadow=None):
    w = d.textlength(text, font=f)
    if shadow:
        d.text((cx - w / 2 + 2, y + 2), text, font=f, fill=shadow)
    d.text((cx - w / 2, y), text, font=f, fill=fill)


def render_background(spec, out, cfg):
    img = Image.open(os.path.join(BG_DIR, cfg["bg"])).convert("RGB")
    W, H = img.size
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = cfg["area"]
    ax0, ay0, ax1, ay1 = x0 * W, y0 * H, x1 * W, y1 * H
    cx, aw, ah = (ax0 + ax1) / 2, ax1 - ax0, ay1 - ay0

    # Các dòng chữ: (khoá, font, tỉ lệ cỡ chữ theo chiều cao vùng, màu)
    rows = [
        ("kicker", BOLD, 0.075, cfg["soft"]),
        ("label", BOLD, 0.10, cfg["main"]),
        ("big", BOLD, 0.30, cfg["accent"]),
        ("unit", BOLD, 0.085, cfg["main"]),
        ("box1", BOLD, 0.075, cfg["main"]),
        ("box2", REG, 0.068, cfg["soft"]),
    ]
    items = []
    for key, path, ratio, color in rows:
        text = (spec.get(key) or "").strip()
        if not text:
            continue
        if key == "big":
            size = ah * 0.38
            f = black_font(BLACK, size)
            while d.textlength(text, font=f) + size * 0.25 > aw and size > 20:
                size -= 4
                f = black_font(BLACK, size)
            bbox = d.textbbox((0, 0), text, font=f)
            h = (bbox[3] - bbox[1]) * 1.22  # chừa chỗ cho chiều sâu 3D + bóng phản chiếu
            items.append((text, size, color, h, bbox[1], key))
        else:
            f = fit(d, text, path, ah * ratio, aw)
            bbox = d.textbbox((0, 0), text, font=f)
            items.append((text, f, color, bbox[3] - bbox[1], bbox[1], key))
    gap = ah * 0.035
    total = sum(item[3] for item in items) + gap * (len(items) - 1)
    y = ay0 + max((ah - total) / 2, 0)
    for text, f, color, h, top, key in items:
        if key == "big":
            render_big3d(img, text, cx, y - top * 0.0, BLACK, f, aw,
                         outline=cfg["outline3d"], depth_color=cfg["depth3d"])
            d = ImageDraw.Draw(img)
        else:
            draw_centered(d, cx, y - top, text, f, color)
        y += h + gap

    ff = fit(d, FOOTER, BOLD, H * 0.04, W * 0.6)
    fx, fy = W * cfg["footer_x"], H * cfg["footer_y"]
    if cfg.get("pill"):
        tw = d.textlength(FOOTER, font=ff)
        bb = d.textbbox((0, 0), FOOTER, font=ff)
        pad_x, pad_y = H * 0.03, H * 0.015
        overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.rounded_rectangle([fx - tw / 2 - pad_x, fy + bb[1] - pad_y, fx + tw / 2 + pad_x, fy + bb[3] + pad_y],
                             radius=H * 0.04, fill=cfg["pill"])
        img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
        d = ImageDraw.Draw(img)
    draw_centered(d, fx, fy, FOOTER, ff, cfg["footer_color"])
    img.save(out, quality=90)


def render_general(spec, out):
    W = H = 1080
    gold, white, soft = (255, 204, 64), (255, 255, 255), (235, 225, 235)
    top, bottom = (10, 110, 70), (10, 30, 40)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for yy in range(H):
        t = yy / H
        d.line([(0, yy), (W, yy)], fill=tuple(int(a * (1 - t) + b * t) for a, b in zip(top, bottom)))
    for x, yy, r in [(90, 120, 38), (990, 170, 30), (120, 930, 26), (980, 900, 40)]:
        d.ellipse([x - r, yy - r, x + r, yy + r], outline=gold, width=4)
    mw = W - 160
    lines = [("kicker", BOLD, 40, soft, 95), ("title", BOLD, 90, white, 165), ("label", BOLD, 52, gold, 320),
             ("big", BOLD, 190, gold, 385), ("unit", BOLD, 56, gold, 610), ("box1", BOLD, 40, white, 735),
             ("box2", REG, 36, soft, 785)]
    for key, path, size, color, yy in lines:
        text = (spec.get(key) or "").strip()
        if text:
            draw_centered(d, W / 2, yy, text, fit(d, text, path, size, mw), color)
    draw_centered(d, W / 2, 900, "Vietlott Bình Dương", font(BOLD, 44), white)
    draw_centered(d, W / 2, 965, "Hãy chơi có trách nhiệm", font(REG, 32), soft)
    img.save(out, quality=90)


def render(spec, out):
    product = (spec.get("product") or spec.get("theme") or "general").lower()
    product = {"red": "power", "blue": "mega", "green": "general"}.get(product, product)
    if product in LAYOUTS:
        render_background(spec, out, LAYOUTS[product])
    else:
        render_general(spec, out)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        render(json.load(fh), sys.argv[2])
    print("saved", sys.argv[2])
