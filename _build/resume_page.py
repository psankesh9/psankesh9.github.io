"""Write resume.html from the LaTeX resume, so the site's resume always matches the PDF source.

Run: python _build/resume_page.py   (make_site.py runs it too)
Reads RESUME_TEX (the user's working resume; it stays outside this public repo because it holds a phone number).
The phone number is left off the web page. If a PDF named PDF_NAME is in the repo root, the page links to it.
"""
import html
import pathlib
import re

RESUME_TEX = pathlib.Path("C:/Users/extra/Downloads/pratheek_sankeshi_resume_deployed.tex")
ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_NAME = "Pratheek_Sankeshi_Resume.pdf"
PHONE = re.compile(r"\(?\d{3}\)?[\s.-]*\d{3}[\s.-]*\d{4}")
# A paper in anonymous review is shown as "under review" with no venue, as on the rest of the site.
VENUE = re.compile(r"(under review at|submitted to) (?:\\textbf\{[^}]*\}|[A-Z][\w-]*(?: \d{4})?)(?: \([^)]*\))?")


def group(s, i):
    """Return (content, end) of the brace group that starts at or after s[i]."""
    while s[i] != "{":
        i += 1
    depth, j = 0, i
    while True:
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1


def groups(s, i, n):
    out = []
    for _ in range(n):
        g, i = group(s, i)
        out.append(g)
    return out, i


def inline(t):
    """LaTeX fragment -> HTML (only what the resume template uses)."""
    def cmd(name, fn):
        nonlocal t
        while True:
            k = t.find("\\" + name + "{")
            if k < 0:
                return
            n = 2 if name == "blacklink" else 1
            args, end = groups(t, k + len(name) + 1, n)
            t = t[:k] + fn(*args) + t[end:]
    for name, fn in [("blacklink", lambda u, x: f"\x01a href=\"{u}\"\x02{x}\x01/a\x02"),
                     ("textbf", lambda x: f"\x01b\x02{x}\x01/b\x02"), ("textit", lambda x: f"\x01i\x02{x}\x01/i\x02"),
                     ("underline", lambda x: x), ("textcolor", lambda x: x), ("small", lambda x: x)]:
        cmd(name, fn)
    for a, b in [("$\\rightarrow$", "→"), ("$\\times$", "×"), ("$\\kappa$", "κ"), ("$\\sim$", "∼"), ("\\%", "%"),
                 ("\\&", "&"), ("\\$", "$"), ("{+}", "+"), ("{,}", ","), ("\\,", "\u2009"), ("\\ ", " "), ("~", "\u00a0"),
                 ("---", "—"), ("--", "–"), ("\\\\", ""), ("$", "")]:
        t = t.replace(a, b)
    t = re.sub(r"\\[a-zA-Z]+\s*", "", t).replace("{", "").replace("}", "")
    t = html.escape(" ".join(t.split()), quote=False)
    return t.replace("\x01", "<").replace("\x02", ">")


def parse(tex):
    body = tex[tex.index("\\begin{document}"):tex.index("\\end{document}")]
    center = body[body.index("\\begin{center}"):body.index("\\end{center}")]
    contact = center.split("\\\\", 1)[1]
    items = [inline(x) for x in contact.split("$|$")]
    items = [x for x in items if x and not PHONE.fullmatch(x.strip())]
    sections = []
    parts = re.split(r"\\section\{([^}]*)\}", body)
    for title, chunk in zip(parts[1::2], parts[2::2]):
        sec = {"title": title, "skills": [], "entries": []}
        for m in re.finditer(r"\\textbf\{([^}]*):\}(.*?)(?:\\\\|$)", chunk, flags=re.M):
            if "\\resumeSubheading" not in chunk:
                sec["skills"].append((inline(m.group(1)), inline(m.group(2))))
        i = 0
        while True:
            k = chunk.find("\\resumeSubheading", i)
            if k < 0:
                break
            (org, loc, role, dates), i = groups(chunk, k + len("\\resumeSubheading"), 4)
            nxt = chunk.find("\\resumeSubheading", i)
            seg = chunk[i:nxt if nxt >= 0 else len(chunk)]
            bullets, j = [], 0
            while True:
                b = seg.find("\\resumeItem{", j)
                if b < 0:
                    break
                g, j = group(seg, b + len("\\resumeItem"))
                bullets.append(inline(g))
            sec["entries"].append(dict(org=inline(org), loc=inline(loc), role=inline(role), dates=inline(dates), bullets=bullets))
        if not sec["skills"] and not sec["entries"]:
            # Plain lines: "\textbf{Title} note \hfill \textit{dates}", and lines without \hfill that continue the note.
            for line in re.split(r"\\\\\s*\n", chunk.replace("\\small", "")):
                line = line.strip()
                if "\\hfill" in line and line.startswith("\\textbf"):
                    left, right = line.split("\\hfill", 1)
                    title, end = group(left, 0)
                    sec["entries"].append(dict(org=inline(title), loc="", role=inline(left[end:]), dates=inline(right), bullets=[]))
                elif line and sec["entries"]:
                    e = sec["entries"][-1]
                    e["role"] = (e["role"] + " " + inline(line)).strip()
        sections.append(sec)
    return items, sections


def render(items, sections, head, rail, foot, E):
    pdf = (ROOT / PDF_NAME).exists()
    out = [head("Resume · Pratheek Sankeshi", "Resume of Pratheek Sankeshi, ML and software engineer.",
                "A resume page from a personal portfolio: contact links, education, skills, professional experience "
                "and projects, each role with dated bullet points, plus a PDF download.", ""),
           rail("", False, active="resume"), '<main class="main" id="main">',
           '<section class="hero hero--case" id="top"><div class="shell">',
           '<a class="back" href="index.html">← Home</a><p class="label">Resume</p><h1>Pratheek Sankeshi</h1>',
           f'<p class="lede resume__contact">{" · ".join(items)}</p>',
           '<div class="ctas">' + (f'<a class="btn btn--solid" href="{PDF_NAME}">Download PDF</a>' if pdf else "")
           + '<a class="btn" href="index.html#work">See the projects</a></div></div></section>',
           '<section class="section section--tight"><div class="shell"><div class="resume">']
    for sec in sections:
        out.append(f'<h2 class="resume__h">{E(sec["title"])}</h2>')
        if sec["skills"]:
            out.append('<div class="spec">' + "".join(f'<div class="spec__row"><span class="label">{k}</span><span>{v}</span></div>'
                                                     for k, v in sec["skills"]) + "</div>")
        for e in sec["entries"]:
            lis = "".join(f"<li>{b}</li>" for b in e["bullets"])
            out.append(f'<div class="rentry"><div class="rentry__top"><h3>{e["org"]}</h3><span class="muted">{e["loc"]}</span></div>'
                       f'<div class="rentry__sub"><span>{e["role"]}</span><span class="label">{e["dates"]}</span></div>'
                       + (f'<ul class="built">{lis}</ul>' if lis else "") + "</div>")
    out.append("</div></div></section>")
    out.append(foot(""))
    return "\n".join(out)


def build(head, rail, foot, E):
    if not RESUME_TEX.exists():
        print("resume_page: no", RESUME_TEX, "- kept the existing resume.html")
        return
    tex = VENUE.sub(lambda m: m.group(1).rsplit(" ", 1)[0], RESUME_TEX.read_text(encoding="utf-8"))
    try:  # titles of papers in anonymous review are replaced on the web page (list kept outside the public repo)
        from private_projects import HELD_TITLES
    except ImportError:
        HELD_TITLES = []
    for title, public in HELD_TITLES:
        tex = tex.replace(title, public)
    items, sections = parse(tex)
    (ROOT / "resume.html").write_text(render(items, sections, head, rail, foot, E), encoding="utf-8", newline="\n")
    n = sum(len(e["bullets"]) for s in sections for e in s["entries"])
    print(f"resume_page: wrote resume.html ({len(sections)} sections, {n} bullets, PDF link: {(ROOT / PDF_NAME).exists()})")


if __name__ == "__main__":
    import make_site
    build(make_site.head, make_site.rail, make_site.foot, make_site.E)
