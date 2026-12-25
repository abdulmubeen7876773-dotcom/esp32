import sys
import json
from responsive_images import responsive_attributes, webp_preferred
import re
from html import unescape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_store import get_content_store
from guide_images import guide_image_alt, guide_image_path, guide_image_srcset, guide_image_variant_path
from guide_mission import mission_index_card, mission_meta_badges_html, render_friendly_intro, render_mission_guide, tutorial_video_section
from site_layout import (
    OG_IMAGE,
    ORG_NAME,
    SITE_DOMAIN,
    SITE_NAME,
    badge_class,
    breadcrumb_schema,
    canonical_url,
    esc,
    footer_html,
    head_html,
    header_html,
    itemlist_schema,
    json_ld_script,
    organization_schema,
    site_href,
    webpage_schema,
    UI_JS_SRC,
    SEARCH_JS_SRC,
)

from learning_journey import beginner_navigation, beginner_continue, journey_catalog

ROOT = Path(__file__).resolve().parent.parent
GUIDES_OUT = ROOT / "guides"
GUIDES_INDEX = ROOT / "guides.html"


def normalize_body(body: str) -> str:
    body = (body or "").strip()
    if not body:
        return ""
    if body.startswith("  "):
        return body
    return "\n".join(f"  {line}" if line.strip() else line for line in body.splitlines())


def guide_hero_image_html(guide: dict) -> str:
    slug = guide["slug"]
    image = guide_image_path(slug)
    srcset = guide_image_srcset(slug, (640, 1024, 1200))
    srcset_attr = f' srcset="{esc(srcset)}" sizes="(max-width: 900px) 100vw, 76vw"' if srcset else responsive_attributes(image, "(max-width: 900px) 100vw, 76vw")
    loading_attr = ' loading="eager" fetchpriority="high"' if srcset_attr else ""
    alt = guide_image_alt(guide)
    hero_w, hero_h = 1200, 675
    try:
        from PIL import Image
        with Image.open(Path(__file__).resolve().parent.parent / image.lstrip("/")) as _im:
            hero_w, hero_h = _im.width, _im.height
    except Exception:
        pass
    return (
        f'<figure class="guide-hero-image" style="margin:1.5rem 0 0;">'
        f'<img src="{esc(image)}"{srcset_attr} alt="{esc(alt)}" width="{hero_w}" height="{hero_h}"{loading_attr} decoding="async" '
        f'style="display:block;width:100%;height:auto;border-radius:var(--radius-lg);border:1px solid var(--border);box-shadow:var(--shadow-md);object-fit:contain;background:var(--surface);">'
        f"</figure>"
    )


def sorted_guides(guides: list[dict]) -> list[dict]:
    return sorted(guides, key=lambda g: (g.get("phase", 99), g.get("sort_order", 99), g.get("slug", "")))


def is_mission_guide(guide: dict) -> bool:
    return guide.get("format") == "mission" or bool(guide.get("mission"))


def legacy_guide_card_html(g: dict) -> str:
    slug = g["slug"]
    href = site_href(f"guides/{slug}.html")
    headline = g.get("headline") or g.get("title", "").split("|")[0].strip()
    desc = g.get("lead") or g.get("meta_description", "")
    if len(desc) > 160:
        desc = desc[:157].rstrip() + "…"
    reading = g.get("reading_time", "")
    srcset = guide_image_srcset(slug, (480, 640))
    image = webp_preferred(guide_image_variant_path(slug, 640) if srcset else guide_image_path(slug))
    srcset_attr = f' srcset="{esc(srcset)}" sizes="(max-width: 680px) 100vw, 33vw"' if srcset else ""
    width = "640" if srcset else "1024"
    height = "360" if srcset else "576"
    alt = guide_image_alt(g)
    return (
        f'<a class="guide-index-card reference-guide-card" href="{esc(href)}">'
        f'<span class="card-media card-media--has-image"><img class="card-media-img" src="{esc(image)}"{srcset_attr} alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async" style="object-fit:contain;"></span>'
        f'<span class="badge badge-reference">Reference Guide</span>'
        f'<span class="badge {badge_class(g.get("proficiency_level", "Beginner"))}">{esc(g.get("proficiency_level", "Beginner"))}</span>'
        f"<h3>{esc(headline)}</h3>"
        f"<p>{esc(desc)}</p>"
        f'<span class="meta">{esc(reading)}</span>'
        f'<span class="card-read-more">Read Guide<span aria-hidden="true">→</span></span></a>'
    )


def faq_section_html(faqs: list[dict]) -> str:
    items = []
    for item in faqs:
        q = item.get("question") or item.get("q", "")
        a = item.get("answer") or item.get("a", "")
        items.append(
            f'<div class="faq-item"><button type="button" class="faq-q" aria-expanded="false">{esc(q)}<span class="plus" aria-hidden="true">+</span></button>'
            f'<div class="faq-a"><p>{esc(a)}</p></div></div>'
        )
    return f"""  <h2 id="faqs">Frequently Asked Questions</h2>
  <div class="faq-list guide-faq">{"".join(items)}</div>"""


def related_section_html(related: list[dict]) -> str:
    if not related:
        return ""
    links = []
    for item in related:
        href = item.get("href", "")
        title = item.get("title", "")
        desc = item.get("description", "")
        desc_html = f'<span class="meta">{esc(desc)}</span>' if desc else ""
        links.append(f'<li><a href="{esc(href)}"><strong>{esc(title)}</strong></a> {desc_html}</li>')
    return f"""  <h2 id="related-guides">Related Guides</h2>
  <ul class="guide-related-list">{"".join(links)}</ul>"""


def beginner_next_steps_html(guide: dict) -> str:
    if guide.get("slug") != "what-is-esp32":
        return ""
    links = [
        ("ESP32 with Arduino IDE", "/guides/installing-arduino-ide-esp32.html", "Set up Arduino IDE, upload your first sketch, and open Serial Monitor."),
        ("Blink an LED with ESP32", "/guides/blink-led-esp32.html", "Build the first hardware test with one LED."),
        ("ESP32 DevKit component guide", "/components/esp32-devkit.html", "Learn board pins, power notes, and beginner-safe wiring habits."),
        ("ESP32 project library", "/projects.html", "Choose a complete project once the basics make sense."),
    ]
    items = "".join(
        f'<li><a href="{esc(href)}"><strong>{esc(label)}</strong></a> <span class="meta">{esc(desc)}</span></li>'
        for label, href, desc in links
    )
    return f"""  <h2 id="next-steps">Next steps</h2>
  <p>After you understand what the ESP32 is, move from reading to a small verified build.</p>
  <ul class="guide-related-list">{items}</ul>"""


def guide_schema(guide: dict, faqs: list[dict]) -> str:
    slug = guide["slug"]
    path = f"guides/{slug}.html"
    url = canonical_url(path)
    title = guide.get("headline") or guide.get("title", "").split("|")[0].strip()
    desc = guide["meta_description"]
    faq_entities = []
    for item in faqs:
        q = item.get("question") or item.get("q", "")
        a = item.get("answer") or item.get("a", "")
        faq_entities.append(
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        )
    article = {
        "@context": "https://schema.org",
        "@type": "LearningResource",
        "learningResourceType": guide.get("learning_resource_type", "Mission"),
        "headline": title,
        "description": desc,
        "datePublished": guide.get("date_published", "2026-06-26"),
        "dateModified": guide.get("date_modified", "2026-06-26"),
        "image": OG_IMAGE,
        "author": {"@type": "Person", "name": "Abdul Mubeen", "url": SITE_DOMAIN + "/author.html"},
        "reviewedBy": {"@type": "Organization", "name": "ESP32 Engine Editorial Team", "url": SITE_DOMAIN + "/editorial-policy.html"},
        "publisher": {
            "@type": "Organization",
            "name": ORG_NAME,
            "logo": {"@type": "ImageObject", "url": OG_IMAGE},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "proficiencyLevel": guide.get("proficiency_level", "Beginner"),
        "keywords": guide.get("keywords", "ESP32, learning, mission"),
    }
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_entities} if faq_entities else ""
    crumbs = breadcrumb_schema(
        [
            ("Home", "/"),
            ("Guides", "guides.html"),
            (title, path),
        ]
    )
    schema = organization_schema() + json_ld_script(article) + crumbs
    if faq:
        schema += json_ld_script(faq)
    return schema


def guide_trust_block(guide: dict, mission: bool = True) -> str:
    updated = guide.get("date_modified", "2026-06-26")
    level = guide.get("proficiency_level", "Beginner")
    reading = guide.get("reading_time", "Self-paced reference")
    refs = [
        ("Testing Methodology", "/testing-methodology.html"),
        ("Editorial Policy", "/editorial-policy.html"),
        ("Author & Editorial Team", "/author.html"),
        ("Espressif ESP32 Documentation", "https://docs.espressif.com/projects/esp-idf/en/latest/esp32/"),
        ("Arduino ESP32 Core", "https://docs.espressif.com/projects/arduino-esp32/en/latest/"),
    ]
    links = "".join(
        f'<li><a href="{esc(url)}"{(" target=\"_blank\" rel=\"noopener noreferrer\"" if url.startswith("http") else "")}>{esc(label)}</a></li>'
        for label, url in refs
    )
    cls = "mission-section academy-unlocks" if mission else "guide-technical-content"
    heading = (
        '<h2 id="trust-heading"><span class="mission-section-icon" aria-hidden="true">Review</span><span class="mission-section-title">Review, Testing, and References</span></h2>'
        if mission
        else '<h2 id="trust-heading">Review, Testing, and References</h2>'
    )
    return f"""<section class="{cls}" id="review-and-references" aria-labelledby="trust-heading">
  {heading}
  <p><strong>Author:</strong> Abdul Mubeen and the ESP32 Engine editorial team. <strong>Last updated:</strong> {esc(updated)}. <strong>Reviewed:</strong> educational accuracy and beginner safety. <strong>Level:</strong> {esc(level)}. <strong>Estimated time:</strong> {esc(reading)}.</p>
  <p>This guide is written for learning and bench prototyping. Check the testing notes before adapting the circuit to different boards, batteries, relays, motors, or outdoor hardware.</p>
  <ul class="guide-related-list">{links}</ul>
</section>"""


def guide_faq_script() -> str:
    return """<script>
document.querySelectorAll(".guide-faq .faq-q").forEach(function(btn) {
  btn.addEventListener("click", function() {
    var item = btn.closest(".faq-item");
    if (!item) return;
    var open = item.classList.contains("open");
    item.closest(".faq-list").querySelectorAll(".faq-item.open").forEach(function(el) {
      el.classList.remove("open");
      var a = el.querySelector(".faq-a");
      if (a) a.style.display = "none";
      var q = el.querySelector(".faq-q");
      if (q) q.setAttribute("aria-expanded", "false");
    });
    item.classList.toggle("open", !open);
    btn.setAttribute("aria-expanded", open ? "false" : "true");
    var ans = item.querySelector(".faq-a");
    if (ans) ans.style.display = open ? "none" : "block";
  });
});
</script>"""


def render_concise_reference(guide: dict) -> str:
    """Opt-in structured reference layout; preserve legacy rendering by default."""
    from article_sections import setup_section, examples_section, sources_section, prepare_article, jump_links
    from guide_mission import _rich_content
    from component_page import faq_section_html as accessible_faq, component_faq_script
    sections = [setup_section(guide.get("setup", {}))]
    for section in guide.get("sections", []):
        section_id = esc(section["id"])
        # Opt-in authored HTML for diagnostic tables; plain-text sections retain
        # their existing escaping and paragraph rendering.
        content = section["html"] if "html" in section else _rich_content(section["text"])
        sections.append(f'<section class="mission-section" id="{section_id}" aria-labelledby="{section_id}-heading"><h2 id="{section_id}-heading">{esc(section["heading"])}</h2>' + content + '</section>')
        if section["id"] == "upload-steps":
            sections.append(examples_section(guide.get("code_examples", [])))
    sections.append('<section class="mission-section" id="next-steps" aria-labelledby="next-steps-heading"><h2 id="next-steps-heading">Next steps</h2>' + _rich_content(guide.get("conclusion", "")) + '</section>')
    sections.extend([accessible_faq(guide.get("faqs", [])), sources_section(guide.get("sources", [])), related_section_html(guide.get("related_guides", []))])
    body = prepare_article("\n".join(sections))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", guide["title"], guide["meta_description"], canonical_path="guides/" + guide["slug"] + ".html", og_type="article", extra_schema=guide_schema(guide, guide.get("faqs", [])))}
</head>
<body class="reference-guide-page">
<main>
{header_html("guides")}
<section class="section-block wrap page-head static-page guide-page">
<nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/guides.html">Guides</a></li><li aria-current="page">{esc(guide["headline"])}</li></ol></nav>
<p class="hero-eyebrow">Setup guide</p>
<h1>{esc(guide["headline"])}</h1>
<p class="article-lead">{esc(guide["lead"])}</p>
<p class="meta guide-meta">{esc(guide["reading_time"])} · Updated {esc(guide["date_modified"])}</p>
{guide_hero_image_html(guide)}
{tutorial_video_section(guide)}
<article class="mission-journey article-concise">
{beginner_navigation(guide["slug"])}{jump_links(body)}
{body}
</article>
</section>
</main>
{footer_html()}
<script src="{SEARCH_JS_SRC}" defer></script>
<script src="{UI_JS_SRC}" defer></script>
<script src="/mission-guide.js" defer></script>
{component_faq_script(sync_aria=True)}
</body>
</html>"""


def render_legacy_guide(guide: dict) -> str:
    if guide.get("concise_layout"):
        return render_concise_reference(guide)
    slug = guide["slug"]
    page_title = guide["title"]
    desc = guide["meta_description"]
    lead = guide.get("lead", desc)
    faqs = guide.get("faqs", [])
    related = guide.get("related_guides", [])
    body = normalize_body(guide.get("body_html", ""))
    copy_script = ""
    if guide.get("copy_code_blocks"):
        # Explicit zero-based pre/code indices distinguish sketches from output,
        # configuration URLs and deliberately labelled conceptual fragments.
        from guide_mission import code_panel
        selected = guide["copy_code_blocks"]
        seen = set()
        block_index = -1
        def selected_code(match):
            nonlocal block_index
            block_index += 1
            key = str(block_index)
            if key not in selected:
                return match.group(0)
            content = unescape(match.group(1))
            if "void setup()" not in content or "void loop()" not in content:
                raise ValueError("Copy selection must be a complete Arduino sketch")
            seen.add(key)
            return code_panel({"filename": selected[key], "content": content})
        body = re.sub(r"<pre><code>(.*?)</code></pre>", selected_code, body, flags=re.S)
        if seen != set(selected):
            raise ValueError("Unknown copy_code_blocks index")
        copy_script = '\n<script src="/mission-guide.js" defer></script>'
    elif guide.get("copy_code_filename"):
        # Opt in only the first complete sketch; leave sample output untouched.
        from guide_mission import code_panel
        body, count = re.subn(
            r"<pre><code>(.*?)</code></pre>",
            lambda match: code_panel({
                "filename": guide["copy_code_filename"],
                "content": unescape(match.group(1)),
            }),
            body, count=1, flags=re.S,
        )
        if not count:
            raise ValueError("copy_code_filename requires a pre/code sketch block")
        copy_script = '\n<script src="/mission-guide.js" defer></script>'
    from article_sections import prepare_article, setup_section, sources_section, jump_links
    body = setup_section(guide.get("setup", {}), "guide-technical-content") + body
    body += sources_section(guide.get("sources", []), "guide-technical-content")
    body = prepare_article(body)
    body = re.sub(r'<pre(?![^>]*tabindex)', '<pre tabindex="0" role="region" aria-label="Example code or output; scroll horizontally if needed"', body)
    if 'aria-label="On this page"' not in body:
        body = jump_links(body) + body
    canon = f"guides/{slug}.html"
    schema = guide_schema(guide, faqs)
    headline = guide.get("headline") or page_title.split("|")[0].strip()
    breadcrumb = f"""  <nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="{site_href()}">Home</a></li><li><a href="{site_href('guides.html')}">Guides</a></li><li aria-current="page">{esc(headline)}</li></ol></nav>"""
    intro = render_friendly_intro(guide, is_mission=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", page_title, desc, canonical_path=canon, og_type="article", extra_schema=schema)}
</head>
<body class="reference-guide-page">
<main>
{header_html("guides")}
<section class="section-block wrap page-head static-page guide-page">
{breadcrumb}
  <p class="hero-eyebrow">Background reading</p>
  <h1>{esc(headline)}</h1>
  <p class="article-lead">{esc(lead)}</p>
  <p class="meta guide-meta">{esc(guide.get("reading_time", "Self-paced reference"))} · Updated {esc(guide.get("date_modified", "2026-06-26"))}</p>
{guide_hero_image_html(guide)}
{intro}
{tutorial_video_section(guide)}
{guide_trust_block(guide, mission=False)}
  <div class="guide-technical-content">
{body}
  </div>
{faq_section_html(faqs)}
{beginner_next_steps_html(guide)}
  <h2 id="conclusion">Conclusion</h2>
  <p>{esc(guide.get("conclusion", ""))}</p>
{related_section_html(related)}
</section>
</main>
{footer_html()}
<script src="{SEARCH_JS_SRC}" defer></script>
<script src="{UI_JS_SRC}" defer></script>{copy_script}
{guide_faq_script()}
</body>
</html>"""


def render_mission_page(guide: dict) -> str:
    slug = guide["slug"]
    page_title = guide["title"]
    desc = guide["meta_description"]
    lead = guide.get("lead", desc)
    canon = f"guides/{slug}.html"
    schema = guide_schema(guide, guide.get("faqs", []))
    headline = guide.get("headline") or page_title.split("|")[0].strip()
    breadcrumb = f"""<nav class="breadcrumb breadcrumb-light" aria-label="Breadcrumb"><ol><li><a href="{site_href()}">Home</a></li><li><a href="{site_href('guides.html')}">Guides</a></li><li aria-current="page">{esc(headline)}</li></ol></nav>"""
    mission_body = render_mission_guide(guide)
    if not guide.get("section_order"):
        # The opt-in concise layout already places these authored sections.
        # Keep the shared mission renderer/project callers unchanged.
        from article_sections import setup_section, sources_section, prepare_article
        mission_body = mission_body.replace(
            '<article class="mission-journey">',
            '<article class="mission-journey">' + setup_section(guide.get("setup", {})), 1)
        mission_body = mission_body.replace('</article>', sources_section(guide.get("sources", [])) + '</article>')
        mission_body = prepare_article(mission_body)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", page_title, desc, canonical_path=canon, og_type="article", extra_schema=schema)}
</head>
<body class="mission-guide-page">
<main>
{header_html("guides")}
<div class="mission-hero-band">
  <section class="wrap mission-hero">
{breadcrumb}
    <div class="mission-hero-inner">
      <p class="hero-eyebrow mission-hero-eyebrow">Interactive Mission</p>
      <h1 class="mission-hero-title">{esc(headline)}</h1>
      <p class="article-lead mission-hero-lead">{esc(lead)}</p>
      {mission_meta_badges_html(guide)}
      {guide_hero_image_html(guide)}
    </div>
  </section>
</div>
<section class="section-block wrap mission-guide-shell">
{beginner_navigation(slug)}{guide_trust_block(guide, mission=True)}
{mission_body}
{beginner_continue(slug)}</section>
</main>
{footer_html()}
<script src="{SEARCH_JS_SRC}" defer></script>
<script src="{UI_JS_SRC}" defer></script>
<script src="/mission-guide.js" defer></script>
</body>
</html>"""


def recorded_media_section(media: dict) -> str:
    """Opt-in contributed media; captions describe the recorded setup, not test claims."""
    notes = "".join(f"<p>{esc(note)}</p>" for note in media.get("notes", []))
    figures = []
    images = media.get("images", [])
    for index, image in enumerate(images, start=1):
        overview = index == 1 and len(images) > 2 and image["src"].lower().endswith((".jpeg", ".jpg"))
        card_class = "recorded-media-card recorded-media-card--overview" if overview else "recorded-media-card"
        figures.append(
            f'<figure class="{card_class}"><a class="recorded-media-image" href="{esc(image["src"])}">'
            f'<img src="{esc(webp_preferred(image["src"]))}"{responsive_attributes(image["src"], "(max-width: 680px) 100vw, 50vw")} alt="{esc(image["alt"])}" '
            f'width="{int(image["width"])}" height="{int(image["height"])}" loading="lazy" decoding="async"></a>'
            f'<figcaption><span class="recorded-media-label">Image {index:02d}</span>'
            f'<p>{esc(image["caption"])}</p>'
            f'<a class="recorded-media-open" href="{esc(image["src"])}">View full-size image <span aria-hidden="true">↗</span></a></figcaption></figure>'
        )
    gallery = ('<div class="recorded-media-grid">' + "".join(figures) + "</div>") if figures else ""
    video = media.get("video")
    clip = ""
    if video:
        clip = (
            f'<figure style="margin:1.5rem 0"><video controls playsinline preload="none" '
            f'width="{int(video["width"])}" height="{int(video["height"])}" '
            f'poster="{esc(video["poster"])}" aria-label="{esc(video["title"])}" '
            'style="display:block;width:100%;height:auto;border-radius:var(--radius-md)">'
            f'<source src="{esc(video["src"])}" type="video/mp4">'
            f'<a href="{esc(video["src"])}">Download the demonstration clip</a></video>'
            f'<figcaption>{esc(video["caption"])}</figcaption></figure>'
            f'<p><a href="{esc(video["src"])}">Open the {"silent " if video.get("silent", True) else ""}demonstration clip</a></p>'
        )
    downloads = "".join(
        f'<li><a href="{esc(item["href"])}" download>{esc(item["label"])}</a></li>'
        for item in media.get("downloads", [])
    )
    return (
        '<section class="mission-section recorded-media" id="recorded-media" aria-labelledby="recorded-media-heading">'
        f'<h2 id="recorded-media-heading" tabindex="-1">{esc(media["heading"])}</h2>'
        + '<p class="recorded-media-intro">Explore the build photos and recorded results. Open any image to inspect the details.</p>'
        + (f'<details class="recorded-media-notes"><summary>About this recorded build</summary>{notes}</details>' if notes else "")
        + gallery + clip
        + (f'<div class="recorded-media-downloads"><h3>Code and files</h3><ul>{downloads}</ul></div>' if downloads else "") + "</section>\n"
    )


def render_guide(guide: dict) -> str:
    if is_mission_guide(guide):
        page = render_mission_page(guide)
    else:
        page = render_legacy_guide(guide)
    media = guide.get("media_evidence")
    if media:
        anchor = re.search(
            r'<(?:section|h2)\b[^>]*\bid="' + re.escape(media["before_id"]) + r'"[^>]*>', page
        )
        if not anchor:
            raise ValueError("Recorded media requires an existing section or heading target")
        page = page[:anchor.start()] + recorded_media_section(media) + page[anchor.start():]
    return page


def render_guides_index(guides: list[dict]) -> str:
    guides = sorted_guides(guides)
    missions = [g for g in guides if is_mission_guide(g)]
    legacy = [g for g in guides if not is_mission_guide(g)]
    reference_config = json.loads((ROOT / "content/reference-guides.json").read_text(encoding="utf-8"))
    reference_by_slug = {g["slug"]: g for g in legacy}
    reference_order = reference_config["guides"]
    if len(reference_order) != len(set(reference_order)) or set(reference_order) != set(reference_by_slug):
        raise ValueError("Reference guide order must contain every reference guide exactly once")
    legacy = [reference_by_slug[slug] for slug in reference_order]
    intro_video = reference_config["intro_video"]
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", intro_video["youtube_id"]):
        raise ValueError("Invalid reference introduction video ID")
    intro_url = "https://www.youtube.com/watch?v=" + intro_video["youtube_id"]
    title = journey_catalog()["guide_index"]["title"]
    desc = journey_catalog()["guide_index"]["description"]
    list_items = [
        {
            "name": g.get("headline") or g.get("title", "").split("|")[0].strip(),
            "url": canonical_url(f"guides/{g['slug']}.html"),
        }
        for g in missions + legacy
    ]
    list_items.insert(len(missions), {"name": intro_video["title"], "url": intro_url})
    schema = (
        organization_schema()
        + webpage_schema(title, desc, "guides.html")
        + breadcrumb_schema([("Home", "/"), ("Guides", "guides.html")])
        + itemlist_schema("ESP32 Engine Missions", list_items)
    )
    mission_cards = "".join(mission_index_card(g) for g in missions)
    missions_html = ""
    if missions:
        missions_html = f"""  <section class="guide-missions-block" id="missions">
    <h2>Mission Journeys</h2>
    <p class="section-sub">{len(missions)} hands-on missions with stories, safety tips, wiring, code, and practical challenges — choose a topic below.</p>
    <div class="mission-index-grid">{mission_cards}</div>
  </section>"""
    legacy_html = ""
    if legacy:
        intro_card = (
            f'<a class="guide-index-card reference-guide-card" href="{esc(intro_url)}" target="_blank" rel="noopener noreferrer">'
            f'<span class="card-media card-media--has-image"><img class="card-media-img" src="{esc(webp_preferred(intro_video["image"]))}" alt="Thumbnail for the ESP32 beginner components video" width="1280" height="720" loading="lazy" decoding="async" style="object-fit:contain;"></span>'
            '<span class="badge badge-reference">Reference Video</span><span class="badge badge-beginner">Beginner</span>'
            f'<h3>{esc(intro_video["title"])}</h3><p>{esc(intro_video["description"])}</p>'
            '<span class="card-read-more">Watch on YouTube (opens in a new tab)<span aria-hidden="true"> →</span></span></a>'
        )
        legacy_cards = intro_card + "".join(legacy_guide_card_html(g) for g in legacy)
        legacy_html = f"""  <section class="guide-phase-block" id="reference">
    <h2>Reference Guides</h2>
    <p class="section-sub">1 beginner components video and {len(legacy)} setup and background articles, in the reference learning order.</p>
    <div class="guide-index-grid reference-guide-grid">{legacy_cards}</div>
  </section>"""
    body = f"""  <nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="{site_href()}">Home</a></li><li aria-current="page">Guides</li></ol></nav>
  <section class="premium-page-hero">
    <div class="premium-page-copy">
      <p class="hero-eyebrow">Learn by doing</p>
  <h1>ESP32 Learning Guides</h1>
  <p class="article-lead">Guides are individual tutorials: choose a skill or part below. Learning Paths arrange those tutorials in an order, with prerequisites and a next step.</p>
  <p class="guide-count-summary meta">{len(missions)} mission journeys · 1 reference video · {len(legacy)} reference guides</p>
  <p class="meta">New to ESP32? Read <a href="{site_href('guides/what-is-esp32.html')}">What Is ESP32?</a>, set up the <a href="{site_href('guides/installing-arduino-ide-esp32.html')}">Arduino IDE</a>, then build <a href="{site_href('guides/blink-led-esp32.html')}">Blink an LED</a>.</p>
    </div>
    <div class="premium-page-visual"><img src="/assets/images/heroes/guides-hero.webp"{responsive_attributes("/assets/images/heroes/guides-hero.webp", "(max-width: 900px) 100vw, 50vw")} fetchpriority="high" alt="ESP32 guide workspace with development board, laptop, and printed wiring notes" width="1024" height="576" loading="eager" decoding="async" style="width:100%;height:100%;min-height:300px;object-fit:cover;display:block;"></div>
  </section>
<nav class="journey-jumps" aria-label="Guide sections"><a href="#missions">Hands-on tutorials</a><a href="#reference">Setup and reference</a><a href="/learning.html">Ordered learning paths</a></nav>
{missions_html}
{legacy_html}
  <p class="meta guide-index-footer"><a href="{site_href('learning.html')}">View learning paths →</a> · <a href="{site_href('projects.html')}">Browse projects →</a></p>"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", title, desc, canonical_path="guides.html", extra_schema=schema)}
</head>
<body>
<main>
{header_html("guides")}
<section class="section-block wrap page-head static-page guide-index-page">
{body}
</section>
</main>
{footer_html()}
<script src="{SEARCH_JS_SRC}" defer></script>
<script src="{UI_JS_SRC}" defer></script>
</body>
</html>"""


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Build guide pages from YAML.")
    parser.add_argument("--slug", action="append", help="Build only this guide (repeatable); leave the guide index untouched.")
    args = parser.parse_args()
    guides = get_content_store().guides()
    if args.slug:
        requested = set(args.slug)
        missing = requested - {guide["slug"] for guide in guides}
        if missing:
            parser.error("Unknown guide slug(s): " + ", ".join(sorted(missing)))
        guides = [guide for guide in guides if guide["slug"] in requested]
    if not guides:
        print("No guides found in content/guides/")
        return
    GUIDES_OUT.mkdir(exist_ok=True)
    for guide in guides:
        slug = guide["slug"]
        out = GUIDES_OUT / f"{slug}.html"
        out.write_text(render_guide(guide), encoding="utf-8")
        kind = "mission" if is_mission_guide(guide) else "legacy"
        print(f"Wrote guides/{slug}.html ({kind})")
    if not args.slug:
        GUIDES_INDEX.write_text(render_guides_index(guides), encoding="utf-8")
        print(f"Wrote guides.html ({len(guides)} guides)")


if __name__ == "__main__":
    main()
