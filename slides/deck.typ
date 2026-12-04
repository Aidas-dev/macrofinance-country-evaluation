// Macro-financial country evaluation: Typst deck.
// Style follows the VU wildcat theme: 16x9 cm pages, burgundy titles, gold rule.
// Build with: typst compile slides/deck.typ

#let vu = rgb("#7D2035")
#let vu-dark = rgb("#4B1320")
#let vu-70 = rgb("#AF667B")
#let vu-40 = rgb("#CDB2B9")
#let vu-20 = rgb("#E6D9DD")
#let vu-10 = rgb("#F2ECEE")
#let gold = rgb("#FFD100")
#let ink = rgb("#1A1A1A")
#let grey = rgb("#6E6E6E")
#let hair = rgb("#D9D9D9")

#let sans = ("TeX Gyre Adventor", "DejaVu Sans")
#let display = ("TeX Gyre Heros", "DejaVu Sans")

#set page(
  width: 16cm,
  height: 9cm,
  margin: (top: 1.85cm, bottom: 0.75cm, x: 0.95cm),
)
#set text(font: sans, size: 9.5pt, fill: ink)
#set par(leading: 0.56em, justify: false)
#set list(
  marker: text(fill: vu, size: 0.85em)[•],
  indent: 0.5em,
  body-indent: 0.4em,
  spacing: 0.42em,
)
#set math.equation(numbering: none, block: true)
#show math.equation.where(block: true): it => align(center, it)

// One content slide: section kicker, burgundy title, gold rule, page number.
#let slide(sec, head, body) = page(
  header: block(width: 100%)[
    #text(font: display, size: 7.2pt, fill: vu-70, tracking: 0.12em)[#upper(sec)]
    #v(-1pt)
    #text(font: display, size: 14.5pt, fill: vu)[#head]
    #v(-2pt)
    #line(length: 1.15cm, stroke: 1.4pt + gold)
  ],
  footer: align(right, text(size: 7pt, fill: grey)[
    #context [#(counter(page).get().first()) / #(counter(page).final().first())]
  ]),
  body,
)

// Small grey aside used under tables and figures.
#let note(body) = block(above: 0.55em, text(size: 7.6pt, fill: grey, body))

// Section sub-head inside a slide body.
#let head2(body) = block(
  above: 0.7em,
  below: 0.25em,
  text(font: display, size: 10pt, weight: "bold", fill: vu-dark)[#body],
)

// Table: burgundy header, zebra rows, first column left, numbers right.
#let vtable(columns, headers, rows, size: 8.2pt, aligns: none) = table(
  columns: columns,
  inset: (x: 5pt, y: 2.6pt),
  stroke: none,
  fill: (x, y) => if y == 0 { vu } else if calc.odd(y) { vu-10 } else { white },
  align: (x, y) => if aligns == none { if x == 0 { left } else { right } } else { aligns.at(x) },
  table.header(..headers.map(h => text(fill: white, weight: "bold", size: size)[#h])),
  ..rows.map(r => r.map(c => text(size: size)[#c])).flatten(),
)

// Figure: image scaled to one dimension, optional caption underneath.
#let fig(path, width: 11cm, height: none, caption: none) = {
  align(center, if height == none { image(path, width: width) } else { image(path, height: height) })
  if caption != none { note(align(center, caption)) }
}

// KPI value with a small uppercase label.
#let stat(value, label) = block[
  #text(font: display, size: 20pt, weight: "bold", fill: vu)[#value]
  #v(0.05em)
  #text(size: 7pt, fill: grey, tracking: 0.08em)[#upper(label)]
]

// ---------------------------------------------------------------- Slide 1
#page(
  margin: 0pt,
  background: image("assets/facets.svg", width: 100%, height: 100%),
)[
  #place(top + left, dx: 0.4cm, dy: 0.25cm, image("assets/vu-logo-white.png", width: 1.7cm))
  #place(bottom + left, dx: 0.95cm, dy: -0.55cm)[
    #block(width: 12.2cm)[
      #text(font: display, size: 7.5pt, fill: gold, tracking: 0.14em)[MACROFINANCE · COUNTRY EVALUATION]
      #v(0.16cm)
      #text(font: display, size: 20pt, fill: white, weight: "bold")[Macro-financial Country Evaluation]
      #v(0.2cm)
      #text(size: 8.8pt, fill: vu-20)[A cross-country assessment of macroeconomic fundamentals and sovereign risk.]
      #v(0.22cm)
      #text(size: 9pt, fill: white)[Author Name · Co-author Name]
      #v(0.08cm)
      #text(size: 7.5pt, fill: vu-20, "author@example.com · coauthor@example.com")
      #v(0.22cm)
      #text(size: 7.8pt, fill: white)[Data collected December 2026 · cross-country panel]
    ]
  ]
]

// ---------------------------------------------------------------- Slide 2
#slide("1 · Question and approach", "Question, evidence, gap")[
  #text(fill: vu-dark, weight: "bold")[Research question.] Which macroeconomic fundamentals explain cross-country differences in sovereign risk, growth and external balance?

  #head2[Evidence]
  - Replace this bullet with the literature and stylised facts for the sample.
  - Replace this bullet with the data sources, country coverage and period.

  #head2[Contribution]
  Replace this paragraph with the gap this project fills and the approach it takes.

  #note[Descriptive correlations from a country-year panel, not causal effects.]
]

// ---------------------------------------------------------------- Slide 3
#slide("2 · Model", "Baseline specification")[
  The baseline links the outcome to a small set of fundamentals, with country and year fixed effects:

  $ y_(i t) = alpha_i + lambda_t + beta' bold(x)_(i t) + epsilon_(i t) $

  #head2[Definitions]
  - $y_(i t)$: outcome for country $i$ in year $t$.
  - $bold(x)_(i t)$: fundamentals such as growth, inflation, public debt and the external balance.
  - $alpha_i$, $lambda_t$: country and year fixed effects.

  #note[Replace with the project's actual specification, sample and standard errors.]
]

// ---------------------------------------------------------------- Slide 4
#page(
  margin: 0pt,
  background: image("assets/facets.svg", width: 100%, height: 100%),
)[
  #place(top + left, dx: 0.4cm, dy: 0.25cm, image("assets/vu-logo-white.png", width: 1.7cm))
  #align(center + horizon)[
    #block(width: 12cm)[
      #text(font: display, size: 10pt, fill: gold, tracking: 0.14em)[MACROFINANCE · COUNTRY EVALUATION]
      #v(0.4cm)
      #text(font: display, size: 20pt, fill: white, weight: "bold")[Macro-financial Country Evaluation]
      #v(0.35cm)
      #text(size: 9pt, fill: vu-20)[A cross-country assessment of macroeconomic fundamentals.]
      #v(0.45cm)
      #text(size: 9pt, fill: gold)[Questions and discussion are welcome.]
    ]
  ]
]
