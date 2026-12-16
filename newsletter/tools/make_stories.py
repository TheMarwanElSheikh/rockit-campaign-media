#!/usr/bin/env python3
"""Instagram story frames (1080x1920) from an issue's carousel slides.

    python3 make_stories.py ../issues/<date>

Reads edition/web/slide_01..08.jpg (1080x1350, owner's logo on a light surface) and writes
edition/web/story_01..08.jpg: each slide unchanged, centred on the brand's cream (#efe9d9) with a soft
shadow, the same layout as the Voyage 001-005 frames in newsletter/stories/. Pages are not redrawn.
"""
import sys
from pathlib import Path
from PIL import Image, ImageFilter

W, H = 1080, 1920
BG = (239, 233, 217)


def frame(slide):
    s = slide.convert("RGB")
    if s.size != (1080, 1350):
        raise SystemExit(f"slide must be 1080x1350, got {s.size}")
    x, y = (W - s.width) // 2, (H - s.height) // 2
    out = Image.new("RGB", (W, H), BG)
    sh = Image.new("L", (W, H), 0)
    sh.paste(70, (x + 4, y + 10, x + s.width - 4, y + s.height + 10))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    out.paste(Image.new("RGB", (W, H), (120, 110, 90)), (0, 0), sh)
    out.paste(s, (x, y))
    return out


def main():
    web = Path(sys.argv[1]) / "edition" / "web"
    for i in range(1, 9):
        frame(Image.open(web / f"slide_{i:02d}.jpg")).save(web / f"story_{i:02d}.jpg", quality=92)
        print("wrote", web / f"story_{i:02d}.jpg")


if __name__ == "__main__":
    main()
