import re
import xml.etree.ElementTree as ET
from pathlib import Path

from site_layout import badge_class, esc, site_href
from guide_images import guide_thumbnail, guide_image_alt, guide_image_path, guide_image_srcset, guide_image_variant_path
from parent_registry import PARENT_BY_SLUG
from article_sections import prepare_article, jump_links, setup_section, examples_section, sources_section, comparison_section
from project_text import card_description, project_slug_from_href, project_title
from pull_resistor_demo import pull_resistor_demo
from responsive_images import responsive_attributes, webp_preferred

_ROOT = Path(__file__).resolve().parent.parent

_ARDUINO_KEYWORDS = frozenset(
    {
        "void", "int", "if", "else", "for", "while", "return", "boolean", "char",
        "long", "float", "double", "byte", "uint8_t", "uint16_t", "uint32_t",
        "true", "false",
    }
)
_ARDUINO_BUILTINS = frozenset(
    {
        "pinMode", "digitalWrite", "digitalRead", "analogRead", "analogWrite",
        "delay", "delayMicroseconds", "Serial", "print", "println", "begin",
        "setup", "loop",
    }
)
_ARDUINO_CONSTANTS = frozenset({"HIGH", "LOW", "INPUT", "OUTPUT", "INPUT_PULLUP"})
_TOKEN_RE = re.compile(r"\#[a-zA-Z_]\w*|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+(?:\.\d+)?\b")


def section_heading(section_id: str, icon: str, title: str) -> str:
    icon_text = str(icon or "").strip()
    title_text = str(title or "").strip()
    show_icon = icon_text and not title_text.lower().startswith(icon_text.lower())
    icon_html = f'<span class="mission-section-icon" aria-hidden="true">{icon}</span>' if show_icon else ""
    return (
        f'<h2 id="{section_id}-heading">'
        f'{icon_html}'
        f'<span class="mission-section-title">{esc(title)}</span>'
        f"</h2>"
    )


def illustration_placeholder(alt: str, label: str = "Illustration", icon: str = "🎨") -> str:
    return f"""<figure class="mission-illustration" aria-label="{esc(alt)}">
  <div class="mission-illustration-frame">
    <span class="mission-illustration-icon" aria-hidden="true">{icon}</span>
    <span class="mission-illustration-label">{esc(label)}</span>
    <span class="mission-illustration-alt">{esc(alt)}</span>
  </div>
</figure>"""


def illustration_block(
    alt: str,
    label: str = "Illustration",
    icon: str = "🎨",
    image: str = "",
) -> str:
    if image:
        rel = image.lstrip("/")
        if (_ROOT / rel).is_file():
            dimensions = ""
            if Path(rel).suffix.lower() in (".webp", ".jpg", ".jpeg", ".png"):
                try:
                    from PIL import Image
                    with Image.open(_ROOT / rel) as _im:
                        dimensions = f' width="{_im.width}" height="{_im.height}"'
                except Exception:
                    pass
            if Path(rel).suffix.lower() == ".svg":
                svg = ET.parse(_ROOT / rel).getroot()
                view_box = svg.get("viewBox", "").split()
                if len(view_box) == 4:
                    width, height = float(view_box[2]), float(view_box[3])
                    if width > 0 and height > 0:
                        dimensions = f' width="{width:g}" height="{height:g}"'
            return f"""<figure class="mission-illustration mission-illustration--image" aria-label="{esc(alt)}">
  <img src="{esc(webp_preferred(image))}"{responsive_attributes(image, "(max-width: 900px) 100vw, 76vw")} alt="{esc(alt)}"{dimensions} loading="lazy" decoding="async">
</figure>"""
    return illustration_placeholder(alt, label, icon)


def mission_number_label(guide: dict) -> str:
    guide_type = str(guide.get("guide_type") or "").strip().lower()
    if guide_type == "quick_build":
        return "Quick Build"
    if guide_type == "classroom_lesson":
        return "Classroom Lesson"
    if guide_type == "troubleshooting":
        return "Troubleshooting"
    if guide_type == "reference":
        return "Reference Guide"
    track_order = guide.get("track_order")
    if track_order is not None:
        return f"Mission {int(track_order):02d}"
    academy = guide.get("academy") or {}
    n = guide.get("mission_number")
    if n is not None:
        return f"Mission {int(n):02d}"
    m = guide.get("mission") or {}
    badge = m.get("badge", "")
    if badge:
        return badge
    return "Mission"


def mission_reading_label(guide: dict) -> str:
    rt = (guide.get("reading_time") or "").strip()
    if rt:
        return (
            rt.replace(" min mission", " minutes")
            .replace(" min read", " minutes")
            .replace(" min", " minutes")
        )
    return "10–15 minutes"


def mission_meta_badges_html(guide: dict, include_trust: bool = True, compact: bool = False) -> str:
    level = guide.get("proficiency_level", "Beginner")
    academy = guide.get("academy") or {}
    parts = [
        f'<span class="badge badge-mission">{esc(mission_number_label(guide))}</span>',
        f'<span class="badge badge-cat">{esc(academy.get("level", "Academy"))}</span>' if academy.get("level") else "",
        f'<span class="badge {badge_class(level)}">{esc(level)}</span>',
        f'<span class="badge badge-time">{esc(mission_reading_label(guide))}</span>',
    ]
    if include_trust:
        parts.append('<span class="badge badge-parent-safe">Parent Safe</span>')
        parts.append('<span class="badge badge-teacher-friendly">Teacher Friendly</span>')
    cls = "mission-meta-row mission-meta-row-compact" if compact else "mission-meta-row"
    return f'<div class="{cls}">{"".join(parts)}</div>'


def academy_link_list(items: list, fallback_prefix: str = "guides", *, use_catalog_copy: bool = True) -> str:
    rows = []
    for item in items:
        if isinstance(item, str):
            title = item.replace("-", " ").title()
            href = site_href(f"{fallback_prefix}/{item}.html")
            desc = ""
        else:
            title = item.get("title") or item.get("name") or item.get("slug", "")
            href = item.get("href", "")
            slug = item.get("slug", "")
            desc = item.get("description", "")
            if not href and slug:
                href = site_href(f"{fallback_prefix}/{slug}.html")
        if fallback_prefix == "projects" and use_catalog_copy:
            slug = project_slug_from_href(href) or (item if isinstance(item, str) else item.get("slug", ""))
            if slug in PARENT_BY_SLUG:
                project = PARENT_BY_SLUG[slug]
                title = project_title(project)
                desc = card_description(project)
                href = site_href(f"projects/{slug}.html")
        desc_html = f'<span class="meta">{esc(desc)}</span>' if desc else ""
        if href:
            rows.append(f'<li><a href="{esc(href)}"><strong>{esc(title)}</strong></a> {desc_html}</li>')
        else:
            rows.append(f"<li><strong>{esc(title)}</strong> {desc_html}</li>")
    return f'<ul class="guide-related-list">{"".join(rows)}</ul>' if rows else ""


def academy_overview_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    if not academy:
        return ""
    current = academy.get("mission_id") or mission_number_label(guide)
    previous = academy.get("previous_mission")
    next_item = academy.get("next_mission")
    previous_html = academy_link_list([previous], "guides") if previous else "<p>Start here.</p>"
    next_html = academy_link_list([next_item], "guides") if next_item else "<p>This path continues through projects and advanced topics.</p>"
    prereq_html = academy_link_list(academy.get("prerequisites", []), "guides") or "<p>No prerequisites.</p>"
    skills = academy.get("skills_learned", [])
    skills_html = "".join(f"<li>{esc(s)}</li>" for s in skills)
    outcome = academy.get("expected_outcome", "")
    challenge = academy.get("mini_challenge", "")
    return f"""<section class="mission-section academy-overview" id="academy-path" aria-labelledby="academy-path-heading">
  {section_heading("academy-path", "Path", "Academy Path")}
  <div class="mission-build-panel">
    <p><strong>Current mission:</strong> {esc(current)} · {esc(academy.get("level", "ESP32 Academy"))}</p>
    <p><strong>Expected outcome:</strong> {esc(outcome)}</p>
    <p><strong>Mini challenge:</strong> {esc(challenge)}</p>
  </div>
  <h3>Required Knowledge</h3>
  {prereq_html}
  <h3>Skills You Unlock</h3>
  {"<ul class='mission-bullets'>" + skills_html + "</ul>" if skills_html else "<p>Skills are listed in the mission complete section.</p>"}
  <div class="next-mission-grid">
    <div class="next-mission-card"><span class="next-mission-label">Previous</span>{previous_html}</div>
    <div class="next-mission-card"><span class="next-mission-label">Next</span>{next_html}</div>
  </div>
</section>"""


def academy_unlocks_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    if not academy:
        return ""
    components = academy.get("unlocked_components", [])
    projects = academy.get("unlocked_projects", [])
    future = academy.get("future_paths", [])
    if not components and not projects and not future:
        return ""
    return f"""<section class="mission-section academy-unlocks" id="unlocks" aria-labelledby="unlocks-heading">
  {section_heading("unlocks", "Unlocks", "What This Unlocks")}
  <h3>Unlocked Components</h3>
  {academy_link_list(components, "components") or "<p>No new components in this mission.</p>"}
  <h3>Unlocked Projects</h3>
  {academy_link_list(projects, "projects") or "<p>Complete the next mission to unlock projects.</p>"}
  <h3>Continue Learning</h3>
  {academy_link_list(future, "guides") or "<p>Continue with the next mission.</p>"}
</section>"""


def mission_list_section(section_id: str, icon: str, title: str, items: list) -> str:
    if not items:
        return ""
    rows = []
    for item in items:
        text = item if isinstance(item, str) else item.get("text", "")
        rows.append(f"<li>{esc(text)}</li>")
    return f"""<section class="mission-section" id="{section_id}" aria-labelledby="{section_id}-heading">
  {section_heading(section_id, icon, title)}
  <ul class="mission-bullets">{"".join(rows)}</ul>
</section>"""


def mission_prose_section(section_id: str, icon: str, title: str, text: str) -> str:
    text = (text or "").strip()
    if not text:
        return ""
    return f"""<section class="mission-section" id="{section_id}" aria-labelledby="{section_id}-heading">
  {section_heading(section_id, icon, title)}
  <div class="mission-prose">{_rich_content(text)}</div>
</section>"""


def gpio_table_section(rows: list) -> str:
    if not rows:
        return ""
    body = []
    for row in rows:
        signal = row.get("signal", "")
        pin = row.get("esp32_pin", "")
        mode = row.get("mode", "")
        notes = row.get("notes", "")
        body.append(f"<tr><td>{esc(signal)}</td><td>{esc(pin)}</td><td>{esc(mode)}</td><td>{esc(notes)}</td></tr>")
    return f"""<section class="mission-section" id="gpio-table" aria-labelledby="gpio-table-heading">
  {section_heading("gpio-table", "GPIO", "GPIO Table")}
  <div class="wiring-table-wrap"><table class="wiring-table">
    <thead><tr><th>Signal</th><th>ESP32 Pin</th><th>Mode</th><th>Notes</th></tr></thead>
    <tbody>{"".join(body)}</tbody>
  </table></div>
</section>"""


def comparison_table_section(rows: list) -> str:
    if not rows:
        return ""
    body = []
    for row in rows:
        mode = row.get("mode", "")
        default = row.get("default_state", "")
        active = row.get("active_state") or row.get("wiring", "")
        use = row.get("when_to_use", "")
        body.append(f"<tr><td>{esc(mode)}</td><td>{esc(default)}</td><td>{esc(active)}</td><td>{esc(use)}</td></tr>")
    return f"""<section class="mission-section" id="input-comparison" aria-labelledby="input-comparison-heading">
  {section_heading("input-comparison", "Compare", "Pull-up vs Pull-down Comparison")}
  <div class="wiring-table-wrap"><table class="wiring-table">
    <thead><tr><th>Setup</th><th>Default State</th><th>Active/Button State</th><th>Typical Use</th></tr></thead>
    <tbody>{"".join(body)}</tbody>
  </table></div>
</section>"""


def input_mode_table_section(rows: list) -> str:
    if not rows:
        return ""
    body = []
    for row in rows:
        mode = row.get("mode", "")
        internal_pull = row.get("internal_pull", "")
        default = row.get("typical_default", "")
        body.append(f"<tr><td>{esc(mode)}</td><td>{esc(internal_pull)}</td><td>{esc(default)}</td></tr>")
    return f"""<section class="mission-section" id="input-modes" aria-labelledby="input-modes-heading">
  {section_heading("input-modes", "Modes", "INPUT vs INPUT_PULLUP vs INPUT_PULLDOWN")}
  <div class="wiring-table-wrap"><table class="wiring-table">
    <thead><tr><th>Mode</th><th>Internal Pull</th><th>Typical Default Behavior</th></tr></thead>
    <tbody>{"".join(body)}</tbody>
  </table></div>
</section>"""


def things_list(items: list) -> str:
    rows = []
    for item in items:
        if isinstance(item, str):
            rows.append(
                f'<li class="mission-thing-item"><span class="mission-thing-icon" aria-hidden="true">📦</span>'
                f'<span class="mission-thing-body">{esc(item)}</span></li>'
            )
            continue
        name = item.get("item") or item.get("name", "")
        note = item.get("note", "")
        link = item.get("link", "")
        icon = item.get("icon", "📦")
        note_html = f'<span class="mission-thing-note">{esc(note)}</span>' if note else ""
        name_html = (
            f'<a href="{esc(link)}" class="mission-thing-name">{esc(name)}</a>'
            if link
            else f'<span class="mission-thing-name">{esc(name)}</span>'
        )
        rows.append(
            f'<li class="mission-thing-item"><span class="mission-thing-icon" aria-hidden="true">{esc(icon)}</span>'
            f'<span class="mission-thing-body">{name_html}{note_html}</span></li>'
        )
    return f'<ul class="mission-things-list">{"".join(rows)}</ul>'


def component_cards_section(items: list, lead: str = "") -> str:
    linked = [i for i in items if isinstance(i, dict) and i.get("link")]
    if not linked:
        return ""
    cards = []
    for item in linked:
        icon = item.get("icon", "🔌")
        name = item.get("item") or item.get("name", "")
        note = item.get("note", "")
        link = item.get("link", "")
        cards.append(
            f"""<a class="mission-component-card" href="{esc(link)}">
  <span class="mission-component-icon" aria-hidden="true">{esc(icon)}</span>
  <div class="mission-component-body">
    <h3>{esc(name)}</h3>
    <p>{esc(note)}</p>
    <span class="mission-component-cta">View component guide<span aria-hidden="true">→</span></span>
  </div>
</a>"""
        )
    lead_text = lead or "Learn more about the parts in your circuit."
    return f"""<section class="mission-section mission-components" id="components" aria-labelledby="components-heading">
  {section_heading("components", "🔌", "Component Spotlight")}
  <p class="mission-section-lead">{esc(lead_text)}</p>
  <div class="mission-component-grid">{"".join(cards)}</div>
</section>"""


def safety_block(items: list) -> str:
    if not items:
        return ""
    lines = []
    for item in items:
        text = item if isinstance(item, str) else item.get("text", "")
        lines.append(f"<li>{esc(text)}</li>")
    return f"""<section class="mission-section mission-safety-section" id="safety" aria-labelledby="safety-heading">
  <aside class="mission-safety" aria-label="Safety first">
    <div class="mission-safety-head">
      <span class="mission-safety-icon" aria-hidden="true">⚠️</span>
      <h2 id="safety-heading">Safety First</h2>
    </div>
    <ul>{"".join(lines)}</ul>
  </aside>
</section>"""


def highlight_arduino(source: str) -> str:
    lines = [_highlight_code_line(line) for line in source.split("\n")]
    return "\n".join(lines)


def _highlight_code_line(line: str) -> str:
    if not line:
        return ""
    comment = ""
    code = line
    if "//" in line:
        idx = line.index("//")
        code, comment = line[:idx], line[idx:]
    if code.strip().startswith("#"):
        return f'<span class="tok-pre">{esc(line)}</span>'
    highlighted = _highlight_tokens(code)
    if comment:
        highlighted += f'<span class="tok-com">{esc(comment)}</span>'
    return highlighted


def _highlight_tokens(code: str) -> str:
    parts = []
    last = 0
    for match in _TOKEN_RE.finditer(code):
        parts.append(esc(code[last : match.start()]))
        word = match.group(0)
        if word.startswith("#"):
            parts.append(f'<span class="tok-pre">{esc(word)}</span>')
        elif word in _ARDUINO_CONSTANTS:
            parts.append(f'<span class="tok-const">{esc(word)}</span>')
        elif word in _ARDUINO_BUILTINS:
            parts.append(f'<span class="tok-fn">{esc(word)}</span>')
        elif word in _ARDUINO_KEYWORDS:
            parts.append(f'<span class="tok-kw">{esc(word)}</span>')
        elif word[0].isdigit():
            parts.append(f'<span class="tok-num">{esc(word)}</span>')
        else:
            parts.append(esc(word))
        last = match.end()
    parts.append(esc(code[last:]))
    return "".join(parts)


def code_panel(code: dict) -> str:
    filename = code.get("filename", "sketch.ino")
    content = (code.get("content") or "").strip("\n")
    language = code.get("language", "arduino")
    if language not in ("arduino", "python"):
        raise ValueError(f"Unsupported code language: {language}")
    highlighted = esc(content) if language == "python" else highlight_arduino(content)
    pre = ('<pre class="code-block" tabindex="0" role="region" aria-label="Python code; scroll horizontally if needed">'
           if language == "python" else '<pre class="code-block">')
    return f"""<div class="code-panel">
  <div class="code-panel-head">
    <div class="code-panel-chrome" aria-hidden="true">
      <span class="code-dot code-dot-red"></span>
      <span class="code-dot code-dot-yellow"></span>
      <span class="code-dot code-dot-green"></span>
    </div>
    <span class="code-panel-filename">{esc(filename)}</span>
    <button type="button" class="btn-copy" data-copy aria-label="Copy code to clipboard">
      <svg class="btn-copy-icon" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
      <span class="btn-copy-label">Copy</span>
    </button>
  </div>
  {pre}<code class="language-{language}">{highlighted}</code></pre>
</div>"""


def quiz_block(questions: list) -> str:
    if not questions:
        return ""
    blocks = []
    for i, q in enumerate(questions):
        options = q.get("options", [])
        correct = int(q.get("correct", 0))
        explanation = q.get("explanation", "")
        correct_fb = q.get("correct_feedback", "")
        wrong_fb = q.get("wrong_feedback", "")
        qid = f"quiz-q-{i}"
        opts_html = "".join(
            f'<button type="button" class="quiz-option" data-index="{j}" data-correct="{1 if j == correct else 0}">{esc(opt)}</button>'
            for j, opt in enumerate(options)
        )
        blocks.append(
            f"""<div class="quiz-question" data-quiz-q="{i}" data-explanation="{esc(explanation)}" data-correct-feedback="{esc(correct_fb)}" data-wrong-feedback="{esc(wrong_fb)}">
  <p class="quiz-q-text" id="{qid}"><span class="quiz-q-num">Q{i + 1}.</span> {esc(q.get("question", ""))}</p>
  <div class="quiz-options" role="group" aria-labelledby="{qid}">{opts_html}</div>
  <p class="quiz-feedback" role="status" aria-live="polite" hidden></p>
</div>"""
        )
    return f"""<section class="mission-section mission-quiz" id="quiz" aria-labelledby="quiz-heading">
  {section_heading("quiz", "❓", "Knowledge Check")}
  <p class="mission-section-lead">Quick check — no grades, just confidence!</p>
  <div class="mission-quiz-list">{"".join(blocks)}</div>
</section>"""


def next_mission_cards(missions: list) -> str:
    if not missions:
        return ""
    cards = []
    for i, m in enumerate(missions):
        slug = m.get("slug", "")
        href = site_href(f"guides/{slug}.html") if slug else site_href("guides.html")
        label = "Up Next" if i == 0 else "Also Try"
        cards.append(
            f"""<a class="next-mission-card" href="{esc(href)}">
  <span class="next-mission-label">{esc(label)}</span>
  <h3>{esc(m.get("title", ""))}</h3>
  <p>{esc(m.get("description", ""))}</p>
  <span class="btn btn-card">Start Mission<span aria-hidden="true">→</span></span>
</a>"""
        )
    return f"""<section class="mission-section mission-next" id="next-mission" aria-labelledby="next-heading">
  {section_heading("next", "🚀", "Continue Your Journey")}
  <div class="next-mission-grid">{"".join(cards)}</div>
</section>"""


def mission_goal_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    m = guide.get("mission") or {}
    goal = (m.get("mission_goal") or academy.get("expected_outcome") or guide.get("lead") or "").strip()
    if not goal:
        return ""
    return f"""<section class="mission-section mission-build" id="mission-goal" aria-labelledby="mission-goal-heading">
  {section_heading("mission-goal", "Goal", "Mission Goal")}
  <div class="mission-build-panel">{_rich_content(goal)}</div>
</section>"""


def mission_value_section(section_id: str, icon: str, title: str, value: str) -> str:
    value = (value or "").strip()
    if not value:
        return ""
    return f"""<section class="mission-section" id="{section_id}" aria-labelledby="{section_id}-heading">
  {section_heading(section_id, icon, title)}
  <div class="mission-prose"><p>{esc(value)}</p></div>
</section>"""


def mission_prerequisites_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    return f"""<section class="mission-section" id="prerequisites" aria-labelledby="prerequisites-heading">
  {section_heading("prerequisites", "Before", "Prerequisites")}
  {academy_link_list(academy.get("prerequisites", []), "guides") or "<p>No prerequisites.</p>"}
</section>"""


def mission_skills_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    skills = academy.get("skills_learned", [])
    if not skills:
        skills = ((guide.get("mission") or {}).get("complete") or {}).get("skills", [])
    return mission_list_section("skills", "Skills", "Skills You'll Learn", skills)


def mission_components_required_section(guide: dict) -> str:
    m = guide.get("mission") or {}
    things = m.get("things_you_need", [])
    academy = guide.get("academy") or {}
    if not things:
        things = [{"item": item} for item in academy.get("components_required", [])]
    if not things:
        return ""
    return f"""<section class="mission-section" id="parts" aria-labelledby="parts-heading">
  {section_heading("parts", "Parts", "Components Required")}
  {things_list(things)}
</section>"""


def common_mistakes_section(items: list) -> str:
    if not items:
        return ""
    rows = []
    for item in items:
        if isinstance(item, str):
            rows.append(f"<li>{esc(item)}</li>")
            continue
        title = item.get("mistake") or item.get("problem") or item.get("title", "")
        why = item.get("why") or item.get("cause", "")
        why_html = f"<p>{esc(why)}</p>" if why else ""
        rows.append(f"<li><h3>{esc(title)}</h3>{why_html}</li>")
    return f"""<section class="mission-section" id="common-mistakes" aria-labelledby="common-mistakes-heading">
  {section_heading("common-mistakes", "Mistakes", "Common Mistakes")}
  <ul class="mission-bullets">{"".join(rows)}</ul>
</section>"""


def troubleshooting_section(items: list) -> str:
    if not items:
        return ""
    rows = []
    for item in items:
        if isinstance(item, str):
            rows.append(f"<li>{esc(item)}</li>")
            continue
        title = item.get("problem") or item.get("title", "")
        cause = item.get("cause", "")
        fix = item.get("fix", "")
        cause_html = f"<p><strong>Likely cause:</strong> {esc(cause)}</p>" if cause else ""
        fix_html = f"<p><strong>Fix:</strong> {esc(fix)}</p>" if fix else ""
        rows.append(f"<li><h3>{esc(title)}</h3>{cause_html}{fix_html}</li>")
    return f"""<section class="mission-section" id="troubleshooting" aria-labelledby="troubleshooting-heading">
  {section_heading("troubleshooting", "!", "Troubleshooting")}
  <p class="mission-section-lead">Most ESP32 problems are wiring, power, library, or timing issues. Check these first.</p>
  <ul class="mission-bullets">{"".join(rows)}</ul>
</section>"""


def remember_forever_section(text: str) -> str:
    text = (text or "").strip()
    if not text:
        return ""
    return f"""<section class="mission-section" id="remember" aria-labelledby="remember-heading">
  {section_heading("remember", "Remember", "Remember This Forever")}
  <div class="mission-build-panel">{_rich_content(text)}</div>
</section>"""


def related_components_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    components = academy.get("unlocked_components", [])
    if not components:
        linked = [item for item in ((guide.get("mission") or {}).get("things_you_need", [])) if isinstance(item, dict) and item.get("link")]
        components = [{"title": item.get("item", ""), "href": item.get("link", ""), "description": item.get("note", "")} for item in linked]
    if not components:
        return ""
    return f"""<section class="mission-section academy-unlocks" id="related-components" aria-labelledby="related-components-heading">
  {section_heading("related-components", "Parts", "Related Components")}
  {academy_link_list(components, "components")}
</section>"""


def related_guides_section(guide: dict) -> str:
    items = guide.get("related_guides", []) or []
    if not items:
        return ""
    return f"""<section class="mission-section academy-unlocks" id="related-guides" aria-labelledby="related-guides-heading">
  {section_heading("related-guides", "Tools", "Related Guides & Tools")}
  {academy_link_list(items, "guides")}
</section>"""

def related_projects_section(guide: dict) -> str:
    """Default to catalog cards; explicit authored copy preserves page-reviewed labels."""
    academy = guide.get("academy") or {}
    projects = academy.get("unlocked_projects", [])
    copy_source = academy.get("project_link_copy", "catalog")
    if copy_source not in {"catalog", "authored"}:
        raise ValueError("project_link_copy must be catalog or authored")
    if not projects:
        projects = inferred_related_projects(guide)
    if not projects:
        return ""
    return f"""<section class="mission-section academy-unlocks" id="related-projects" aria-labelledby="related-projects-heading">
  {section_heading("related-projects", "Projects", "Related Projects")}
  {academy_link_list(projects, "projects", use_catalog_copy=copy_source != "authored")}
</section>"""


def inferred_related_projects(guide: dict) -> list[dict]:
    slug = guide.get("slug", "")
    text = " ".join(
        [
            slug,
            guide.get("headline", ""),
            guide.get("lead", ""),
            guide.get("meta_description", ""),
            str((guide.get("mission") or {}).get("title", "")),
        ]
    ).lower()
    matches: list[dict] = []

    def add(title: str, href: str, description: str) -> None:
        if any(item.get("href") == href for item in matches):
            return
        matches.append({"title": title, "href": href, "description": description})

    if any(word in text for word in ("oled", "display", "i2c")):
        add(
            "ESP32 OLED Weather Clock",
            "/projects/esp32-oled-weather-clock.html",
            "Use display and I2C skills to show live weather values on a small OLED screen.",
        )
    if any(word in text for word in ("temperature", "humidity", "environment", "sensor", "dht", "bme")):
        add(
            "ESP32 IoT Weather Station",
            "/projects/esp32-iot-weather-station.html",
            "Apply environmental sensor readings in a complete ESP32 weather project.",
        )
    if any(word in text for word in ("button", "input", "debounce", "pull-up", "pull down", "digital")):
        add(
            "ESP32 Smart Door Lock",
            "/projects/esp32-smart-door-lock.html",
            "Use reliable input logic as part of a real access-control project.",
        )
    if any(word in text for word in ("pwm", "brightness", "speed", "motor", "robot")):
        add(
            "ESP32 Line Following Robot",
            "/projects/esp32-line-following-robot.html",
            "Use output control and timing concepts in a robotics build.",
        )
    if any(word in text for word in ("analog", "adc", "ldr", "soil", "potentiometer")):
        add(
            "ESP32 Smart Irrigation System",
            "/projects/esp32-smart-irrigation-system.html",
            "Turn analog sensor readings into threshold decisions for watering automation.",
        )
    if not matches:
        add(
            "ESP32 IoT Weather Station",
            "/projects/esp32-iot-weather-station.html",
            "A beginner-friendly capstone that connects ESP32 wiring, code, and sensor readings.",
        )
    return matches[:3]


def mission_nav_section(section_id: str, icon: str, title: str, item: dict | None, fallback: str = "") -> str:
    if item:
        return f"""<section class="mission-section academy-unlocks" id="{section_id}" aria-labelledby="{section_id}-heading">
  {section_heading(section_id, icon, title)}
  {academy_link_list([item], "guides")}
</section>"""
    if fallback:
        return f"""<section class="mission-section academy-unlocks" id="{section_id}" aria-labelledby="{section_id}-heading">
  {section_heading(section_id, icon, title)}
  <p>{esc(fallback)}</p>
</section>"""
    return ""


def continue_learning_section(guide: dict) -> str:
    academy = guide.get("academy") or {}
    future = academy.get("future_paths", [])
    if not future:
        future = (guide.get("mission") or {}).get("next_missions", [])
    if not future:
        return ""
    return f"""<section class="mission-section mission-next" id="continue-learning" aria-labelledby="continue-learning-heading">
  {section_heading("continue-learning", "Next", "Continue Learning")}
  {academy_link_list(future, "guides")}
</section>"""


def mission_card_html(guide: dict) -> str:
    m = guide.get("mission") or {}
    icon = m.get("icon", "🚀")
    title = m.get("title", "")
    label = mission_number_label(guide)
    return f"""<header class="mission-card">
  <div class="mission-card-glow" aria-hidden="true"></div>
  <span class="mission-card-icon" aria-hidden="true">{esc(icon)}</span>
  <span class="mission-card-badge">{esc(label)}</span>
  <h2 class="mission-card-title">{esc(title)}</h2>
</header>"""


def reference_intro_card(guide: dict) -> str:
    headline = guide.get("headline") or guide.get("title", "").split("|")[0].strip()
    return f"""<div class="reference-intro-card">
  <span class="reference-intro-label">Reference Guide</span>
  <h2 class="reference-intro-title">{esc(headline)}</h2>
</div>"""


def wiring_steps_html(steps: list) -> str:
    items = []
    for i, step in enumerate(steps, 1):
        items.append(
            f"""<li class="mission-step-wrap">
  <div class="mission-step">
    <span class="mission-num">{i}</span>
    <p class="mission-step-text">{esc(step)}</p>
  </div>
</li>"""
        )
    return f'<ol class="mission-steps-list">{"".join(items)}</ol>'


def tutorial_video_section(guide: dict) -> str:
    """Render optional YAML-backed videos: Academy lesson main, reference second."""
    parts = []
    main = _video_embed_section(guide, guide.get("tutorial_video") or {}, "watch-tutorial", "Watch the tutorial")
    if main:
        parts.append(main)
    ref = guide.get("reference_video") or {}
    if ref:
        ref = dict(ref)
        ref.setdefault("note", "Reference video from our ESP32-ENGINE reference-guides channel (@ESP32-ENGINE) covering the same topic from a different angle. Follow this written guide for the supported board, wiring and code.")
        parts.append(_video_embed_section(guide, ref, "reference-video", "Reference video"))
    return "\n".join(parts)


def _video_embed_section(guide: dict, video: dict, section_id: str, heading: str) -> str:
    if not video:
        return ""
    heading = video.get("label") or heading
    video_id = str(video.get("youtube_id", ""))
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
        raise ValueError(f"Invalid tutorial YouTube ID for {guide.get('slug', 'guide')}")
    title = video.get("title") or f"{guide.get('headline', 'ESP32')} video tutorial"
    note = video.get("note", "")
    note_html = f'<p class="mission-section-lead">{esc(note)}</p>' if note else ""
    thumbnail = guide_thumbnail(guide) if section_id == "watch-tutorial" else {}
    poster_attr = ""
    permissions = "encrypted-media; picture-in-picture; fullscreen"
    if thumbnail:
        # Local srcdoc poster: contact YouTube only after play is activated.
        poster_doc = (
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><style>'
            'html,body{margin:0;height:100%;background:#102b24}'
            'a{position:absolute;inset:0;display:grid;place-items:center;color:white}'
            'img{position:absolute;width:100%;height:100%;object-fit:contain}'
            'span{z-index:1;display:grid;place-items:center;width:64px;height:48px;'
            'background:#102b24;border:2px solid white;border-radius:12px;font:28px Arial}'
            'a:focus-visible{outline:4px solid #8dd6b3;outline-offset:-4px}'
            '</style></head><body>'
            f'<a href="https://www.youtube-nocookie.com/embed/{video_id}?autoplay=1" '
            f'aria-label="Play {esc(title)}">'
            f'<img src="{esc(webp_preferred(thumbnail["image"]))}" alt="Supplied video thumbnail artwork" '
            f'width="{thumbnail["width"]}" height="{thumbnail["height"]}">'
            '<span aria-hidden="true">&#9654;</span></a></body></html>'
        )
        poster_attr = f' srcdoc="{esc(poster_doc)}"'
        permissions = "autoplay; " + permissions
    return f"""<section class="mission-section guide-tutorial-video" id="{section_id}" aria-labelledby="{section_id}-heading">
  <h2 id="{section_id}-heading">{esc(heading)}</h2>
  {note_html}
  <div class="guide-video-frame" style="position:relative;aspect-ratio:16 / 9;width:100%;overflow:hidden;border-radius:var(--radius-lg);background:var(--surface);outline:1px solid var(--border);outline-offset:-1px;">
    <iframe{poster_attr} src="https://www.youtube-nocookie.com/embed/{video_id}" title="{esc(title)}" loading="lazy" allow="{permissions}" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" width="560" height="315" style="position:absolute;inset:0;width:100%;height:100%;border:0;"></iframe>
  </div>
  <p><a href="https://www.youtube.com/watch?v={video_id}" target="_blank" rel="noopener noreferrer" aria-label="Open on YouTube: {esc(title)} (opens in a new tab)">Open on YouTube</a></p>
</section>"""


def render_friendly_intro(guide: dict, *, is_mission: bool) -> str:
    m = guide.get("mission") or {}
    intro = guide.get("intro") or {}

    if is_mission:
        header = mission_card_html(guide)
        story = (m.get("story") or "").strip()
        eli12 = (m.get("eli12") or "").strip()
        safety_html = ""
    else:
        header = reference_intro_card(guide)
        story = (intro.get("story") or guide.get("lead") or "").strip()
        eli12 = (intro.get("eli12") or "").strip()
        safety = intro.get("safety", [])
        if not safety:
            safety = [
                {"text": "Work at a clear desk with good lighting."},
                {"text": "Children should have an adult nearby when plugging in USB cables."},
                {"text": "Disconnect power before changing wiring."},
            ]
        safety_html = safety_block(safety)

    story_html = ""
    if story:
        story_html = f"""<section class="mission-section guide-intro-story" id="story" aria-labelledby="story-heading">
  {section_heading("story", "📖", "The Story")}
  <div class="mission-story">{_rich_content(story)}</div>
</section>"""

    eli12_html = ""
    if eli12:
        eli12_html = f"""<section class="mission-section" id="eli12" aria-labelledby="eli12-heading">
  <div class="eli12-box mission-eli12">
    {section_heading("eli12", "🧒", "Explain Like I'm 12")}
    <div class="eli12-content">{_rich_content(eli12)}</div>
  </div>
</section>"""

    return f"""<div class="guide-friendly-intro">
{header}
{story_html}
{eli12_html}
{safety_html}
</div>"""


def _output_preview(text: str) -> str:
    if not text.strip():
        return ""
    blocks = [b.strip() for b in text.split("\n\n") if b.strip()]
    return blocks[0] if blocks else ""


def code_section(code: dict, output: str, *, show_output_preview: bool = True) -> str:
    if not code.get("content"):
        return ""
    notes = (code.get("notes") or code.get("explain") or "").strip()
    notes_html = ""
    if notes:
        notes_html = f'<div class="mission-code-notes">{_rich_content(notes)}</div>'
    preview = _output_preview(output) if show_output_preview else ""
    preview_html = ""
    if preview:
        preview_html = f"""<aside class="mission-code-preview" aria-label="Expected result preview">
  <h3 class="mission-code-preview-title"><span class="mission-code-preview-icon" aria-hidden="true">✨</span> What you'll see</h3>
  <div class="mission-code-preview-body">{_rich_content(preview)}</div>
</aside>"""
    preview_slot = f"\n    {preview_html}" if show_output_preview else ""
    return f"""<section class="mission-section" id="code" aria-labelledby="code-heading">
  {section_heading("code", "⌨️", "Arduino Code")}
  <p class="mission-section-lead">Copy this into Arduino IDE, then click Upload.</p>
  <div class="mission-code-layout">
    <div class="mission-code-main">{code_panel(code)}</div>{preview_slot}
  </div>
  {notes_html}
</section>"""


def challenge_section(challenge: str, items: list) -> str:
    if items:
        rows = []
        for item in items:
            icon = item.get("icon", "🎯") if isinstance(item, dict) else "🎯"
            text = item.get("text", item) if isinstance(item, dict) else str(item)
            rows.append(
                f'<li class="mission-challenge-item">'
                f'<span class="mission-challenge-icon" aria-hidden="true">{esc(icon)}</span>'
                f'<span class="mission-challenge-text">{esc(text)}</span></li>'
            )
        body = f'<ul class="mission-challenge-list">{"".join(rows)}</ul>'
    elif challenge.strip():
        body = f'<div class="mission-challenge-box">{_rich_content(challenge)}</div>'
    else:
        return ""
    return f"""<section class="mission-section mission-challenge" id="challenge" aria-labelledby="challenge-heading">
  {section_heading("challenge", "🎯", "Mini Challenge")}
  <p class="mission-section-lead">No wrong answers — experiment and have fun!</p>
  {body}
</section>"""


def common_problems_section(items: list) -> str:
    if not items:
        return ""
    rows = []
    for item in items:
        if isinstance(item, str):
            rows.append(f"<li>{esc(item)}</li>")
            continue
        title = item.get("problem") or item.get("title", "")
        cause = item.get("cause", "")
        fix = item.get("fix", "")
        cause_html = f"<p><strong>Likely cause:</strong> {esc(cause)}</p>" if cause else ""
        fix_html = f"<p><strong>Fix:</strong> {esc(fix)}</p>" if fix else ""
        rows.append(f"<li><h3>{esc(title)}</h3>{cause_html}{fix_html}</li>")
    return f"""<section class="mission-section" id="troubleshooting" aria-labelledby="troubleshooting-heading">
  {section_heading("troubleshooting", "!", "Common Problems")}
  <p class="mission-section-lead">Most ESP32 problems are wiring, power, library, or timing issues. Check these first.</p>
  <ul class="mission-bullets">{"".join(rows)}</ul>
</section>"""


def mission_faq_section(items: list) -> str:
    if not items:
        return ""
    rows = []
    for item in items:
        q = item.get("question") or item.get("q", "")
        a = item.get("answer") or item.get("a", "")
        rows.append(f"<li><h3>{esc(q)}</h3><p>{esc(a)}</p></li>")
    return f"""<section class="mission-section" id="faqs" aria-labelledby="faqs-heading">
  {section_heading("faqs", "?", "FAQs")}
  <ul class="mission-bullets">{"".join(rows)}</ul>
</section>"""


def render_mission_guide(guide: dict) -> str:
    m = guide.get("mission") or {}
    academy = guide.get("academy") or {}
    intro_html = render_friendly_intro(guide, is_mission=True)

    goal_html = mission_goal_section(guide)
    estimated_time_html = mission_value_section(
        "estimated-time",
        "Time",
        "Estimated Time",
        academy.get("estimated_time") or guide.get("reading_time", ""),
    )
    difficulty_html = mission_value_section(
        "difficulty",
        "Level",
        "Difficulty",
        academy.get("difficulty") or guide.get("proficiency_level", ""),
    )
    prerequisites_html = mission_prerequisites_section(guide)
    skills_html = mission_skills_section(guide)
    components_required_html = mission_components_required_section(guide)

    concept = m.get("concept") or {}
    concept_body = (concept.get("body") or "").strip()
    concept_image = (concept.get("image") or "").strip()
    concept_html = ""
    if concept_image:
        concept_title = (concept.get("title") or "Concept").strip()
        concept_html = f"""<section class="mission-section" id="concept" aria-labelledby="concept-heading">
  {section_heading("concept", "Concept", concept_title)}
  {illustration_block(concept.get("illustration_alt", concept_title), concept_title, "Concept", concept_image)}
  <div class="mission-prose">{_rich_content(concept_body)}</div>
</section>"""
    # Older layouts repeat the concept/intro by default. A page can opt out
    # without suppressing a separately authored engineering explanation.
    repeat_explanations = m.get("repeat_explanations", True)
    engineering_text = m.get("engineering_explanation", "") or (concept_body if repeat_explanations else "")
    engineering_html = mission_prose_section("engineering", "Engineering", "Engineering Explanation", engineering_text)
    analogy_html = mission_prose_section("analogy", "Real World", "Real-World Analogy", m.get("real_life_analogy", "") or (m.get("eli12", "") if repeat_explanations else ""))
    engineer_tip_html = mission_prose_section("engineer-tip", "Tip", "Engineer Tip", m.get("engineer_tip", ""))
    floating_recap_html = mission_prose_section("floating-recap", "Recap", "Floating Pin Recap", m.get("floating_pin_recap", ""))
    internal_resistor_html = mission_prose_section("internal-resistor", "Internal", "ESP32 Internal Pull-up and Pull-down Resistors", m.get("internal_resistor_explanation", ""))
    external_resistor_html = mission_prose_section("external-resistor", "External", "External Pull-Up and Pull-Down Resistors", m.get("external_resistor_explanation", ""))
    resistor_value_html = mission_prose_section("resistor-value", "Value", "What Value Pull-up Resistor Should I Use with ESP32?", m.get("resistor_value_explanation", ""))
    if resistor_value_html:
        resistor_value_html = "\n" + resistor_value_html
    input_mode_html = input_mode_table_section(m.get("input_mode_comparison", []))
    if input_mode_html:
        input_mode_html = "\n" + input_mode_html
    comparison_html = comparison_table_section(m.get("comparison_table", []))

    wiring = m.get("wiring") or {}
    wiring_steps = wiring.get("steps", [])
    wiring_html = ""
    if wiring_steps or wiring.get("illustration_alt"):
        full_size_link = (f'\n  <p><a href="{esc(wiring.get("image", ""))}">Open wiring diagram full size</a></p>'
                          if wiring.get("open_full_size") and wiring.get("image") else "")
        wiring_html = f"""<section class="mission-section" id="wiring" aria-labelledby="wiring-heading">
  {section_heading("wiring", "Wiring", "Wiring Diagram")}
  <p class="mission-section-lead">Follow these steps in order. Unplug USB before you change any wires.</p>
  {illustration_block(wiring.get("illustration_alt", "Wiring diagram"), "Wiring Diagram", "Wiring", wiring.get("image", ""))}{full_size_link}
  {wiring_steps_html(wiring_steps)}
</section>"""
    gpio_html = gpio_table_section(m.get("gpio_table", []))

    code = m.get("code") or {}
    output = m.get("expected_output", "").strip()
    code_html = code_section(code, output, show_output_preview=m.get("show_output_preview", True))
    code_explanation_items = m.get("code_explanation", [])
    if not code_explanation_items and code.get("notes"):
        code_explanation_items = [{"text": line[2:].strip()} for line in code.get("notes", "").splitlines() if line.strip().startswith("- ")]
    code_explanation_html = mission_list_section("code-explanation", "Code", "Line-by-line Explanation", code_explanation_items)

    output_html = ""
    if output:
        output_html = f"""<section class="mission-section mission-output" id="output" aria-labelledby="output-heading">
  {section_heading("output", "Output", "Expected Behaviour")}
  <div class="mission-output-body">{_rich_content(output)}</div>
</section>"""
    experiment_html = mission_prose_section("experiment", "Experiment", "Experiment: Leave the Input Floating", m.get("experiment", ""))

    problems = m.get("common_problems", [])
    common_mistakes_html = common_mistakes_section(m.get("common_mistakes", []) or problems) if m.get("show_common_mistakes", True) else ""
    troubleshooting_html = troubleshooting_section(m.get("troubleshooting", []) or problems)
    challenge_html = challenge_section(
        m.get("challenge", "").strip(),
        m.get("challenge_items", []),
    )
    remember_html = remember_forever_section(m.get("remember_forever", ""))
    faq_html = mission_faq_section(guide.get("faqs", []))
    related_components_html = related_components_section(guide)
    related_projects_html = related_projects_section(guide)
    related_guides_html = related_guides_section(guide)
    previous_html = mission_nav_section("previous-mission", "Previous", "Previous Mission", academy.get("previous_mission"), "Start here.")
    next_item = academy.get("next_mission")
    if not next_item and m.get("next_missions"):
        next_item = m.get("next_missions", [])[0]
    next_html = mission_nav_section("next-mission", "Next", "Next Mission", next_item, "Continue with projects and advanced topics.")
    if not academy.get("show_next_mission", True):
        next_html = ""
    continue_html = continue_learning_section(guide)

    # Opt-in section selection leaves existing mission layouts unchanged.
    if guide.get("section_order"):
        sections = {
            "setup": setup_section(guide.get("setup", {})),
            "prerequisites": prerequisites_html,
            "parts": components_required_html,
            "concept": concept_html,
            "internal-resistor": internal_resistor_html,
            "external-resistor": external_resistor_html,
            "resistor-value": resistor_value_html,
            "input-comparison": comparison_section(m.get("comparison_table", [])),
            "interactive-pull-demo": pull_resistor_demo(m.get("interactive_pull_demo", False)),
            "wiring": wiring_html,
            "gpio": gpio_html,
            "code": examples_section(m.get("examples", [])) if m.get("examples") else code_html,
            "output": output_html,
            "experiment": experiment_html,
            "troubleshooting": troubleshooting_html,
            "engineer-tip": engineer_tip_html,
            "quiz": quiz_block(m.get("quiz", [])),
            "challenge": challenge_html,
            "faqs": faq_html,
            "next-mission": next_html,
            "continue-learning": continue_html,
            "sources": sources_section(guide.get("sources", [])),
            "related-guides": related_guides_html,
        }
        order = guide["section_order"]
        if len(order) != len(set(order)) or any(key not in sections for key in order):
            raise ValueError("Invalid or duplicate mission section_order")
        body = "\n".join(sections[key] for key in order if sections[key])
        # Videos remain immediately after the introduction and before wiring/code.
        body = intro_html + "\n" + tutorial_video_section(guide) + "\n" + body
        body = prepare_article(body)
        return '<article class="mission-journey article-concise">' + jump_links(body) + body + '</article>'

    return f"""<article class="mission-journey">
{intro_html}
{tutorial_video_section(guide)}
{goal_html}
{estimated_time_html}
{difficulty_html}
{prerequisites_html}
{skills_html}
{components_required_html}
{concept_html}
{engineering_html}
{analogy_html}
{floating_recap_html}
{internal_resistor_html}
{external_resistor_html}{resistor_value_html}{input_mode_html}
{comparison_html}
{wiring_html}
{gpio_html}
{code_html}
{code_explanation_html}
{output_html}
{experiment_html}
{common_mistakes_html}
{troubleshooting_html}
{engineer_tip_html}
{remember_html}
{challenge_html}
{faq_html}
{related_components_html}
{related_projects_html}
{related_guides_html}
{previous_html}
{next_html}
{continue_html}
</article>"""

def mission_index_card(guide: dict) -> str:
    slug = guide["slug"]
    href = site_href(f"guides/{slug}.html")
    headline = guide.get("headline") or guide.get("title", "").split("|")[0].strip()
    desc = guide.get("lead") or guide.get("meta_description", "")
    if len(desc) > 120:
        desc = desc[:117].rstrip() + "…"
    m = guide.get("mission") or {}
    icon = m.get("icon", "🚀")
    srcset = guide_image_srcset(slug, (480, 640))
    image = guide_image_variant_path(slug, 640) if srcset else guide_image_path(slug)
    srcset_attr = f' srcset="{esc(srcset)}" sizes="(max-width: 680px) 100vw, 33vw"' if srcset else ""
    width = "640" if srcset else "1024"
    height = "360" if srcset else "576"
    alt = guide_image_alt(guide)
    thumbnail = guide_thumbnail(guide)
    if thumbnail:
        image = thumbnail["image"]
        width, height = thumbnail["width"], thumbnail["height"]
        srcset_attr = ""
        alt = f"{headline} — supplied thumbnail artwork"

    return f"""<a class="mission-index-card" href="{esc(href)}">
  <span class="card-media card-media--has-image"><img class="card-media-img" src="{esc(webp_preferred(image))}"{srcset_attr} alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async" style="object-fit:contain;"></span>
  <span class="mission-index-icon" aria-hidden="true">{esc(icon)}</span>
  {mission_meta_badges_html(guide)}
  <h3>{esc(headline)}</h3>
  <p>{esc(desc)}</p>
  <span class="btn btn-card">Start Mission<span aria-hidden="true">→</span></span>
</a>"""


def _paragraphs(text: str) -> str:
    if not text:
        return ""
    parts = [p.strip() for p in text.split("\n\n") if p.strip()]
    return "".join(f"<p>{esc(p)}</p>" for p in parts)


def _rich_content(text: str) -> str:
    if not text:
        return ""
    blocks = [b.strip() for b in text.split("\n\n") if b.strip()]
    html_parts = []
    for block in blocks:
        lines = [ln.strip() for ln in block.split("\n") if ln.strip()]
        if lines and all(ln.startswith("- ") for ln in lines):
            items = "".join(f"<li>{esc(ln[2:])}</li>" for ln in lines)
            html_parts.append(f'<ul class="mission-bullets">{items}</ul>')
        else:
            html_parts.append(f"<p>{esc(block)}</p>")
    return "".join(html_parts)
