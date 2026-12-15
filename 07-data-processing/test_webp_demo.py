import tempfile
import unittest
from pathlib import Path

from PIL import Image

from webp_demo import convert, make_originals, run, sha256


class WebpTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_conversion_preserves_originals_and_is_idempotent(self):
        result = run(self.root)
        self.assertTrue(result["originales_preservados"])
        self.assertEqual(result["segunda_ejecucion_sin_reescrituras"], 4)
        self.assertEqual(result["archivos_webp"], 4)

    def test_dimensions_alpha_and_no_rewrite(self):
        original = make_originals(self.root / "originals")[1]
        output = self.root / "webp"
        original_hash = sha256(original)
        first = convert(original, output)
        self.assertEqual([item["dimensions"] for item in first], [[160, 80], [240, 120]])
        variant = output / first[1]["file"]
        original_mtime = variant.stat().st_mtime_ns
        with Image.open(variant) as image:
            self.assertEqual(image.format, "WEBP")
            self.assertEqual(image.getpixel((0, 0))[3], 0)
            self.assertEqual(image.getpixel((120, 60))[3], 255)
        self.assertEqual([item["status"] for item in convert(original, output)], ["unchanged"] * 2)
        self.assertEqual(variant.stat().st_mtime_ns, original_mtime)
        self.assertEqual(sha256(original), original_hash)

    def test_no_resize_above_source_dimensions_and_no_exif(self):
        source = self.root / "foto.jpg"
        exif = Image.Exif()
        exif[274] = 6
        exif[270] = "metadato ficticio"
        Image.new("RGB", (120, 80)).save(source, exif=exif)
        output = self.root / "webp"
        record = convert(source, output, (320,))[0]
        with Image.open(output / record["file"]) as result:
            self.assertEqual(result.size, (80, 120))
            self.assertEqual(len(result.getexif()), 0)
