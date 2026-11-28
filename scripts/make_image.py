"""Vẽ ảnh bài đăng cho fanpage Vietlott Bình Dương.

Dùng:  python3 scripts/make_image.py spec.json out.jpg

spec.json (mọi trường là chữ; để trống thì bỏ dòng đó):
{
  "product": "power",       # power | mega | lotto | general  -> chọn ảnh nền
  "style":   "burst",       # classic | burst | balls | news  -> chọn bố cục (xem dưới)
  "kicker":  "TỐI NAY · THỨ BẢY 28/11 · 18H",   # dòng nhỏ trên cùng
  "label":   "JACKPOT 1 HƠN",                   # dòng tiêu đề / chữ trên ruy băng
  "big":     "51,8 TỶ",                         # số nổi bật, chữ vàng 3D (<= 8 ký tự)
  "unit":    "ĐỒNG",                            # dòng dưới số lớn
  "box1":    "Kỳ #01429 · Jackpot 2 có chủ",    # dòng phụ đậm
  "box2":    "Mega 6/45 Chủ nhật 29/11",        # dòng phụ thường
  "balls":   ["14","18","24","28","34","55"],   # style=balls: bộ số trúng thưởng
  "special": "32",                              # style=balls: số đặc biệt Power (nếu có)
  "title":   "ĐIỂM TIN XỔ SỐ · 29/11",          # style=news: chữ trên ruy băng
  "items":   ["Tin 1 ngắn gọn", "Tin 2", "Tin 3"]  # style=news: 3–4 tin
}

Các style:
- classic: khối chữ giữa ảnh, số vàng 3D có bóng phản chiếu.
- burst:   ruy băng đỏ + tia sáng vàng toả sau số + kim tuyến lấp lánh (Jackpot lớn, tin vui).
- balls:   hàng bóng xổ số 3D in bộ số trúng thưởng (bài [Kết quả]).
- news:    ruy băng tiêu đề + 3–4 thẻ tin đánh số (bài [Điểm tin], [Hỏi đáp]).

Ảnh nền: power / mega / lotto dùng ảnh anh Hùng tạo (vietlott/backgrounds/*.jpg);
general cắt phần sóng màu (không có logo) từ một nền, đổi màu theo ngày.
Chân ảnh luôn có "Vietlott Bình Dương · Hãy chơi có trách nhiệm".
Không có câu về độ tuổi (theo yêu cầu chủ page).
"""
import datetime as dt
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from styles import apply_style  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..")
FONTS = {
    "bold": os.path.join(REPO, "fonts", "DejaVuSans-Bold.ttf"),
    "reg": os.path.join(REPO, "fonts", "DejaVuSans.ttf"),
    "black": os.path.join(REPO, "fonts", "Montserrat-Variable.ttf"),
}
BG_DIR = os.path.join(REPO, "vietlott", "backgrounds")

BLUE = {"main": (12, 45, 120), "soft": (30, 60, 110), "pill": (10, 40, 120, 200),
        "ribbon": (205, 20, 35), "ribbon_dark": (120, 8, 15)}
RED = {"main": (140, 10, 20), "soft": (100, 35, 35), "pill": (130, 10, 20, 200),
       "ribbon": (20, 70, 170), "ribbon_dark": (10, 35, 100)}
GREEN = {"main": (10, 85, 35), "soft": (25, 70, 40), "pill": (10, 80, 30, 200),
         "ribbon": (205, 20, 35), "ribbon_dark": (120, 8, 15)}
COMMON = {"outline3d": (150, 10, 20), "depth3d": (95, 5, 12), "footer_color": (255, 255, 255), "footer_y": 0.905}

# Vùng trống để vẽ (tỉ lệ x0, y0, x1, y1) – tránh logo, ngôi sao và bóng trên nền.
LAYOUTS = {
    "power": dict(COMMON, **BLUE, bg="power.jpg", area=(0.33, 0.30, 0.74, 0.77), footer_x=0.50),
    "mega": dict(COMMON, **RED, bg="mega.jpg", area=(0.22, 0.33, 0.76, 0.80), footer_x=0.45),
    "lotto": dict(COMMON, **GREEN, bg="lotto.jpg", area=(0.22, 0.30, 0.78, 0.80), footer_x=0.50),
}
# Nền "general": cắt vùng sóng không có logo của một nền, xoay vòng theo ngày.
GENERAL_CROP = (0.30, 0.42, 0.80, 1.0)
FOOTER = "Vietlott Bình Dương  ·  Hãy chơi có trách nhiệm"


def _font(path, size):
    return ImageFont.truetype(path, max(int(size), 12))


def general_layout(spec):
    order = ["power", "mega", "lotto"]
    pick = spec.get("general_bg")
    if pick not in order:
        pick = order[dt.date.today().toordinal() % 3]
    base = LAYOUTS[pick]
    src = Image.open(os.path.join(BG_DIR, base["bg"])).convert("RGB")
    W, H = src.size
    x0, y0, x1, y1 = GENERAL_CROP
    crop = src.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))).resize((W, H), Image.LANCZOS)
    cfg = dict(base, area=(0.14, 0.12, 0.86, 0.80), footer_x=0.50)
    return crop, cfg


def render(spec, out):
    product = (spec.get("product") or spec.get("theme") or "general").lower()
    product = {"red": "power", "blue": "mega", "green": "general"}.get(product, product)
    if product in LAYOUTS:
        cfg = LAYOUTS[product]
        img = Image.open(os.path.join(BG_DIR, cfg["bg"])).convert("RGB")
    else:
        img, cfg = general_layout(spec)
    W, H = img.size
    x0, y0, x1, y1 = cfg["area"]
    area = (x0 * W, y0 * H, x1 * W, y1 * H)
    style = (spec.get("style") or ("news" if spec.get("items") else "classic")).lower()
    img = apply_style(style, img, spec, cfg, area, FONTS)

    d = ImageDraw.Draw(img)
    ff = _font(FONTS["bold"], H * 0.04)
    while d.textlength(FOOTER, font=ff) > W * 0.6:
        ff = _font(FONTS["bold"], ff.size - 2)
    fx, fy = W * cfg["footer_x"], H * cfg["footer_y"]
    tw = d.textlength(FOOTER, font=ff)
    bb = d.textbbox((0, 0), FOOTER, font=ff)
    pad_x, pad_y = H * 0.03, H * 0.015
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(overlay).rounded_rectangle(
        [fx - tw / 2 - pad_x, fy + bb[1] - pad_y, fx + tw / 2 + pad_x, fy + bb[3] + pad_y],
        radius=H * 0.04, fill=cfg["pill"])
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)
    d.text((fx - tw / 2, fy), FOOTER, font=ff, fill=cfg["footer_color"])
    img.save(out, quality=90)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        render(json.load(fh), sys.argv[2])
    print("saved", sys.argv[2])
