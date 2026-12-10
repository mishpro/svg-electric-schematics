"""Voltage divider — smallest complete example."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from schematic import Sheet

s = Sheet(160, 90, style="iec", lang="en")
s.text(6, 8, "Resistive divider (12 V → ADC)", cls="sec")

s.net_flag(10, 20, "VIN 12V", "r")
s.wire((16, 20), (60, 20))
s.res(60, 20, 60, 44, "R1 10к")          # vertical
s.junction(60, 50)
s.res(60, 50, 60, 74, "R2 10к")
s.gnd(60, 74)
s.wire((60, 50), (96, 50))
s.net_flag(96, 50, "ADC", "r")

r = s.check()
assert not r["dangling"] and not r["through_body"], r
out = pathlib.Path(__file__).with_name("out.svg")
s.save(str(out))
print("wrote", out, "| unconnected:", r["unconnected_pins"])
