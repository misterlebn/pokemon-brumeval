# V00.12 : decors et planches de l'opening -> film/*.webp (vues prises dans le jeu par test/decors.js, rangees dans film_src/)
import re,base64,io,os,shutil,numpy as np,cv2
from PIL import Image
os.makedirs('film',exist_ok=True);T=''.join(open(f'src/{f}.js',encoding='utf8').read() for f in('assets','sprites2'))
get=lambda k:Image.open(io.BytesIO(base64.b64decode(re.search(r'"%s":\{"a":"data:image/webp;base64,([^"]+)"'%k,T)[1]))).convert('RGBA')
for n,s in dict(clairval='clairval0',nuit='clairval1',aube='clairval2',marais='marais0',cote='cote0',volcan='volcan0',gel='gel0',temple='temple0').items():
    im=Image.open(f'film_src/{s}.png').convert('RGB');im.save(f'film/{n}.webp',quality=80,method=6)
A=Image.new('RGBA',(320*4,320*3))
for i,k in enumerate(('chene1','erable1','sombre','saule','palmier','cerisier','mort','sapin1','roseau','colonne1','bouleau','sapin2')):
    im=get(k);im=im.crop(im.getbbox());s=min(312/im.width,316/im.height);im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS);A.paste(im,(i%4*320+(320-im.width)//2,i//4*320+320-im.height))
A.save('film/arbres.webp',quality=82,method=6)
for n in(1,4,7,3,6,9,25,94,131,78,471,149,483,484):shutil.copy(f'combat_src/{n}.webp',f'film/p{n}.webp')
t=open('src/sheets.js',encoding='utf8').read();O=Image.new('RGBA',(480*4,480))
for i,n in enumerate((452,130,467,473)):
    im=Image.open(io.BytesIO(base64.b64decode(re.search(r'"%d":\["([^"]+)"'%n,t)[1]))).convert('RGBA').crop((0,0,32,32));a=(np.array(im)[...,3]>127).astype(np.uint8)*255
    q=np.zeros((480,480),np.float32);q[60:444,48:432]=cv2.resize(a,(384,384),interpolation=cv2.INTER_NEAREST)/255.;q=cv2.GaussianBlur(q,(0,0),9)*.75+cv2.GaussianBlur(q,(0,0),24)*.25
    z=np.zeros((480,480,4),np.uint8);z[...,:3]=(14,9,20);z[...,3]=np.clip(q*285,0,255);O.paste(Image.fromarray(z),(i*480,0))
O.save('film/ombres.webp',quality=75,alpha_quality=70,method=6)
print(sum(os.path.getsize('film/'+f) for f in os.listdir('film'))/1e6,'Mo',len(os.listdir('film')))
