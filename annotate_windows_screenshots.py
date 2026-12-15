"""Annotate the 19 Windows Chrome Gmail-creation screenshots (a.png-s.png) with privacy blurs, red boxes, arrows, and step badges."""
from pathlib import Path
from PIL import Image, ImageDraw

from annotate_screenshots import _font, blur_regions, draw_arrow, draw_badge, draw_box

SRC_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\creating account using windows")
OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_windows")
PREVIEW_PATH = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_windows_preview.jpg")

# Privacy blurs: hide existing personal email addresses and one-time QR verification code
BLURS = {
    "a": [(170, 286, 745, 326)],  # existing kanordaraman@gmail.com suggestion
    "b": [(820, 360, 1290, 422)],  # existing BENJAMEN DARAMAN / bisu.edu.ph account
    "d": [(70, 8, 250, 36)],  # background tab title
    "i": [(1023, 537, 1086, 557)],  # unique g.co/verify code token
}

ANNOTATIONS = [
    {
        "file": "a",
        "label": "Open Chrome & search gmail.com",
        "boxes": [(118, 42, 340, 86), (118, 88, 360, 132)],
        "arrows": [((450, 64), (350, 64)), ((450, 110), (370, 110))],
    },
    {
        "file": "b",
        "label": "Click Use another account",
        "boxes": [(818, 425, 1100, 476)],
        "arrows": [((720, 450), (806, 450))],
    },
    {
        "file": "c",
        "label": "Click Create account",
        "boxes": [(1048, 526, 1185, 574)],
        "arrows": [((930, 550), (1036, 550))],
    },
    {
        "file": "d",
        "label": "Click For my personal use",
        "boxes": [(1048, 616, 1242, 668)],
        "arrows": [((930, 642), (1036, 642))],
    },
    {
        "file": "e",
        "label": "Enter your Name & click Next",
        "boxes": [(822, 316, 1286, 384), (822, 404, 1286, 472), (1202, 518, 1286, 566)],
        "arrows": [((1090, 542), (1192, 542))],
    },
    {
        "file": "f",
        "label": "Enter Birthday, Gender & Next",
        "boxes": [(822, 316, 1286, 378), (822, 392, 1286, 454), (1202, 526, 1286, 574)],
        "arrows": [((1090, 550), (1192, 550))],
    },
    {
        "file": "g",
        "label": "Choose Gmail address & Next",
        "boxes": [(818, 314, 1240, 482), (1202, 528, 1286, 576)],
        "arrows": [((720, 340), (808, 340)), ((1244, 636), (1244, 586))],
    },
    {
        "file": "h",
        "label": "Create Password & click Next",
        "boxes": [(822, 310, 1286, 368), (822, 388, 1286, 446), (822, 454, 980, 488), (1202, 534, 1286, 582)],
        "arrows": [((1090, 558), (1192, 558))],
    },
    {
        "file": "i",
        "label": "Scan QR or open link on phone",
        "boxes": [(920, 200, 1172, 452), (845, 510, 1280, 586)],
        "arrows": [((810, 326), (908, 326)), ((740, 548), (835, 548))],
    },
    {
        "file": "j",
        "label": "Wait for phone verification",
        "boxes": [(306, 316, 772, 390)],
        "arrows": [((539, 252), (539, 306))],
    },
    {
        "file": "k",
        "label": "Add recovery email or Skip",
        "boxes": [(822, 326, 1286, 390), (822, 520, 1052, 568), (1058, 520, 1286, 568)],
        "arrows": [((937, 632), (937, 578))],
    },
    {
        "file": "l",
        "label": "Review account & click Next",
        "boxes": [(818, 318, 1060, 378), (1202, 518, 1286, 566)],
        "arrows": [((1090, 542), (1192, 542))],
    },
    {
        "file": "m",
        "label": "Scroll down Privacy & Terms",
        "boxes": [],
        "arrows": [((1540, 220), (1540, 740))],
    },
    {
        "file": "n",
        "label": "Click I agree",
        "boxes": [(1180, 662, 1280, 708)],
        "arrows": [((1068, 685), (1168, 685))],
    },
    {
        "file": "o",
        "label": "Choose Not now or Continue",
        "boxes": [(1060, 644, 1164, 690), (1172, 644, 1286, 690)],
        "arrows": [((1112, 756), (1112, 700))],
    },
    {
        "file": "p",
        "label": "Click Yes, I'm in to sync",
        "boxes": [(804, 422, 898, 464)],
        "arrows": [((968, 443), (908, 443))],
    },
    {
        "file": "q",
        "label": "Account signed in!",
        "boxes": [(1542, 98, 1590, 144), (1195, 198, 1555, 294)],
        "arrows": [((1460, 121), (1532, 121)), ((1100, 246), (1185, 246))],
    },
    {
        "file": "r",
        "label": "Search gmail.com again",
        "boxes": [(118, 42, 340, 86), (118, 88, 560, 132)],
        "arrows": [((660, 110), (572, 110))],
    },
    {
        "file": "s",
        "label": "Your Gmail Inbox is ready!",
        "boxes": [(6, 154, 156, 218), (262, 212, 496, 258)],
        "arrows": [((246, 186), (166, 186))],
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font_b = _font(26)
    thumbs = []

    for idx, spec in enumerate(ANNOTATIONS, start=1):
        key = spec["file"]
        src = SRC_DIR / f"{key}.png"
        with Image.open(src) as im:
            rgba = im.convert("RGBA")
        if key in BLURS:
            rgba = blur_regions(rgba, BLURS[key], radius=14)
        overlay = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        for rect in spec["boxes"]:
            draw_box(draw, rect, width=6, radius=14)
        for p0, p1 in spec["arrows"]:
            draw_arrow(draw, p0, p1, width=8, head_len=30, head_w=24)
        draw_badge(draw, idx, spec["label"], font_b, pos=(24, 782), height=44)

        out_img = Image.alpha_composite(rgba, overlay).convert("RGB")
        out_path = OUT_DIR / f"{idx:02d}_annotated.jpg"
        out_img.save(out_path, quality=92)
        thumbs.append(out_img.resize((400, 225), Image.Resampling.LANCZOS))

    cols, rows = 4, 5
    pad = 12
    tw, th = thumbs[0].size
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (20, 24, 34))
    for i, thumb in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(thumb, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(PREVIEW_PATH, quality=90)
    print(f"Annotated {len(ANNOTATIONS)} Windows screenshots -> {OUT_DIR}")
    print(f"Preview sheet -> {PREVIEW_PATH}")


if __name__ == "__main__":
    main()
