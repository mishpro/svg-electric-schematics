"""Regression tests for the checks in scripts/schematic.py.

Run with:  python3 -m unittest discover -s tests -v
No third-party packages; pytest also collects these if installed.
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from schematic import Sheet  # noqa: E402


class DanglingTests(unittest.TestCase):
    def test_open_wire_is_reported(self):
        s = Sheet(100, 60)
        s.wire((10, 10), (40, 10))
        self.assertEqual(len(s.check()["dangling"]), 2)

    def test_two_wires_meeting_are_connected(self):
        s = Sheet(100, 60)
        s.wire((10, 10), (40, 10))
        s.wire((40, 10), (40, 30))
        dangling = s.check()["dangling"]
        self.assertNotIn((40.0, 10.0), dangling)      # the corner is connected
        self.assertEqual(len(dangling), 2)            # the two free ends are not

    def test_wire_ending_on_pin_is_connected(self):
        s = Sheet(100, 60)
        s.pin("U1.IN", 10, 10)
        s.wire((10, 10), (40, 10))
        self.assertEqual(s.check()["dangling"], [(40.0, 10.0)])

    def test_net_flag_stub_is_not_dangling(self):
        s = Sheet(100, 60)
        s.net_flag(10, 10, "VIN", "r")
        self.assertEqual(s.check()["dangling"], [])

    def test_rail_ends_are_not_dangling(self):
        s = Sheet(100, 60)
        s.rail((10, 10), (90, 10))
        self.assertEqual(s.check()["dangling"], [])


class BodyTests(unittest.TestCase):
    def test_resistor_leads_are_not_through_body(self):
        s = Sheet(100, 60)
        s.res(50, 10, 50, 30)
        self.assertEqual(s.check()["through_body"], [])

    def test_wire_through_resistor_is_reported(self):
        s = Sheet(100, 60)
        s.res(50, 10, 50, 30)
        s.wire((50, 0), (50, 40))
        self.assertNotEqual(s.check()["through_body"], [])

    def test_partial_penetration_into_block_is_reported(self):
        s = Sheet(100, 60)
        s.block(40, 20, 80, 40, "U1")
        s.wire((60, 10), (60, 30))          # ends inside the block
        self.assertNotEqual(s.check()["through_body"], [])

    def test_wire_touching_block_edge_is_fine(self):
        s = Sheet(100, 60)
        s.block(40, 20, 80, 40, "U1")
        s.wire((60, 10), (60, 20))          # stops on the edge
        self.assertEqual(s.check()["through_body"], [])


class NetTests(unittest.TestCase):
    def test_isolated_pin_is_reported(self):
        s = Sheet(100, 60)
        s.pin("U1.A", 10, 10)
        s.wire((10, 10), (30, 10))
        s.pin("U2.B", 60, 10)
        s.wire((60, 10), (80, 10))
        self.assertTrue(s.check()["isolated_nets"])

    def test_connected_pins_are_one_net(self):
        s = Sheet(100, 60)
        s.pin("U1.A", 10, 10)
        s.pin("U2.B", 40, 10)
        s.wire((10, 10), (40, 10))
        r = s.check()
        self.assertEqual(r["isolated_nets"], [])
        self.assertGreaterEqual(r["nets"], 1)


class TextTests(unittest.TestCase):
    def test_label_straddling_block_edge_is_reported(self):
        s = Sheet(100, 60)
        s.block(20, 20, 60, 40, "U1")
        s.text(58, 30, "straddles the right edge")
        self.assertTrue(s.check()["text_overlaps"])

    def test_pin_name_inside_block_is_fine(self):
        s = Sheet(100, 60)
        s.block(20, 20, 80, 50, "U1")
        s.text(30, 30, "inside")
        self.assertEqual(s.check()["text_overlaps"], [])


class JunctionTests(unittest.TestCase):
    def test_junction_off_wire_is_reported(self):
        s = Sheet(100, 60)
        s.wire((10, 10), (40, 10))
        s.junction(25, 30)
        self.assertTrue(s.check()["junction_off_wire"])

    def test_junction_on_wire_is_fine(self):
        s = Sheet(100, 60)
        s.wire((10, 10), (40, 10))
        s.junction(25, 10)
        self.assertEqual(s.check()["junction_off_wire"], [])


class FlagTests(unittest.TestCase):
    def test_flag_stub_over_wire_is_reported(self):
        s = Sheet(100, 60)
        s.wire((10, 20), (40, 20))
        s.net_flag(40, 20, "X", "l")        # stub runs back along the wire
        self.assertTrue(s.check()["flag_on_wire"])

    def test_flag_away_from_wire_is_fine(self):
        s = Sheet(100, 60)
        s.wire((10, 20), (40, 20))
        s.net_flag(40, 20, "X", "r")
        self.assertEqual(s.check()["flag_on_wire"], [])


class LayoutTests(unittest.TestCase):
    def test_symbol_body_inside_block_is_reported(self):
        s = Sheet(100, 60)
        s.block(30, 20, 80, 50, "U1")
        s.cap(40, 20, 40, 40)               # body sits inside the block
        self.assertTrue(s.check()["body_overlap"])

    def test_free_label_inside_block_is_reported(self):
        s = Sheet(100, 60)
        s.block(20, 20, 80, 50, "U1")
        s.text(40, 35, "32", cls="net")
        self.assertTrue(s.check()["text_in_block"])

    def test_pin_name_inside_block_is_fine(self):
        s = Sheet(100, 60)
        s.block(20, 20, 80, 50, "U1")
        s.text(24, 40, "IN", cls="pin")
        self.assertEqual(s.check()["text_in_block"], [])

    def test_text_outside_margins_is_reported(self):
        s = Sheet(100, 60)
        s.text(2, 55, "edge", cls="tiny")
        self.assertTrue(s.check()["text_out_of_sheet"])


class TextOnWireTests(unittest.TestCase):
    def test_note_over_wire_is_reported(self):
        s = Sheet(100, 60)
        s.wire((10, 30), (90, 30))
        s.text(20, 32, "note", cls="tiny")
        self.assertTrue(s.check()["text_on_wire"])

    def test_note_in_empty_band_is_fine(self):
        s = Sheet(100, 60)
        s.wire((10, 30), (90, 30))
        s.text(20, 45, "note", cls="tiny")
        self.assertEqual(s.check()["text_on_wire"], [])


if __name__ == "__main__":
    unittest.main()
