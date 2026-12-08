# Label lock: re-project the exact flat pack art onto a pack face in an AI image (4-point perspective),
# keeping the AI image's light by multiplying with its smoothed relative luminance.
#
# USAGE
#   python3 -I label_lock.py TARGET ART OUT  TLx,TLy TRx,TRy BRx,BRy BLx,BLy
#   e.g. python3 -I label_lock.py founder-out/S01_t2_G.png ../../renders/textures/carton_variety_front.png \
#            locked/S01_t2_G_locked.png 412,388 690,402 676,812 398,798
#
# INPUT EXPECTATIONS (founder outputs from the Gemini app or Flow, see ../founder-kit/KIT.md)
#   TARGET  The original download (PNG/JPG/WebP, any size, RGB or RGBA; alpha is dropped). Never a screenshot,
#           never a re-saved or cropped copy: work on a copy, keep the original untouched in founder-out/.
#   ART     The flat front art for the SAME face and flavour, from art/renders/textures/:
#             carton front -> carton_<variety|nimbu|orange|aampanna>_front.png (1800x2520, ratio 5:7)
#             sachet front -> stick_<nimbu|orange|aampanna>_front.png (1080x3600, ratio 3:10)
#           Use the full-size texture, not the small JPEG in founder-kit/refs/.
#   CORNERS Pixel coordinates in TARGET of the visible face's four corners, in this order:
#           top-left, top-right, bottom-right, bottom-left AS PRINTED on the art (so if the pack is upside
#           down in the picture, "top-left" is the art's top-left, wherever it lands). Read them in any
#           image viewer that shows cursor position (GIMP, Photoshop, Preview inspector), at 100% zoom.
#   FACE    Must be flat and fully visible: carton fronts, or sachets lying flat. Fingers or objects over the
#           face get painted over by the art (fix by hand: mask the fingers back from TARGET). Curved or
#           bent sachets (held, torn) do NOT lock well: check the word by eye and reject if it is wrong.
#           The model's face shape must roughly match the art ratio; if the AI drew a wider or squatter
#           box, the warp will stretch the art: reject that try instead of locking it.
#   OUT     Written as PNG at TARGET's size. Then: compare at 100% with ART (every word, ring fill level,
#           colour block order, veg mark), do a grade pass (the locked face often reads too bright), and log
#           the file in art/image-licence-log.csv as an ai-composite, internal concept only.
# Shading is clipped to 0.7..1.15 of the art and blurred (radius ~ width/60) so the AI's wrong letters
# do not print through; strong hard-light patterns on the face are softened as a result.
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
if len(sys.argv)!=8: sys.exit(__doc__ or 'usage: label_lock.py TARGET ART OUT TL TR BR BL (see header)')
tgt=Image.open(sys.argv[1]).convert('RGB'); art=Image.open(sys.argv[2]).convert('RGB')
pts=[tuple(map(float,p.split(','))) for p in sys.argv[4:8]]
W,H=tgt.size; aw,ah=art.size
src=[(0,0),(aw,0),(aw,ah),(0,ah)]
def coeffs(dst,src):  # PIL wants mapping from output(dst) to input(src)
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A+= [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
    return np.linalg.solve(np.array(A),np.array(B)).tolist()
warped=art.transform((W,H),Image.PERSPECTIVE,coeffs(pts,src),Image.BICUBIC)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon(pts,fill=255)
# shading from the AI image, low-pass so its (wrong) letters don't print through
r=max(2,W/60)
L=np.asarray(tgt.convert('L').filter(ImageFilter.GaussianBlur(r)),dtype=np.float32)
A=np.asarray(warped.convert('L').filter(ImageFilter.GaussianBlur(r)),dtype=np.float32)
m=np.asarray(mask)>0
# light = target luminance / art luminance, both low-passed: removes albedo, keeps the scene's light falloff
shade=np.clip(L/np.maximum(A,1),0.7,1.15)
shade=np.asarray(Image.fromarray(np.clip(shade*100,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r*2)),dtype=np.float32)/100
shade=shade[...,None]
out=np.asarray(tgt,dtype=np.float32).copy()
wa=np.asarray(warped,dtype=np.float32)*shade
out[m]=wa[m]
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(sys.argv[3])
print('ok',sys.argv[3])
