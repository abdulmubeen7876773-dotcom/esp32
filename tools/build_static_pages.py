import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_store import get_content_store
from site_counts import render_count_tokens
from site_layout import (
    SITE_NAME,
    SITE_DOMAIN,
    breadcrumb_schema,
    footer_html,
    head_html,
    header_html,
    organization_schema,
    json_ld_script,
    static_page_shell,
    webpage_schema,
    website_schema,
    UI_JS_SRC,
)

ROOT = Path(__file__).resolve().parent.parent


def normalize_body(body: str) -> str:
    body = render_count_tokens(body)
    body = (body or "").strip()
    if not body:
        return ""
    if body.startswith("  "):
        return body
    return "\n".join(f"  {line}" if line.strip() else line for line in body.splitlines())


def normalize_heading_outline(body: str) -> str:
    if "<h1" not in body or "<h2" in body.split("<h1", 1)[-1].split("<h3", 1)[0]:
        return body
    return body.replace("</h1>", '</h1>\n<h2 class="visually-hidden">Page sections</h2>', 1)


def page_schema(page: dict) -> str:
    slug = page["slug"]
    title = page["title"]
    desc = page["meta_description"]
    crumbs = breadcrumb_schema([("Home", "/"), (title.split("|")[0].strip(), f"{slug}.html")])
    page_types = {
        "contact": "ContactPage",
        "about": "AboutPage",
    }
    page_type = page_types.get(slug, "WebPage")
    schema = organization_schema() + webpage_schema(title, desc, f"{slug}.html", page_type) + crumbs
    if slug == "about":
        schema += website_schema()
    if slug == "academy":
        courses = [
            ("ESP32 Fundamentals", "Beginner", 11),
            ("Arduino Coding for ESP32", "Beginner", 11),
            ("Sensors & Analog Inputs", "Intermediate", 10),
            ("Displays & Output Control", "Intermediate", 4),
            ("IoT & Wireless", "Intermediate", 6),
            ("Power, Sleep & Capstone", "Advanced", 4),
        ]
        schema += json_ld_script(
            {
                "@context": "https://schema.org",
                "@type": "ItemList",
                "name": "ESP32 Engine Academy Courses",
                "url": f"{SITE_DOMAIN}/academy.html",
                "numberOfItems": len(courses),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "item": {
                            "@type": "Course",
                            "name": name,
                            "description": f"{level} ESP32 course with {count} lessons, wiring diagrams and Arduino code.",
                            "url": f"{SITE_DOMAIN}/academy.html",
                            "provider": {"@type": "Organization", "name": "ESP32 Engine", "url": SITE_DOMAIN + "/"},
                            "isAccessibleForFree": True,
                        },
                    }
                    for i, (name, level, count) in enumerate(courses)
                ],
            }
        )
        schema += json_ld_script(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in [
                        ("Is the Academy free?", "Yes. All courses, guides and videos are free, with no sign-up required."),
                        ("Which board do I need?", "A classic ESP32-WROOM-32 on a 30-pin DevKit V1 development board, plus a data-capable USB cable. Each lesson lists its exact parts."),
                        ("Where do I start if I am a complete beginner?", "Start with ESP32 Fundamentals, Lesson 1: What Is ESP32?, then follow the lessons in order."),
                    ]
                ],
            }
        )
    if slug.startswith("academy/course-1/"):
        vid = page.get("video_id", "")
        schema += json_ld_script({
            "@context": "https://schema.org", "@type": "LearningResource",
            "name": title.split("|")[0].strip(), "description": desc,
            "url": f"{SITE_DOMAIN}/{slug}.html", "learningResourceType": "Video lesson",
            "educationalLevel": "Beginner", "inLanguage": "en", "isAccessibleForFree": True,
            "provider": {"@type": "Organization", "name": "ESP32 Engine", "url": SITE_DOMAIN + "/"},
            "isPartOf": {"@type": "Course", "name": "Course 1 — ESP32 Fundamentals", "url": f"{SITE_DOMAIN}/academy.html"},
        })
        if vid:
            schema += json_ld_script({
                "@context": "https://schema.org", "@type": "VideoObject",
                "name": title.split("|")[0].strip(), "description": desc,
                "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                "uploadDate": str(page.get("upload_date", "2026-12-25")),
                "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}",
                "contentUrl": f"https://www.youtube.com/watch?v={vid}",
                "publisher": {"@type": "Organization", "name": "ESP32 Engine", "url": SITE_DOMAIN + "/"},
            })
    if slug.startswith("tools/"):
        schema += json_ld_script(
            {
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": title.split("|")[0].strip(),
                "description": desc,
                "url": f"{SITE_DOMAIN}/{slug}.html",
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any (web browser)",
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "publisher": {"@type": "Organization", "name": "ESP32 Engine", "url": SITE_DOMAIN + "/"},
            }
        )
    if slug == "author":
        schema += json_ld_script(
            {
                "@context": "https://schema.org",
                "@type": "Person",
                "name": "Abdul Mubeen",
                "url": f"{SITE_DOMAIN}/author.html",
                "worksFor": {"@type": "Organization", "name": "ESP32 Engine", "url": SITE_DOMAIN + "/"},
                "knowsAbout": [
                    "ESP32",
                    "Arduino",
                    "embedded systems education",
                    "electronics prototyping",
                    "STEM learning",
                ],
            }
        )
    return schema


def cms_page_html(page: dict) -> str:
    slug = page["slug"]
    body = page.get("body_html", "")
    if slug == "learning":
        from learning_journey import beginner_route_html
        body = body.replace("{{beginner_route}}", beginner_route_html(get_content_store().guides(), "esp32-basics"))
        if "{{learning_roadmap}}" in body:
            from learning_roadmap import render_roadmap
            body = body.replace("{{learning_roadmap}}", render_roadmap())
    rendered = static_page_shell(
        page.get("nav", slug),
        page["title"],
        page["meta_description"],
        normalize_body(normalize_heading_outline(body)),
        f"{slug}.html",
        page_schema(page),
    )
    if slug == "learning" and "{{learning_roadmap}}" in page.get("body_html", ""):
        rendered = rendered.replace("</head>", '<link rel="stylesheet" href="/assets/learning-roadmap.css?v=20261030">\n</head>')
        rendered = rendered.replace("</body>", '<script src="/assets/learning-roadmap.js?v=20261030" defer></script>\n</body>')
    return rendered


def not_found_page() -> str:
    schema = organization_schema() + webpage_schema(
        f"Page Not Found | {SITE_NAME}",
        "The page you requested was not found on ESP32 Engine.",
        "404.html",
        "WebPage",
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", f"Page Not Found | {SITE_NAME}", "The page you requested was not found on ESP32 Engine.", canonical_path="404.html", robots="noindex,nofollow", extra_schema=schema)}
</head>
<body>
<main>
{header_html("home")}
<section class="section-block wrap page-head static-page">
  <h1>Page not found</h1>
  <img src="/assets/images/heroes/academy-hero.webp" alt="ESP32 Engine Academy workspace — start a lesson while we find your page" width="1024" height="572" loading="eager" decoding="async" style="width:100%;height:auto;display:block;border-radius:14px;object-fit:cover;margin:0 0 1.25rem;">
  <p>The page you requested does not exist or may have moved.</p>
  <p><a class="btn btn-primary" href="/">Back to Home</a> · <a class="btn btn-secondary" href="/projects.html">Browse Projects</a></p>
</section>
</main>
{footer_html()}
<script src="{UI_JS_SRC}" defer></script>
</body>
</html>"""


def main():
    pages = get_content_store().pages()
    if not pages:
        raise SystemExit("No pages found in content/pages/. Add a YAML file under content/pages/.")
    for slug, data in pages.items():
        out = ROOT / f"{slug}.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(cms_page_html(data), encoding="utf-8")
        print(f"Wrote {slug}.html")
    (ROOT / "404.html").write_text(not_found_page(), encoding="utf-8")
    print("Wrote 404.html")


if __name__ == "__main__":
    main()
