"""Annotate Benjamen's 14 iPhone XR Gmail-creation screenshots with crisp red boxes, arrows, and step badges."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\creating account using iphoneXR")
OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_iphoneXR")
PREVIEW_PATH = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_preview.jpg")

RED = (239, 35, 35, 255)
RED_GLOW = (239, 35, 35, 55)
WHITE = (255, 255, 255, 255)


def _font(size: int) -> ImageFont.ImageFont:
    for cand in (
        Path("C:/Windows/Fonts/arialbd.ttf"),
        Path("C:/Windows/Fonts/seguisb.ttf"),
    ):
        if cand.exists():
            return ImageFont.truetype(str(cand), size=size)
    return ImageFont.load_default()


def draw_box(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], width: int = 7, radius: int = 18) -> None:
    x0, y0, x1, y1 = rect
    draw.rounded_rectangle((x0, y0, x1, y1), radius=radius, fill=RED_GLOW, outline=RED, width=width)


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    width: int = 9,
    head_len: int = 34,
    head_w: int = 26,
) -> None:
    x0, y0 = start
    x1, y1 = end
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux

    # Shorten shaft slightly so it stops cleanly inside arrowhead base
    sx1 = x1 - ux * (head_len * 0.72)
    sy1 = y1 - uy * (head_len * 0.72)
    draw.line([(x0, y0), (sx1, sy1)], fill=RED, width=width)

    bx, by = x1 - ux * head_len, y1 - uy * head_len
    p1 = (bx + px * (head_w * 0.5), by + py * (head_w * 0.5))
    p2 = (bx - px * (head_w * 0.5), by - py * (head_w * 0.5))
    draw.polygon([(x1, y1), p1, p2], fill=RED)


def draw_badge(
    draw: ImageDraw.ImageDraw,
    step_num: int,
    label: str,
    font_b: ImageFont.ImageFont,
    pos: tuple[int, int] = (22, 56),
    height: int = 42,
) -> None:
    pill = f"Step {step_num}: {label}"
    tw = font_b.getlength(pill)
    bx0, by0 = pos
    bx1, by1 = int(bx0 + tw + 36), by0 + height
    draw.rounded_rectangle((bx0, by0, bx1, by1), radius=20, fill=RED, outline=WHITE, width=3)
    draw.text(((bx0 + bx1) / 2, (by0 + by1) / 2), pill, font=font_b, fill=WHITE, anchor="mm")


def blur_regions(img: Image.Image, rects: list[tuple[int, int, int, int]], radius: int = 16) -> Image.Image:
    out = img.copy()
    for x0, y0, x1, y1 in rects:
        patch = out.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(radius=radius))
        out.paste(patch, (x0, y0))
    return out


BLURS = {
    1: [(115, 625, 765, 735)],
    2: [(35, 535, 780, 960)],
    3: [(40, 540, 520, 610), (210, 815, 620, 955), (60, 960, 680, 1340)],
    12: [(210, 725, 620, 868), (60, 868, 680, 1242)],
}


ANNOTATIONS = {
    1: {
        "label": "Type gmail.com & tap Go",
        "boxes": [(20, 108, 725, 192), (686, 1538, 818, 1640)],
        "arrows": [((560, 250), (380, 188)), ((560, 1445), (710, 1548))],
    },
    2: {
        "label": "Tap Use another account",
        "boxes": [(36, 976, 520, 1060)],
        "arrows": [((660, 1018), (532, 1018))],
    },
    3: {
        "label": "Tap Add account...",
        "boxes": [(40, 1344, 340, 1435)],
        "arrows": [((520, 1390), (355, 1390))],
    },
    4: {
        "label": "Tap Create account",
        "boxes": [(30, 996, 286, 1068)],
        "arrows": [((460, 1032), (298, 1032))],
    },
    5: {
        "label": "Pick For my personal use",
        "boxes": [(22, 992, 290, 1066), (22, 1094, 386, 1188)],
        "arrows": [((545, 1141), (398, 1141))],
    },
    6: {
        "label": "Enter Name & tap Next",
        "boxes": [(44, 738, 784, 854), (44, 898, 784, 1014), (618, 1118, 784, 1206)],
        "arrows": [((465, 1162), (606, 1162))],
    },
    7: {
        "label": "Enter Birthday, Gender & Next",
        "boxes": [(44, 650, 784, 774), (44, 800, 784, 922), (618, 1086, 784, 1176)],
        "arrows": [((465, 1131), (606, 1131))],
    },
    8: {
        "label": "Choose Gmail address & Next",
        "boxes": [(38, 705, 650, 1028), (618, 1140, 784, 1230)],
        "arrows": [((725, 760), (630, 760)), ((465, 1185), (606, 1185))],
    },
    9: {
        "label": "Create Password & tap Next",
        "boxes": [(44, 776, 784, 902), (40, 912, 360, 976), (618, 1084, 784, 1174)],
        "arrows": [((465, 1129), (606, 1129))],
    },
    10: {
        "label": "Scroll down Terms",
        "boxes": [],
        "arrows": [((772, 1060), (772, 1460))],
    },
    11: {
        "label": "Tap I agree",
        "boxes": [(588, 1480, 780, 1574)],
        "arrows": [((435, 1527), (576, 1527))],
    },
    12: {
        "label": "Select your new Gmail",
        "boxes": [(36, 1245, 775, 1378)],
        "arrows": [((665, 1185), (560, 1242))],
    },
    13: {
        "label": "Enter Password & tap Next",
        "boxes": [(44, 754, 784, 882), (618, 1066, 784, 1156)],
        "arrows": [((465, 1111), (606, 1111))],
    },
    14: {
        "label": "Inbox ready! (Welcome email)",
        "boxes": [(12, 550, 816, 696), (740, 364, 814, 434)],
        "arrows": [((560, 780), (430, 700))],
    },
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font_b = _font(26)
    thumbs = []

    for idx in range(1, 15):
        src = SRC_DIR / f"{idx}.jpg"
        with Image.open(src) as im:
            rgba = im.convert("RGBA")
        if idx in BLURS:
            rgba = blur_regions(rgba, BLURS[idx], radius=16)
        overlay = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        spec = ANNOTATIONS[idx]
        for rect in spec["boxes"]:
            draw_box(draw, rect)
        for p0, p1 in spec["arrows"]:
            draw_arrow(draw, p0, p1)
        draw_badge(draw, idx, spec["label"], font_b)

        out_img = Image.alpha_composite(rgba, overlay).convert("RGB")
        out_path = OUT_DIR / f"{idx:02d}_annotated.jpg"
        out_img.save(out_path, quality=92)
        thumbs.append(out_img.resize((240, 519), Image.Resampling.LANCZOS))

    # Build 5x3 overview sheet for instant visual QA
    cols, rows = 5, 3
    pad = 12
    tw, th = thumbs[0].size
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (20, 24, 34))
    for i, thumb in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(thumb, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(PREVIEW_PATH, quality=90)
    print(f"Annotated 14 screenshots -> {OUT_DIR}")
    print(f"Preview sheet -> {PREVIEW_PATH}")


if __name__ == "__main__":
    main()
