#!/usr/bin/env python3
"""Create a new Project or News page from the templates.

  python3 tools/new_page.py project my-project
  python3 tools/new_page.py news    my-news

Creates project/<name>.html (news pages: project/news-<slug>.html) from templates/,
then prints the card to paste into index.html and, for news, the deep-link line.
Fill in every {{PLACEHOLDER}} in the new page, then run:  grep -n "{{" project/<file>
"""
import sys, shutil, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) != 3 or sys.argv[1] not in ("project", "news"):
    sys.exit(__doc__)
kind, slug = sys.argv[1], sys.argv[2]
name = f"news-{slug}.html" if kind == "news" else f"{slug}.html"
dst = root / "project" / name
if dst.exists():
    sys.exit(f"{dst} already exists")
text = (root / "templates" / f"{kind}-template.html").read_text()
text = text.replace("{{SLUG}}", slug)
dst.write_text(text)
print(f"created project/{name}\n")

if kind == "project":
    print("Paste inside <div class=\"p-grid\"> in the #projects section of index.html:\n")
    print(f'''      <div class="p-card reveal">
        <img class="p-thumb" src="assets/covers/COVER.svg" alt="" loading="lazy">
        <h3 class="p-title" data-zh="TITLE_ZH">TITLE_EN</h3>
        <div class="p-tags"><span class="tag">Tag1</span><span class="tag">Tag2</span></div>
        <p class="p-desc" data-zh="DESC_ZH">DESC_EN</p>
        <button class="p-link" data-project="project/{name}" data-zh="查看 →">View →</button>
      </div>''')
else:
    print("Paste at the TOP of <div class=\"p-grid news-list\"> in the #news section of index.html (newest first):\n")
    print(f'''      <div class="p-card reveal">
        <div class="p-media">
          <img class="p-thumb" src="assets/covers/COVER.svg" alt="" loading="lazy">
          <div class="p-date" data-zh="DATE_ZH">DATE_EN</div>
        </div>
        <h3 class="p-title" data-zh="TITLE_ZH">TITLE_EN</h3>
        <div class="p-tags"><span class="tag">Tag</span></div>
        <p class="p-desc" data-zh="SUMMARY_ZH">SUMMARY_EN</p>
        <button class="p-link" data-project="project/{name}" data-share="#news/{slug}" data-zh="閱讀 →">Read →</button>
      </div>''')
    print(f"\nAdd this line to the NEWS = {{ ... }} map in the deep-link script of index.html:\n")
    print(f"      '{slug}': 'project/{name}',")
