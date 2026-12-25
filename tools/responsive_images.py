"""Responsive copies for existing homepage and guide-list artwork."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def responsive_attributes(src, sizes):
    widths = (480, 768, 1024, 1280)
    path = Path(src)
    variants = []
    for width in widths:
        for suffix in dict.fromkeys((path.suffix, ".webp")):
            variant = str(path.with_name(path.stem + "-" + str(width) + suffix)).replace("\\", "/")
            if (ROOT / variant.lstrip("/")).is_file():
                variants.append(f"{variant} {width}w")
                break
    if not variants:
        return ""
    # Keep the original as the largest candidate only for known source dimensions.
    original_width = 1672 if path.name == "esp32-workbench.webp" else (1024 if path.name == "guides-hero.webp" else 1408)
    try:
        from PIL import Image
        with Image.open(ROOT / src.lstrip("/")) as _im:
            original_width = _im.width
    except Exception:
        pass
    if original_width > max(int(v.rsplit(" ", 1)[1][:-1]) for v in variants):
        variants.append(f"{webp_preferred(src)} {original_width}w")
    return f' srcset="{", ".join(variants)}" sizes="{sizes}"'


HOME_HERO_SIZES = "(max-width: 760px) calc(100vw - 36px), (max-width: 1100px) 50vw, 640px"


def webp_preferred(src):
    """Return the .webp sibling of a jpg/png asset when it exists and is smaller."""
    if not src or not src.startswith("/") or "?" in src:
        return src
    path = Path(src)
    if path.suffix.lower() not in (".jpg", ".jpeg", ".png"):
        return src
    candidate = path.with_suffix(".webp")
    original_file = ROOT / src.lstrip("/")
    candidate_file = ROOT / str(candidate).lstrip("/")
    if candidate_file.is_file() and (not original_file.is_file() or candidate_file.stat().st_size < original_file.stat().st_size):
        return str(candidate).replace("\\", "/")
    return src
