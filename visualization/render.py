"""Build the offline HTML and animated GIF from the verified plain grid."""
import json
import math
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
GRID = [[int(cell) for cell in row.split()]
        for row in (HERE.parent / "object" / "torus.txt").read_text().splitlines()]
PALETTE = ("#ed8e76", "#f0c36d", "#8ec8a2", "#7eb8e8", "#bda7ee", "#f0a3c9", "#e0ebf6")


def project(u, v, angle):
    t, s = math.tau * u + angle, math.tau * v
    radius = 145 + 58 * math.cos(s)
    x, y, z = radius * math.cos(t), radius * math.sin(t), 58 * math.sin(s)
    return 260 + x, 158 + .58 * y - .82 * z


def render_frame(index):
    angle = math.tau * index / 48
    image = Image.new("RGB", (520, 350), "#182337")
    draw = ImageDraw.Draw(image)
    for c in range(6):
        line = [project(r / 96, c / 6, angle) for r in range(97)]
        draw.line(line, fill="#65a9da" if c == 0 else "#55708a", width=2)
    for r in range(36):
        line = [project(r / 36, c / 48, angle) for c in range(49)]
        draw.line(line, fill="#65a9da" if r == 0 else "#344b65")
    for a, row in enumerate((839, 0)):
        for column in (5, 0, 1):
            x, y = project(row / 840, column / 6, angle)
            x, y = x + (7 if a else -7), y + (6 if a else -6)
            draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=PALETTE[GRID[row][column] - 1])
    draw.text((21, 310), "840 x 6 permutation torus | 2 x 3 window across both seams", fill="#f0f3f8")
    draw.text((21, 327), "Origin (839,5):  5 6 4 / 3 1 2  |  missing symbol 7", fill="#bac9dd")
    return image


if __name__ == "__main__":
    template = (HERE / "guide.template.html").read_text()
    guide = template.replace("__GRID_DATA__", json.dumps(GRID, separators=(",", ":")))
    (HERE / "index.html").write_text(guide)
    frames = [render_frame(index) for index in range(48)]
    frames[0].save(HERE / "torus.gif", save_all=True, append_images=frames[1:], duration=70, loop=0)
    with ZipFile(HERE / "torus-explorer.zip", "w") as archive:
        for name in ("index.html", "README.md"):
            entry = ZipInfo(name, (2026, 11, 28, 0, 0, 0))
            archive.writestr(entry, (HERE / name).read_bytes(), compress_type=ZIP_DEFLATED)
