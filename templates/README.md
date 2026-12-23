# Adding a Project or a News item

Everything is static HTML. A new page takes about 5 minutes.

## 1. Make a cover picture (pixel art)
```bash
python3 tools/pixel_cover.py my-cover      # writes assets/covers/my-cover.svg
```
Edit `scene()` in `tools/pixel_cover.py` first (see the tips at the top of that file).

## 2. Make the page from a template
```bash
python3 tools/new_page.py project my-project   # -> project/my-project.html
python3 tools/new_page.py news    my-news      # -> project/news-my-news.html
```
The script prints the card to paste into `index.html`.
Open the new page and fill every `{{PLACEHOLDER}}`. Check none are left:
```bash
grep -n "{{" project/my-project.html
```
Every text has two parts: the English text between the tags and a Chinese `data-zh="..."`.

## 3. Add the card to index.html
- **Project:** paste the card inside `<div class="p-grid">` in the `#projects` section.
- **News:** paste it at the top of `<div class="p-grid news-list">` in the `#news` section (newest first),
  and add `'my-news': 'project/news-my-news.html'` to the `NEWS = {...}` map in the script.
  That map is what makes the share link `index.html#news/my-news` open the page directly.

## 4. Photos
- News photos go in `assets/news/` (resize first: `sips -Z 900 in.jpg --out assets/news/name.jpg`).
- Project figures go in `assets/repo/`.
- Do not use patient images, and check that other people in a photo are fine to show on a public site.

## 5. Check
Run a local server and open the page in both languages and a phone width:
```bash
python3 -m http.server 8765
```

## What each news page gives you for free
Top bar with **Share link** (copies `index.html#news/<slug>`) and **Embed** (copies an `<iframe>`).
The embed version is the same page with `?embed=1`, which hides the top bar.
Sections are numbered and figures get "Figure N." automatically.
