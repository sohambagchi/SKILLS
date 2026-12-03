// Renders one figure on its own page, cropped to its size, for the LaTeX build:
//   typst compile --root . --input fig=example figs/render.typ figs/example.pdf
// `make figs` runs this for every figs/<name>-figure.typ; each defines `fig`.
#import "../style/doc.typ": text-args

#set page(width: auto, height: auto, margin: 0pt)
#set text(..text-args)

#import (sys.inputs.fig + "-figure.typ"): fig
#fig
