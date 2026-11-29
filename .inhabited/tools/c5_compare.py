# before/after sheet: row 1 = before walk shots, row 2 = after walk shots, labelled, scaled.
# usage: python3 c5_compare.py <before_dir> <after_dir> <out.png> <scale> [first_index] [count]
import sys, glob
from PIL import Image, ImageDraw
bd, ad, out, sc = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
a0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0; n = int(sys.argv[6]) if len(sys.argv) > 6 else 99
def load(d):
    return [Image.open(f).convert('RGB') for f in sorted(glob.glob(d + '/s*.png'))[a0:a0 + n]]
B, A = load(bd), load(ad)
w, h = B[0].size; w2, h2 = int(w * sc), int(h * sc); g = 8; lab = 26
cols = max(len(B), len(A))
S = Image.new('RGB', (cols * (w2 + g) - g, 2 * (h2 + lab) + g), (250, 250, 250))
d = ImageDraw.Draw(S)
for r, (name, ims) in enumerate((('BEFORE (build 4)', B), ('AFTER (rebuild 4)', A))):
    y = r * (h2 + lab + g); d.text((4, y + 6), name, fill=(20, 20, 20))
    for i, im in enumerate(ims): S.paste(im.resize((w2, h2), Image.LANCZOS), (i * (w2 + g), y + lab))
S.save(out, optimize=True); print(out, S.size)
