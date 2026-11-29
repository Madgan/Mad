# paste walk shots side by side into one sheet: python3 c5_sheet.py <dir> <out.png> [cols]
import sys, glob
from PIL import Image
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 99
fs = sorted(glob.glob(d + '/s*.png')); ims = [Image.open(f) for f in fs]
w, h = ims[0].size; g = 12; cols = min(cols, len(ims)); rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (cols * w + (cols - 1) * g, rows * h + (rows - 1) * g), (40, 40, 40))
for i, im in enumerate(ims): S.paste(im, ((i % cols) * (w + g), (i // cols) * (h + g)))
S.save(out, optimize=True); print(out, S.size)
