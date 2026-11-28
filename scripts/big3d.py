from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

def black_font(path, size):
    f = ImageFont.truetype(path, int(size))
    try:
        f.set_variation_by_axes([900])
    except Exception:
        pass
    return f

def gradient(size, stops):
    """Vertical gradient image (RGB) from list of (pos, color)."""
    w, h = size
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            if p0 <= t <= p1:
                k = (t - p0) / max(p1 - p0, 1e-6)
                g.putpixel((0, y), tuple(int(a + (b - a) * k) for a, b in zip(c0, c1)))
                break
    return g.resize((w, h))

def render_big3d(img, text, cx, top, font_path, size, max_w,
                 outline=(120, 8, 18), depth_color=(90, 5, 12), reflect=True, stops=None):
    """Draw a thick, gold, extruded 3D number with gloss + reflection. Returns bottom y (incl. reflection)."""
    d = ImageDraw.Draw(img)
    while size > 20:
        f = black_font(font_path, size)
        if d.textlength(text, font=f) + size * 0.25 <= max_w:
            break
        size -= 4
    stroke = max(int(size * 0.045), 2)
    depth = max(int(size * 0.07), 3)
    bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = depth + stroke + int(size * 0.1)
    W, H = tw + pad * 2, th + pad * 2
    ox, oy = pad - bb[0], pad - bb[1]

    def mask(dx=0, dy=0, sw=0):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).text((ox + dx, oy + dy), text, font=f, fill=255, stroke_width=sw, stroke_fill=255)
        return m

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft shadow
    sh = mask(depth + 4, depth + 6, stroke).filter(ImageFilter.GaussianBlur(size * 0.05))
    layer.paste(Image.new("RGBA", (W, H), (0, 0, 0, 110)), (0, 0), sh)
    # extrusion
    for i in range(depth, 0, -1):
        layer.paste(Image.new("RGBA", (W, H), depth_color + (255,)), (0, 0), mask(i, i, stroke))
    # outline
    layer.paste(Image.new("RGBA", (W, H), outline + (255,)), (0, 0), mask(0, 0, stroke))
    # gold fill
    fill_mask = mask()
    gold = gradient((W, H), stops or [(0.0, (255, 250, 205)), (0.42, (255, 214, 70)), (0.55, (240, 160, 20)), (1.0, (255, 205, 60))])
    layer.paste(gold.convert("RGBA"), (0, 0), fill_mask)
    # gloss on upper part
    gloss = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(gloss)
    gd.rectangle([0, 0, W, oy + bb[1] + th * 0.42], fill=90)
    gloss = ImageChops.multiply(gloss, fill_mask)
    layer.paste(Image.new("RGBA", (W, H), (255, 255, 255, 255)), (0, 0), gloss)
    # thin inner highlight line
    x0 = int(cx - W / 2)
    img.paste(layer, (x0, int(top - pad)), layer)
    bottom = top - pad + H
    if reflect:
        ref = layer.transpose(Image.FLIP_TOP_BOTTOM)
        rh = int(H * 0.38)
        ref = ref.crop((0, 0, W, rh))
        fade = Image.new("L", (W, rh))
        for y in range(rh):
            ImageDraw.Draw(fade).line([(0, y), (W, y)], fill=int(95 * (1 - y / rh) ** 2))
        alpha = ImageChops.multiply(ref.split()[3], fade)
        ref.putalpha(alpha)
        ry = int(top - pad + H - pad * 1.6)
        img.paste(ref, (x0, ry), ref)
        bottom = ry + rh * 0.55
    return bottom, th
