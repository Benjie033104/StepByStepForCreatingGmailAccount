"""Annotate the 29 real Windows Google Docs screenshots (1-4, 6-30; skipping 5) with privacy blurs, red boxes, arrows, and step badges."""
from pathlib import Path
from PIL import Image, ImageDraw

from annotate_screenshots import _font, blur_regions, draw_arrow, draw_badge, draw_box

SRC_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\screenshot of using google docs in drive")
OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_docs")
PREVIEW_PATH = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_docs_preview.jpg")

# Privacy blurs: hide colleague names, emails, and unrelated folders/files in Drive
BLURS = {
    1: [(275, 250, 1545, 326), (275, 444, 1545, 855)],
    2: [(324, 250, 1545, 326), (324, 444, 1545, 855)],
    29: [(275, 250, 1545, 326), (275, 486, 1545, 855)],
}

# Exact sequence from user (skipping 5.png)
SPECS = [
    {
        "src": 1,
        "label": "Open Drive & click + New",
        "boxes": [(15, 228, 244, 268), (14, 158, 118, 218)],
        "arrows": [((210, 188), (128, 188))],
    },
    {
        "src": 2,
        "label": "Click Google Docs",
        "boxes": [(14, 342, 326, 382)],
        "arrows": [((410, 362), (336, 362))],
    },
    {
        "src": 3,
        "label": "Blank Doc opens (name it!)",
        "boxes": [(12, 90, 206, 146), (412, 224, 880, 360)],
        "arrows": [((286, 112), (214, 112))],
    },
    {
        "src": 4,
        "label": "Choose text style",
        "boxes": [(332, 160, 448, 198), (334, 200, 536, 608)],
        "arrows": [((610, 290), (544, 290))],
    },
    {
        "src": 6,
        "label": "See style differences",
        "boxes": [(22, 326, 180, 504), (464, 306, 636, 578)],
        "arrows": [((720, 440), (646, 440))],
    },
    {
        "src": 7,
        "label": "Choose a professional font",
        "boxes": [(450, 160, 536, 198), (450, 250, 672, 364)],
        "arrows": [((748, 342), (682, 342))],
    },
    {
        "src": 8,
        "label": "Highlight & change font size",
        "boxes": [(496, 302, 632, 380), (542, 160, 628, 198)],
        "arrows": [((585, 246), (585, 206))],
    },
    {
        "src": 9,
        "label": "Font size changed to 26",
        "boxes": [(542, 160, 628, 198), (496, 304, 704, 376)],
        "arrows": [((780, 340), (712, 340))],
    },
    {
        "src": 10,
        "label": "Click Bold (B)",
        "boxes": [(634, 160, 666, 198), (496, 302, 720, 386)],
        "arrows": [((650, 248), (650, 206))],
    },
    {
        "src": 11,
        "label": "Click Italic (I)",
        "boxes": [(664, 160, 696, 198), (496, 302, 720, 386)],
        "arrows": [((680, 248), (680, 206))],
    },
    {
        "src": 12,
        "label": "Click Underline (U)",
        "boxes": [(694, 160, 726, 198), (496, 302, 720, 386)],
        "arrows": [((710, 248), (710, 206))],
    },
    {
        "src": 13,
        "label": "Choose Text Color (Red)",
        "boxes": [(724, 160, 758, 198), (750, 206, 776, 231)],
        "arrows": [((846, 219), (784, 219))],
    },
    {
        "src": 14,
        "label": "Text color changed to Red",
        "boxes": [(724, 160, 758, 198), (496, 302, 720, 386)],
        "arrows": [((794, 344), (728, 344))],
    },
    {
        "src": 15,
        "label": "Highlight text color",
        "boxes": [(754, 160, 790, 198), (496, 302, 708, 374)],
        "arrows": [((680, 179), (746, 179))],
    },
    {
        "src": 16,
        "label": "Insert -> Upload from computer",
        "boxes": [(846, 160, 880, 198), (846, 226, 1084, 260)],
        "arrows": [((1156, 243), (1092, 243))],
    },
    {
        "src": 17,
        "label": "Pick CCISLOGO & click Open",
        "boxes": [(176, 260, 656, 290), (468, 434, 558, 468)],
        "arrows": [((626, 451), (566, 451))],
    },
    {
        "src": 18,
        "label": "CCISLOGO added to page",
        "boxes": [(426, 326, 892, 800)],
        "arrows": [((968, 560), (900, 560))],
    },
    {
        "src": 19,
        "label": "Align: Left align",
        "boxes": [(880, 160, 922, 198), (886, 182, 918, 214)],
        "arrows": [((820, 198), (878, 198))],
    },
    {
        "src": 20,
        "label": "Align: Center align",
        "boxes": [(880, 160, 922, 198), (918, 182, 948, 214), (546, 228, 780, 636)],
        "arrows": [((856, 420), (790, 420))],
    },
    {
        "src": 21,
        "label": "Align: Right align",
        "boxes": [(880, 160, 922, 198), (736, 228, 960, 636)],
        "arrows": [((660, 420), (728, 420))],
    },
    {
        "src": 22,
        "label": "Align: Justify",
        "boxes": [(862, 138, 902, 172), (346, 222, 578, 636)],
        "arrows": [((654, 420), (588, 420))],
    },
    {
        "src": 23,
        "label": "Line spacing -> Double",
        "boxes": [(922, 160, 956, 198), (922, 264, 1162, 300)],
        "arrows": [((1234, 282), (1170, 282))],
    },
    {
        "src": 24,
        "label": "Double spacing applied",
        "boxes": [(922, 268, 1162, 304), (366, 240, 594, 424)],
        "arrows": [((670, 330), (604, 330))],
    },
    {
        "src": 25,
        "label": "Create a Checklist",
        "boxes": [(956, 160, 996, 198), (390, 240, 640, 710)],
        "arrows": [((716, 460), (650, 460))],
    },
    {
        "src": 26,
        "label": "Create a Bulleted list",
        "boxes": [(996, 160, 1036, 198), (388, 240, 630, 690)],
        "arrows": [((706, 460), (640, 460))],
    },
    {
        "src": 27,
        "label": "Create a Numbered list",
        "boxes": [(1036, 160, 1078, 198), (388, 240, 630, 690)],
        "arrows": [((706, 460), (640, 460))],
    },
    {
        "src": 28,
        "label": "Saved to Drive -> Close tab",
        "boxes": [(228, 92, 340, 120), (492, 6, 514, 34)],
        "arrows": [((578, 20), (522, 20))],
    },
    {
        "src": 29,
        "label": "Check Drive: Saved automatically!",
        "boxes": [(15, 228, 244, 268), (274, 434, 1524, 480)],
        "arrows": [((210, 457), (266, 457))],
    },
    {
        "src": 30,
        "label": "Re-open your saved Doc",
        "boxes": [(48, 92, 180, 124), (366, 314, 576, 750)],
        "arrows": [((650, 520), (584, 520))],
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.jpg"):
        old.unlink()
    font_b = _font(26)
    thumbs = []

    for idx, spec in enumerate(SPECS, start=1):
        src_num = spec["src"]
        src_path = SRC_DIR / f"{src_num}.png"
        with Image.open(src_path) as im:
            rgba = im.convert("RGBA")
        if src_num in BLURS:
            rgba = blur_regions(rgba, BLURS[src_num], radius=16)
        overlay = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        for rect in spec["boxes"]:
            draw_box(draw, rect, width=6, radius=12)
        for p0, p1 in spec["arrows"]:
            draw_arrow(draw, p0, p1, width=8, head_len=30, head_w=24)
        draw_badge(draw, idx, spec["label"], font_b, pos=(24, 782), height=44)

        out_img = Image.alpha_composite(rgba, overlay).convert("RGB")
        out_path = OUT_DIR / f"{idx:02d}_annotated.jpg"
        out_img.save(out_path, quality=92)
        thumbs.append(out_img.resize((400, 225), Image.Resampling.LANCZOS))

    cols, rows = 5, 6
    pad = 12
    tw, th = thumbs[0].size
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (20, 24, 34))
    for i, thumb in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(thumb, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(PREVIEW_PATH, quality=90)
    print(f"Annotated {len(SPECS)} Google Docs screenshots -> {OUT_DIR}")
    print(f"Preview sheet -> {PREVIEW_PATH}")


if __name__ == "__main__":
    main()
