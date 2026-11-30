"""Blur plates/private info, crop, export WebP. Boxes are fractions (x0,y0,x1,y1) of the original."""
from PIL import Image, ImageFilter, ImageDraw
import os
SRC='/workspace/lead-mkti'; OUT='assets/img'
BLUR={
 'g06':[(.355,.84,.445,.905)],
 'g07':[(.12,.055,.275,.095)],
 'g10':[(.95,.605,1,.66),(0,.90,.15,.96)],
 'g11':[(0,.51,.035,.55),(.10,.505,.135,.535),(.25,.525,.29,.56),(.395,.555,.435,.59),(.84,.57,.895,.615)],
 'g14':[(.185,.435,.235,.47),(.955,.76,1,.91)],
 'g15':[(.665,.435,.765,.555)],
 'g16':[(.50,.595,.59,.675),(.685,.235,.74,.29)],
 'g19':[(.685,.56,.815,.705),(.595,.635,.66,.705)],
 'g21':[(.565,.345,.745,.425)],
 'g23':[(.515,.695,.575,.775),(.595,.415,.655,.455),(.815,.395,.89,.445)],
 'g26':[(.10,.545,.19,.655),(.61,.80,.73,1.0)],
 'g33':[(.775,.565,.845,.715)],
 'g37':[(.725,.53,.77,.565)],
 'g12':[(.17,.28,.36,.37)],
 'g05':[(.85,.07,1,.20),(.10,.46,.32,.64)],
}
CROP={'g39':(0,.07,1,1)}
USE=['g05','g06','g07','g09','g10','g11','g12','g14','g15','g16','g19','g20','g21','g22','g23','g24','g25','g26','g27','g28','g29','g30','g32','g33','g34','g35','g36','g37','g39','g40']
def feather_blur(im,box):
    W,H=im.size;x0,y0,x1,y1=[int(v) for v in (box[0]*W,box[1]*H,box[2]*W,box[3]*H)]
    pad=int(max(x1-x0,y1-y0)*.35)+6
    r=max(10,int((x1-x0)*.18))
    bl=im.filter(ImageFilter.GaussianBlur(r))
    m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
    d.rounded_rectangle([x0,y0,x1,y1],radius=int(min(x1-x0,y1-y0)*.3),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(max(4,pad//3)))
    # strengthen core
    core=Image.new('L',im.size,0);ImageDraw.Draw(core).rectangle([x0,y0,x1,y1],fill=255)
    m=Image.composite(core,m,core)
    return Image.composite(bl,im,m)
os.makedirs(OUT,exist_ok=True)
for n in USE:
    im=Image.open(f'{SRC}/{n}.jpg').convert('RGB')
    for b in BLUR.get(n,[]): im=feather_blur(im,b)
    if n in CROP:
        W,H=im.size;c=CROP[n];im=im.crop((int(c[0]*W),int(c[1]*H),int(c[2]*W),int(c[3]*H)))
    im.save(f'/workspace/garyscarcraft-work/blur_{n}.jpg',quality=85)
    for w in (1600,800):
        j=im.copy()
        if j.width>w: j=j.resize((w,round(j.height*w/j.width)),Image.LANCZOS)
        j.save(f'{OUT}/{n}-{w}.webp','WEBP',quality=80,method=6)
    print(n,im.size)
