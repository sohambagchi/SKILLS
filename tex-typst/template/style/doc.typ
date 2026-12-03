// Compact layout: letter, 0.75in margins, 10pt Libertinus, block paragraphs,
// unnumbered tight headings, numeric citations. Mirrors style/doc.sty.

// Shared with figs/render.typ, so figure PDFs match the text around them.
#let text-args = (font: "Libertinus Serif", size: 10pt)

#let doctitle(body) = align(center, text(1.4em, weight: "bold", body))

// Author for the page header: `#docauthor[name][affiliation]` anywhere in the body.
#let docauthor(name, affiliation) = [#metadata((name: name, affiliation: affiliation)) <docauthor>]

#let doc(body) = {
  set page(paper: "us-letter", margin: 0.75in, numbering: "1", header: context {
    let a = query(<docauthor>)
    if a.len() > 0 {
      set text(size: 9pt)
      a.first().value.name
      h(1fr)
      a.first().value.affiliation
    }
  })
  set text(..text-args)
  set par(justify: true, leading: 0.55em, spacing: 0.95em)
  show heading: set block(above: 1em, below: 0.6em)
  show heading: set text(size: 10pt)
  show heading.where(level: 1): set text(size: 12pt)
  show heading.where(level: 3): set text(style: "italic")
  set list(indent: 0.6em, spacing: 0.55em)
  set enum(indent: 0.6em, spacing: 0.55em)
  show figure.caption: set text(size: 9pt)
  set bibliography(style: "ieee", title: "References")
  show bibliography: set text(size: 9pt)
  show bibliography: set par(spacing: 0.4em)
  body
}
