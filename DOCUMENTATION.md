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
_quarto.yml              Site config: title, navbar, footer, theme
custom.scss              All styling (colours, fonts, layout)
_includes/
  head.html              Fonts and icon libraries
  banner.html            Banner image + the profile card shown on every page

index.qmd                Home / About me
publications.qmd         Publications, generated from references.bib
research.qmd             Research projects
blog.qmd                 Blog index (builds itself from posts/)
cv.qmd                   Embedded CV PDF
contact.qmd              Contact form

references.bib           Your publications in BibTeX format
posts/<slug>/index.qmd   One folder per blog post
images/                  Banner, profile photo, post images
cv.pdf                   Your CV (you need to add this)

_site/                   Generated output — never edit, never commit
```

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

## 5. Adding a new page

**Step 1.** Create the file, for example `teaching.qmd`:

```markdown
---
title: "Teaching"
description: "Courses and supervision."
---

Your content here.
```

**Step 2.** Add it to the navbar in `_quarto.yml`:

```yaml
  navbar:
    right:
      - text: "Teaching"
        href: teaching.qmd
```

Order in that list is the order in the navbar.

---

## 6. Adding publications

Publications are generated from `references.bib`. Export BibTeX from Google
Scholar, Zotero, or your reference manager and paste the entries in:

```bibtex
@article{tshisekedi2026frailty,
  author  = {Tshisekedi, Kalonji A. and Others, A. N.},
  title   = {Title of the paper},
  journal = {Journal Name},
  year    = {2026},
  volume  = {12},
  pages   = {101--115},
  doi     = {10.1234/example}
}
```

Everything in the file is listed automatically — you do not edit
`publications.qmd`. Remove the placeholder entry once you add real ones.

To change the citation style, edit the `csl:` line in `publications.qmd`. Styles
are listed at <https://www.zotero.org/styles>.

---

## 7. Adding your CV

Drop a file named `cv.pdf` in the project root. The CV page embeds it and offers
Open-in-new-tab and Download buttons. Replacing the file updates the page.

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
