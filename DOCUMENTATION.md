# Site documentation

Everything you need to run, write for, and publish this website. No prior Quarto
knowledge assumed.

---

## 1. What this site is built with

[Quarto](https://quarto.org) — a static site generator that turns Markdown files
into HTML. You write `.qmd` files (Markdown with a YAML header), run one command,
and Quarto produces a finished website in `_site/`.

There is no database, no JavaScript build step, and no `node_modules`. The whole
site is plain text files plus images.

**Requirement:** the Quarto CLI. Check it is installed:

```bash
quarto --version
```

If that fails, install it from <https://quarto.org/docs/get-started/> or with
`brew install --cask quarto`.

---

## 2. Project layout

```
_quarto.yml              Site config: which pages publish, navbar, footer
custom.scss              All styling (colours, fonts, layout)
_includes/
  head.html              Self-hosted fonts + Person/WebSite structured data
  banner.html            Banner image + the profile card shown on every page
_scripts/
  postprocess.py         Runs after every render; see section 12
fonts/                   Open Sans, served from this site rather than Google

index.qmd                Home / About me          [live]
publications.qmd         Generated from references.bib   [live]
blog.qmd                 Blog index, builds itself from posts/   [live]
contact.qmd              Contact form             [live]
research.qmd             Research projects        [HIDDEN]
cv.qmd                   Embedded CV PDF          [HIDDEN]

publications.yml         Your publications, one block each
_templates/
  publication.ejs        How a publication entry is laid out
posts/<slug>/index.qmd   One folder per blog post
images/                  Banner, profile photo, post images

_site/                   Generated output — never edit, never commit
```

`research.qmd` and `cv.qmd` exist but are not published. See section 5.

---

## 3. Working locally

Start a live preview. It opens a browser and reloads automatically every time you
save a file:

```bash
quarto preview
```

Stop it with `Ctrl+C`.

Build the site once without previewing:

```bash
quarto render
```

The result lands in `_site/`. That folder is generated, so it is in `.gitignore`
and should never be edited or committed by hand.

---

## 4. Writing a blog post

The blog already holds 19 posts, migrated from the previous site. They live in
`posts/`, one folder each. Open any of them to see a working example before you
write your own.

The blog index builds itself. You never edit `blog.qmd` to add, reorder, or
remove a post — it reads the `posts/` folder every time the site is rendered and
sorts by date, newest first.

**Step 1.** Create a folder for the post. Use a short, lowercase, hyphenated name
— this becomes the URL.

```bash
mkdir -p posts/my-new-post
```

**Step 2.** Create `posts/my-new-post/index.qmd` with this header:

```markdown
---
title: "A clear, specific title"
description: "One sentence shown on the blog index."
date: 2026-12-17
categories: [Bioinformatics, Tutorial]
---

Your first paragraph starts here. Write in plain Markdown.

## A section heading

Normal **bold**, *italic*, and [links](https://example.com) all work.
```

**Step 3.** Save, then run `quarto preview` and visit `/blog.html`. The post
appears automatically, newest first. You never edit `blog.qmd` to add a post.

### Frontmatter fields

| Field | Required | What it does |
|---|---|---|
| `title` | yes | Post title, shown everywhere |
| `description` | no | Summary on the blog index and in search results |
| `date` | yes | `YYYY-MM-DD`. Controls ordering |
| `categories` | no | Clickable filter badges |
| `draft` | no | `true` hides the post from the published site |

### Adding images to a post

Put the image inside the post's own folder, then reference it by filename:

```
posts/my-new-post/
  index.qmd
  diagram.png
```

```markdown
![A caption describing the image](diagram.png)
```

Images shared across posts live in `images/` and are referenced from the site
root, for example `![](/images/blogs/Resistance.png)`.

### Code blocks

Fenced code blocks are syntax-highlighted automatically:

````markdown
```bash
samtools sort input.bam -o sorted.bam
```
````

To actually **run** R or Python and show real output, mark the language in braces
and install the matching engine (`knitr` for R, `jupyter` for Python):

````markdown
```{r}
summary(cars)
```
````

---

## 5. Adding, hiding, and removing pages

Two places control a page. Both live in `_quarto.yml`:

- **`project: render:`** decides whether the page is built and published at all.
- **`website: navbar:`** decides whether a link to it appears in the menu.

A page needs to be in *both* lists to be visible and reachable.

### Adding a page

**Step 1.** Create the file, for example `teaching.qmd`:

```markdown
---
title: "Teaching"
description: "Courses and supervision."
---

Your content here.
```

**Step 2.** Add it to the render list in `_quarto.yml` so it gets built:

```yaml
project:
  render:
    - index.qmd
    - teaching.qmd      # <- add this
```

**Step 3.** Add it to the navbar so people can find it:

```yaml
  navbar:
    right:
      - text: "Teaching"
        href: teaching.qmd
```

Order in the navbar list is the order on screen. Run `quarto preview` to check.

### Hiding a page without deleting it

This is how `research.qmd` and `cv.qmd` are currently set up. The files are kept,
but nothing is built and no link is shown.

**Step 1.** Comment the file out of the render list:

```yaml
project:
  render:
    - index.qmd
    # - research.qmd
    # - cv.qmd
```

**Step 2.** Remove or comment out its navbar entry.

**Step 3.** Check nothing still links to it. A link to a page that is no longer
built produces a warning when rendering: `Unable to resolve link target`.

To bring a hidden page back, uncomment both lines. Nothing else is needed — the
content has been sitting there untouched the whole time.

### Deleting a page for good

Delete the `.qmd` file, then remove its entries from the render list and the
navbar. Remember to check for links to it from other pages.

---

## 6. Adding publications

Publications live in **`publications.yml`**, one block per entry. The page reads
that file, sorts newest first, and renders each entry with its title, authors,
venue, and buttons. You never edit `publications.qmd`.

To add a paper, append a block:

```yaml
- title: "Full title of the paper"
  authors: "Smith, J., **Tshisekedi, K. A.**, & Jones, A."
  venue: "Journal Name, vol. 12, no. 3, e12345"
  year: 2026
  doi: "10.1234/example"
```

### The fields

| Field | Required | What it does |
|---|---|---|
| `title` | yes | Shown bold; becomes a link if `doi` is set |
| `authors` | yes | Full author list, written out as you want it to read |
| `venue` | yes | Journal and volume, or the institution for a thesis |
| `year` | yes | Sorts the list and is appended to the venue line |
| `doi` | no | Just the DOI, not a URL. Adds a **DOI** button |
| `pdf` | no | A URL, or `/files/paper.pdf`. Adds a **PDF** button |
| `data` | no | Zenodo, OSF, NCBI, figshare… Adds a **Data** button |

Leave an optional field out and its button simply does not appear. The theses in
the list have no `doi`, which is why they show no buttons.

### Formatting inside the fields

These fields take **Markdown, not HTML**:

- `**Tshisekedi, K. A.**` bolds your name in the author list. Do this in every
  entry — it is what makes your own name findable at a glance.
- `*Naganishia randhawae*` italicises species names.
- Writing `<i>…</i>` or `<b>…</b>` will show up as literal text on the page.

### Hosting a PDF yourself

Put the file in a `files/` folder at the project root, add `files` to the
`resources:` list in `_quarto.yml`, then point at it:

```yaml
  pdf: "/files/my-paper.pdf"
```

Check with the publisher that you are allowed to post the version you are
posting. Accepted manuscripts are usually fine; publisher PDFs often are not.

## 7. Adding your CV

The CV page is built but **currently hidden**, because there is no CV file yet.
To turn it on:

1. Drop a file named `cv.pdf` in the project root.
2. In `_quarto.yml`, uncomment `- cv.qmd` in the render list and `- cv.pdf` in
   the resources list.
3. Add the navbar entry back:

```yaml
      - text: "CV"
        href: cv.qmd
```

The page embeds the PDF and offers Open-in-new-tab and Download buttons.
Replacing `cv.pdf` later updates the page with no other changes.

---

## 8. Making the contact form work

The form posts to [Formspree](https://formspree.io), which is free for low
volumes. Static sites cannot process form submissions on their own.

1. Create a free Formspree account and a new form.
2. Copy the form endpoint, which looks like `https://formspree.io/f/abcdwxyz`.
3. In `contact.qmd`, replace `YOUR_FORM_ID` with your form's id.

Until you do this, the form renders but submissions go nowhere.

---

## 9. Changing the look

All styling lives in `custom.scss`. The design tokens are at the top:

```scss
$accent:      #b12b32;   // links and accents
$ink:         #212121;   // body text
$paper:       #ffffff;   // page background
$bar:         #f0f0f0;   // navbar and footer background
$sidebar-w:   216px;     // profile card width
$content-max: 680px;     // reading width
$banner-h:    310px;     // banner height
```

Change a value, save, and the preview reloads.

**Banner image:** replace `images/banner.jpg`. A wide, short image works best
(roughly 1500×500).

**Profile card:** edit `_includes/banner.html` — name, role, affiliation, and the
social links all live there. It appears on every page, so you edit it once.

---

## 10. Publishing

The site deploys automatically. Pushing to `main` triggers
`.github/workflows/deploy.yml`, which installs Quarto, runs `quarto render`, and
publishes `_site/` to GitHub Pages at <https://kalonjilabs.com>.

```bash
git add .
git commit -m "Add post on variant calling"
git push
```

Then watch the run:

```bash
gh run watch
```

A deploy takes roughly a minute. You do not build or commit `_site/` yourself —
the Action does it.

---

## 11. Troubleshooting

**Styling changes do not show up.** Quarto caches compiled SCSS. Clear it:

```bash
rm -rf .quarto _site && quarto render
```

**A page is missing from the built site.** Quarto only renders files it knows
about. Check the file has a valid YAML header with `---` on its own line at the
top and bottom.

**The navbar link 404s.** In `_quarto.yml`, `href` must point at the `.qmd`
source file (`href: research.qmd`), not the built `.html`.

**A post does not appear on the blog index.** Check that the file is at
`posts/<slug>/index.qmd`, that `date` is a real date in `YYYY-MM-DD` form, and
that `draft: true` is not set.

**Deploy fails in GitHub Actions.** Run `quarto render` locally first. The Action
runs the same command, so anything that fails locally fails there too.

**Everything looks unstyled.** `custom.scss` probably has a syntax error — an
unclosed brace or a missing semicolon. Quarto reports SCSS errors when rendering.

---

## 12. Performance and search visibility

The site is built to load light and to be legible to search engines and AI
assistants. A few deliberate choices are worth knowing about, because they are
easy to undo by accident.

### Nothing is loaded from another company's server

No Google Fonts, no icon CDN. Everything a visitor downloads comes from
`kalonjilabs.com`. That is faster (no extra DNS lookups, no third-party
round-trips), it keeps working if a CDN goes down, and no third party gets a log
entry for each of your readers.

- **Fonts** live in `fonts/` and are declared with `@font-face` in
  `_includes/head.html`. Open Sans is a variable font, so one file covers every
  weight from 300 to 800.
- **Icons** are inline SVG in `_includes/banner.html`. Loading an entire icon
  font to show four icons is the single most common way an otherwise light page
  becomes heavy.

If you add an icon, paste the SVG inline rather than reaching for Font Awesome.

### Images

Each photo exists twice: a `.webp` and a `.jpg`, wired up with `<picture>` so
modern browsers take the smaller WebP and anything older falls back to JPEG.

To replace an image, make both versions:

```python
from PIL import Image
im = Image.open("source.jpg").convert("RGB")
im.save("images/banner.webp", "WEBP", quality=78, method=6)
im.save("images/banner.jpg",  "JPEG", quality=82, optimize=True, progressive=True)
```

Always set `width` and `height` on the `<img>`. They stop the page from jumping
around while the image loads. One caution learned the hard way: a `height`
attribute overrides a CSS `aspect-ratio`, so the CSS also sets `height: auto`.

### The post-render script

`_scripts/postprocess.py` runs automatically after `quarto render`, wired up by
`post-render:` in `_quarto.yml`. It is standard-library Python, so there is
nothing to install. It does three things:

1. **Removes assets Quarto ships but this site never uses** — Bootstrap Icons,
   Tippy and Popper, about 318 KB. Each removal is guarded: the script searches
   the rendered HTML for the thing that would need it, and if it finds it, the
   file stays. So if you start using a `bi-` icon or add a footnote, the right
   file comes back on its own.
2. **Sets the homepage `<title>`** to lead with your name. Quarto would
   otherwise produce "About me – Dr. Kalonji A. Tshisekedi", which buries the
   thing people actually search for.
3. **Adds BlogPosting structured data** to every post.

To turn it off, comment out the `post-render:` lines in `_quarto.yml`. The site
still builds and looks identical; it is just heavier and less legible to search
engines.

### Structured data

Three kinds of schema.org JSON-LD are published:

| Where | What | Source |
|---|---|---|
| Every page | `Person` and `WebSite` | `_includes/head.html` |
| Publications | `ItemList` of `ScholarlyArticle` and `Thesis` | generated from `publications.yml` |
| Each blog post | `BlogPosting` | added by the post-render script |

The `Person` block is what ties your name to your ORCID, Google Scholar and
LinkedIn profiles via `sameAs`, and lists your research areas under
`knowsAbout`. **If your affiliation, research focus or profile links change,
edit that block.** It is the part search engines read to work out who you are.

The publications schema is generated from the same YAML the page is built from,
so it cannot drift out of step with what visitors see.

Check your work with Google's
[Rich Results Test](https://search.google.com/test/rich-results) after
publishing.

### Other things already set up

- `robots.txt` and a sitemap, with the sitemap pointed at correctly.
- Canonical URLs on every page, so duplicate addresses do not compete.
- Open Graph and Twitter Card tags, so links shared in a chat or on social media
  show the right title, description and photo.
- `llms.txt` at the site root. An emerging convention: a plain-text summary of
  who you are and what you have published, for AI assistants that look for it.
  **Keep it in step with your publications** — nothing updates it automatically.

### Checking the weight

```bash
quarto render
du -sh _site
```

A fresh first visit to the homepage transfers roughly 295 KB, of which about
140 KB is the two photos. If that number climbs sharply, something new is being
loaded from somewhere — check the `<head>` for a stylesheet you did not add
deliberately.
