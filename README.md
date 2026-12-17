# kalonjilabs.com

Personal academic website of Dr Kalonji A. Tshisekedi — genomicist and data
scientist.

Built with [Quarto](https://quarto.org) and deployed to GitHub Pages at
<https://kalonjilabs.com>.

## Quick start

```bash
quarto preview      # live preview at localhost:4200, reloads on save
quarto render       # build once into _site/
```

Push to `main` and GitHub Actions renders and publishes the site automatically.

## Writing a post

```bash
mkdir -p posts/my-new-post
```

Create `posts/my-new-post/index.qmd`:

```markdown
---
title: "Post title"
description: "One-line summary."
date: 2026-12-17
categories: [Bioinformatics]
---

Content here.
```

It appears on `/blog` automatically.

## Full documentation

See **[DOCUMENTATION.md](DOCUMENTATION.md)** for pages, publications, the CV, the
contact form, styling, deployment, and troubleshooting.

## Licence

[MIT](LICENSE)
