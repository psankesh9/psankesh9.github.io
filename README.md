# psankesh9.github.io

Personal portfolio of Pratheek Sankeshi: a static site (HTML, CSS, a little JS), no build step.

- `_build/make_site.py` writes `index.html`, `projects/*.html` and `assets/`. All site text lives in that file.
- `_build/build.py` copies the demo pages (`voicescore/`, `litmt/`, `who-said-that/`) from the project folders.

```
python _build/make_site.py
python _build/build.py
```

GitHub Pages serves the repo root. Folders starting with `_` are not published.
