"""Generate the portfolio: index.html, projects/*.html, assets/site.css + site.js at the repo root.

Run: python C:/Users/extra/Desktop/resumeWebsite/_build/make_site.py   (then build.py refreshes the demo subpages)
Format modelled on a personal site the user liked (side rail, statement hero, case-study pages), minus its
mini-games and chatbot. Every number comes from C:/Users/extra/resume/RESUME.md bullet banks or the project's
own showcase page; don't add one without a source.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent  # the repo root is the site
E = html.escape

NAME = "Pratheek Sankeshi"
EMAIL = "psankesh9@berkeley.edu"
GITHUB = "https://github.com/psankesh9"
LINKEDIN = "https://linkedin.com/in/pratheek-sankeshi"

# ---------------------------------------------------------------- card art (inline SVG, illustrations only)
def art_av():
    cells = []
    for r in range(6):
        for c in range(10):
            k = max(0.0, 1 - ((c - 7) ** 2 + (r - 1.5) ** 2) ** 0.5 / 7)
            cells.append(f'<rect x="{6 + c * 19:.0f}" y="{6 + r * 18:.0f}" width="16" height="15" rx="1.5" '
                         f'fill="var(--acc)" fill-opacity="{0.06 + k * 0.8:.2f}"/>')
    return "".join(cells)


def art_vs():
    lanes = [("var(--ink2)", [(6, 40), (72, 30), (134, 60)]), ("var(--acc)", [(48, 20), (106, 24)]),
             ("var(--acc2)", [(30, 14), (178, 16)])]
    out = []
    for i, (col, blocks) in enumerate(lanes):
        y = 16 + i * 32
        out.append(f'<rect x="0" y="{y}" width="200" height="24" fill="var(--ink)" fill-opacity=".05"/>')
        out += [f'<rect x="{x}" y="{y + 3}" width="{w}" height="18" rx="2" fill="{col}"/>' for x, w in blocks]
    out.append('<line x1="98" y1="8" x2="98" y2="116" stroke="var(--hot)" stroke-width="1.5"/>')
    return "".join(out)


def art_who():
    out = ['<text x="16" y="74" font-size="70" font-family="Instrument Serif,serif" fill="var(--acc)">\u201c</text>']
    for name, y, on in (("Elizabeth", 30, 1), ("Darcy", 62, 0), ("Jane", 94, 0)):
        out.append(f'<line x1="60" y1="60" x2="110" y2="{y}" stroke="var(--ink)" stroke-opacity="{1 if on else .25}" '
                   f'stroke-width="{2.2 if on else 1.2}"/>')
        out.append(f'<rect x="110" y="{y - 11}" width="80" height="22" rx="3" fill="{"var(--acc)" if on else "none"}" '
                   f'stroke="var(--ink)" stroke-opacity="{0 if on else .3}"/>')
        out.append(f'<text x="150" y="{y + 4}" text-anchor="middle" font-size="11" font-family="Geist Mono,monospace" '
                   f'fill="{"var(--bg)" if on else "var(--ink2)"}">{name}</text>')
    return "".join(out)


def art_lit():
    out = []
    left = [(14, 4), (32, 3), (48, 5), (70, 3), (88, 4)]
    right = [(16, 4), (36, 4), (56, 3), (72, 4), (92, 3)]
    for (y, n), (y2, _) in zip(left, right):
        out += [f'<rect x="12" y="{y + j * 3.6:.1f}" width="{60 - (j % 2) * 12}" height="2" fill="var(--ink2)"/>' for j in range(n)]
        out.append(f'<path d="M76 {y + 3} C100 {y + 3},100 {y2 + 3},124 {y2 + 3}" fill="none" stroke="var(--acc)" stroke-width="1.4"/>')
    for y, n in right:
        out += [f'<rect x="128" y="{y + j * 3.6:.1f}" width="{60 - (j % 2) * 10}" height="2" fill="var(--ink2)"/>' for j in range(n)]
    return "".join(out)


def art_ars():
    out = []
    for i, w in enumerate((120, 90, 140)):
        y = 14 + i * 28
        out.append(f'<rect x="20" y="{y}" width="160" height="18" rx="2" fill="none" stroke="var(--ink)" stroke-opacity=".3"/>')
        out.append(f'<rect x="26" y="{y + 7}" width="{w - 10}" height="4" rx="1" fill="var(--ink2)"/>')
    out.append('<rect x="20" y="98" width="70" height="20" rx="2" fill="none" stroke="var(--hot)" stroke-dasharray="3 3"/>')
    out.append('<text x="55" y="112" text-anchor="middle" font-size="10" font-family="Geist Mono,monospace" fill="var(--hot)">you</text>')
    out.append('<path d="M150 100 l8 8 l16 -16" fill="none" stroke="var(--acc)" stroke-width="3"/>')
    return "".join(out)


# ---------------------------------------------------------------- content
PROJECTS = [
    dict(
        slug="av-validation-gap", title="AV Validation Gap", year="2026", kind="Capstone, team of three",
        art=art_av,
        card="A crash-risk map of where California let driverless cars carry the public before there was a safety record, with LLM-read crash reports and a trip planner.",
        metric=("68%", "of Waymo's 2025–26 collisions in the 10% of road the model ranked riskiest"),
        sub="A census-tract crash-risk map for San Francisco and Los Angeles, built for UC Berkeley's MIDS capstone.",
        tags=["Negative-binomial GLM", "Local LLMs", "Monte Carlo", "DVC"],
        ctas=[("Open the live map", "https://av-validation-gap-site.vercel.app", True)],
        glance=[("Role", "ML engineer on a team of three"),
                ("Team", "Malachi Nguyen, Pratheek Sankeshi, Nithya Srinivasan"),
                ("Timeline", "Sep 2026 – Dec 2026"),
                ("Coverage", "San Francisco and Los Angeles; statewide build of 9,129 census tracts"),
                ("Stack", "Python, statsmodels, Qwen3.5-9B, Gemma 4 12B, DVC, GitHub Actions")],
        metrics=[("68%", "of Waymo's 2025–26 collisions fell in the riskiest 10% of road km (held out by region; 90% range 64–73%)"),
                 ("AUC 0.86", "ranking a quarter the model never saw: trained through June, scored on the next filing (0.82 on tracts with no crash history)"),
                 ("κ 0.93–0.95", "agreement with NHTSA's coded fields when local LLMs read 1,409 crash narratives")],
        problem="Where has California let driverless cars carry the public before there was a public safety record to judge them by? We built a census-tract map of that gap, and of where the next crashes are most likely.",
        built=["A census-tract crash-risk model (negative-binomial GLM), validated by holding out whole regions.",
               "An out-of-time check: trained on data through June, it ranked the following quarter's filing at AUC 0.86.",
               "Benchmarks against GAM, spatial-lag, XGBoost, CatBoost, TabPFN, stacking and FLAML AutoML on 9 held-out region splits; only spatial context beat the GLM beyond its error bar.",
               "Local LLMs (Qwen3.5-9B, Gemma 4 12B) reading 1,409 crash narratives, matching NHTSA's coded fields at κ 0.93–0.95.",
               "A per-mile disengagement-risk estimate from DMV reports, with a simulation-calibrated model and Monte Carlo 90% ranges.",
               "A statewide risk map and trip planner on a 34K-node road graph. A “lower-risk route” badge shows only when the route wins at least 90% of paired Monte Carlo draws and is at most 10% slower.",
               "A reproducible DVC pipeline with 19 data contracts checked in CI."],
        quote="The model earned trust only after it ranked a quarter it had never seen.",
        outcome="Presented as the team's final MIDS capstone on 8 Dec 2026. The live map and trip planner are public; Malachi Nguyen deployed the site.",
    ),
    dict(
        slug="voicescore", title="VoiceScore", year="Since 2024", kind="Personal product, solo",
        art=art_vs,
        card="Turns novels into multi-voice audiobooks on one 12 GB GPU: the author's exact words, a local LLM deciding who speaks each line, and a flagger for the doubtful ones.",
        metric=("81.5%", "speaker attribution with a local 8B model on 1,112 human-labeled quotes"),
        sub="A local-first pipeline from raw text to a finished multi-voice audiobook, with zero per-chapter API cost.",
        tags=["Qwen3-8B", "Kokoro-82M", "GPU profiling", "MCP"],
        ctas=[("Listen to the demo", "../voicescore/index.html", True),
              ("2025 prototype code", "https://github.com/psankesh9/VoiceScore", False)],
        glance=[("Role", "Solo: design, models and infrastructure"),
                ("Timeline", "Sep 2024 – present"),
                ("Hardware", "One RTX 5070 (12 GB)"),
                ("Models", "Qwen3-8B for attribution; Kokoro-82M, Qwen3-TTS and VoxCPM2 for speech; faster-whisper for checking"),
                ("Tests", "171 automated tests")],
        metrics=[("81.5%", "speaker attribution on 1,112 human-labeled quotes from 28 novels, up from 75.8%"),
                 ("3×", "decode speed (29 → 93 tok/s) after profiling the GPU and moving every LLM layer onto it, at equal accuracy"),
                 ("73.5%", "of wrong speaker labels caught by a learned flagger that sends 30% of lines to human review")],
        problem="An audiobook with a cast has to know who speaks every line. Cloud APIs charge per chapter, and tools that paraphrase the text change the book. The goal: the author's exact words, the right voice on each line, on one consumer GPU.",
        built=["A splitter that cuts the text into verbatim spans, recovering 99.9% of quotes across 28 novels (48,810 quote spans). The text is never rewritten.",
               "A rule engine that answers 27.6% of quotes at 97.8% precision, with a local Qwen3-8B handling the rest (75.8% → 81.5%; silent errors 9.4% → 6.6%).",
               "A learned error flagger (logistic regression, cross-validated by novel) that catches 73.5% of wrong labels while flagging 30% of lines.",
               "GPU profiling (roofline, kernel launches): putting all 37 LLM layers on the GPU tripled decode speed, and Qwen3-TTS turned out launch-bound at about 110k kernel launches per second of audio.",
               "Narration with Kokoro-82M at 100× real time and a 1.0–1.6% word error rate on a Whisper read-back.",
               "A resumable GPU job queue with duty-cycle throttling and VRAM and RAM caps, plus an MCP server so an agent can review flagged lines.",
               "Pre-registered experiments with stop rules; one rejected change cut decode time 40% but lost 5.6 accuracy points."],
        quote="The author's words go in, and the same words come out, each in the right voice.",
        outcome="The demo plays chapter one of Pride and Prejudice (public domain) with a live voice score. The production code is private; the 2025 prototype is public.",
    ),
    dict(
        slug="who-said-that", art=art_who,
        teaser=dict(meta="2026 · Research", title="Speaker attribution in novels",
                    text="A research paper on working out who speaks each line of dialogue in a novel. It is in double-blind "
                         "peer review, so the paper, its results and the demo are offline until the decision."),
    ),
    dict(
        slug="litmt", title="litMT", year="Since 2023", kind="Research, in development", dev=True,
        art=art_lit,
        card="Do LLM translations of Russian classics sound like Constance Garnett because they remember her, or because both translate literally?",
        metric=None,
        sub="A Russian–English literary translation dataset and an ongoing study of translation style.",
        tags=["Multilingual BERT", "Alignment", "Stylometry", "In development"],
        ctas=[("Read the interim study", "../litmt/index.html", True)],
        glance=[("Status", "In development; interim results only"),
                ("Origin", "BergLab, UC San Diego (2023–24), continued in 2026"),
                ("Data", "9 Russian classics, each with 2–4 English translations by 5 translators"),
                ("Methods", "Paragraph alignment (MT pivot + Needleman–Wunsch), translator attribution, stylometry")],
        metrics=[("63.5%", "best of 59 saved runs for 5-way translator attribution on unseen books, against 20% chance"),
                 ("1,812", "Russian–Garnett–Hogarth paragraph triples re-aligned, covering at least 96% of the source"),
                 ("86.3%", "chapter-disjoint stylometry baseline (TF-IDF + LinearSVC) for telling the translators apart")],
        problem="English readers meet Russian novels through translators, and Constance Garnett translated many of the classics. When an LLM translates the same passage, does it echo Garnett from memory, or simply translate as literally as she did?",
        built=["A dataset of 9 Russian classics, each with 2–4 English translations by 5 translators, aligned paragraph by paragraph.",
               "Multilingual BERT fine-tuned for translator attribution on unseen books.",
               "An audit of the 2023–24 pipeline that fixed its evaluation: permuted confusion-matrix labels, a book–translator confound in the holdout, and a string-check bug.",
               "A controlled test of the Garnett echo: name-swapped inputs, prompt variants and bootstrap intervals over 1,609 paragraphs, run on rented cloud GPUs."],
        quote="Before testing a new idea, the old evaluation had to be fixed.",
        outcome="In development. The interim study page shows the current results, and the numbers will change.",
    ),
    dict(
        slug="autoresumesubmit", title="Job-application copilot", year="2026", kind="Tool, in development", dev=True,
        art=art_ars,
        card="Finds fresh postings, ranks the ones where I know someone, fills the application form from one profile, checks what it typed, and stops before Submit.",
        metric=("47 / 47", "planned fields filled and read back on three live forms; nothing submitted"),
        sub="A review-gated pipeline from job alerts to a filled application form.",
        tags=["Python", "Playwright", "SQLite", "No LLM in the loop"],
        ctas=[],
        glance=[("Status", "In development; supervised fills on live forms, every Submit left to a person"),
                ("Stack", "Python 3.14, Playwright, SQLite, Typer"),
                ("Sources", "Job-alert e-mails, the SimplifyJobs new-grad feed, public Greenhouse, Lever and Ashby job boards"),
                ("Tests", "117 offline tests, including three real forms saved as fixtures")],
        metrics=[("47 / 47", "planned fields filled and confirmed by reading the page back, on three live Greenhouse and Ashby forms (15 Dec 2026)"),
                 ("0", "LLM calls in the recurring loop: parsing and matching are rule-based, so it costs nothing to run"),
                 ("34 → 15", "open form questions across 40 queued applications once standard answers were derived from the profile")],
        problem="New-grad postings fill quickly, and every application asks for the same details in a slightly different form. Bots that click Submit break site rules and send careless applications.",
        built=["Readers for job-alert e-mails (no LLM), the SimplifyJobs new-grad feed and public job-board APIs, de-duplicated in SQLite.",
               "Filters for titles and for postings that ask for more than 3 years of experience.",
               "Form fillers for Greenhouse, Lever and Ashby: text fields, dropdowns, radios, checkboxes and resume upload, all from one profile.",
               "An answer bank: each unknown question is asked once, then reused on every later form; standard screening questions are answered from profile facts.",
               "A read-back check after filling: every planned answer is compared with what the page shows, and mismatches are listed for the reviewer.",
               "A local dashboard that ranks the queue, matches postings to referral contacts and drafts the outreach note.",
               "Guardrails: review mode by default, a hard stop on any CAPTCHA, and LinkedIn and Handshake left for a person to open."],
        quote="The tool does the typing; a person decides what gets sent.",
        outcome="In development. The first supervised fills on live forms ran on 15 Dec 2026; the tool stops at the review gate and a person clicks Submit. The code is private.",
    ),
]

PAPERS = [
    ("Dec 2026", "Speaker attribution in novels (title withheld)",
     "First author · Under double-blind peer review",
     "This paper is in double-blind review: the reviewers must not learn who wrote it. Until the decision, "
     "its title, PDF, results and demo are not posted here or anywhere else public.",
     []),
]

# Projects not public yet: shown only as a teaser card. Their full case studies live in the gitignored
# private_projects.py on the author's PC; remove a slug from HOLD to publish it.
HOLD = {"who-said-that"}
try:
    from private_projects import FULL as _FULL
except ImportError:
    _FULL = {}
for _p in PROJECTS:
    _p.update(_FULL.get(_p["slug"], {}))
LIVE = [p for p in PROJECTS if p["slug"] not in HOLD]

EXPERIENCE = [
    ("Jan 2026 – Nov 2026", "Software Engineer, Virtuoso", "Cadence Design Systems",
     "Specified the TPin and MFP checkers with Samsung engineers and built both in SKILL; cut checker runtime 95% (2 min → 5 s). Built agent skills that expose them on Cadence's internal AI agent platform."),
    ("Jun 2025 – Sep 2025", "Software Engineering (ML) Intern", "Cadence Design Systems",
     "Built the first production-ready Virtuoso APR Routing ChatBot, used by 200+ engineers and handling 1,000+ weekly queries; earned the SHINE Creator Award."),
    ("Sep 2024 – May 2025", "Founding ML Infrastructure Engineer", "Alama AI",
     "Built hybrid retrieval (FAISS + BM25 + BERT reranker) that lifted top-1 precision from 68% to 84%; Redis caching and parallel inference cut latency 40%."),
    ("Apr 2023 – May 2024", "Student Researcher", "BergLab, UC San Diego",
     "Built the Russian–English literary translation dataset behind litMT."),
]
EDUCATION = [
    ("University of California, Berkeley", "Master of Science in Data Science", "May 2025 – Dec 2026", "Berkeley, CA"),
    ("University of California, San Diego", "Bachelor of Science in Mathematics and Computer Science", "Sep 2020 – Dec 2024", "San Diego, CA"),
]
TOOLKIT = [
    ("Languages", "Python, C++, SQL, Java, SKILL"),
    ("ML and LLMs", "PyTorch, Transformers, LoRA/QLoRA, Ollama, RAG (BM25, FAISS, ChromaDB), scikit-learn, XGBoost, statsmodels, SHAP"),
    ("Systems", "FastAPI, Docker, Redis, PostgreSQL, AWS, GitHub Actions, DVC, MCP, asyncio, PyTorch profiler, NVML, pytest"),
    ("Speech", "Kokoro-82M, Qwen3-TTS, VoxCPM2, faster-whisper"),
]

# ---------------------------------------------------------------- page chrome
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Instrument+Serif:ital@0;1&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">')


def head(title, desc, search, prefix):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#11141f">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{prefix}assets/site.css">
<script>document.documentElement.classList.add('js');try{{if(!document.documentElement.dataset.theme){{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}}}catch(e){{}}</script>
</head>
<body>
"""


def rail(prefix, home, active=None):
    base = "" if home else f"{prefix}index.html"
    links = [("top", "Home"), ("about", "About"), ("work", "Work"), ("papers", "Papers"), ("experience", "Experience"), ("contact", "Contact")]
    items = "".join(f'<a class="rail__link" href="{base}#{i}" data-sec="{i}"><span class="rail__tick"></span>{t}</a>' for i, t in links)
    items += (f'<a class="rail__link{" is-active" if active == "resume" else ""}" href="{prefix}resume.html" data-sec="resume">'
              '<span class="rail__tick"></span>Resume</a>')
    return f"""<aside class="rail" aria-label="Site">
<a class="wordmark" href="{base}#top"><span class="wordmark__mark">PS</span><span class="wordmark__name">{NAME}</span></a>
<nav class="rail__links">{items}</nav>
<div class="rail__foot"><div class="rail__progress"><i id="prog"></i></div><button class="rail__theme" id="theme" type="button" aria-label="Switch light or dark theme">Light / dark</button></div>
</aside>
<header class="mobilebar"><a class="wordmark" href="{base}#top"><span class="wordmark__mark">PS</span><span class="wordmark__name">{NAME}</span></a>
<nav class="mobilebar__links">{"".join(f'<a href="{base}#{i}">{t}</a>' for i, t in links[1:])}<a href="{prefix}resume.html">Resume</a></nav></header>
"""


def foot(prefix):
    return f"""<footer class="footer"><div class="shell">
<span>{NAME} · Berkeley, CA</span><span>Static site, no tracking · <a href="{GITHUB}" rel="noopener">GitHub</a> · <a href="{LINKEDIN}" rel="noopener">LinkedIn</a></span>
</div></footer>
</main>
<script src="{prefix}assets/site.js"></script>
</body>
</html>
"""


PORTRAIT_FILES = ("portrait.jpg", "portrait.jpeg", "portrait.png", "portrait.webp")
PLACEHOLDER = """<svg viewBox="0 0 320 400" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Portrait placeholder">
<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--acc)" stop-opacity=".20"/><stop offset="1" stop-color="var(--acc2)" stop-opacity=".10"/></linearGradient>
<pattern id="pd" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="var(--ink)" fill-opacity=".10"/></pattern></defs>
<rect width="320" height="400" fill="url(#pg)"/><rect width="320" height="400" fill="url(#pd)"/>
<circle cx="160" cy="158" r="62" fill="var(--ink)" fill-opacity=".20"/>
<path d="M36 400c0-84 52-136 124-136s124 52 124 136z" fill="var(--ink)" fill-opacity=".20"/>
</svg>"""


def portrait(prefix=""):
    """The hero photo. Drop assets/portrait.jpg (or .png/.webp, about 4:5) in the repo and rebuild;
    until then a neutral placeholder is drawn."""
    for name in PORTRAIT_FILES:
        if (ROOT / "assets" / name).exists():
            inner = (f'<img src="{prefix}assets/{name}" alt="Portrait of {NAME}" width="640" height="800" '
                     'loading="eager" decoding="async">')
            note = "Berkeley, CA"
            break
    else:
        inner, note = PLACEHOLDER, "Photo coming soon"
    return f"""<figure class="portrait">
<div class="portrait__frame">{inner}<i class="portrait__c portrait__c--tl"></i><i class="portrait__c portrait__c--br"></i></div>
<figcaption><span>{NAME}</span><span>{note}</span></figcaption>
</figure>"""


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#11141f"/>
<rect x="3" y="3" width="58" height="58" rx="8" fill="none" stroke="#ccebd4" stroke-width="2"/>
<text x="32" y="41" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="24" font-weight="600" fill="#f5f0ed">PS</text></svg>
"""


def svg(p):
    return f'<svg viewBox="0 0 200 124" preserveAspectRatio="xMidYMid meet" aria-hidden="true">{p["art"]()}</svg>'


# ---------------------------------------------------------------- home
def home():
    cards = []
    for p in PROJECTS:
        if p["slug"] in HOLD:
            t = p.get("teaser")
            if t:
                cards.append(f"""<div class="card card--static">
<div class="card__media">{svg(p)}</div>
<div class="card__body"><p class="meta">{E(t['meta'])} <span class="tag">Under review</span></p><h3>{E(t['title'])}</h3><p>{E(t['text'])}</p>
<span class="card__note">Offline during double-blind review</span></div></div>""")
            continue
        m = (f'<p class="card__metric"><b>{E(p["metric"][0])}</b>{E(p["metric"][1])}</p>' if p["metric"] else "")
        tag = '<span class="tag tag--dev">In development</span>' if p.get("dev") else ""
        cards.append(f"""<a class="card" href="projects/{p['slug']}.html">
<div class="card__media">{svg(p)}</div>
<div class="card__body"><p class="meta">{E(p['year'])} · {E(p['kind'])} {tag}</p><h3>{E(p['title'])}</h3><p>{E(p['card'])}</p>{m}
<span class="link-arrow">Read the case study <span aria-hidden="true">→</span></span></div></a>""")
    papers = "".join(f'<div class="row"><span class="row__d">{E(d)}</span><div><h3>{E(t)}</h3><p class="muted">{E(st)}</p><p>{E(ab)}</p>'
                     + (f'<p class="paper__links">{" · ".join(f'<a href="{h}"{" download" if h.endswith(".pdf") else ""}>{E(l)}</a>' for l, h in links)}</p>' if links else "") + '</div></div>'
                     for d, t, st, ab, links in PAPERS)
    exp = "".join(f'<div class="row"><span class="row__d">{E(d)}</span><div><h3>{E(r)} <span class="muted">· {E(c)}</span></h3><p>{E(t)}</p></div></div>'
                  for d, r, c, t in EXPERIENCE)
    edu = "".join(f'<div class="row"><span class="row__d">{E(d)}</span><div><h3>{E(s)}</h3><p>{E(deg)} · {E(loc)}</p></div></div>'
                  for s, deg, d, loc in EDUCATION)
    tools = "".join(f'<div class="tool"><p class="label">{E(k)}</p><p>{E(v)}</p></div>' for k, v in TOOLKIT)
    body = f"""{rail('', True)}
<main class="main" id="main">
<section class="hero" id="top" data-sec="top"><div class="shell">
<div class="hero__grid">
<div class="hero__text">
<p class="status"><i class="status__dot"></i>Open to ML, software and forward-deployed roles</p>
<p class="label">ML and software engineer · Berkeley, CA</p>
<h1>I build ML systems<br><em>and test them on data</em><br>they've never seen.</h1>
<p class="lede">MS in Data Science at UC Berkeley, previously a software engineer at Cadence Design Systems. I work on LLM evaluation, retrieval, speech and GPU performance.</p>
<div class="ctas"><a class="btn btn--solid" href="#work">See the work</a><a class="btn" href="resume.html">Resume</a><a class="btn" href="#contact">Get in touch</a></div>
</div>
{portrait()}
</div>
<div class="stats">
<div><b>95%</b><span>checker runtime cut at Cadence (2 min → 5 s)</span></div>
<div><b>200+</b><span>engineers used the routing ChatBot I built</span></div>
<div><b>68%</b><span>of Waymo collisions fell in the 10% of road our model ranked riskiest</span></div>
</div>
</div></section>

<section class="section" id="about" data-sec="about"><div class="shell">
<div class="head" data-reveal><p class="label">About</p><h2>Background</h2></div>
<div class="about" data-reveal>
<div class="prose">
<p>I'm finishing an MS in Data Science at UC Berkeley. Before that I was a software engineer at Cadence Design Systems on Virtuoso, where I built the TPin and MFP checkers with Samsung engineers and shipped an LLM routing assistant used by more than 200 engineers.</p>
<p>Most of my projects share one habit: test the model on data it has never seen. Held-out regions and an unseen quarter for crash risk, unseen novels for audiobook speaker labels, unseen books for translator style.</p>
<p class="now"><span class="label">Currently</span> Finishing my MS (Dec 2026), building VoiceScore, and open to ML, software and forward-deployed engineering roles.</p>
</div>
<div><p class="label">Education</p><div class="list">{edu}</div></div>
</div>
<p class="label" style="margin-top:56px">Technical toolkit</p>
<div class="tools" data-reveal>{tools}</div>
</div></section>

<section class="section" id="work" data-sec="work"><div class="shell">
<div class="head" data-reveal><p class="label">Work</p><h2>Projects and case studies</h2><p class="head__desc">Each case study says what was built, how it was checked, and what the numbers mean.</p></div>
<div class="grid" data-reveal>{''.join(cards)}</div>
</div></section>

<section class="section" id="papers" data-sec="papers"><div class="shell">
<div class="head" data-reveal><p class="label">Papers</p><h2>Research write-ups</h2></div>
<div class="list">{papers}</div>
</div></section>

<section class="section" id="experience" data-sec="experience"><div class="shell">
<div class="head" data-reveal><p class="label">Experience</p><h2>Where I've worked</h2></div>
<div class="list">{exp}</div>
</div></section>

<section class="section contact" id="contact" data-sec="contact"><div class="shell">
<div class="head" data-reveal><p class="label">Contact</p><h2>Let's talk about ML systems, evaluation, or a role on your team.</h2></div>
<div class="list">
<a class="crow" href="mailto:{EMAIL}"><span class="label">Email</span><span>{EMAIL}</span><span aria-hidden="true">→</span></a>
<a class="crow" href="{GITHUB}" rel="noopener"><span class="label">GitHub</span><span>github.com/psankesh9</span><span aria-hidden="true">→</span></a>
<a class="crow" href="{LINKEDIN}" rel="noopener"><span class="label">LinkedIn</span><span>linkedin.com/in/pratheek-sankeshi</span><span aria-hidden="true">→</span></a>
</div>
</div></section>
{foot('')}"""
    search = ("A personal portfolio site for an ML and software engineer: a statement headline with key numbers, background and "
              "education, a grid of project case studies (driverless-car crash risk, multi-voice audiobooks, "
              "literary translation, a job-application copilot), work experience and contact links. Dark navy with warm off-white "
              "text, a mint accent and a side rail for navigation.")
    return head(f"{NAME} · ML and software engineer", "ML and software engineer: LLM evaluation, retrieval, speech and GPU performance.", search, "") + body


# ---------------------------------------------------------------- case study pages
def case(i):
    p = LIVE[i]
    prev, nxt = LIVE[i - 1], LIVE[(i + 1) % len(LIVE)]
    ctas = "".join(f'<a class="btn{" btn--solid" if solid else ""}" href="{E(u)}"{" rel=\"noopener\"" if u.startswith("http") else ""}>{E(t)}</a>'
                   for t, u, solid in p["ctas"])
    tags = "".join(f'<span class="tag">{E(t)}</span>' for t in p["tags"])
    glance = "".join(f'<div class="spec__row"><span class="label">{E(k)}</span><span>{E(v)}</span></div>' for k, v in p["glance"])
    metrics = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in p["metrics"])
    built = "".join(f"<li>{E(b)}</li>" for b in p["built"])
    body = f"""{rail('../', False)}
<main class="main" id="main">
<section class="hero hero--case" id="top" data-sec="top"><div class="shell">
<a class="back" href="../index.html#work">← All projects</a>
<p class="label">Case study · {E(p['year'])} · {E(p['kind'])}</p>
<h1>{E(p['title'])}</h1>
<p class="lede">{E(p['sub'])}</p>
<div class="tags">{tags}</div>
{f'<div class="ctas">{ctas}</div>' if ctas else ''}
</div></section>

<section class="section section--tight"><div class="shell">
<div class="glance">
<div class="case-art">{svg(p)}</div>
<div><p class="label">At a glance</p><div class="spec">{glance}</div></div>
</div>
<div class="stats stats--case">{metrics}</div>
</div></section>

<section class="section section--tight"><div class="shell"><div class="reading">
<p class="label">The problem</p><p class="big">{E(p['problem'])}</p>
<p class="label" style="margin-top:48px">What I built</p><ul class="built">{built}</ul>
<blockquote>{E(p['quote'])}</blockquote>
<p class="label">Outcome</p><p class="big">{E(p['outcome'])}</p>
{f'<div class="ctas" style="margin-top:28px">{ctas}</div>' if ctas else ''}
</div></div></section>

<section class="section section--tight"><div class="shell">
<div class="pn">
<a href="{prev['slug']}.html"><span class="label">Previous project</span><b>{E(prev['title'])}</b></a>
<a href="{nxt['slug']}.html"><span class="label">Next project</span><b>{E(nxt['title'])}</b></a>
</div>
</div></section>
{foot('../')}"""
    search = (f"A case study page from a personal portfolio: {p['title']}. {p['sub']} It lists the project at a glance, key "
              "results, the problem, what was built, a pull quote and the outcome, with links to the next project.")
    return head(f"{p['title']} · {NAME}", p["sub"], search[:590], "../") + body


CSS = r"""
:root{--sans:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif;--serif:"Instrument Serif",Georgia,serif;--mono:"Geist Mono",ui-monospace,Consolas,monospace;
--bg:#11141f;--bg2:#0f1321;--card:#f5f0ed08;--ink:#f5f0ed;--ink2:#f5f0edad;--mute:#f5f0ed75;--line:#f5f0ed24;--line2:#f5f0ed6b;--acc:#ccebd4;--acc2:#7e9bc9;--hot:#ff5c5c;--btn:#ccebd4;--btnfg:#11141f;
--sec:clamp(72px,9vw,128px);--gut:clamp(20px,4vw,48px);color-scheme:dark}
:root[data-theme=light]{color-scheme:light;--bg:#f5f0ed;--bg2:#ede7e2;--card:#11100e06;--ink:#11100e;--ink2:#4a453f;--mute:#7d766e;--line:#11100e29;--line2:#11100e80;--acc:#3f8a5c;--acc2:#4e6ba1;--hot:#cf2e2e;--btn:#11141f;--btnfg:#f5f0ed}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--sans);overflow-x:clip}
::selection{background:#ccebd447}
a{color:inherit}
h1,h2,h3{margin:0;font-weight:500;letter-spacing:-.025em;line-height:1.04;text-wrap:balance}
h1{font-size:clamp(44px,7.4vw,104px)}
h1 em,h2 em,blockquote{font-family:var(--serif);font-style:italic;font-weight:400}
h2{font-size:clamp(32px,4.4vw,56px);max-width:20ch}
h3{font-size:22px;letter-spacing:-.01em;line-height:1.2}
p{margin:0}
.label{font:500 13px/1.4 var(--mono);color:var(--mute);letter-spacing:.02em}
.muted{color:var(--mute);font-weight:400}
.shell{max-width:1120px;margin:0 auto;padding-inline:var(--gut)}
.main{margin-left:220px}
/* rail */
.rail{position:fixed;inset:0 auto 0 0;width:220px;border-right:1px solid var(--line);padding:28px 22px;display:flex;flex-direction:column;gap:40px;background:var(--bg);z-index:5}
.wordmark{display:flex;align-items:center;gap:10px;text-decoration:none}
.wordmark__mark{display:grid;place-items:center;width:34px;height:34px;border:1px solid var(--line2);border-radius:3px;font:500 13px var(--mono)}
.wordmark__name{font-weight:600;font-size:15px;line-height:1.2}
.rail__links{display:flex;flex-direction:column;gap:2px}
.rail__link{display:flex;align-items:center;gap:12px;min-height:40px;text-decoration:none;color:var(--ink2);font-size:15px}
.rail__tick{width:14px;height:1px;background:var(--line2);transition:width .2s,background .2s}
.rail__link:hover{color:var(--ink)}
.rail__link.is-active{color:var(--ink)}
.rail__link.is-active .rail__tick{width:26px;background:var(--hot)}
.rail__foot{margin-top:auto;display:flex;flex-direction:column;gap:14px}
.rail__progress{height:2px;background:var(--line)}
.rail__progress i{display:block;height:100%;width:0;background:var(--acc)}
.rail__theme{font:500 13px var(--mono);color:var(--ink2);background:none;border:1px solid var(--line2);border-radius:3px;min-height:40px;cursor:pointer}
.mobilebar{display:none}
/* hero */
.hero{position:relative;isolation:isolate;padding-block:clamp(96px,14vw,180px) var(--sec);border-bottom:1px solid var(--line)}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;
background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);background-size:56px 56px;background-position:-1px -1px;
-webkit-mask-image:linear-gradient(180deg,#000 30%,transparent 85%);mask-image:linear-gradient(180deg,#000 30%,transparent 85%)}
.hero .shell{display:flex;flex-direction:column;gap:26px}
.hero--case{padding-block:clamp(64px,9vw,120px) clamp(48px,6vw,80px)}
.hero--case h1{font-size:clamp(44px,6.4vw,88px)}
.lede{font-size:clamp(18px,1.6vw,21px);color:var(--ink2);max-width:58ch}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border:1px solid var(--line2);border-radius:3px;text-decoration:none;font-weight:500;transition:background .15s,color .15s}
.btn:hover{background:var(--ink);color:var(--bg)}
.btn--solid{background:var(--btn);color:var(--btnfg);border-color:var(--btn)}
.btn--solid:hover{filter:brightness(1.06);background:var(--btn);color:var(--btnfg)}
a:focus-visible,button:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--line);margin-top:24px}
.stats div{padding:18px 20px 0 0;display:flex;flex-direction:column;gap:6px;color:var(--ink2);font-size:15px;line-height:1.4}
.stats div+div{padding-left:20px;border-left:1px solid var(--line)}
.stats b{font:400 clamp(36px,4.4vw,56px)/1 var(--serif);color:var(--ink)}
.stats--case{margin-top:48px}
.back{font:500 14px var(--mono);color:var(--mute);text-decoration:none}
.back:hover{color:var(--ink)}
/* sections */
.section{padding-block:var(--sec);border-bottom:1px solid var(--line)}
.section--tight{padding-block:clamp(48px,6vw,88px)}
.head{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-bottom:clamp(36px,5vw,64px)}
.head__desc{color:var(--ink2);max-width:52ch}
.about{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px 64px}
.prose{display:flex;flex-direction:column;gap:18px;color:var(--ink2);font-size:18px}
.prose .now{color:var(--ink);border-left:2px solid var(--acc);padding-left:16px}
.prose .now .label{display:block;margin-bottom:4px}
.list{border-top:1px solid var(--line)}
.row{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr);gap:4px 28px;padding:20px 0;border-bottom:1px solid var(--line)}
.paper__links{margin-top:8px;font:500 13px/1.6 var(--mono)}
.row__d{font:500 13px/1.8 var(--mono);color:var(--mute)}
.row h3{font-size:19px;margin-bottom:6px}
.row p{color:var(--ink2);font-size:16px}
.about .row{grid-template-columns:minmax(0,1fr)}
.tools{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);margin-top:12px}
.tool{padding:18px 18px 0 0;display:flex;flex-direction:column;gap:8px;font-size:15.5px;color:var(--ink2)}
.tool+.tool{padding-left:18px;border-left:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
.card{background:var(--bg);text-decoration:none;display:flex;flex-direction:column;transition:background .2s}
.card:hover{background:var(--bg2)}
.card__media{background:var(--card);border-bottom:1px solid var(--line);aspect-ratio:16/9;display:grid;place-items:center;padding:20px}
.card__media svg,.case-art svg{width:100%;height:100%;max-height:220px}
.card__body{padding:24px 26px 28px;display:flex;flex-direction:column;gap:12px;flex:1}
.card__body>p:not(.meta):not(.card__metric){color:var(--ink2);font-size:16px}
.meta{font:500 13px var(--mono);color:var(--mute);display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.card__metric{display:flex;gap:12px;align-items:baseline;color:var(--ink2);font-size:14.5px;line-height:1.35;border-top:1px solid var(--line);padding-top:12px}
.card__metric b{font:400 32px/1 var(--serif);color:var(--ink);white-space:nowrap}
.link-arrow{margin-top:auto;font-weight:500;color:var(--acc)}
.card--static:hover{background:var(--bg)}
.card__note{margin-top:auto;font:500 13px var(--mono);color:var(--mute)}
.card:hover .link-arrow span{margin-left:4px}
@media(min-width:821px){.grid>.card:last-child:nth-child(odd){grid-column:1/-1;flex-direction:row}.grid>.card:last-child:nth-child(odd) .card__media{flex:0 0 50%;border-bottom:0;border-right:1px solid var(--line)}}
.tag{display:inline-block;font:500 12.5px var(--mono);padding:3px 9px;border:1px solid var(--line2);border-radius:3px;color:var(--ink2)}
.tag--dev{border-color:var(--hot);color:var(--hot)}
.tags{display:flex;flex-wrap:wrap;gap:8px}
.crow{display:grid;grid-template-columns:minmax(0,8em) minmax(0,1fr) auto;gap:16px;align-items:center;padding:22px 0;border-bottom:1px solid var(--line);text-decoration:none;font-size:clamp(18px,2vw,24px)}
.crow:hover{color:var(--acc)}
.contact h2{max-width:24ch}
/* case study */
.glance{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:32px 56px;align-items:start}
.case-art{background:var(--card);border:1px solid var(--line);aspect-ratio:16/10;display:grid;place-items:center;padding:24px}
.spec{border-top:1px solid var(--line);margin-top:12px}
.spec__row{display:grid;grid-template-columns:minmax(0,8em) minmax(0,1fr);gap:16px;padding:12px 0;border-bottom:1px solid var(--line);font-size:16px}
.reading{max-width:820px}
.big{font-size:clamp(19px,1.8vw,23px);line-height:1.5;margin-top:12px}
.built{margin:14px 0 0;padding:0;list-style:none;border-top:1px solid var(--line)}
.built li{padding:14px 0 14px 28px;border-bottom:1px solid var(--line);color:var(--ink2);position:relative}
.built li::before{content:"";position:absolute;left:4px;top:26px;width:12px;height:1px;background:var(--acc)}
blockquote{margin:56px 0;font-size:clamp(30px,3.6vw,46px);line-height:1.15;color:var(--ink);border-left:2px solid var(--acc);padding-left:24px}
.pn{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
.pn a{background:var(--bg);padding:26px;text-decoration:none;display:flex;flex-direction:column;gap:8px}
.pn a:last-child{text-align:right}
.pn b{font:400 clamp(26px,3vw,36px)/1.1 var(--serif)}
.pn a:hover{background:var(--bg2)}
.footer{padding-block:28px;color:var(--mute);font-size:14px}
.footer .shell{display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:space-between}
.resume{max-width:900px}
.resume__h{max-width:none;font-size:clamp(26px,3vw,34px);margin:48px 0 14px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.resume__h:first-child{margin-top:0}
.resume__contact a{color:var(--ink)}
.rentry{padding:18px 0 6px}
.rentry__top,.rentry__sub{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;align-items:baseline}
.rentry__top h3{font-size:20px}
.rentry__top h3 a{text-decoration:none}
.rentry__sub{color:var(--ink2);margin-top:4px}
.rentry .built{margin-top:12px}
.rentry .built li{padding:10px 0 10px 28px;font-size:16px}
.rentry .built li::before{top:22px}
@media(max-width:1000px){.rail{display:none}.main{margin-left:0}
.mobilebar{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:5;padding:12px var(--gut);background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.mobilebar__links{display:flex;gap:16px;overflow-x:auto}.mobilebar__links a{text-decoration:none;color:var(--ink2);font-size:15px;padding:10px 0;flex:none}
html{scroll-padding-top:80px}}
@media(max-width:820px){.about,.glance{grid-template-columns:minmax(0,1fr)}.grid{grid-template-columns:minmax(0,1fr)}.tools{grid-template-columns:repeat(2,minmax(0,1fr))}.tool:nth-child(3){padding-left:0;border-left:0}}
@media(max-width:600px){.stats{grid-template-columns:minmax(0,1fr)}.stats div+div{padding-left:0;border-left:0;border-top:1px solid var(--line);padding-top:14px;margin-top:4px}.row,.spec__row{grid-template-columns:minmax(0,1fr)}.tools{grid-template-columns:minmax(0,1fr)}.tool+.tool{padding-left:0;border-left:0}.crow{grid-template-columns:minmax(0,1fr) auto}.crow .label{grid-column:1/-1}.pn{grid-template-columns:minmax(0,1fr)}.pn a:last-child{text-align:left}}
/* hero: text + portrait */
.hero__grid{display:grid;grid-template-columns:minmax(0,1fr) clamp(220px,22vw,300px);gap:clamp(28px,4vw,64px);align-items:end}
.hero__text{display:flex;flex-direction:column;gap:26px}
.hero h1{font-size:clamp(42px,4.9vw,78px)}
.status{display:inline-flex;align-items:center;gap:10px;align-self:flex-start;font:500 13px/1.3 var(--mono);color:var(--ink2);border:1px solid var(--line2);border-radius:999px;padding:7px 14px 7px 12px;background:var(--card)}
.status__dot{width:8px;height:8px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 0 var(--acc);animation:pulse 2.4s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--acc) 60%,transparent)}70%{box-shadow:0 0 0 9px transparent}100%{box-shadow:0 0 0 0 transparent}}
.portrait{margin:0;display:flex;flex-direction:column;gap:10px}
.portrait__frame{position:relative;aspect-ratio:4/5;border:1px solid var(--line2);background:var(--bg2);border-radius:3px}
.portrait__frame img,.portrait__frame svg{position:absolute;inset:8px;width:calc(100% - 16px);height:calc(100% - 16px);object-fit:cover;border-radius:2px;display:block}
.portrait__frame img{filter:saturate(.92) contrast(1.02)}
.portrait__c{position:absolute;width:18px;height:18px;border:2px solid var(--acc)}
.portrait__c--tl{top:-5px;left:-5px;border-right:0;border-bottom:0}
.portrait__c--br{bottom:-5px;right:-5px;border-left:0;border-top:0}
.portrait figcaption{display:flex;justify-content:space-between;gap:12px;font:500 12.5px/1.4 var(--mono);color:var(--mute)}
/* motion */
.js [data-reveal]{opacity:0;transform:translateY(18px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].is-in{opacity:1;transform:none}
.card{position:relative}
.card::after{content:"";position:absolute;left:0;top:0;height:2px;width:0;background:var(--acc);transition:width .35s}
.card:not(.card--static):hover::after{width:100%}
.card__media svg{transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.card:not(.card--static):hover .card__media svg{transform:scale(1.04)}
.link-arrow span{display:inline-block;transition:transform .2s}
.card:hover .link-arrow span{margin-left:0;transform:translateX(5px)}
.row{transition:padding-left .2s}
.list>.row:hover{padding-left:8px}
.crow span:last-child{transition:transform .2s}
.crow:hover span:last-child{transform:translateX(6px)}
.stats b{font-variant-numeric:tabular-nums}
@media(max-width:1180px){.hero__grid{grid-template-columns:minmax(0,1fr);align-items:start}.portrait{order:-1;flex-direction:row;align-items:flex-end;gap:16px}.portrait__frame{width:132px;flex:none}.portrait figcaption{flex-direction:column;justify-content:flex-end;gap:2px}}
@media(max-width:600px){.portrait__frame{width:104px}.status{font-size:12px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.js [data-reveal]{opacity:1;transform:none}}
"""

JS = r"""
{
const root=document.documentElement;
const tb=document.getElementById('theme');
if(tb)tb.addEventListener('click',()=>{const next=(root.dataset.theme==='light')?'dark':'light';root.dataset.theme=next;try{localStorage.setItem('theme',next)}catch(e){}});
const bar=document.getElementById('prog');
const onScroll=()=>{const h=document.documentElement.scrollHeight-innerHeight;if(bar)bar.style.width=(h>0?Math.min(100,scrollY/h*100):0)+'%'};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const links=[...document.querySelectorAll('.rail__link')];
const secs=[...document.querySelectorAll('[data-sec]')].filter(s=>s.tagName==='SECTION');
if(secs.length>1&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('is-active',a.dataset.sec===e.target.dataset.sec))}})},{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>io.observe(s));
}else if(!links.some(a=>a.classList.contains('is-active'))){links.forEach(a=>a.classList.toggle('is-active',a.dataset.sec==='work'))}
const rev=[...document.querySelectorAll('[data-reveal]')];
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const ro=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-in');ro.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05});
  rev.forEach(el=>ro.observe(el));
  setTimeout(()=>rev.forEach(el=>el.classList.add('is-in')),2500);
}else{rev.forEach(el=>el.classList.add('is-in'))}
}
"""


def held(p):
    t = p["teaser"]
    page = head(f"{t['title']} · Pratheek Sankeshi", "This project is offline while its paper is in double-blind peer review.",
                "A short notice page from a personal portfolio: one project is offline during anonymous peer review.", "../")
    page = page.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    return page + f"""{rail('../', False)}
<main class="main" id="main">
<section class="hero hero--case" id="top" data-sec="top"><div class="shell">
<a class="back" href="../index.html#work">← All projects</a>
<p class="label">{E(t['meta'])} · Under review</p>
<h1>{E(t['title'])}</h1>
<p class="lede">This project is offline while its paper is in double-blind peer review.</p>
</div></section>
<section class="section section--tight"><div class="shell"><div class="prose">
<p>In double-blind review the reviewers do not know who wrote a paper, and the authors do not know who reviews it. A public page that ties the paper to my name would break that, so I have taken down the paper, its results, the walkthrough and the case study.</p>
<p>They will be back once the review is over. Until then I am glad to talk about the work in person: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></div></section>
{foot('../')}"""


def main():
    (ROOT / "assets").mkdir(parents=True, exist_ok=True)
    (ROOT / "projects").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/site.css").write_text(CSS.strip() + "\n", encoding="utf-8", newline="\n")
    (ROOT / "assets/site.js").write_text(JS.strip() + "\n", encoding="utf-8", newline="\n")
    (ROOT / "assets/favicon.svg").write_text(FAVICON, encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text(home(), encoding="utf-8", newline="\n")
    for i, p in enumerate(LIVE):
        (ROOT / f"projects/{p['slug']}.html").write_text(case(i), encoding="utf-8", newline="\n")
    for p in PROJECTS:  # a held project's old address explains why it is offline; the case study is never left behind
        if p["slug"] in HOLD:
            (ROOT / f"projects/{p['slug']}.html").write_text(held(p), encoding="utf-8", newline="\n")
    print("wrote index.html, assets/site.css, assets/site.js and", len(LIVE), "case studies; held back:", ", ".join(sorted(HOLD)) or "none")
    import resume_page
    resume_page.build(head, rail, foot, E)


if __name__ == "__main__":
    main()
