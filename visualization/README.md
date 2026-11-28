# Explore the permutation torus

Open `index.html` in a browser. It runs offline with the complete grid embedded. Use the row and column controls to inspect an exact window. The rotatable torus is a schematic with a sampled long direction. The window table prints the actual entries in order and appends the missing symbol.

The initial window starts at (839, 5) in zero-based indexing. It crosses both seams and yields (5, 6, 4, 3, 1, 2, 7).

Run `python3 visualization/render.py` from a source checkout with Python 3.9 or newer and Pillow to regenerate the HTML, GIF and offline ZIP. The interactive HTML and ZIP need only a browser.
