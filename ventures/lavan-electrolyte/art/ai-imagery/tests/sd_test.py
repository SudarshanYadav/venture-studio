# AI-imagery CPU test: (A) pixel-locked pack + AI-generated surroundings, (B) whole-image AI pass (shows label drift).
import sys, time, torch
from PIL import Image, ImageFilter
from diffusers import StableDiffusionInpaintPipeline
SRC='/home/user/venture-studio/ventures/lavan-electrolyte/art/renders/png/R8_catalogue-cutout_render.png'
OUT='/home/user/venture-studio/ventures/lavan-electrolyte/art/ai-imagery/tests/'
torch.set_num_threads(4)
full=Image.open(SRC).convert('RGB')
X0,Y0,S=340,420,1350           # crop square containing the carton
crop=full.crop((X0,Y0,X0+S,Y0+S))
box=(620-X0,488-Y0,1408-X0,1552-Y0)  # carton bbox inside crop (from gridded thumbnail)
N=640; k=N/S
pipe=StableDiffusionInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',
    variant='fp16',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False)
small=crop.resize((N,N),Image.LANCZOS)
prompt=("photograph of a pale oak wooden desk by a window, soft morning daylight from the left, "
        "a plain steel tumbler in the background, shallow depth of field, natural, editorial product photography, 85mm")
neg="text, logo, letters, watermark, people, hands, cartoon, illustration, oversaturated, blurry product"
# --- Test A: mask everything except the carton
m=Image.new('L',(N,N),255)
from PIL import ImageDraw
ImageDraw.Draw(m).rectangle([int(box[0]*k)+2,int(box[1]*k)+2,int(box[2]*k)-2,int(box[3]*k)-2],fill=0)
for seed in (11,23):
    t=time.time()
    g=torch.Generator().manual_seed(seed)
    r=pipe(prompt=prompt,negative_prompt=neg,image=small,mask_image=m,num_inference_steps=25,guidance_scale=7.0,
           height=N,width=N,generator=g).images[0]
    r.save(OUT+f'A{seed}_raw-model-output_ai.png')
    # paste back exact pack pixels at full crop resolution
    big=r.resize((S,S),Image.LANCZOS)
    pm=Image.new('L',(S,S),0); ImageDraw.Draw(pm).rectangle(box,fill=255); pm=pm.filter(ImageFilter.GaussianBlur(1.5))
    big.paste(crop,(0,0),pm)
    big.save(OUT+f'A{seed}_pack-pasted-back_ai-composite.png')
    print('A',seed,round(time.time()-t),'s',flush=True)
# --- Test B: let the model repaint the whole frame incl. the pack (strength 0.45)
t=time.time()
g=torch.Generator().manual_seed(11)
r=pipe(prompt=prompt,negative_prompt=neg,image=small,mask_image=Image.new('L',(N,N),255),strength=0.45,
       num_inference_steps=40,guidance_scale=7.0,height=N,width=N,generator=g).images[0]
r.save(OUT+'B11_whole-frame-repaint_ai.png')
small.save(OUT+'B_input-render-640.png')
print('B',round(time.time()-t),'s',flush=True)
