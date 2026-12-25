# materiaux des interieurs, ajoutes sous les 8 tuiles des batiments (256 px chacune). Alpha bas = lumineux.
import numpy as np,random
from PIL import Image,ImageDraw,ImageFilter
S=256
def grain(im,k=9,g=1,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGBA')).astype(np.float32);n=r.normal(0,1,(S//g,S//g));n=np.asarray(Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype(np.uint8)).resize((S,S),3)).astype(np.float32)/255-.5
    a[...,:3]=np.clip(a[...,:3]+n[...,None]*k*4,0,255);return Image.fromarray(a.astype(np.uint8))
def base(c):return Image.new('RGBA',(S,S),(*c,255))
def tapis(c,d,o,seed):
    im=base(c);D=ImageDraw.Draw(im);D.rectangle((0,0,255,255),outline=d,width=14);D.rectangle((20,20,235,235),outline=o,width=4);D.rectangle((30,30,225,225),outline=d,width=3)
    for i in range(3):
        r=70-i*22;D.polygon([(128,128-r),(128+r,128),(128,128+r),(128-r,128)],fill=(o if i%2 else d))
    for x,y in((46,46),(210,46),(46,210),(210,210)):D.ellipse((x-8,y-8,x+8,y+8),fill=o)
    a=np.asarray(im).astype(np.int16).copy();a[::4,:,:3]-=10;a[:,::4,:3]-=5;return grain(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),7,1,seed)
def livres():
    r=random.Random(7);im=base((58,36,22));D=ImageDraw.Draw(im);C=[(128,52,42),(58,84,104),(150,112,52),(74,98,62),(96,66,96),(176,150,104),(60,60,72),(138,82,50)]
    for k in range(4):
        y=8+k*62;D.rectangle((8,y,247,y+52),fill=(30,18,12));x=11
        while x<238:
            w=r.randint(9,19);h=r.randint(34,49);c=r.choice(C)
            if r.random()<.10:x+=w;continue
            D.rectangle((x,y+52-h,min(x+w,245),y+52),fill=c);D.line((x,y+52-h,x,y+52),fill=tuple(min(255,v+36) for v in c),width=2);D.line((min(x+w,245),y+52-h,min(x+w,245),y+52),fill=tuple(v//2 for v in c),width=1)
            if r.random()<.6:D.rectangle((x+3,y+58-h,min(x+w-2,244),y+62-h),fill=(206,178,104))
            x+=w+1
        D.rectangle((0,y+52,255,y+60),fill=(92,60,36));D.line((0,y+53,255,y+53),fill=(128,88,54),width=2)
    D.rectangle((0,0,7,255),fill=(92,60,36));D.rectangle((248,0,255,255),fill=(76,48,28));return grain(im,4,2,3)
def carreau():
    im=base((196,190,176));D=ImageDraw.Draw(im)
    for i in range(4):
        for j in range(4):
            v=((i*7+j*13)%5-2)*4;D.rectangle((i*64+2,j*64+2,i*64+61,j*64+61),fill=(206+v,201+v,188+v));D.line((i*64+2,j*64+2,i*64+61,j*64+2),fill=(226,222,210),width=2)
    return grain(im,5,4,5)
def dalle():
    im=base((66,68,96));D=ImageDraw.Draw(im);D.rectangle((3,3,252,252),fill=(88,90,122));D.rectangle((3,3,252,252),outline=(116,120,156),width=3)
    for r in(92,74):D.ellipse((128-r,128-r,128+r,128+r),outline=(142,138,176),width=3)
    for i in range(8):
        a=i*np.pi/4;D.line((128+40*np.cos(a),128+40*np.sin(a),128+72*np.cos(a),128+72*np.sin(a)),fill=(142,138,176),width=3)
    D.ellipse((116,116,140,140),fill=(168,160,196));return grain(im,8,4,6)
def lit():
    im=base((150,62,54));D=ImageDraw.Draw(im)
    for i in range(5):
        for j in range(5):
            if (i+j)%2:D.rectangle((i*52,60+j*52,i*52+51,60+j*52+51),fill=(176,140,92))
    D.rectangle((0,0,255,58),fill=(226,218,198));D.rounded_rectangle((26,8,230,50),14,fill=(242,238,224),outline=(196,188,168),width=3);return grain(im,6,2,8)
def carte():
    im=base((92,60,36));D=ImageDraw.Draw(im);D.rectangle((12,12,243,243),fill=(214,192,146));D.polygon([(40,60),(96,34),(170,44),(214,88),(204,160),(150,214),(78,206),(38,140)],fill=(150,158,104),outline=(86,72,46))
    D.polygon([(150,120),(190,110),(200,150),(164,170)],fill=(96,136,150));D.line([(60,150),(96,120),(128,136),(160,96),(196,84)],fill=(150,62,48),width=4)
    for x,y in((60,150),(96,120),(128,136),(160,96),(196,84)):D.ellipse((x-6,y-6,x+6,y+6),fill=(150,62,48))
    for x,y in((110,70),(128,62),(146,72)):D.polygon([(x-11,y+12),(x,y-10),(x+11,y+12)],fill=(120,104,84))
    return grain(im,6,3,9)
def banniere():
    im=base((40,58,86));D=ImageDraw.Draw(im);D.rectangle((0,0,255,14),fill=(196,156,74));D.rectangle((10,14,245,250),outline=(196,156,74),width=5)
    P=[(128+(66 if i%4==0 else 44 if i%2==0 else 24)*np.sin(i*np.pi/8),122-(66 if i%4==0 else 44 if i%2==0 else 24)*np.cos(i*np.pi/8)) for i in range(16)];D.polygon(P,fill=(212,174,92));D.ellipse((104,98,152,146),fill=(40,58,86));D.ellipse((114,108,142,136),fill=(226,206,150));D.line((70,206,186,206),fill=(196,156,74),width=5);return grain(im,5,2,10)
def machine():
    im=base((70,80,84));D=ImageDraw.Draw(im);D.rectangle((0,0,255,255),outline=(48,54,58),width=8);D.rectangle((26,26,230,142),fill=(18,34,38),outline=(110,122,126),width=5)
    a=np.asarray(im).copy()
    Z=Image.new('L',(S,S),255);E=ImageDraw.Draw(Z);E2=ImageDraw.Draw(im)
    pts=[(36+i*6,86-int(26*np.sin(i*.55)*np.exp(-((i-16)/9)**2))) for i in range(32)];E2.line(pts,fill=(150,240,190),width=5);E.line(pts,fill=70,width=6)
    for i,c in enumerate(((236,96,74),(240,196,86),(130,220,130),(120,190,240))):
        x=48+i*52;E2.ellipse((x-12,176,x+12,200),fill=c,outline=(40,44,48),width=3);E.ellipse((x-8,180,x+8,196),fill=90)
    for i in range(6):E2.line((40,216+i*5,216,216+i*5),fill=(50,58,62),width=2)
    im=grain(im,4,2,11);im.putalpha(Z);return im
TT=[tapis((112,42,40),(78,28,30),(178,144,84),2),livres(),carreau(),dalle(),lit(),carte(),banniere(),machine()]
def atlas(b8):
    q=Image.new('RGBA',(1024,1024),(0,0,0,255));q.paste(b8.convert('RGBA').resize((1024,512)),(0,0))
    for i,t in enumerate(TT):q.paste(t,(i%4*256,512+i//4*256))
    return q
if __name__=='__main__':
    W=Image.new('RGB',(1024,512));[W.paste(t.convert('RGB'),(i%4*256,i//4*256)) for i,t in enumerate(TT)];W.save('/tmp/q.png')
