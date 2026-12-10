---
name: svg-electric-schematics
description: >
  Draw electrical schematics as SVG: functional, block and wiring diagrams — components,
  nets, labels, junction dots, IEC or ANSI symbols, reproducible millimetre-exact source
  with built-in connectivity checks. Use when the user asks to draw, edit, fix or verify an
  electrical circuit diagram, wiring diagram or electronics block diagram, or needs a
  schematic as an image, SVG or PDF-ready vector file. Not for PCB layout, routing,
  simulation or 3D models.
license: MIT
compatibility: Python 3.10+, no third-party packages; preview PNG needs any headless browser (optional)
---

# SVG electric schematics

Draw a schematic as a small Python script that emits SVG in millimetres. The script is the
source of truth: it can be re-run, diffed, reviewed and fixed, unlike a drawing made by hand.

## When to use

- "draw / sketch / fix / redraw an electrical circuit", "wiring diagram", "block diagram of
  a board", "show how this is connected";
- a schematic must be checked: dangling wires, wires crossing component bodies, duplicate
  net names, pins left unconnected;
- output must be a file (SVG/PNG/PDF) that stays editable.

## When not to use

- PCB layout, trace routing, gerbers — different tool class;
- simulation (SPICE), BOM pricing, 3D enclosures;
- decorative illustrations where electrical correctness is irrelevant.

## Workflow

1. **Collect the netlist.** Ask for (or extract from the request) components and connections.
   Never invent pin numbers, package names or component ratings. If something is unknown, ask
   one short question or mark it as an assumption on the sheet. See `references/accuracy.md`.
2. **Pick the sheet.** Default A4 landscape (297×210 mm), `style="iec"`, no frame and no title
   block unless the user asks. Style rules: `references/style.md`.
3. **Build with `scripts/schematic.py`.** Describe components and wires in a `build.py`; the
   helper returns real pin coordinates, so wires are routed against geometry, not guesses.
4. **Run the checks.** `Sheet.check()` must report `dangling == []` and `through_body == []`.
   Fix every item; warnings about unconnected pins are reported to the user, not silently kept.
5. **Preview.** Render `out.svg` in a headless browser to `out.png` and look at it. Text
   collisions and overlapping symbols do not show up in the checks.
6. **Report.** Give the file paths, the assumption list, and anything not verified against a
   datasheet.

## API in brief

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from schematic import Sheet

s = Sheet(297, 210, style="iec")        # millimetres; style: "iec" | "ansi"
s.block(20, 40, 90, 90, "U1 7805", ["linear"])   # module box; wires may not enter it
s.pin("U1.IN", 20, 55)                  # declare a pin (for the checks)
s.res(120, 40, 120, 60, "R1 10к")       # vertical: x1 == x2 ; horizontal: y1 == y2
s.cap(140, 40, 140, 60, "C1 10мк", pol=True)
s.diode(160, 50, "schottky", rot=90, label="D1")
s.ntc(180, 40, 180, 60, "NTC 10к")
s.gnd(120, 60)                          # earth symbol, counts as a pin "GND"
s.net_flag(200, 50, "5V OUT", "r")      # address label, not a wire by itself
s.wire((90, 55), (120, 55))             # polyline, orthogonal by convention
s.junction(120, 55)                     # dot: wires DO connect here
s.rail((20, 18), (280, 18))             # bus: both ends open by design
s.battery(40, 120, 40, 160, "GB1"); s.fuse(80, 120, 80, 160, "F1")
s.switch(120, 120, 120, 160, "S1"); s.button(160, 120, 160, 160, "SB1")
s.inductor(200, 120, 240, 120, "L1")
s.nc(170, 80)                           # "no connection" cross
s.check()       # {'dangling': [...], 'through_body': [...], 'duplicate_labels': [...],
                #  'unconnected_pins': [...], 'nets': 7, 'isolated_nets': [...],
                #  'text_overlaps': [...]}
s.save("out.svg")
```

Rules the helpers already enforce:

- a component body and a module block are no-go areas — any intersection is reported,
  including a wire that ends inside a block;
- symbols keep a fixed 12 mm body, so long spans stay readable;
- junctions are explicit: crossing without a dot means "not connected";
- dashed lines and dashed bodies mean "optional part of the circuit" (agreed convention).

## Symbol set

Resistor, capacitor (polar/non-polar), diode, Schottky, Zener, TVS, thermistor, inductor
(see `references/symbols.md` for geometry and how to add your own), battery, fuse, switch,
button, ground, junction, no-connect, connector and module block, net label, pin labels.

## Output conventions

- `build.py` + `out.svg` per schematic; keep them together in one folder;
- commit `out.svg` (text, reviewable) and a `out.png` preview when the repo accepts binaries;
- file names: lowercase, hyphenated, no spaces.

## Pitfalls seen in real work

- a wire that runs *through* a resistor body instead of to its pin — the checker catches it;
- a dashed pull-up left floating at the MCU pin with no source label — label both ends;
- duplicated label `GPIO25` next to a pin already named `GPIO25` — keep one;
- "0 Ω resistor" is a jumper; say so in the notes instead of drawing a wire;
- NTC looks like a crossed-out resistor; it is a thermistor (diagonal + `-t°`).
