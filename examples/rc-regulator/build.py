"""Linear regulator with input/output capacitors and an LED indicator."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from schematic import Sheet

s = Sheet(200, 110, style="iec", lang="en")
s.text(6, 8, "5 V linear regulator", cls="sec")

# input
s.net_flag(10, 30, "VIN 9V", "r")
s.wire((16, 30), (40, 30))
s.junction(28, 30)
s.cap(28, 30, 28, 62, "C1 10мк")
s.gnd(28, 62)

# regulator block
s.block(40, 20, 96, 56, "U1 7805", ["linear, 1 A"])
s.pin("U1.IN", 40, 30)
s.pin("U1.GND", 56, 56)
s.pin("U1.OUT", 96, 30)
s.wire((56, 56), (56, 62))
s.gnd(56, 62)

# output + indicator
s.wire((96, 30), (140, 30))
s.junction(112, 30)
s.cap(112, 30, 112, 62, "C2 10мк")
s.gnd(112, 62)

s.junction(128, 30)
s.res(128, 30, 128, 44, "R1 1к")
s.diode(128, 52, "diode", 90, "D1 LED")
s.gnd(128, 60)

s.net_flag(140, 30, "5V OUT", "r")

r = s.check()
assert not r["dangling"] and not r["through_body"], r
out = pathlib.Path(__file__).with_name("out.svg")
s.save(str(out))
print("wrote", out, "| unconnected:", r["unconnected_pins"])
