// Case 2: Pain at the Pump - Typst deck.
// Style follows the VU wildcat theme: 16x9 cm pages, burgundy titles, gold rule.
// Build with: typst compile --root . slides/deck.typ
// Numbers come from results/case2_results.json; charts come from slides/make_charts.py.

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

#let res = json("../results/case2_results.json")

#set page(
  width: 16cm,
  height: 9cm,
  margin: (top: 1.85cm, bottom: 0.75cm, x: 0.95cm),
)
#set text(font: sans, size: 9.5pt, fill: ink)
#set par(leading: 0.65em, spacing: 1.2em, justify: false)
#set list(
  marker: text(fill: vu, size: 0.85em)[•],
  indent: 0.5em,
  body-indent: 0.4em,
  spacing: 0.75em,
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
  above: 1.6em,
  below: 1.3em,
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
      #text(font: display, size: 7.5pt, fill: gold, tracking: 0.14em)[CASE 2 · FISCAL AND MONETARY POLICY]
      #v(0.16cm)
      #text(font: display, size: 20pt, fill: white, weight: "bold")[Pain at the Pump]
      #v(0.2cm)
      #text(size: 8.8pt, fill: vu-20)[A fiscal response to the energy shock in Country A.]
      #v(0.22cm)
      #text(size: 9pt, fill: white)[Group 2]
      #v(0.08cm)
      #text(size: 7.5pt, fill: vu-20)[Hypothetical proposal by the Ministry of Finance]
      #v(0.22cm)
      #text(size: 7.8pt, fill: white)[4 December 2026 · Country A · cross-sectional scenario]
    ]
  ]
]

// ---------------------------------------------------------------- Slide 2
#slide("1 · Situation", "The shock in numbers")[
  #grid(
    columns: (62%, 1fr),
    column-gutter: 0.7cm,
    [ #fig("assets/inflation.png", width: 8.5cm) ],
    [
      #stat(res.display.oil_change, "Brent vs before")
      #v(0.25cm)
      #stat(res.display.gdp, "real GDP growth")
      #v(0.25cm)
      #stat(res.display.expectations, "inflation expectations")
    ],
  )
  #note[Deficit 2.0% of GDP, debt 40% of GDP. Energy is 4.0 pp of the 7.0% headline.]
]

// ---------------------------------------------------------------- Slide 3
#slide("2 · Assessment", "A small negative gap")[
  #grid(
    columns: (1fr, 1fr),
    column-gutter: 0.4cm,
    stat(res.display.output_gap, "output gap"),
    stat(res.display.core, "core inflation"),
  )
  #v(0.15cm)
  - Output gap (actual output minus potential output): negative, close to zero. Growth fell from 0.6% to 0.0% q-o-q, against 0.5% potential.
  - Core inflation is 3.0%, above the 2% target. Energy explains 4.0 pp of the 7.0% headline.
  - Expectations rose from 3% to 8%. The gap is small, so a large stimulus is not justified.

  #note[Potential growth: 0.5% q-o-q.]
]

// ---------------------------------------------------------------- Slide 4
#slide("3 · ECB stance", "Too loose for a supply shock")[
  #grid(
    columns: (48%, 1fr),
    column-gutter: 0.7cm,
    [ #fig("assets/taylor.png", width: 6.6cm) ],
    [
      - The Taylor rule gives 9.8% on headline inflation and 3.8% on core. The deposit rate is 2.5%.
      - The ECB can look through a supply shock, but 8% expectations and 12% wage demands support a tightening bias.
    ],
  )
  #note[Taylor rule: neutral real rate 0.5%, target 2%, output gap -0.5%.]
]

// ---------------------------------------------------------------- Slide 5
#slide("4 · Options", "Universal cap or targeted transfers")[
  #vtable(
    (1.6fr, 1.1fr, 1.1fr),
    ("", "A: universal cap", "B: targeted transfers"),
    res.options_table.map(r => (r.metric, r.a, r.b)),
    size: 7.3pt,
  )
  #note[Option A has no end date, so its 2.0% cost repeats every year. Option B lasts 12 months. The debt path uses a 2.5% interest rate and 2% nominal growth.]
]

// ---------------------------------------------------------------- Slide 6
#slide("5 · Debt path", "Duration drives the difference")[
  #fig("assets/debt_path.png", width: 10.2cm)
  #note[After ten years, debt is about 69% under A and 51% under B. Option A repeats its 2.0% cost every year. The ten-year path assumes the cap stays in place. A future government, or this one later, can change or remove it.]
]

// ---------------------------------------------------------------- Slide 7
#slide("6 · Recommendation", "Choose B: targeted and temporary")[
  #text(size: 11pt, fill: vu-dark, weight: "bold")[Option B: 0.5% of GDP for 12 months, with a sunset.]

  #head2[Why B]
  - It reaches low-income households and sound energy-intensive SMEs, and it keeps the price signal.
  - It raises the deficit to 2.5% of GDP and debt to 41.7% after one year.
  - It adds 0.3% to output and 0.2 pp to inflation.

  #head2[Why not A]
  A universal cap costs 2.0% of GDP a year and has no end date. The output gap is only -0.5%, so a 2% impulse is four times too large.
]

// ---------------------------------------------------------------- Slide 8
#slide("7 · Breaking news", "Relief on oil, risk on wages")[
  #grid(
    columns: (45%, 1fr),
    column-gutter: 0.6cm,
    [ #fig("assets/oil_path.png", width: 6.2cm) ],
    [
      - Oil at \$90 is 25% below the \$120 peak but 28.6% above the \$70 starting point.
      - Wage deals of 12% and expectations of 8% raise second-round inflation risk.
      - Keep B, narrow the targeting, and review at six months.
    ],
  )
  #note[The direction of the recommendation does not change. The case for A weakens.]
]

// ---------------------------------------------------------------- Slide 9
#slide("8 · Impacts", "A small impulse and contained debt")[
  #vtable(
    (1.9fr, 1fr, 1fr),
    ("Effect after one year", "A: cap", "B: transfers"),
    res.impacts_table.map(r => (r.metric, r.a, r.b)),
    size: 7.6pt,
  )
  - B adds 0.3% to output and 0.2 pp to inflation. Debt reaches 41.7% after one year.
  - A adds 0.8% to output and 0.5 pp to core inflation. Debt reaches 43.2% after one year.
  - B is consistent with a 50 bp ECB bias. A needs about 100 bp.

  #note[The cap lowers measured headline inflation while it is in force. It raises core pressure and creates a rebound on exit.]
]

// ---------------------------------------------------------------- Slide 10
#page(
  margin: 0pt,
  background: image("assets/facets.svg", width: 100%, height: 100%),
)[
  #place(top + left, dx: 0.4cm, dy: 0.25cm, image("assets/vu-logo-white.png", width: 1.7cm))
  #align(center + horizon)[
    #block(width: 12cm)[
      #text(font: display, size: 10pt, fill: gold, tracking: 0.14em)[CASE 2 · FISCAL AND MONETARY POLICY]
      #v(0.4cm)
      #text(font: display, size: 20pt, fill: white, weight: "bold")[Recommendation: B]
      #v(0.35cm)
      #text(size: 9pt, fill: vu-20)[Targeted, temporary, with a sunset.]
      #v(0.2cm)
      #text(size: 8.5pt, fill: vu-20)[Group 2 · hypothetical proposal by the Ministry of Finance]
      #v(0.45cm)
      #text(size: 9pt, fill: gold)[Questions and discussion are welcome.]
    ]
  ]
]
