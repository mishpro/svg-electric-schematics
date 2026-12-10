# Symbol catalogue

All symbols live in `scripts/schematic.py` and are drawn in millimetres. Terminals are the
points where wires are allowed to meet; the body between them is a no-go area.

| Helper | Symbol | Terminals | Notes |
|---|---|---|---|
| `res(x1,y1,x2,y2,label, dashed)` | resistor | both ends of the span | body 12 mm long, 3.6 mm wide; IEC rectangle (ANSI zig-zag with `style="ansi"`) |
| `cap(x1,y1,x2,y2,label,pol)` | capacitor | both ends | two plates, 2.4 mm gap; `pol=True` adds the `+` mark |
| `diode(x,y,kind,rot,label)` | diode family | (x, y−6) … (x, y+6) | `kind`: `diode`, `schottky`, `zener`, `tvs` |
| `ntc(x1,y1,x2,y2,label)` | thermistor | both ends | resistor + diagonal stroke; mark it as `NTC 10к` |
| `gnd(x,y,rot)` | ground | (x, y) | three decreasing bars; registers a `GND` pin |
| `junction(x,y)` | junction dot | — | use only at 3+ conductor meeting points |
| `nc(x,y)` | no connection | — | a cross at an unused pin |
| `net_flag(x,y,name,direction)` | address label | (x, y) | `direction` = `r`/`l`/`u`/`d`; label both ends of a broken net |
| `block(x1,y1,x2,y2,title,sub)` | module | its own pins via `pin()` | purchased module: only its terminals are drawn |
| `wire(*pts, cls)` | wire | — | `cls="dash"` for optional circuits |

Not shipped as helpers yet (draw with `wire()` + `text()`, or extend the file): battery,
fuse, switch, button, inductor, connector pin/socket. Geometry used in the reference sheets:

- battery: long plate 8 mm, short plate 4 mm, 3 mm apart, `+` near the long plate;
- fuse: 9×3.6 mm rectangle with a line through it;
- switch (SPST): two contact dots 4 mm apart, lever 30° up;
- button (NO): two dots, actuator bar above, 3 mm stem;
- inductor: four 1.5 mm arcs, 12 mm total;
- connector pin/socket: small open square / cup, 2 mm.

## Adding a symbol

1. Draw it in local coordinates, centred on the span, terminals on the x or y axis.
2. Append the body rectangle to `self._bodies` so the through-body check covers it
   (module blocks are covered too: a wire must not cross a block).
3. Append the terminal pair to `self._links`; otherwise wires to it will look dangling.
4. Add a row to this table and one example line to `SKILL.md`.
