# Saravanan Raju · Portfolio

Live at **https://sarlike.github.io**

The site is generated with Python (standard library only) and published by GitHub Actions.

## How to edit

All the text lives in **`content.py`**: about, links, projects, experience, education, skills.

1. Open `content.py` (on github.com, click it and then the pencil icon).
2. Change the text. Wrap words in `**double stars**` to make them bold.
3. Commit. GitHub runs `build.py` and the site updates in about a minute (see the **Actions** tab).

To add a project, copy one `{ ... },` block in `PROJECTS` and change it.

## Preview on your computer

```
python build.py
```

Then open `_site/index.html` in a browser.

## Files

| File | What it is |
|------|------------|
| `content.py` | All the words on the site: the only file you normally edit |
| `build.py` | Turns `content.py` into the website |
| `template.html` | Page layout |
| `style.css` | Colors and fonts: change the values at the top to restyle |
| `assets/` | Images and resume PDFs |
