# Recolour any background into the flat-vector palette (owner, 3 Dec 2026): luminance -> navy/indigo/gold gradient map + soft edge vignette.
# Use: style(PIL image) -> 1920x1080 RGB. The __main__ block batch-converts a folder of "Abstract N" files and makes a preview sheet.
import sys,glob,re,os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
STOPS=[(0,'#0B1230'),(.35,'#2E3770'),(.6,'#3A2E6E'),(.82,'#D68408'),(1,'#FFD58A')]
def hx(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
xs=np.array([s for s,_ in STOPS]); cs=np.stack([hx(c) for _,c in STOPS])
LUT=np.stack([np.interp(np.linspace(0,1,256),xs,cs[:,k]) for k in range(3)],1)
def style(im):
    im=im.convert('RGB'); im=im.resize((1920,1080),Image.LANCZOS) if im.size!=(1920,1080) else im
    a=np.asarray(im,float); L=(a@[.299,.587,.114]).clip(0,255)
    lo,hi=np.percentile(L,1),np.percentile(L,99.5)
    L=((L-lo)/max(hi-lo,1)).clip(0,1)*.92                      # stretch, keep top highlights from blowing out
    out=LUT[(L*255).astype(int)]
    yy,xx=np.mgrid[0:1080,0:1920]; r=np.hypot((xx-960)/960,(yy-540)/540)
    out*= (1-.45*np.clip(r-.55,0,1)**1.5)[...,None]             # dark edge vignette (flat-vector look)
    return Image.fromarray(out.clip(0,255).astype(np.uint8))
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
    fs=sorted(glob.glob(src+'/*'),key=lambda f:int(re.search(r'Abstract (\d+)',f).group(1)))
    cw,ch,n=192,108,10
    for half in (0,1):
        sh=Image.new('RGB',(n*cw,5*(ch+18)),(255,255,255)); d=ImageDraw.Draw(sh)
        for i,f in enumerate(fs[half*50:(half+1)*50]):
            num=int(re.search(r'Abstract (\d+)',f).group(1)); s=style(Image.open(f)); s.save(f'{dst}/abstract-{num:03d}.jpg',quality=90)
            x,y=(i%n)*cw,(i//n)*(ch+18); sh.paste(s.resize((cw-4,ch-4)),(x+2,y+2)); d.text((x+4,y+ch),str(num),fill=(0,0,0))
        sh.save(f'styled_{half}.png')
