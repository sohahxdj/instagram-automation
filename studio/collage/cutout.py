# Cut subjects out of photos: python3 cutout.py outdir in1.jpg in2.jpg ...   (BiRefNet model in ~/.u2net)
import sys, os, numpy as np
from PIL import Image
from rembg import remove, new_session
out = sys.argv[1]; s = new_session(os.environ.get('CUT_MODEL', 'birefnet-general'))
for f in sys.argv[2:]:
    im = Image.open(f).convert('RGB'); im.thumbnail((1700, 1700))
    r = remove(im, session=s, post_process_mask=False)
    bb = Image.fromarray((np.array(r)[..., 3] > 20).astype('uint8') * 255).getbbox()
    r.crop(bb).save(os.path.join(out, os.path.basename(f).rsplit('.', 1)[0] + '.png')); print(f, bb, flush=True)
