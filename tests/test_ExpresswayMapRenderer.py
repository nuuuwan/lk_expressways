import struct
import tempfile
import unittest
from pathlib import Path

from lk_expressways import ExpresswayMapRenderer


class TestExpresswayMapRenderer(unittest.TestCase):
    def test_render_writes_png_with_requested_dimensions(self):
        root = Path(__file__).parents[1]
        renderer = ExpresswayMapRenderer(root / "data")
        with tempfile.TemporaryDirectory() as folder:
            output = renderer.render(Path(folder) / "map.png", 300, 400)
            content = output.read_bytes()
        self.assertEqual(content[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", content[16:24]), (300, 400))

    def test_completion_dates_use_full_year_and_month(self):
        renderer = ExpresswayMapRenderer("data")
        self.assertEqual(renderer._format_completion("2030-05"), "2030 May")
        self.assertEqual(renderer._format_completion("mid-2028"), "2028 June")
