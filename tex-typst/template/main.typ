#import "style/doc.typ": *
#show: doc

#docauthor[Author Name][Affiliation]
#doctitle[Document Title]

== Introduction

Write in either `main.typ` or `main.tex`, then run `make update` to carry the
change to the other. *Bold*, _italic_, lists, citations @example, footnotes#footnote[Like this one.],
and references to figures such as @fig-example survive the round trip.

- A list item
- Another, with math: $x lt.eq y$

// typst-only
#import "figs/example-figure.typ" as example
#figure(example.fig, kind: image, caption: [One Typst source draws the figure for both builds.]) <fig-example>
// end typst-only
// tex: \input{figs/figures}

#bibliography("bib/references.bib")
