// Example figure: replace or delete (with its entries in main.typ and
// figs/figures.tex). main.typ places `fig` in a #figure; `make figs` renders it
// to figs/example.pdf for the LaTeX build.
#let fig = {
  set text(size: 8pt)
  let step(body) = rect(inset: 4pt, radius: 2pt, body)
  stack(dir: ltr, spacing: 6pt, step[`*-figure.typ`], $arrow.r$, step[Typst], $arrow.r$, step[PDF for LaTeX])
}
