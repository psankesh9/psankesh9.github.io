"""Refresh the portfolio's project pages from each project's own showcase page.

Run: python C:/Users/extra/Desktop/resumeWebsite/_build/build.py
make_site.py writes the hub and case studies; this only re-copies the demo subpages:
  voicescore/     <- VoiceScore/showcase/site/index.html + pp-ch1.mp3
  litmt/          <- litMT/showcase/index.html
  who-said-that/  <- DSC266/site/index.html + data.json (only once that project leaves HOLD in make_site.py)
Each subpage gets a thin "all projects" link back to the hub.
"""
import pathlib
import re
import shutil

from make_site import HOLD

DESK = pathlib.Path("C:/Users/extra/Desktop")
SITE = pathlib.Path(__file__).resolve().parent.parent  # the repo root is the site
BACK = ('<a href="../index.html" style="display:block;padding:10px max(4vw,16px);background:#04140d;color:#fff;'
        'font:600 14px/1.4 system-ui,sans-serif;text-decoration:none">&larr; Pratheek Sankeshi: all projects</a>')


def add_back(html: str) -> str:
    html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + BACK, html, count=1)
    assert n == 1, "no <body> tag"
    return html


def write(rel: str, html: str) -> None:
    out = SITE / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(add_back(html), encoding="utf-8", newline="\n")


def strip_paper(h: str) -> str:
    def rep(old: str, new: str) -> None:
        nonlocal h
        assert h.count(old) == 1, f"DSC266 page changed; update build.py: {old[:50]}"
        h = h.replace(old, new)

    rep('<a href="#results">Results</a><a href="#paper">Paper</a>\n<a class="btn" href="#paper">Read the paper</a>',
        '<a href="#results">Results</a>')
    rep('<span id="pstatus">Preprint, under review</span> · <span id="pdate"></span>', "research paper in preparation")
    h, n = re.subn(r'<section id="paper" class="band">.*?</section>\n', "", h, flags=re.S)
    assert n == 1, "paper section not found"
    rep('<br>Paper version <span id="fver"></span>', "")
    rep("fetch('paper.json').then(r=>r.json()).then(P=>{paperMeta(P);openPdf(P.bytes)}).catch(()=>openPdf(0));\n", "")
    rep("charts the results, and embeds the latest PDF of the paper.", "and charts the results.")
    return h


def strip_paper_card(h: str) -> str:
    """Hide the VoiceScore page's "Related research" card while that project is held."""
    h, n = re.subn(r'\s*<div class="paper">\s*<div>.*?</div>\s*<p>.*?</p>\s*</div>', "", h, count=1, flags=re.S)
    assert n == 1, "VoiceScore paper card not found; update build.py"
    return h


def main() -> None:
    vs = (DESK / "VoiceScore/showcase/site/index.html").read_text(encoding="utf-8")
    vs = re.sub(r"Paper written for [^<.]*\.", "Preprint, under review.", vs)  # never name the venue while under review
    write("voicescore/index.html", strip_paper_card(vs) if "who-said-that" in HOLD else vs)
    shutil.copy2(DESK / "VoiceScore/showcase/site/pp-ch1.mp3", SITE / "voicescore/pp-ch1.mp3")
    write("litmt/index.html", (DESK / "litMT/showcase/index.html").read_text(encoding="utf-8"))
    if "who-said-that" in HOLD:
        shutil.rmtree(SITE / "who-said-that", ignore_errors=True)  # generated copy; rebuilt when released
    else:
        write("who-said-that/index.html", (DESK / "DSC266/site/index.html").read_text(encoding="utf-8"))
        for f in ("data.json", "paper.json", "paper.pdf"):  # the page embeds the paper from paper.json + paper.pdf
            shutil.copy2(DESK / "DSC266/site" / f, SITE / "who-said-that" / f)
    print("rebuilt:", ", ".join(sorted(str(p.relative_to(SITE)) for d in ("voicescore", "litmt", "who-said-that") if (SITE / d).exists() for p in (SITE / d).rglob("*") if p.is_file())))


if __name__ == "__main__":
    main()
