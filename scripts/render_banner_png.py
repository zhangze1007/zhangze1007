"""Render static banner.png for README fallback (Climate Dish HUD)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 820, 220
BG = (11, 18, 24)
TEAL = (59, 224, 208)
MINT = (124, 255, 178)
AMBER = (240, 168, 75)
INK = (232, 251, 255)
GRID = (27, 51, 64)

root = Path(__file__).resolve().parents[1]
out = root / "assets" / "banner.png"


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    for x in range(40, W, 100):
        draw.line((x, 0, x, H), fill=GRID, width=1)
    for y in range(40, H, 66):
        draw.line((0, y, W, y), fill=GRID, width=1)

    draw.rectangle((18, 28, 802, 192), outline=TEAL, width=2)
    draw.arc((292, 48, 528, 152), start=200, end=-20, fill=TEAL, width=3)
    draw.ellipse((292, 116, 528, 140), outline=MINT, width=2)
    draw.line((410, 48, 410, 24), fill=AMBER, width=2)
    draw.ellipse((404, 18, 416, 30), fill=AMBER)
    draw.ellipse((402, 102, 418, 118), fill=MINT)

    try:
        font_l = ImageFont.truetype("consola.ttf", 22)
        font_s = ImageFont.truetype("consola.ttf", 11)
    except OSError:
        font_l = ImageFont.load_default()
        font_s = ImageFont.load_default()

    draw.text((36, 44), "CLIMATE DISH · LINK", fill=INK, font=font_s)
    draw.text((620, 44), "BAND 09.4 GHz", fill=INK, font=font_s)
    draw.text((410, 158), "ZHANG ZE", fill=INK, font=font_l, anchor="mm")
    draw.text(
        (410, 188),
        "CLIMATETECH · AI4S · SPATIAL GIS",
        fill=TEAL,
        font=font_s,
        anchor="mm",
    )

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()