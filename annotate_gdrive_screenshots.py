from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

from annotate_screenshots import _font, blur_regions, draw_arrow, draw_badge, draw_box

SRC_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\screenshot of organizing a google drive")
OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_gdrive")
PREVIEW_PATH = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_gdrive_preview.jpg")

# Left sidebar location boxes on 1599x899 Drive view
SB_NEW = (14, 155, 120, 216)
# Steps 2-26 have "Projects" above "My Drive"
SB_MY_DRIVE = (16, 310, 238, 344)
SB_STARRED = (16, 466, 238, 502)
# Steps 29-36 do not have "Projects" above "My Drive"
SB_MY_DRIVE_ALT = (16, 260, 238, 294)
SB_SHARED = (16, 344, 238, 379)
SB_TRASH = (16, 484, 238, 518)

# Each entry: (src_filename, badge_label, blurs, boxes, arrows)
SPECS: list[tuple[
    str,
    str,
    list[tuple[int, int, int, int]],
    list[tuple[int, int, int, int]],
    list[tuple[tuple[int, int], tuple[int, int]]],
]] = [
    (
        "1.png",
        "Open Google Drive",
        [(865, 535, 980, 608)],  # blur Samie message shortcut
        [(130, 44, 460, 82), (1492, 102, 1544, 146), (1374, 222, 1450, 304)],
        [((520, 62), (465, 62)), ((1518, 66), (1518, 98)), ((1324, 263), (1370, 263))],
    ),
    (
        "2.png",
        "Inside My Drive",
        [],
        [SB_MY_DRIVE, (268, 166, 392, 208), (272, 222, 878, 260), (1446, 272, 1516, 304)],
        [((244, 327), (268, 248))],
    ),
    (
        "3.png",
        "Filter by Type",
        [],
        [SB_MY_DRIVE, (448, 222, 540, 258), (450, 260, 718, 795)],
        [((394, 240), (444, 240))],
    ),
    (
        "4.png",
        "Filter by People",
        [(558, 342, 804, 554)],  # blur private emails in People filter
        [SB_MY_DRIVE, (548, 222, 654, 258), (550, 260, 814, 560)],
        [((494, 240), (544, 240))],
    ),
    (
        "5.png",
        "Filter by Modified Date",
        [],
        [SB_MY_DRIVE, (658, 222, 768, 258), (660, 258, 930, 560)],
        [((604, 240), (654, 240))],
    ),
    (
        "6.png",
        "Filter Source or Click + New",
        [],
        [SB_MY_DRIVE, SB_NEW, (774, 222, 876, 258), (776, 258, 995, 366)],
        [((720, 240), (770, 240)), ((168, 186), (124, 186))],
    ),
    (
        "7.png",
        "Click + New -> New folder",
        [],
        [(18, 160, 336, 208)],
        [((392, 184), (340, 184))],
    ),
    (
        "8.png",
        "Name Folder & Create",
        [],
        [SB_MY_DRIVE, (620, 434, 976, 488), (906, 510, 978, 550)],
        [((564, 461), (616, 461)), ((852, 530), (902, 530))],
    ),
    (
        "9.png",
        "Right-Click Inside Folder",
        [],
        [(268, 166, 616, 208), (748, 336, 1068, 456)],
        [((692, 405), (744, 405))],
    ),
    (
        "10.png",
        "Select File & Click Open",
        [],
        [(180, 260, 450, 290), (468, 434, 558, 468)],
        [((412, 451), (464, 451))],
    ),
    (
        "11.png",
        "Upload Complete",
        [],
        [(268, 166, 616, 208), (270, 310, 1525, 357), (1208, 744, 1568, 850)],
        [((235, 333), (266, 333))],
    ),
    (
        "12.png",
        "View Uploaded File",
        [],
        [(14, 98, 54, 138), (66, 92, 226, 132)],
        [((34, 174), (34, 142))],
    ),
    (
        "13.png",
        "Folder Upload",
        [],
        [(176, 398, 448, 426), (462, 426, 554, 460)],
        [((410, 443), (458, 443))],
    ),
    (
        "14.png",
        "Folder Uploaded Here",
        [],
        [(268, 166, 616, 208), (270, 310, 1525, 357), (1210, 663, 1568, 850)],
        [((235, 333), (266, 333))],
    ),
    (
        "15.png",
        "Open Uploaded Folder",
        [],
        [(268, 166, 1112, 208), (270, 310, 1525, 690)],
        [((235, 428), (266, 428))],
    ),
    (
        "16.png",
        "Click 3-Dot Menu",
        [],
        [(268, 166, 616, 208), (1152, 352, 1478, 662)],
        [((1095, 507), (1148, 507))],
    ),
    (
        "17.png",
        "Organize -> Move File",
        [],
        [(268, 166, 616, 208), (1152, 650, 1478, 690), (835, 650, 1152, 692)],
        [((780, 671), (831, 671))],
    ),
    (
        "18.png",
        "Pick Destination Folder",
        [(520, 446, 985, 655)],  # blur unrelated personal/colleague folders
        [(692, 310, 784, 346), (512, 362, 1082, 405), (994, 664, 1076, 706)],
        [((638, 328), (688, 328)), ((938, 685), (990, 685))],
    ),
    (
        "19.png",
        "File Moved Inside",
        [],
        [(268, 166, 1112, 208), (270, 688, 1525, 736)],
        [((235, 712), (266, 712))],
    ),
    (
        "20.png",
        "Verify Moved File",
        [],
        [(14, 98, 54, 138), (66, 92, 226, 132)],
        [((34, 174), (34, 142))],
    ),
    (
        "21.png",
        "Change Folder Color",
        [],
        [(268, 166, 616, 208), (270, 310, 620, 357), (838, 640, 1154, 800)],
        [((782, 720), (834, 720))],
    ),
    (
        "22.png",
        "Color-Code Folders",
        [],
        [(268, 166, 616, 208), (270, 310, 620, 454), (838, 490, 1154, 650)],
        [((782, 570), (834, 570))],
    ),
    (
        "23.png",
        "Add Folder to Starred",
        [],
        [(268, 166, 616, 208), (1152, 558, 1478, 598), (838, 396, 1152, 430)],
        [((782, 413), (834, 413))],
    ),
    (
        "24.png",
        "View in Starred",
        [(300, 298, 460, 345)],  # blur DARAMAN row name
        [SB_STARRED, (268, 166, 380, 208), (275, 355, 1525, 405)],
        [((244, 484), (272, 380))],
    ),
    (
        "25.png",
        "Share or Copy Link",
        [],
        [(268, 166, 616, 208), (1152, 520, 1478, 558), (838, 514, 1152, 608)],
        [((782, 561), (834, 561))],
    ),
    (
        "26.png",
        "Invite by Email & Role",
        [],
        [(580, 344, 898, 396), (904, 344, 1030, 396), (736, 398, 1030, 560), (948, 608, 1030, 650)],
        [((892, 629), (944, 629))],
    ),
    (
        "27.png",
        "Check Receiver Gmail Inbox",
        [(70, 6, 240, 36), (1140, 256, 1360, 288), (135, 292, 1530, 845)],
        [(72, 202, 198, 242), (142, 252, 1530, 290)],
        [((102, 271), (138, 271))],
    ),
    (
        "28.png",
        "Click Open in Email",
        [(735, 246, 975, 275)],  # blur sender email inside invitation card
        [(514, 355, 895, 622), (508, 688, 594, 728)],
        [((452, 708), (504, 708))],
    ),
    (
        "29.png",
        "Opened in Shared with me",
        [(790, 378, 945, 855)],  # blur Owner username column
        [(268, 166, 958, 208)],
        [((220, 187), (264, 187))],
    ),
    (
        "30.png",
        "Add Shortcut to My Drive",
        [
            (280, 412, 600, 448),  # blur DSReport row
            (280, 505, 520, 548),  # blur BOHOL CONTENT
            (280, 600, 1120, 645),  # blur W4 row + sender email
            (280, 696, 1120, 740),  # blur MASTER PROMPT row + sender email
        ],
        [SB_SHARED, (1152, 572, 1478, 616), (836, 364, 1152, 408)],
        [((780, 386), (832, 386))],
    ),
    (
        "31.png",
        "All Locations -> Add",
        [(275, 405, 490, 740)],  # blur background shared files left of dialog
        [SB_SHARED, (688, 306, 782, 342), (988, 356, 1054, 392), (1004, 662, 1088, 708)],
        [((635, 324), (684, 324)), ((948, 685), (1000, 685))],
    ),
    (
        "32.png",
        "Shortcut Added to My Drive",
        [(275, 434, 1525, 855)],  # blur unrelated personal files below
        [SB_MY_DRIVE_ALT, (268, 166, 392, 208), (275, 378, 650, 430)],
        [((235, 404), (272, 404))],
    ),
    (
        "33.png",
        "Click Move to Trash",
        [(275, 434, 1140, 855)],  # blur unrelated personal files left of menu
        [SB_MY_DRIVE_ALT, (1150, 792, 1478, 838)],
        [((1094, 815), (1146, 815))],
    ),
    (
        "34.png",
        "Item Moved to Trash",
        [(275, 378, 1525, 855)],  # blur personal files list
        [SB_MY_DRIVE_ALT, (20, 772, 300, 828)],
        [((355, 800), (305, 800))],
    ),
    (
        "35.png",
        "Restore from Trash",
        [],
        [SB_TRASH, (268, 166, 355, 208), (275, 430, 1525, 480), (1154, 585, 1478, 622)],
        [((1098, 603), (1150, 603))],
    ),
    (
        "36.png",
        "Restored to My Drive",
        [(275, 434, 1525, 855)],  # blur unrelated personal files below
        [SB_MY_DRIVE_ALT, (268, 166, 392, 208), (275, 378, 1525, 430)],
        [((235, 404), (272, 404))],
    ),
]


def annotate_one(idx: int, src_name: str, label: str, blurs, boxes, arrows) -> Image.Image:
    src_path = SRC_DIR / src_name
    img = Image.open(src_path).convert("RGB")
    if blurs:
        img = blur_regions(img, blurs, radius=16)
    draw = ImageDraw.Draw(img, "RGBA")
    for box in boxes:
        draw_box(draw, box, width=6, radius=14)
    for start, end in arrows:
        draw_arrow(draw, start, end, width=8, head_len=28, head_w=22)
    font_b = _font(24)
    badge_y = img.height - 117
    draw_badge(draw, idx, label, font_b, pos=(24, badge_y), height=44)
    out_path = OUT_DIR / f"{idx:02d}_annotated.jpg"
    img.save(out_path, format="JPEG", quality=90, optimize=True)
    return img


def build_preview(images: list[Image.Image]) -> None:
    cols = 4
    rows = (len(images) + cols - 1) // cols
    thumb_w, thumb_h = 440, 248
    pad = 14
    sheet = Image.new("RGB", (cols * thumb_w + (cols + 1) * pad, rows * thumb_h + (rows + 1) * pad), (18, 24, 34))
    for i, im in enumerate(images):
        r, c = divmod(i, cols)
        resized = im.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(resized, (pad + c * (thumb_w + pad), pad + r * (thumb_h + pad)))
    sheet.save(PREVIEW_PATH, format="JPEG", quality=88, optimize=True)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.iterdir():
        if old.is_file():
            old.unlink()
    rendered: list[Image.Image] = []
    for idx, (src_name, label, blurs, boxes, arrows) in enumerate(SPECS, start=1):
        rendered.append(annotate_one(idx, src_name, label, blurs, boxes, arrows))
    build_preview(rendered)
    print(f"Annotated {len(rendered)} Google Drive screenshots -> {OUT_DIR}")


if __name__ == "__main__":
    main()
