---
name: tex-typst
description: >
  Sets up and maintains a document that builds from both LaTeX and Typst: a nix
  flake with a minimal TeX Live and Typst, a Makefile, a converter that keeps
  main.tex and main.typ in step (`make update`), Typst figures shared by both
  builds, and a cold-build benchmark of the two compilers (`make compare`). Use
  when starting a paper, proposal or other document that should build with both,
  when adapting one to a venue's or funder's template, or when syncing or
  benchmarking the two builds. Triggers: /tex-typst, "set up latex and typst",
  "make a typst version", "sync the tex and typst", "make update", "compare
  latex and typst".
---

# tex-typst

One document, two sources: `main.tex` (default build) and `main.typ` (fallback), kept in step by `scripts/convert.py`. `template/` next to this file holds everything generic. Only the parts listed under **Template-dependent parts** are adapted per project.

## Set up

1. Get nix per **use-nix**.
2. Copy the template without overwriting anything: `cp -rn --preserve=timestamps <this skill>/template/. <project>/`. If the project already has a file the template ships (`Makefile`, `flake.nix`, `.gitignore`), merge the two by hand.
3. Existing document: replace the template's `main.tex` or `main.typ` with it, delete the other, and run `make update` to generate it (it gets the preamble from `DEFAULT` in `convert.py`). Then adapt the template-dependent parts below to match the existing preamble.
4. Delete the example: `figs/example-figure.typ`, `figs/example.pdf`, its block in `main.typ`, its float in `figs/figures.tex`, and the `example` entry in `bib/references.bib`, unless the user wants to keep them as a pattern.
5. `git add` everything before the first build: in a git repository, a flake sees only tracked files. Commit the `flake.lock` that the first `nix develop` creates.
6. Before handing over, check that `make`, `make typ` and a no-op `make update` all succeed, and read both PDFs.

## Commands

`make` exists only inside the dev shell: work in `nix develop`, or run `nix develop -c make <target>`. The Makefile calls `nix develop` for each tool when it runs outside the shell.

| Target | Does |
|---|---|
| `make` / `make watch` | `main.tex` → `build/main.pdf` (latexmk) |
| `make typ` / `make watch-typ` | `main.typ` → `build/main-typ.pdf` |
| `make figs` | each `figs/<name>-figure.typ` → `figs/<name>.pdf`, for LaTeX (`make` runs it first) |
| `make update` | converts the newer of `main.tex`/`main.typ` into the older; a no-op when they are in sync |
| `make compare RUNS=n` | `update`, then n cold builds with each compiler |

`MAIN=<name>` switches every target to `<name>.tex`/`<name>.typ`.

## Editing in two formats

- Edit one side, then run `make update` before editing the other. The newer file overwrites the older one's body, so edits made to both between updates lose the older file's edits.
- Only the body converts; each side keeps its own preamble. After an update, read `git diff` of the converted file. Constructs the converter doesn't know (tables, math beyond symbol names, custom environments) pass through verbatim and can break the other build. Rewrite them in plain form, or wrap them in the figure markers below.
- Figures and anything else that can't convert: keep the Typst code between `// typst-only` and `// end typst-only`, and give LaTeX its counterpart as a `// tex: <latex line>` line, usually `\input{figs/figures}`. Cross-references are written `@fig-x` in Typst and `Figure~\ref{fig-x}` in LaTeX.
- A figure is `figs/<name>-figure.typ` defining `fig`. `main.typ` imports it and places it with `#figure(<name>.fig, kind: image, ...)`. `kind: image` matters: without it Typst may label the figure "Listing". LaTeX includes `figs/<name>.pdf` from `figs/figures.tex`, whose captions are copies to keep in step by hand.

## Template-dependent parts

Handle these ad hoc whenever the document must follow a given template (a venue class, a funder's format, page limits). Each one is marked as such in its file.

1. **Style pair.** `style/doc.sty` and `style/doc.typ` must mirror each other: paper, margins, font, sizes, heading style, captions, header and footer. For a venue `.cls`, put it in `style/` and use it from `main.tex`'s preamble. For Typst, use the venue's Typst Universe template if one exists (`@preview/<name>:<version>`, pinned and fetched on first compile), otherwise write the mirror into `style/doc.typ`. Then compare the PDFs page by page: page count, where pages break, how headings and captions look.
2. **TeX packages.** The flake's `texliveBasic.withPackages` list is minimal. For each ``File `x.sty' not found`` in `build/main.log`, add the CTAN package that provides it (usually the attribute of the same name), along with font packages for any new font.
3. **Converter tables.** Add each macro the style defines on both sides to `MACROS` in `scripts/convert.py`. If the style files are renamed, update `DEFAULT` and `figs/render.typ`'s import.
4. **Bibliography.** `\bibliographystyle` in the `.sty` and `set bibliography(style: ...)` in the `.typ` must name matching styles (`IEEEtran` ↔ `"ieee"`, `ACM-Reference-Format` ↔ `"association-for-computing-machinery"`).
5. **Figure layout.** Placement and grouping (side by side, top or bottom of the page) are written separately in the `typst-only` block and in `figs/figures.tex`. Keep them equivalent.

## Benchmarks

`make compare` times builds from an empty output directory each run: latexmk with all its bibtex reruns, and Typst. Both run inside a single dev-shell entry, so nix startup isn't counted. The LaTeX time leaves out rendering the Typst figures (done beforehand), while the Typst time includes them. Report the printed min, mean and max as they are, with the run count.
