"""
Builds the website from content.py into the _site/ folder.

Run it yourself to preview:
    python build.py
    then open _site/index.html in a browser.

Uses only the Python standard library, nothing to install.
"""

import html
import re
import shutil
from pathlib import Path

import content as c

ROOT = Path(__file__).parent
OUT = ROOT / "_site"


def text(s):
    """Escape text for HTML and turn **bold** into <b>bold</b>."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s))


def link(label, url, cls=""):
    external = url.startswith("http")
    extra = ' target="_blank" rel="noopener"' if external else ""
    return f'<a class="{cls}" href="{html.escape(url)}"{extra}>{html.escape(label)}</a>'


def project_card(p):
    tag = "data" if p["category"] == "Data" else "ml"
    points = "".join(f"<li>{text(x)}</li>" for x in p["points"])
    tools = "".join(f"<span>{html.escape(t)}</span>" for t in p["tools"])
    links = " ".join(link(k, v, "btn small") for k, v in p["links"].items())
    image = ""
    if p.get("image"):
        image = f'<img src="{p["image"]}" alt="{html.escape(p["title"])}" loading="lazy">'
    return f"""
    <article class="card">
      <span class="tag {tag}">{html.escape(p["category"])}</span>
      <h3>{html.escape(p["title"])}</h3>
      <p>{text(p["summary"])}</p>
      <ul>{points}</ul>
      {image}
      <div class="tools">{tools}</div>
      {f'<div class="links">{links}</div>' if links else ""}
    </article>"""


def build():
    links = " ".join(link(k, v, "btn") for k, v in c.LINKS.items())
    resumes = " ".join(link(k, v, "btn primary") for k, v in c.RESUMES.items())
    about = "".join(f"<p>{text(p)}</p>" for p in c.ABOUT)
    projects = "".join(project_card(p) for p in c.PROJECTS)
    experience = "".join(
        f"""<div class="row"><div><b>{html.escape(e["role"])}</b>, {html.escape(e["org"])}
        <p>{text(e["text"])}</p></div><span class="dates">{html.escape(e["dates"])}</span></div>"""
        for e in c.EXPERIENCE
    )
    education = "".join(f"<li>{text(e)}</li>" for e in c.EDUCATION)
    skills = "".join(
        f'<div><h4>{html.escape(group)}</h4><div class="tools">'
        + "".join(f"<span>{html.escape(s)}</span>" for s in items)
        + "</div></div>"
        for group, items in c.SKILLS.items()
    )

    page = (ROOT / "template.html").read_text(encoding="utf-8")
    for key, value in {
        "NAME": html.escape(c.NAME),
        "TAGLINE": html.escape(c.TAGLINE),
        "LINKS": links,
        "RESUMES": resumes,
        "ABOUT": about,
        "PROJECTS": projects,
        "EXPERIENCE": experience,
        "EDUCATION": education,
        "SKILLS": skills,
    }.items():
        page = page.replace("{{" + key + "}}", value)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(page, encoding="utf-8")
    shutil.copy(ROOT / "style.css", OUT / "style.css")
    shutil.copytree(ROOT / "assets", OUT / "assets")
    print(f"Built {OUT / 'index.html'}")


if __name__ == "__main__":
    build()
