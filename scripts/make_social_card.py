"""Regenerate public/og-default.png with the current Marked Keychains wordmark."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SITE = Path(r"C:\Users\young\Downloads\keychain_site")
FONT_DIR = Path(r"C:\Windows\Fonts")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


def main() -> None:
    width, height = 1200, 630
    paper = "#f2eee4"
    ink = "#193029"
    muted = "#5b675d"
    accent = "#a84626"
    image = Image.new("RGB", (width, height), paper)
    draw = ImageDraw.Draw(image)

    draw.rectangle((0, 0, width, 18), fill=ink)
    draw.rectangle((76, 86, 86, 504), fill=accent)

    draw.text(
        (117, 98),
        "MARKED KEYCHAINS",
        font=font("arialbd.ttf", 27),
        fill=ink,
    )
    draw.text((114, 172), "Small objects.", font=font("georgia.ttf", 94), fill=ink)

    y = 314
    draw.text((114, y), "Your", font=font("georgiai.ttf", 94), fill=accent)
    your_width = draw.textlength("Your", font=font("georgiai.ttf", 94))
    draw.text((114 + your_width + 22, y), "story.", font=font("georgia.ttf", 94), fill=ink)

    draw.line((117, 507, 1138, 507), fill=ink, width=1)
    draw.text(
        (117, 539),
        "Custom keychains · Buyer guides · Research · Custom work",
        font=font("arial.ttf", 26),
        fill=muted,
    )

    destination = SITE / "public" / "og-default.png"
    image.save(destination, optimize=True)
    print(f"wrote {destination}")


if __name__ == "__main__":
    main()
