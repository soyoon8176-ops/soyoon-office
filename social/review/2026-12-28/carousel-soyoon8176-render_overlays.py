#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
render_overlays.py — 2026-12-26 IG 캐러셀 v2 오버레이 재편집 (공통기준 2-2-6)

- 입력: commit 0ebd3423 의 클린 원본 JPG 10장 (clean/*.jpg, 1080x1350)
- 출력: 1080x1350 JPG 10장 (quality=95, subsampling=0) + contact sheet 2장
- 텍스트 문구는 fd8b5a7a 승인본과 동일. 배치·색·그림자만 2-2-6 기준으로 재적용.
- 실행: python3 render_overlays.py [--config overlay_config.json] [--root ..]
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

# ---------- helpers ----------

def hex_rgba(h, alpha=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


class FontBank:
    def __init__(self, path):
        self.path = path
        self.cache = {}

    def get(self, size, weight):
        key = (int(size), weight)
        if key not in self.cache:
            f = ImageFont.truetype(self.path, int(size))
            try:
                f.set_variation_by_name(weight)
            except Exception:
                pass
            self.cache[key] = f
        return self.cache[key]


def ink_bbox(font, text):
    """Ink bbox relative to draw origin (l, t, r, b)."""
    return font.getbbox(text)


def draw_text_ink(draw, xy, text, font, fill):
    """Place so that the INK top-left lands on xy."""
    l, t, r, b = font.getbbox(text)
    draw.text((xy[0] - l, xy[1] - t), text, font=font, fill=fill)
    return (xy[0], xy[1], xy[0] + (r - l), xy[1] + (b - t))


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / float(e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def apply_veil(rgba_img, veil):
    """Soft white gradient wash at the top-left text side (never reaches x>840)."""
    W, H = rgba_img.size
    xs = np.arange(W, dtype=np.float32)[None, :]
    ys = np.arange(H, dtype=np.float32)[:, None]
    y_fade = 1.0 - smoothstep(0, veil["y_fade_end"], ys)          # 1 at y=0 -> 0 at y_fade_end
    x_fade = 1.0 - smoothstep(veil["x_full_until"], veil["x_fade_end"], xs)
    alpha = veil["alpha"] * y_fade * x_fade
    alpha[:, int(veil["x_fade_end"]) + 1:] = 0.0                  # hard-stop before IG zone
    alpha = np.clip(alpha, 0, 1)
    a = (alpha * 255).astype(np.uint8)
    white = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    white.putalpha(Image.fromarray(a, mode="L"))
    return Image.alpha_composite(rgba_img, white)


def blurred_shadow(mask_img, offset_y, blur, alpha):
    """Take an L mask, return RGBA black shadow layer."""
    W, H = mask_img.size
    shifted = Image.new("L", (W, H), 0)
    shifted.paste(mask_img, (0, offset_y))
    shifted = shifted.filter(ImageFilter.GaussianBlur(blur))
    arr = (np.asarray(shifted).astype(np.float32) * alpha).astype(np.uint8)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.putalpha(Image.fromarray(arr, mode="L"))
    return layer


def pill(text, font, height, pad_x, radius, fill_rgba, text_rgba, shadow, weight="label"):
    """Return (RGBA image, width, height, text_bbox_inside)."""
    l, t, r, b = font.getbbox(text)
    tw, th = r - l, b - t
    w = int(tw + pad_x * 2)
    h = height
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=fill_rgba)
    # center text ink
    tx = (w - tw) / 2 - l
    ty = (h - th) / 2 - t
    d.text((tx, ty), text, font=font, fill=text_rgba)
    # shadow layer
    if shadow:
        mask = Image.new("L", (w + 20, h + 20), 0)
        dm = ImageDraw.Draw(mask)
        dm.rounded_rectangle([10, 10, 10 + w - 1, 10 + h - 1], radius=radius, fill=255)
        sh = blurred_shadow(mask, shadow["offset_y"], shadow["blur"], shadow["alpha"])
        canvas = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
        canvas = Image.alpha_composite(canvas, sh)
        canvas.alpha_composite(img, (10, 10))
        return canvas, w, h, 10
    return img, w, h, 0


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(os.path.dirname(__file__), "overlay_config.json"))
    ap.add_argument("--root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    ap.add_argument("--report", default=None)
    args = ap.parse_args()

    root = args.root
    cfg = json.load(open(args.config, encoding="utf-8"))
    st = cfg["style"]
    safe = cfg["safe"]
    ig = safe["ig_free_zone"]
    W, H = cfg["meta"]["canvas"]
    font_path = os.path.join(root, st["font_path"])
    fb = FontBank(font_path)

    report = []
    outputs = []

    for card in cfg["cards"]:
        name = f'{card["account"]}-{card["card"]}'
        src = os.path.join(root, card["src"])
        out = os.path.join(root, card["out"])
        base = Image.open(src).convert("RGBA")
        assert base.size == (W, H), (src, base.size)

        if card.get("veil"):
            base = apply_veil(base, card["veil"])

        # --- build overlay layer (text + pills) on transparent canvas
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        dark_text = card["theme"] == "dark_on_light"
        color_hex = st["navy"] if dark_text else st["white"]
        fill = hex_rgba(color_hex, st.get("text_alpha", 240))

        tsize = card.get("title_size", st["title_size"])
        tfont = fb.get(tsize, st["title_weight"])
        sfont = fb.get(st["sub_size"], st["sub_weight"])

        boxes = []  # (kind, label, x0, y0, x1, y1)

        # title lines
        y = card["title_y"]
        title_boxes = []
        for line in card["title_lines"]:
            l, t, r, b = tfont.getbbox(line)
            lw, lh = r - l, b - t
            if card["align"] == "right":
                x0 = card["text_right_x"] - lw
            else:
                x0 = card["text_x"]
            bb = draw_text_ink(draw, (x0, y), line, tfont, fill)
            title_boxes.append(bb)
            boxes.append(("title", line, *bb))
            y = bb[3] + st["title_line_gap"]
        title_bottom = max(bb[3] for bb in title_boxes)

        # sub lines
        y = title_bottom + st["title_sub_gap"]
        for line in card["sub_lines"]:
            l, t, r, b = sfont.getbbox(line)
            lw = r - l
            if card["align"] == "right":
                x0 = card["text_right_x"] - lw
            else:
                x0 = card["text_x"]
            bb = draw_text_ink(draw, (x0, y), line, sfont, fill)
            boxes.append(("sub", line, *bb))
            y = bb[3] + st["sub_line_gap"]

        # --- pills (bottom band, separated: AI label bottom-left, page number bottom-right)
        ps = st["pill"]
        pfont = fb.get(ps["font_size"], ps["weight"])
        page_rgba = hex_rgba(ps["text_hex"], 255)
        page_l, pw, ph, pad = pill(card["page"], pfont, ps["height"], ps["pad_x"], ps["radius"],
                                   tuple(ps["fill_rgba"]), page_rgba, ps["shadow"])
        ai_l, aw, ah, _ = pill(card["ai_label"], pfont, ps["height"], ps["pad_x"], ps["radius"],
                               tuple(ps["fill_rgba"]), page_rgba, ps["shadow"])

        bottom = safe["y1"]
        page_x = safe["x1"] - pw
        page_y = bottom - ph
        ai_x = safe["x0"]
        ai_y = bottom - ph

        # draw shadow+pills onto overlay
        for layer, (px, py) in ((page_l, (page_x - pad, page_y - pad)), (ai_l, (ai_x - pad, ai_y - pad))):
            overlay.alpha_composite(layer, (px, py))
        draw = ImageDraw.Draw(overlay)
        boxes.append(("page", card["page"], page_x, page_y, page_x + pw, page_y + ph))
        boxes.append(("ai", card["ai_label"], ai_x, ai_y, ai_x + aw, ai_y + ah))

        # --- shadow for white text (light_on_dark) : thin soft shadow
        if not dark_text:
            # text-only mask
            tmask = Image.new("L", (W, H), 0)
            td = ImageDraw.Draw(tmask)
            y = card["title_y"]
            for line in card["title_lines"]:
                l, t, r, b = tfont.getbbox(line)
                lw = r - l
                x0 = card["text_right_x"] - lw if card["align"] == "right" else card["text_x"]
                td.text((x0 - l, y - t), line, font=tfont, fill=255)
                y = y + (b - t) + st["title_line_gap"]
            y = title_bottom + st["title_sub_gap"]
            for line in card["sub_lines"]:
                l, t, r, b = sfont.getbbox(line)
                lw = r - l
                x0 = card["text_right_x"] - lw if card["align"] == "right" else card["text_x"]
                td.text((x0 - l, y - t), line, font=sfont, fill=255)
                y = y + (b - t) + st["sub_line_gap"]
            sh = st["light_text_shadow"]
            shadow_layer = blurred_shadow(tmask, sh["offset_y"], sh["blur"], sh["alpha"])
            # shadow beneath overlay
            base = Image.alpha_composite(base, shadow_layer)

        final = Image.alpha_composite(base, overlay)

        # --- validation
        problems = []
        for kind, label, x0, y0, x1, y1 in boxes:
            if x0 < safe["x0"] or x1 > safe["x1"] or y0 < safe["y0"] or y1 > safe["y1"]:
                problems.append(f"safe-area violated [{kind}] {label!r} bbox=({x0},{y0},{x1},{y1})")
            # IG free zone: any part with y<180 must not have x>840
            if y0 < ig["y_lt"] and x1 > ig["x_gt"]:
                problems.append(f"IG zone violated [{kind}] {label!r} bbox=({x0},{y0},{x1},{y1})")
        # overlap between boxes
        def overlap(a, b):
            return not (a[4] <= b[2] or b[4] <= a[2] or a[5] <= b[3] or b[5] <= a[3])
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                if overlap(boxes[i], boxes[j]):
                    problems.append(f"overlap: {boxes[i][0]}:{boxes[i][1]!r} vs {boxes[j][0]}:{boxes[j][1]!r}")
        # verify actual overlay alpha in IG zone is zero
        oa = np.asarray(overlay.split()[-1])
        ig_max = int(oa[0:ig["y_lt"], ig["x_gt"] + 1:W].max())
        if ig_max > 0:
            problems.append(f"overlay alpha in IG zone = {ig_max}")
        # verify final image not blank-rendered in margins check: text alpha in safe zone
        if problems:
            print(f"[FAIL] {name}")
            for p in problems:
                print("   -", p)
            sys.exit(1)

        os.makedirs(os.path.dirname(out), exist_ok=True)
        final.convert("RGB").save(out, "JPEG", quality=95, subsampling=0, optimize=True)

        report.append({
            "file": os.path.basename(out),
            "account": card["account"],
            "card": card["card"],
            "page": card["page"],
            "theme": card["theme"],
            "align": card["align"],
            "text_boxes": [
                {"kind": k, "text": lbl, "bbox": [int(x0), int(y0), int(x1), int(y1)]}
                for k, lbl, x0, y0, x1, y1 in boxes
            ],
            "ig_zone_alpha_max": ig_max,
            "ig_zone_covered": False,
        })
        outputs.append((card["account"], card["card"], out))
        print(f"[OK] {name} -> {card['out']}  title={tsize}px  page_pill=({page_x},{page_y},{page_x+pw},{page_y+ph}) ai_pill=({ai_x},{ai_y},{ai_x+aw},{ai_y+ah})")

    # --- contact sheets (5 across, 360x450 each => 1800x450)
    contact_accounts = cfg.get("meta", {}).get("contact_accounts") or sorted({c["account"] for c in cfg["cards"]})
    for account in contact_accounts:
        sheet = Image.new("RGB", (1800, 450), (255, 255, 255))
        for i in range(1, 6):
            p = os.path.join(root, "out", f"{account}-{i}.jpg")
            im = Image.open(p).convert("RGB").resize((360, 450), Image.LANCZOS)
            sheet.paste(im, ((i - 1) * 360, 0))
        out = os.path.join(root, "out", f"{account}-contact.jpg")
        sheet.save(out, "JPEG", quality=92, subsampling=0)
        print(f"[OK] contact sheet -> {out}")

    rep_path = args.report or os.path.join(root, "build", "layout_report.json")
    json.dump(report, open(rep_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"[OK] layout report -> {rep_path}")


if __name__ == "__main__":
    main()
