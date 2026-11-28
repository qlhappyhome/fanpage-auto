"""Các kiểu bố cục ảnh (style) cho fanpage Vietlott Bình Dương.

Mỗi hàm nhận (img, spec, cfg, area, fonts) và vẽ trực tiếp lên img (RGB), trả về img.
area = (x0, y0, x1, y1) theo pixel: vùng trống để vẽ nội dung.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from big3d import black_font, render_big3d


# ---------- tiện ích chung ----------

def _font(path, size):
    return ImageFont.truetype(path, max(int(size), 12))


def _fit(d, text, path, size, max_w, black=False):
    while size > 14:
        f = black_font(path, size) if black else _font(path, size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return black_font(path, size) if black else _font(path, size)


def _center_text(d, cx, y, text, f, fill, stroke=0, stroke_fill=None):
    w = d.textlength(text, font=f) + stroke * 2
    top = d.textbbox((0, 0), text, font=f, stroke_width=stroke)[1]
    d.text((cx - w / 2, y - top), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    return bb[3] - bb[1]


def _wrap(d, text, f, max_w, max_lines=2):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while d.textlength(lines[-1] + "…", font=f) > max_w and " " in lines[-1]:
            lines[-1] = lines[-1].rsplit(" ", 1)[0]
        lines[-1] += "…"
    return lines


def sparkles(img, rng, area, n=14, colors=((255, 255, 255), (255, 220, 90))):
    """Rắc vài ngôi sao lấp lánh 4 cánh quanh vùng nội dung."""
    x0, y0, x1, y1 = area
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for _ in range(n):
        x = rng.uniform(x0 - (x1 - x0) * 0.08, x1 + (x1 - x0) * 0.08)
        y = rng.uniform(y0, y1)
        r = rng.uniform(6, 22) * img.size[1] / 1100
        c = rng.choice(colors)
        a = rng.randint(150, 255)
        ld.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
                    (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)],
                   fill=c + (a,))
    glow = layer.filter(ImageFilter.GaussianBlur(3))
    base = img.convert("RGBA")
    base = Image.alpha_composite(base, glow)
    base = Image.alpha_composite(base, layer)
    return base.convert("RGB")


def ribbon(img, cx, y, text, path, size, max_w, color=(200, 20, 30), dark=(120, 8, 15), fg=(255, 255, 255)):
    """Dải ruy băng có đuôi gấp, chữ trắng ở giữa. Trả về (img, chiều cao)."""
    d = ImageDraw.Draw(img)
    f = _fit(d, text, path, size, max_w * 0.82)
    tw = d.textlength(text, font=f)
    bb = d.textbbox((0, 0), text, font=f)
    th = bb[3] - bb[1]
    pad_x, pad_y = th * 0.9, th * 0.45
    w, h = tw + pad_x * 2, th + pad_y * 2
    x0, x1 = cx - w / 2, cx + w / 2
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    tail = h * 0.7
    # đuôi
    ld.polygon([(x0 + h * 0.3, y + h * 0.25), (x0 - tail, y + h * 0.25), (x0 - tail + h * 0.35, y + h * 0.75),
                (x0 - tail, y + h * 1.25), (x0 + h * 0.3, y + h * 1.25)], fill=color + (255,))
    ld.polygon([(x1 - h * 0.3, y + h * 0.25), (x1 + tail, y + h * 0.25), (x1 + tail - h * 0.35, y + h * 0.75),
                (x1 + tail, y + h * 1.25), (x1 - h * 0.3, y + h * 1.25)], fill=color + (255,))
    ld.polygon([(x0, y + h), (x0 + h * 0.3, y + h * 1.25), (x0 + h * 0.3, y + h)], fill=dark + (255,))
    ld.polygon([(x1, y + h), (x1 - h * 0.3, y + h * 1.25), (x1 - h * 0.3, y + h)], fill=dark + (255,))
    shadow = layer.filter(ImageFilter.GaussianBlur(6))
    ld.rounded_rectangle([x0, y, x1, y + h], radius=h * 0.12, fill=color + (255,))
    ld.rectangle([x0, y, x1, y + h * 0.45], fill=tuple(min(255, c + 35) for c in color) + (255,))
    base = Image.alpha_composite(img.convert("RGBA"), shadow)
    base = Image.alpha_composite(base, layer).convert("RGB")
    d = ImageDraw.Draw(base)
    d.text((cx - tw / 2, y + pad_y - bb[1]), text, font=f, fill=fg)
    return base, h * 1.25


def sunburst(img, cx, cy, radius, color=(255, 215, 80), rays=24, alpha=110, rng=None):
    """Tia sáng toả tròn sau con số."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    rot = (rng.random() if rng else 0) * math.pi
    for i in range(rays):
        a0 = rot + 2 * math.pi * i / rays
        a1 = a0 + math.pi / rays
        ld.polygon([(cx, cy), (cx + radius * math.cos(a0), cy + radius * math.sin(a0)),
                    (cx + radius * math.cos(a1), cy + radius * math.sin(a1))], fill=color + (alpha,))
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    steps = 40
    for s in range(steps):
        r = radius * (1 - s / steps)
        md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=int(255 * (s / steps) ** 0.8))
    layer.putalpha(Image.composite(layer.split()[3], Image.new("L", img.size, 0), mask))
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - radius * 0.55, cy - radius * 0.35, cx + radius * 0.55, cy + radius * 0.35],
               fill=(255, 255, 255, 170))
    glow = glow.filter(ImageFilter.GaussianBlur(radius * 0.18))
    base = Image.alpha_composite(img.convert("RGBA"), layer)
    return Image.alpha_composite(base, glow).convert("RGB")


BALL_COLORS = [(230, 35, 45), (250, 170, 20), (30, 120, 220), (25, 160, 75), (150, 60, 200), (240, 110, 30)]


def ball(diam, color, text, font_path, special=False):
    """Quả bóng xổ số bóng loáng 3D có số ở giữa."""
    s = int(diam)
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    steps = 60
    hx, hy = s * 0.36, s * 0.32
    for i in range(steps):
        t = i / steps
        r = s / 2 * (1 - t)
        cx = s / 2 + (hx - s / 2) * t
        cy = s / 2 + (hy - s / 2) * t
        k = t ** 1.4
        dark = tuple(c * 0.72 for c in color)
        light = tuple(c + (255 - c) * 0.55 for c in color)
        col = tuple(min(255, int(a + (b - a) * k)) for a, b in zip(dark, light))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,))
    # vòng trắng chứa số
    ir = s * 0.29
    ring = (255, 220, 70) if special else (255, 255, 255)
    d.ellipse([s / 2 - ir, s / 2 - ir, s / 2 + ir, s / 2 + ir], fill=ring + (255,))
    f = black_font(font_path, s * 0.30)
    tw = d.textlength(text, font=f)
    bb = d.textbbox((0, 0), text, font=f)
    d.text((s / 2 - tw / 2, s / 2 - (bb[1] + bb[3]) / 2), text, font=f, fill=(40, 20, 20))
    # đốm sáng
    hl = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([s * 0.18, s * 0.10, s * 0.48, s * 0.30], fill=(255, 255, 255, 150))
    hl = hl.filter(ImageFilter.GaussianBlur(s * 0.04))
    im = Image.alpha_composite(im, hl)
    return im


def paste_with_shadow(img, piece, x, y, blur=8, offset=(6, 10), alpha=90):
    sh = Image.new("RGBA", piece.size, (0, 0, 0, 0))
    sh.putalpha(piece.split()[3].point(lambda v: v * alpha // 255))
    pad = blur * 3
    canvas = Image.new("RGBA", (piece.width + pad * 2, piece.height + pad * 2), (0, 0, 0, 0))
    canvas.paste(sh, (pad, pad), sh)
    canvas = canvas.filter(ImageFilter.GaussianBlur(blur))
    base = img.convert("RGBA")
    base.alpha_composite(canvas, (int(x + offset[0] - pad), int(y + offset[1] - pad)))
    base.alpha_composite(piece, (int(x), int(y)))
    return base.convert("RGB")


# ---------- các style ----------

def style_classic(img, spec, cfg, area, fonts):
    """Khối chữ giữa ảnh, số tiền vàng 3D (mẫu ban đầu)."""
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = area
    cx, aw, ah = (x0 + x1) / 2, x1 - x0, y1 - y0
    rows = [("kicker", fonts["bold"], 0.075, cfg["soft"]), ("label", fonts["bold"], 0.10, cfg["main"]),
            ("big", None, 0.38, None), ("unit", fonts["bold"], 0.085, cfg["main"]),
            ("box1", fonts["bold"], 0.075, cfg["main"]), ("box2", fonts["reg"], 0.068, cfg["soft"])]
    items = []
    for key, path, ratio, color in rows:
        text = (spec.get(key) or "").strip()
        if not text:
            continue
        if key == "big":
            f = _fit(d, text, fonts["black"], ah * ratio, aw * 0.85, black=True)
            bb = d.textbbox((0, 0), text, font=f)
            items.append((key, text, f.size, None, (bb[3] - bb[1]) * 1.22))
        else:
            f = _fit(d, text, path, ah * ratio, aw)
            bb = d.textbbox((0, 0), text, font=f)
            items.append((key, text, f, color, bb[3] - bb[1]))
    gap = ah * 0.035
    total = sum(i[4] for i in items) + gap * (len(items) - 1)
    y = y0 + max((ah - total) / 2, 0)
    for key, text, f, color, h in items:
        if key == "big":
            render_big3d(img, text, cx, y, fonts["black"], f, aw, outline=cfg["outline3d"], depth_color=cfg["depth3d"])
            d = ImageDraw.Draw(img)
        else:
            _center_text(d, cx, y, text, f, color)
        y += h + gap
    return img


def style_burst(img, spec, cfg, area, fonts, rng):
    """Ruy băng đỏ ở trên + tia sáng vàng toả sau con số + kim tuyến."""
    x0, y0, x1, y1 = area
    cx, aw, ah = (x0 + x1) / 2, x1 - x0, y1 - y0
    y = y0
    d = ImageDraw.Draw(img)
    if spec.get("kicker"):
        y += _center_text(d, cx, y, spec["kicker"], _fit(d, spec["kicker"], fonts["bold"], ah * 0.065, aw),
                          cfg["soft"]) + ah * 0.03
    label = spec.get("label") or spec.get("ribbon")
    if label:
        img, h = ribbon(img, cx, y, label, fonts["bold"], ah * 0.085, aw * 0.9,
                        color=cfg.get("ribbon", (205, 20, 35)), dark=cfg.get("ribbon_dark", (120, 8, 15)))
        y += h + ah * 0.02
    big = (spec.get("big") or "").strip()
    if big:
        d = ImageDraw.Draw(img)
        f = _fit(d, big, fonts["black"], ah * 0.40, aw * 0.85, black=True)
        bb = d.textbbox((0, 0), big, font=f)
        bh = bb[3] - bb[1]
        img = sunburst(img, cx, y + bh * 0.55, aw * 0.48, rng=rng)
        img = sparkles(img, rng, (x0, y, x1, y + bh * 1.2), n=16)
        render_big3d(img, big, cx, y, fonts["black"], f.size, aw, outline=cfg["outline3d"],
                     depth_color=cfg["depth3d"], reflect=False)
        y += bh * 1.12 + ah * 0.03
    d = ImageDraw.Draw(img)
    for key, path, ratio, color in [("unit", fonts["bold"], 0.075, cfg["main"]), ("box1", fonts["bold"], 0.068, cfg["main"]),
                                    ("box2", fonts["reg"], 0.062, cfg["soft"])]:
        text = (spec.get(key) or "").strip()
        if text and y < y1:
            y += _center_text(d, cx, y, text, _fit(d, text, path, ah * ratio, aw), color) + ah * 0.025
    return img


def style_balls(img, spec, cfg, area, fonts, rng):
    """Hàng bóng xổ số 3D in bộ số trúng thưởng – hợp với bài [Kết quả]."""
    x0, y0, x1, y1 = area
    cx, aw, ah = (x0 + x1) / 2, x1 - x0, y1 - y0
    nums = [str(n) for n in (spec.get("balls") or [])]
    special = str(spec.get("special") or "").strip()
    if not nums:
        return style_burst(img, spec, cfg, area, fonts, rng)
    d = ImageDraw.Draw(img)
    y = y0
    if spec.get("kicker"):
        y += _center_text(d, cx, y, spec["kicker"], _fit(d, spec["kicker"], fonts["bold"], ah * 0.065, aw),
                          cfg["soft"]) + ah * 0.025
    if spec.get("label"):
        y += _center_text(d, cx, y, spec["label"], _fit(d, spec["label"], fonts["bold"], ah * 0.09, aw),
                          cfg["main"]) + ah * 0.04
    count = len(nums) + (1 if special else 0)
    gap_sep = 0.35 if special else 0
    diam = min(ah * 0.25, aw * 1.05 / (count + gap_sep + (count - 1) * 0.12))
    total_w = diam * count + diam * 0.12 * (count - 1) + diam * gap_sep
    bx = cx - total_w / 2
    palette = BALL_COLORS[:]
    rng.shuffle(palette)
    img = sparkles(img, rng, (x0, y - diam * 0.3, x1, y + diam * 1.2), n=10)
    for i, n in enumerate(nums):
        b = ball(diam, palette[i % len(palette)], n.zfill(2), fonts["black"])
        img = paste_with_shadow(img, b, bx, y)
        bx += diam * 1.12
    if special:
        d = ImageDraw.Draw(img)
        bx += diam * gap_sep * 0.1
        sep_f = _font(fonts["bold"], diam * 0.6)
        d.text((bx - diam * 0.05, y + diam * 0.12), "|", font=sep_f, fill=cfg["main"])
        bx += diam * gap_sep * 0.9
        b = ball(diam, (200, 150, 20), special.zfill(2), fonts["black"], special=True)
        img = paste_with_shadow(img, b, bx, y)
    y += diam * 1.25
    big = (spec.get("big") or "").strip()
    d = ImageDraw.Draw(img)
    if big:
        f = _fit(d, big, fonts["black"], ah * 0.24, aw * 0.8, black=True)
        render_big3d(img, big, cx, y, fonts["black"], f.size, aw, outline=cfg["outline3d"],
                     depth_color=cfg["depth3d"], reflect=False)
        bb = d.textbbox((0, 0), big, font=f)
        y += (bb[3] - bb[1]) * 1.15 + ah * 0.02
        d = ImageDraw.Draw(img)
    for key, path, ratio, color in [("unit", fonts["bold"], 0.07, cfg["main"]), ("box1", fonts["bold"], 0.065, cfg["main"]),
                                    ("box2", fonts["reg"], 0.06, cfg["soft"])]:
        text = (spec.get(key) or "").strip()
        if text and y < y1:
            y += _center_text(d, cx, y, text, _fit(d, text, path, ah * ratio, aw), color) + ah * 0.02
    return img


def style_news(img, spec, cfg, area, fonts, rng):
    """Bảng điểm tin: ruy băng tiêu đề + 3–4 thẻ kính, mỗi thẻ một tin có số thứ tự."""
    x0, y0, x1, y1 = area
    cx, aw, ah = (x0 + x1) / 2, x1 - x0, y1 - y0
    title = spec.get("title") or spec.get("label") or "ĐIỂM TIN XỔ SỐ"
    img, h = ribbon(img, cx, y0, title, fonts["bold"], ah * 0.085, aw,
                    color=cfg.get("ribbon", (205, 20, 35)), dark=cfg.get("ribbon_dark", (120, 8, 15)))
    y = y0 + h + ah * 0.03
    news = [n for n in (spec.get("items") or []) if n][:4] or [t for t in (spec.get("box1"), spec.get("box2")) if t]
    if not news:
        return img
    space = y1 - y
    card_h = min(space / len(news) - ah * 0.025, ah * 0.2)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    rects = []
    for i in range(len(news)):
        top = y + i * (card_h + ah * 0.025)
        r = [x0 - aw * 0.04, top, x1 + aw * 0.04, top + card_h]
        rects.append(r)
        ld.rounded_rectangle(r, radius=card_h * 0.25, fill=(255, 255, 255, 215), outline=cfg["main"] + (90,), width=3)
    shadow = layer.filter(ImageFilter.GaussianBlur(8))
    base = Image.alpha_composite(img.convert("RGBA"), shadow)
    base = Image.alpha_composite(base, layer).convert("RGB")
    d = ImageDraw.Draw(base)
    nf = black_font(fonts["black"], card_h * 0.5)
    for i, (text, r) in enumerate(zip(news, rects)):
        bd = card_h * 0.72
        bx, by = r[0] + card_h * 0.18, r[1] + (card_h - bd) / 2
        d.ellipse([bx, by, bx + bd, by + bd], fill=cfg.get("ribbon", (205, 20, 35)))
        n = str(i + 1)
        tw = d.textlength(n, font=nf)
        bb = d.textbbox((0, 0), n, font=nf)
        d.text((bx + bd / 2 - tw / 2, by + bd / 2 - (bb[1] + bb[3]) / 2), n, font=nf, fill=(255, 255, 255))
        tx = bx + bd + card_h * 0.22
        maxw = r[2] - tx - card_h * 0.2
        f = _fit(d, "Ag", fonts["bold"], card_h * 0.27, 10 ** 6)
        lines = _wrap(d, text, f, maxw, 2)
        lh = (d.textbbox((0, 0), "Ag", font=f)[3]) * 1.12
        ty = r[1] + (card_h - lh * len(lines)) / 2
        for ln in lines:
            d.text((tx, ty), ln, font=f, fill=cfg["main"])
            ty += lh
    return base


STYLES = {"classic": style_classic, "burst": style_burst, "balls": style_balls, "news": style_news}


def apply_style(name, img, spec, cfg, area, fonts):
    rng = random.Random(str(spec))
    fn = STYLES.get(name, style_classic)
    if fn is style_classic:
        return fn(img, spec, cfg, area, fonts)
    return fn(img, spec, cfg, area, fonts, rng)
