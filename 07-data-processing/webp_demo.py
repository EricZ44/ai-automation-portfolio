"""Conversión reproducible de imágenes sintéticas en un directorio nuevo."""

import argparse
import hashlib
import json
import tempfile
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


def make_originals(root):
    root.mkdir()
    photo = Image.new("RGB", (640, 320), "#f0eee7")
    ImageDraw.Draw(photo).rectangle((40, 40, 600, 280), fill="#214f69")
    photo.save(root / "figura.jpg")
    overlay = Image.new("RGBA", (240, 120), (0, 0, 0, 0))
    ImageDraw.Draw(overlay).ellipse((12, 12, 228, 108), fill=(255, 120, 30, 255))
    overlay.save(root / "transparencia.png")
    return sorted(root.iterdir())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def convert(source, output, widths=(160, 320)):
    output.mkdir(exist_ok=True)
    records = []
    with Image.open(source) as opened:
        original = ImageOps.exif_transpose(opened)
        mode = "RGBA" if original.has_transparency_data else "RGB"
        original = original.convert(mode)
        for width in widths:
            if type(width) is not int or width < 1:
                raise ValueError("El ancho debe ser un entero positivo")
            resized = original.copy()
            resized.thumbnail((width, original.height), Image.Resampling.LANCZOS)
            encoded = BytesIO()
            resized.save(encoded, "WEBP", quality=85)
            data = encoded.getvalue()
            destination = output / f"{source.name}-{width}.webp"
            unchanged = destination.is_file() and destination.read_bytes() == data
            if not unchanged:
                destination.write_bytes(data)
            records.append({
                "file": destination.name,
                "dimensions": list(resized.size),
                "bytes": len(data),
                "status": "unchanged" if unchanged else "written",
            })
    return records


def run(root):
    sources = make_originals(root / "originals")
    source_hashes = {source: sha256(source) for source in sources}
    output = root / "webp"
    first = [record for source in sources for record in convert(source, output)]
    second = [record for source in sources for record in convert(source, output)]
    return {
        "originales_preservados": all(sha256(path) == digest for path, digest in source_hashes.items()),
        "primera_ejecucion": first,
        "segunda_ejecucion_sin_reescrituras": sum(record["status"] == "unchanged" for record in second),
        "archivos_webp": len(list(output.glob("*.webp"))),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Directorio de salida nuevo y opcional")
    args = parser.parse_args()
    if args.output is not None:
        args.output.mkdir(parents=True, exist_ok=False)
        result = run(args.output)
    else:
        with tempfile.TemporaryDirectory() as directory:
            result = run(Path(directory))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
