# graphismes ajoutes en V00.06 (dossier Pokemon de Nolan) -> src/sprites2.js
import json,os,io,base64,numpy as np,cv2
from PIL import Image
os.chdir('/home/claude/bvl');src=open('pack.py').read();A={}
def enc(im,**k): b=io.BytesIO();im.save(b,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
i=src.index('def sheet(');j=src.index("G='/home/claude/everything");exec(src[i:j])
D='/mnt/user-data/uploads/Jeu_everything-is-Métamorph/sprites/Graphics/'
if os.path.isdir(D):
    os.makedirs('ch2',exist_ok=True)
    for f in('BW2_rocket(male)','BW2_rocket(female)','BW2_rocket2(female)','rocket_archer','rocket_petrel','BW_giovanni','BWPoliceman','BW_SS_Captain','BWRedRock','BW_rocksmash','berrytreeSTRANGE','berrytreeLIECHIBERRY'):Image.open(D+'Characters/'+f+'.png').convert('RGBA').save('ch2/'+f+'.png')
    for f in('RAZZBERRY','NANABBERRY','ENIGMABERRY','SITRUSBERRY','REDAPRICORN','REVIVALHERB'):Image.open(D+'Items/'+f+'.png').convert('RGBA').save('ch2/'+f+'.png')
C=lambda n:Image.open('ch2/'+n+'.png')
for k,f in dict(rocketm='BW2_rocket(male)',rocketf='BW2_rocket(female)',rocketr='BW2_rocket2(female)',amos='rocket_archer',lambda_='rocket_petrel',giovanni='BW_giovanni',policier='BWPoliceman',capitaine='BW_SS_Captain',lila='BWRedRock').items():sheet(k,C(f),'h')
sheet('rocher',C('BW_rocksmash'),'h',wpp=.05,em=8)
def carre(im):
    q=Image.new('RGBA',(256,256))
    for r in range(4):
        for c in range(4):
            t=im.crop((c*32,r*64,c*32+32,r*64+64));b=t.getbbox();t=t.crop((0,b[1],32,b[3]));q.paste(t,(c*64+16,r*64+62-t.height))
    return q
base=carre(C('berrytreeLIECHIBERRY'))
def teinte(im,rgb):
    a=np.array(im).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];m=(a[...,3]>0)&(r>g*1.35)&(r>b*1.2);l=(r/255)[...,None];o=np.clip(l*np.array(rgb)*1.15,0,255);a[...,:3]=np.where(m[...,None],o,a[...,:3]);return Image.fromarray(a.astype(np.uint8))
for k,c in dict(baie=(70,130,255),framby=(255,120,30),nanab=(255,150,170),noig=(200,150,60),herbe=(150,255,110)).items():sheet('pl_'+k,teinte(base,c),'h',wpp=.030,em=14)
sheet('pl_etoile',carre(C('berrytreeSTRANGE')),'h',wpp=.032,em=26)
ico=lambda f:'data:image/png;base64,'+base64.b64encode(open(f'ch2/{f}.png','rb').read()).decode()
js='Object.assign(ASSETS,'+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+');\nObject.assign(IT,'+json.dumps(dict(framby=ico('RAZZBERRY'),nanab=ico('NANABBERRY'),etoile=ico('ENIGMABERRY'),noig=ico('REDAPRICORN'),herbe=ico('REVIVALHERB')))+');\n'
open('src/sprites2.js','w').write(js);print(len(js)/1e3,'ko',list(A))
