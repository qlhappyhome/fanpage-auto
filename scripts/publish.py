"""Thêm một bài mới vào nguồn RSS của một fanpage.

Dùng:
  python3 scripts/publish.py --page vietlott --title "Tiêu đề" \
      --caption caption.txt --image anh.jpg

- Chép ảnh vào <page>/images/<mã bài>.jpg
- Ghi bài vào <page>/items.json và dựng lại <page>/feed.xml
- Thẻ <link> của mỗi bài là đường dẫn công khai tới ảnh, để Zapier
  đưa thẳng vào bước "Create Page Photo" trên Facebook.
- Xoá ảnh cũ hơn 90 ngày để kho luôn gọn.
Sau đó tự commit và push lên GitHub (cần chạy git push riêng nếu muốn).
"""
import argparse
import datetime as dt
import json
import os
import shutil
from email.utils import format_datetime
from xml.sax.saxutils import escape

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RAW_BASE = "https://raw.githubusercontent.com/qlhappyhome/fanpage-auto/main"
PAGES = {
    "vietlott": {"name": "Vietlott Bình Dương", "desc": "Tin tức Vietlott cho fanpage Vietlott Bình Dương"},
    "shopee": {"name": "Shopee Collect", "desc": "Xu hướng mua sắm Shopee cho fanpage Shopee Collect"},
}
KEEP_ITEMS = 30
KEEP_DAYS = 90
VN = dt.timezone(dt.timedelta(hours=7))


def build_feed(page, items):
    meta = PAGES[page]
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0">',
        "<channel>",
        f"<title>{escape(meta['name'])}</title>",
        f"<link>{RAW_BASE}/{page}/feed.xml</link>",
        f"<description>{escape(meta['desc'])}</description>",
        "<language>vi</language>",
    ]
    for it in items:
        img_url = f"{RAW_BASE}/{page}/images/{it['image']}" if it.get("image") else None
        # <link>: đường dẫn ảnh nếu có; bài chỉ có chữ thì trỏ về kho (Zapier sẽ đăng bài chữ)
        link = img_url or f"https://github.com/qlhappyhome/fanpage-auto#{page}-{it['id']}"
        parts += [
            "<item>",
            f"<title>{escape(it['title'])}</title>",
            f"<link>{link}</link>",
            f"<guid isPermaLink=\"false\">{page}-{it['id']}</guid>",
            f"<pubDate>{it['pubDate']}</pubDate>",
            f"<description>{escape(it['caption'])}</description>",
        ]
        if img_url:
            parts.append(f'<enclosure url="{img_url}" type="image/jpeg" length="{it["size"]}"/>')
        parts.append("</item>")
    parts += ["</channel>", "</rss>", ""]
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", required=True, choices=PAGES.keys())
    ap.add_argument("--title", required=True)
    ap.add_argument("--caption", required=True, help="đường dẫn file chữ chứa nội dung bài")
    ap.add_argument("--image", help="ảnh đính kèm (không bắt buộc với Shopee Collect)")
    a = ap.parse_args()

    page_dir = os.path.join(REPO, a.page)
    img_dir = os.path.join(page_dir, "images")
    os.makedirs(img_dir, exist_ok=True)
    items_path = os.path.join(page_dir, "items.json")
    items = []
    if os.path.exists(items_path):
        with open(items_path, encoding="utf-8") as fh:
            items = json.load(fh)

    now = dt.datetime.now(VN)
    pid = now.strftime("%Y%m%d-%H%M")
    img_name = None
    if a.image:
        img_name = f"{pid}.jpg"
        shutil.copyfile(a.image, os.path.join(img_dir, img_name))
    with open(a.caption, encoding="utf-8") as fh:
        caption = fh.read().strip()

    items = [it for it in items if it["id"] != pid]
    items.insert(0, {
        "id": pid,
        "title": a.title.strip(),
        "caption": caption,
        "image": img_name,
        "size": os.path.getsize(os.path.join(img_dir, img_name)) if img_name else 0,
        "pubDate": format_datetime(now),
    })
    items = items[:KEEP_ITEMS]

    # xoá ảnh cũ hơn KEEP_DAYS ngày và không còn trong feed
    keep = {it["image"] for it in items if it.get("image")}
    cutoff = now - dt.timedelta(days=KEEP_DAYS)
    for f in os.listdir(img_dir):
        p = os.path.join(img_dir, f)
        if f not in keep and dt.datetime.fromtimestamp(os.path.getmtime(p), VN) < cutoff:
            os.remove(p)

    with open(items_path, "w", encoding="utf-8") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(page_dir, "feed.xml"), "w", encoding="utf-8") as fh:
        fh.write(build_feed(a.page, items))
    print("added", pid, "->", f"{RAW_BASE}/{a.page}/images/{img_name}" if img_name else "(bài chỉ có chữ)")


if __name__ == "__main__":
    main()
