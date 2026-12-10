# Style rules

## Sheet

- Millimetres, 1:1. Default A4 landscape (297×210); A3 (420×297) when a sheet has more than
  ~25 components; A2 (594×420) for full board wiring with several modules.
- No frame and no title block by default. Add a one-line header (`svg-electric-schematics`,
  title, date) at the top-left. A ГОСТ/ISO frame is opt-in, never default.
- Content margins: 6 mm from the edges.

## Lines

| Element | Width | Notes |
|---|---|---|
| Wire | 0.35 mm | orthogonal only, 90° bends |
| Component body | 0.5 mm | rectangle, triangle, plates |
| Module block | 0.6 mm | double line optional |
| Thin/auxiliary | 0.25 mm | NTC stroke, pin ticks |
| Dashed | 0.35 mm, 1.4/1.0 | optional circuit, mechanical link |

- Junction: filled circle r = 0.8 mm, **only** where three or more conductors meet.
- Crossing without a dot = not connected. Never rely on this for power nets; route rails.

## Symbols

- IEC by default: resistor is a 9×3.6 mm rectangle, body 12 mm along the wire.
- ANSI (`style="ansi"`): resistor is a zig-zag, same 12 mm span.
- Ground: vertical stub 3 mm + three decreasing horizontal bars.
- Pin names are written **inside** the block, next to the edge, 1.9 mm font.
- Reference designators (`R1`, `C3`, `U2`) and values go next to the symbol, values rotated
  along vertical parts.

## Text

- Font: DejaVu Sans / Liberation Sans, black.
- Sizes: pin 1.9, value 1.9, net label 2.2 bold, block title 2.6 bold, section 3.0 bold.
- Sheet language = user's language. Keep `SKILL.md` and code in English.
- Units in values: `10к`, `4.7 мкФ`, `5V`, `3V3`; do not mix `uF` and `мкФ` on one sheet.

## Nets and labels

- Rails (GND, 3V3, 5V) are drawn as horizontal or vertical buses, not as scattered labels.
- Address labels (`net_flag`) mark a net where the wire is interrupted. Label **both** ends,
  and write the destination at the source: `STAT1 → GPIO25`, `← STAT1`.
- Do not duplicate a label that repeats the pin name at the same point.
- Optional circuits (populated only if a module exposes pads): dashed wires **and** dashed
  component bodies, plus one note explaining when they are installed.

## Blocks (purchased modules)

- A module is a rectangle with its own pin names; its internals are not drawn.
- Write the module name and the pin list inside; leave the middle empty rather than filling
  it with decoration.
- Note on the sheet that the clone's pinout and pad availability must be checked on the board.
