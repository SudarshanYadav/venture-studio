# Label lock: re-project the exact flat pack art onto a pack face in an AI image (4-point perspective),
# keeping the AI image's light by multiplying with its smoothed relative luminance.
# usage: label_lock.py target.png art.png out.png x0,y0 x1,y1 x2,y2 x3,y3   (TL TR BR BL corners of the face)
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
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
