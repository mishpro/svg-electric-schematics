"""MCU + I2C sensor: pull-ups, decoupling, address labels."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from schematic import Sheet

s = Sheet(220, 130, style="iec", lang="en")
s.text(6, 8, "MCU + I²C sensor", cls="sec")

# rails
s.wire((14, 18), (206, 18)); s.text(14, 16, "3V3", cls="net")
s.wire((14, 118), (206, 118)); s.gnd(110, 118)

# MCU
s.block(24, 34, 84, 96, "U1 MCU", ["I²C master"])
s.pin("U1.3V3", 34, 34); s.wire((34, 34), (34, 18))
s.pin("U1.GND", 46, 96); s.wire((46, 96), (46, 118))
s.pin("U1.SDA", 84, 60); s.pin("U1.SCL", 84, 72)
s.text(80, 61, "SDA", cls="pin", anchor="end")
s.text(80, 73, "SCL", cls="pin", anchor="end")

# sensor
s.block(140, 34, 196, 96, "U2 sensor", ["I²C, 0x48"])
s.pin("U2.3V3", 150, 34); s.wire((150, 34), (150, 18))
s.pin("U2.GND", 160, 96); s.wire((160, 96), (160, 118))
s.pin("U2.SDA", 140, 60); s.pin("U2.SCL", 140, 72)

# I2C lines with pull-ups
s.wire((84, 60), (140, 60))
s.wire((84, 72), (140, 72))
s.junction(100, 60); s.res(100, 18, 100, 60, "R1 4.7к")
s.junction(108, 72); s.res(108, 18, 108, 72, "R2 4.7к")

# decoupling (left of the MCU, not over the block)
s.junction(19, 18); s.cap(19, 18, 19, 30, "C1 100н"); s.gnd(19, 30)

r = s.check()
assert not r["dangling"] and not r["through_body"], r
out = pathlib.Path(__file__).with_name("out.svg")
s.save(str(out))
print("wrote", out, "| unconnected:", r["unconnected_pins"])
