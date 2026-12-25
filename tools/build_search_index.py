import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_store import assert_phase1_static, get_content_store
from project_text import project_meta_description, project_title, public_projects

ROOT = Path(__file__).resolve().parent.parent
INDEX_OUT = ROOT / "search-index.json"
SEARCH_PAGE = ROOT / "search.html"


def entry(type_label: str, title: str, desc: str, href: str, **extra) -> dict:
    from site_layout import site_href

    normalized_href = href if href.startswith(("http://", "https://")) else site_href(href)
    row = {"type": type_label, "title": title, "desc": desc, "href": normalized_href}
    row.update(extra)
    return row


def build_index() -> list:
    store = get_content_store()
    items = []
    for c in store.components():
        items.append(
            entry(
                "Component",
                c["name"],
                c.get("summary", ""),
                f"/components/{c['slug']}.html",
                slug=c["slug"],
                category=c.get("category", ""),
                difficulty=c.get("difficulty", "Beginner"),
            )
        )
    for g in store.guides():
        title = g.get("headline") or g.get("title", "").split("|")[0].strip()
        desc = g.get("lead") or g.get("meta_description", "")
        items.append(
            entry(
                "Guide",
                title,
                desc,
                f"/guides/{g['slug']}.html",
                slug=g["slug"],
                category="Guide",
                difficulty=g.get("proficiency_level", "Beginner"),
            )
        )
    for p in public_projects(store.projects()):
        cat = p.get("category", "")
        desc = project_meta_description(p)
        items.append(
            entry(
                "Project",
                project_title(p),
                desc,
                f"/projects/{p['slug']}.html",
                slug=p["slug"],
                category=cat,
                difficulty=(p.get("project") or {}).get("difficulty") or p.get("difficulty", "Beginner"),
            )
        )
    for slug, page in store.pages().items():
        title = page.get("title", slug).split("|")[0].strip()
        desc = page.get("meta_description", "")
        if slug not in ("privacy", "terms", "disclaimer"):
            if slug.startswith("academy/course-"):
                items.append(entry("Lesson", title, desc, f"/{slug}.html", category="Course 1", difficulty="Beginner"))
            elif slug.startswith("tools/"):
                items.append(entry("Tool", title, desc, f"/{slug}.html", category="Calculator", difficulty="Beginner"))
            else:
                items.append(entry("Page", title, desc, f"/{slug}.html"))
    items.append(entry("Page", "All Projects", "Browse ESP32 project library", "/projects.html"))
    items.append(entry("Page", "Component Encyclopedia", "Sensors, displays, motors and more", "/components.html"))
    items.append(entry("Download", "GitHub Repository", "Code templates and project source", "https://github.com/abdulmubeen7876773-dotcom/esp32"))
    return items


def search_page_html() -> str:
    from site_layout import SITE_NAME, footer_html, head_html, header_html, organization_schema, webpage_schema, UI_JS_SRC, SEARCH_JS_SRC

    title = f"Search Projects, Guides and Components | {SITE_NAME}"
    desc = "Search components, projects, guides, downloads, and news on ESP32 Engine."
    schema = organization_schema() + webpage_schema(title, desc, "search.html")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_html("", title, desc, canonical_path="search.html", extra_schema=schema, robots="noindex,follow")}
</head>
<body>
<main>
{header_html("home")}
<section class="section-block wrap page-head">
  <h1>Search</h1>
  <img src="/assets/images/generated/heroes/learning-paths-esp32-1024.webp" srcset="/assets/images/generated/heroes/learning-paths-esp32-480.webp 480w, /assets/images/generated/heroes/learning-paths-esp32-768.webp 768w, /assets/images/generated/heroes/learning-paths-esp32-1024.webp 1024w" sizes="(max-width: 900px) 100vw, 76vw" fetchpriority="high" alt="ESP32 learning paths, guides and projects you can search on ESP32 Engine" width="1024" height="576" loading="eager" decoding="async" style="width:100%;height:auto;display:block;border-radius:14px;object-fit:cover;margin:0 0 1.25rem;">
  <form class="search-overlay-form" action="/search.html" method="get" style="max-width:640px;flex-wrap:wrap">
    <input id="search-page-input" name="q" type="search" placeholder="Search everything…" autocomplete="off" aria-label="Search ESP32 Engine" style="flex:1 1 220px;min-width:0;padding:0.85rem 1rem;border-radius:14px;border:2px solid var(--border);font-size:1.125rem">
    <button type="submit" class="btn btn-primary">Search</button>
  </form>
  <div class="search-filters" role="group" aria-label="Filter search results" style="display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin:1rem 0">
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="All" aria-pressed="true">All</button>
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="Lesson" aria-pressed="false">Lessons</button>
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="Guide" aria-pressed="false">Guides</button>
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="Project" aria-pressed="false">Projects</button>
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="Component" aria-pressed="false">Components</button>
    <button type="button" class="btn btn-secondary btn-sm" data-search-type="Tool" aria-pressed="false">Tools</button>
    <label class="meta">Level <select id="search-difficulty" aria-label="Filter by difficulty"><option value="">Any level</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></label>
  </div>
  <p class="meta">Not sure what to search for? Browse <a href="/projects.html">all ESP32 projects</a>, check <a href="/news.html">latest site updates</a>, or use the <a href="/404.html">missing-page help page</a>.</p>
  <div class="search-results" id="search-page-results" role="status" aria-live="polite"></div>
</section>
</main>
{footer_html()}
<script src="{SEARCH_JS_SRC}" defer></script>
<script src="{UI_JS_SRC}" defer></script>
</body>
</html>"""


def main():
    assert_phase1_static()
    items = build_index()
    INDEX_OUT.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    SEARCH_PAGE.write_text(search_page_html(), encoding="utf-8")
    print(f"Wrote search-index.json ({len(items)} items) + search.html")


if __name__ == "__main__":
    main()
