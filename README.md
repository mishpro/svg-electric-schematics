# svg-electric-schematics

An agent skill for drawing electrical schematics as SVG — functional, block and wiring
diagrams — from a small Python script in millimetres, with built-in connectivity checks.

Why a script instead of a drawing tool: the schematic stays reviewable and fixable. Change a
value, re-run, and the sheet is regenerated; the checker catches dangling wires and wires that
run through a component body.

## Install

```bash
npx skills add mishpro/svg-electric-schematics -g -y
```

No Python packages required: Python 3.10+ and the standard library only. A PNG preview needs a
headless browser (optional).

## Quick start

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from schematic import Sheet

s = Sheet(160, 90)
s.net_flag(10, 20, "VIN 12V", "r")
s.wire((16, 20), (60, 20))
s.res(60, 20, 60, 44, "R1 10к")
s.junction(60, 50)
s.res(60, 50, 60, 74, "R2 10к")
s.gnd(60, 74)
s.wire((60, 50), (96, 50))
s.net_flag(96, 50, "ADC", "r")
print(s.check())          # dangling / through_body / duplicate_labels / unconnected_pins
s.save("out.svg")
```

## Examples

| Example | What it shows |
|---|---|
| [`examples/divider`](examples/divider) | smallest complete sheet: two resistors, net labels, ground |
| [`examples/rc-regulator`](examples/rc-regulator) | module block, input/output capacitors, LED indicator |
| [`examples/i2c-sensor`](examples/i2c-sensor) | two blocks, I²C pull-ups, decoupling, rails |

Each folder has `build.py`, `out.svg` and `out.png`.

## Rails and labels

| Helper | Meaning |
|---|---|
| `wire((x1,y1),(x2,y2))` | a conductor between two points; both ends must reach a pin, another wire or a flag |
| `rail((x1,y1),(x2,y2))` | a bus (GND, 3V3, 5V). **Both ends are open by design** and never reported as dangling |
| `net_flag(x,y,name,dir)` | an address label: a 6 mm stub plus text. The stub must **not** lie on a wire — otherwise the wire looks like it ends at the text. Put the flag where the wire stops, pointing away from it |
| `junction(x,y)` | a filled dot meaning "these conductors connect". It must sit on a wire; a dot in empty space is reported |

A net is continued across the sheet by repeating the same `net_flag` name. Label both ends and
write the destination at the source (`STAT1 → GPIO25`, `← STAT1`).

## What it checks

`Sheet.check()` returns four lists:

- `dangling` — a wire end that reaches neither a pin nor another wire;
- `through_body` — a wire that crosses a component body instead of terminating on its pin;
- `duplicate_labels` — the same address label used in two places on unrelated nets;
- `unconnected_pins` — declared pins with no wire (reported, not fatal);
- `nets`, `isolated_nets` — connected groups of pins; a group with a single pin is suspicious;
- `text_overlaps` — a label that straddles a component edge or collides with another label.

Tests for the checks themselves: `python3 -m unittest discover -s tests -v` (13 cases, no
dependencies).

## What it does not do

PCB layout, circuit simulation, BOM sourcing, 3D. Use KiCad/CircuiTikZ for those.

## Licence

MIT, © 2026 mishpro.
