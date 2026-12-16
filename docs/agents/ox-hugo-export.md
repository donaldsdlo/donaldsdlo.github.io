# ox-hugo re-export and SVG figure mechanics

## Headless re-export (no running Emacs)

`C-c C-e H H` in Emacs is the normal path. To re-export from a shell — after
a scripted edit to the `.org`, or in CI-less regeneration — run the same
export headless:

```bash
cat > /tmp/export.el <<'EOF'
;; -*- lexical-binding: t; -*-
(require 'ox-hugo)
(require 'ob-mermaid)
(setq org-confirm-babel-evaluate nil)   ; batch has no stdin for y-or-n-p
(setq ob-mermaid-cli-path (executable-find "mmdc"))
(setq ob-mermaid-default-config-file
      "E:/mypackages/neomacs-config/.local/etc/mermaid/mermaid.json")
(find-file "D:/Documents/donaldsdlo.github.io/content-org/<path>.org")
(org-hugo-export-wim-to-md)
(kill-emacs)
EOF
emacs --batch \
  -L /e/CDATA/.local/straight/repos/ox-hugo \
  -L /e/CDATA/.local/straight/repos/tomelr \
  -L /e/CDATA/.local/straight/repos/ob-mermaid \
  -l /tmp/export.el
```

Paths: the user's config is `~/.emacs.d`, a symlink to
`E:\mypackages\neomacs-config`; straight packages live under
`E:\CDATA\.local` because `EMACS_LOCAL_ROOT` points there. Loading the
full `init.el` headless crashes on a rime-related `sys/windowsp`, hence
the `-L` list instead.

Gotchas:

- Never inline the elisp in `--eval` — MSYS mangles the quotes. Write a
  file and pass `-l`.
- `org-confirm-babel-evaluate` must be nil, or the export dies reading
  stdin at the first `yes-or-no-p`.

## Mermaid figures (`:file` -> SVG)

A mermaid block carrying `:file` generates its image at export time and
exports ONLY the image — org implies `:exports results`, so no mermaid
source reaches the markdown and the page loads no mermaid script:

```org
#+begin_src mermaid :file ../../static/images/acm/<article>/<name>.svg :exports results
flowchart TD
    ...
#+end_src
#+CAPTION: ...
#+ATTR_HTML: :width 90%
#+RESULTS:
[[file:../../static/images/acm/<article>/<name>.svg]]
```

- The `#+CAPTION`/`#+ATTR_HTML` lines must sit directly above
  `#+RESULTS:`. A caption affiliated with the src block is dropped when
  org replaces the block with its results.
- The `#+RESULTS:` block is what `C-c C-c` writes; keep it in the source
  so re-exports update it in place.
- ox-hugo rewrites paths under `<base>/static/` to `/images/...` in the
  generated figure shortcode; the `static/` directory must exist.
- mmdc runs with the user's `mermaid.json` (htmlLabels:false, CJK font
  stack), so SVGs carry real `<text>` and render Chinese in browsers.
- Regenerating without Emacs: the headless export above also executes
  the blocks — that is why `ob-mermaid` is on the `-L` list.