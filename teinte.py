# teintes naturelles pour les personnages : indigo, garance, ocre, lin. Lit brut/*.js, ecrit src/*.js
import re,io,base64,numpy as np,cv2,os
from PIL import Image
os.chdir('/home/claude/bvl')
PAS=set('roche1 roche2 roche3 stele lampe panneau fontaine colonne1 colonne2 souche champis tonneau chene1 chene2 erable1 erable2 sombre bouleau sapin1 sapin2 sapin3 saule buisson baies buisson2 fougere roseau ball ball2 ball3 palmier cerisier mort algue rocher noel d_trophee d_piano d_citrouille d_gateau'.split())
non=lambda k:k in PAS or k.startswith(('t_','pl_','d_fl_'))
# teinte d'origine -> teinte naturelle, part de saturation gardee, saturation max
X=np.array([0,18,34,48,62,90,130,165,190,215,245,270,295,325,345,360.])
Y=np.array([7,17,31,40,46,74,104,150,205,216,226,268,318,346,358,367.])
G=np.array([.86,.84,.80,.76,.70,.62,.58,.54,.60,.66,.68,.58,.58,.60,.72,.86])
M=np.array([.74,.70,.68,.64,.60,.50,.46,.42,.48,.54,.54,.44,.46,.50,.60,.74])
def teinte(im):
    a=np.array(im.convert('RGBA'));rgb=a[...,:3].astype(np.float32)/255
    h,s,v=cv2.split(cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV))
    peau=np.clip(1-np.abs(h-24)/16,0,1)*np.clip((v-.62)/.14,0,1)*np.clip((.62-s)/.10,0,1)*np.clip((s-.12)/.08,0,1)
    h2=np.interp(h,X,Y)%360;s2=np.minimum(s*np.interp(h,X,G),np.interp(h,X,M))
    vif=np.clip((s-.45)/.4,0,1)*np.clip((v-.6)/.3,0,1);v2=v*(1-.17*vif)
    o=cv2.cvtColor(cv2.merge([h2.astype(np.float32),s2.astype(np.float32),v2.astype(np.float32)]),cv2.COLOR_HSV2RGB)
    L=lambda q:q@np.array([.299,.587,.114],np.float32)
    o=o*np.clip((L(rgb)*.92+.004)/(L(o)+.004),.5,1)[...,None]   # garder la profondeur : une teinture, pas un pastel
    neu=np.clip(1-s/.16,0,1)[...,None]                       # blancs et gris : lin et laine
    o=o*(1-neu)+o*np.array([1.0,.965,.885],np.float32)*neu*(1-.05*v[...,None])
    o=o*np.array([1.01,.99,.95],np.float32)                 # une lumiere un peu plus chaude
    p=peau[...,None];o=o*(1-p)+rgb*np.array([.985,.965,.94],np.float32)*p
    a[...,:3]=np.clip(o*255+.5,0,255).astype(np.uint8);return Image.fromarray(a)
if __name__=='__main__':
    from palettes import habille
    n=0
    for f in('assets','sprites2','sprites3'):
        t=open(f'brut/{f}.js',encoding='utf8').read()
        def r(m):
            global n
            if m[1]=='t_bati':
                import tuiles;b=io.BytesIO();tuiles.atlas(Image.open(io.BytesIO(base64.b64decode(m[2])))).save(b,'WEBP',lossless=False,quality=90,method=6,alpha_quality=100);return f'"t_bati":{{"a":"data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"'
            if non(m[1]):return m[0]
            q=Image.open(io.BytesIO(base64.b64decode(m[2])));b=io.BytesIO();habille(q,m[1],'m',teinte(q),4,4).save(b,'WEBP',lossless=True,method=6,exact=False);n+=1
            return f'"{m[1]}":{{"a":"data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"'
        open(f'src/{f}.js','w',encoding='utf8').write(re.sub(r'"(\w+)":\{"a":"data:image/webp;base64,([^"]+)"',r,t))
    print(n,'personnages teints')
