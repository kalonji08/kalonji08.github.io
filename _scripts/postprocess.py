#!/usr/bin/env python3
"""Runs automatically after `quarto render` (wired up in _quarto.yml).

Two jobs, neither of which Quarto does on its own:

1. Strip assets Quarto ships by default that this site never uses, so visitors
   do not download them. Every removal is guarded: if a page starts using the
   thing, the guard notices and the file stays.
2. Give each blog post schema.org BlogPosting data, so search engines and AI
   assistants can read its title, date and author.

Standard library only, so there is nothing to install. Safe to run repeatedly.
"""

import json
import pathlib
import re
import sys

SITE = pathlib.Path("_site")
BASE = "https://kalonjilabs.com"

if not SITE.is_dir():
    sys.exit("_site not found; run `quarto render` first")

pages = sorted(SITE.rglob("*.html"))
corpus = "\n".join(p.read_text(encoding="utf-8") for p in pages)


# --------------------------------------------------------- 1. strip dead weight

def strip(label, tag_pattern, files, guard):
    """Drop a <link>/<script> from every page and delete its files, unless
    `guard` matches somewhere in the rendered site."""
    if re.search(guard, corpus):
        print(f"  keeping {label}: still in use")
        return 0
    touched = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        new = re.sub(tag_pattern, "", text)
        if new != text:
            page.write_text(new, encoding="utf-8")
            touched += 1
    freed = 0
    for rel in files:
        f = SITE / rel
        if f.exists():
            freed += f.stat().st_size
            f.unlink()
    print(f"  dropped {label}: {touched} pages, {freed / 1024:.0f} KB")
    return freed


print("post-render: stripping unused assets")
saved = 0

# Bootstrap Icons: only needed by a page using a `bi-*` class.
saved += strip(
    "bootstrap-icons",
    r'\s*<link[^>]*bootstrap-icons\.css[^>]*>',
    ["site_libs/bootstrap/bootstrap-icons.css",
     "site_libs/bootstrap/bootstrap-icons.woff"],
    r'class="[^"]*\bbi-',
)

# Tippy powers hover popups for footnotes, citations and cross-references.
# All three are off, so it only matters if a page actually contains one of
# those elements. Note the guard looks for real markup: Quarto always inlines
# a helper that mentions `tippy(`, so matching on that would never strip.
saved += strip(
    "tippy",
    r'\s*<script[^>]*tippy\.umd\.min\.js[^>]*></script>|\s*<link[^>]*tippy\.css[^>]*>',
    ["site_libs/quarto-html/tippy.umd.min.js",
     "site_libs/quarto-html/tippy.css"],
    r'<a[^>]*class="[^"]*(footnote-ref|quarto-xref|citation)',
)

# Popper positions Bootstrap dropdowns, tooltips and popovers. The navbar here
# is a flat list of links, so nothing instantiates one.
saved += strip(
    "popper",
    r'\s*<script[^>]*popper\.min\.js[^>]*></script>',
    ["site_libs/quarto-html/popper.min.js"],
    r'data-bs-toggle="(dropdown|tooltip|popover)"|class="[^"]*dropdown-menu',
)

print(f"  saved {saved / 1024:.0f} KB in total")


# ------------------------------------------------------ 2. homepage <title>

# Quarto builds every <title> as "page title – site title". On the homepage
# that gives "About me – Dr. Kalonji A. Tshisekedi", which buries the name.
# A search for the name should match the first words of the title, so set it
# directly. The <h1> on the page still reads "About me".
HOME_TITLE = "Dr Kalonji A. Tshisekedi — Genomicist and Data Scientist"

home = SITE / "index.html"
if home.exists():
    text = home.read_text(encoding="utf-8")
    new = re.sub(r"<title>.*?</title>", f"<title>{HOME_TITLE}</title>", text,
                 count=1, flags=re.S)
    if new != text:
        home.write_text(new, encoding="utf-8")
        print(f"post-render: homepage title set to {HOME_TITLE!r}")


# ------------------------------------------------- 3. describe the blog posts

def first(pattern, text):
    m = re.search(pattern, text)
    return m.group(1).strip() if m else ""


print("post-render: describing blog posts")
count = 0

for page in sorted(SITE.glob("posts/*/index.html")):
    text = page.read_text(encoding="utf-8")
    if "BlogPosting" in text:
        continue

    title = first(r'<meta property="og:title" content="([^"]*)"', text) \
        or first(r"<title>(.*?)</title>", text)
    title = re.sub(r"\s*[–-]\s*Dr\.?\s*Kalonji.*$", "",
                   title.replace("&nbsp;", " ")).strip()

    url = f"{BASE}/posts/{page.parent.name}/"
    payload = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": title,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author": {"@type": "Person", "@id": f"{BASE}/#person",
                   "name": "Kalonji A. Tshisekedi"},
        "publisher": {"@id": f"{BASE}/#person"},
        "inLanguage": "en",
    }

    description = first(r'<meta name="description" content="([^"]*)"', text)
    if description:
        payload["description"] = description

    date = first(r'<meta property="article:published_time" content="([^"]*)"', text)
    if not date:
        # Quarto prints the date in the title block, e.g. "August 20, 2025".
        shown = first(r'date[^>]*>\s*<p[^>]*>([^<]{6,40})</p>', text)
        for fmt in ("%B %d, %Y", "%d %B %Y"):
            try:
                from datetime import datetime
                date = datetime.strptime(shown.strip(), fmt).strftime("%Y-%m-%d")
                break
            except ValueError:
                continue
    if re.match(r"\d{4}-\d{2}-\d{2}", date or ""):
        payload["datePublished"] = date[:10]

    block = ('<script type="application/ld+json">'
             + json.dumps(payload, ensure_ascii=False) + "</script>\n</head>")
    page.write_text(text.replace("</head>", block, 1), encoding="utf-8")
    count += 1

print(f"  described {count} posts")
print("post-render: done")
