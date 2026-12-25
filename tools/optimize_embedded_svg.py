"""Extract raster images embedded (base64) inside SVG wrappers to real WebP.

Some concept illustrations were shipped as .svg files containing the same
WebP twice as base64 data URIs (350-550 KB each). The extracted WebP at
quality 74 is roughly a quarter of that, and 480/768 variants feed srcset.
True vector SVGs (wiring diagrams) have no data URI and are untouched.
"""
import base64
import io
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_URI = re.compile(r"data:image/(?:webp|png|jpeg);base64,([A-Za-z0-9+/=]+)")


def convert(svg_path: Path) -> Path | None:
    text = svg_path.read_text(encoding="utf-8", errors="ignore")
    match = DATA_URI.search(text)
    if not match:
        return None
    from PIL import Image

    raw = base64.b64decode(match.group(1))
    image = Image.open(io.BytesIO(raw)).convert("RGB")
    out = svg_path.with_suffix(".webp")
    image.save(out, "WEBP", quality=74, method=6)
    for width in (480, 768):
        if image.width > width:
            variant = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
            variant.save(svg_path.with_name(f"{svg_path.stem}-{width}.webp"), "WEBP", quality=72, method=6)
    return out


def main() -> None:
    converted = []
    for svg in sorted((ROOT / "assets" / "visuals").rglob("*.svg")):
        out = convert(svg)
        if out:
            converted.append((svg, out))
    before = sum(s.stat().st_size for s, _ in converted)
    after = sum(o.stat().st_size for _, o in converted)
    print(f"Converted {len(converted)} embedded-raster SVGs: {before // 1024} KB -> {after // 1024} KB (main WebP)")
    for svg, out in converted:
        print(f"  {svg.relative_to(ROOT)} -> {out.name}")


if __name__ == "__main__":
    main()
