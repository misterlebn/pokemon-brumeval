# grands sprites de dresseurs : faces (depot smogon/sprites, series 4 et 5) et dos du joueur (dossier Trainers), teintes comme le reste -> src/dresdata.js
import io,json,base64,os,numpy as np,cv2
from PIL import Image
from teinte import teinte
C='/tmp/smo/src/_uncategorized/canonical/trainers/';N='/tmp/smo/src/_uncategorized/noncanonical/trainers/';H=C+'gen4/heartgold-soulsilver/';B=C+'gen5/black-white/';W=C+'gen5/black2-white2/';D=C+'gen4/diamond-pearl/'
L=dict(sorbe=H+'Erika',basile=H+'Misty',aldric=H+'Brock',mortimer=H+'Morty',jasmine=H+'Jasmine',auguste=H+'Blaine',fredo=H+'Pryce',peter=H+'Lance',silver=H+'Silver',jeannine=H+'Janine',inezia=W+'Elesa',bardane=B+'Clay',sandra=H+'Clair',carolina=B+'Skyla',goyah=B+'Alder',firmin=B+'Janitor',morgane=H+'Sabrina',giovanni=H+'Giovanni',rocketm=H+'Rocket_Grunt',rocketf=H+'Rocket_Grunt~F',rocketr=H+'Ariana',amos=H+'Archer',lambda_=H+'Petrel',e_insecte=H+'Bug_Catcher',e_combat=B+'Battle_Girl',e_riche=B+'Rich_Boy',v_guitare=W+'Guitarist',e_montagne=B+'Hiker',ouvrier=B+'Worker',skieuse=H+'Skier',e_sac=B+'Backpacker',v_ombrelle=B+'Parasol_Lady',e_feu=H+'Firebreather',v_dame=B+'Lady',v_homme=B+'Ace_Trainer',v_monsieur=B+'Gentleman',v_danse=B+'Dancer',v_ecolier=B+'School_Kid',v_ecoliere=B+'School_Kid~F',marin=D+'Sailor',v_burt=B+'Veteran',v_garcon=B+'Youngster',v_fillette=B+'Lass',v_mamie=B+'Veteran~F',homme=B+'Poke__0301fan',femme=B+'Poke__0301fan~F',pecheur=B+'Fisherman',rangerm=B+'Poke__0301mon_Ranger',rangerf=B+'Poke__0301mon_Ranger~F',policier=B+'Policeman',capitaine=D+'Sailor',sage=H+'Sage',h_f=N+'gen7/sun-moon/Selene',h_m=C+'gen4/platinum/Lucas')
def b64(im):
    b=io.BytesIO();im.save(b,'WEBP',lossless=True,method=6,quality=100);return base64.b64encode(b.getvalue()).decode()
def chapeau(im):  # le beret rouge devient un bonnet blanc, comme sur la carte
    a=np.array(im);h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV);y=np.arange(a.shape[0])[:,None];m=(a[...,3]>0)&((h[...,0]<10)|(h[...,0]>165))&(h[...,1]>110)&(y<a.shape[0]*.24)
    v=h[...,2].astype(np.float32)/255;w=np.clip(v*1.12+.10,0,1);
    for c,k in enumerate((226,226,240)):a[...,c]=np.where(m,np.clip(w*k,0,255),a[...,c])
    return Image.fromarray(a)
F={}
for k,p in L.items():
    if not os.path.exists(p+'.png'):print('ABSENT',k,p.split('/')[-1]);continue
    im=Image.open(p+'.png').convert('RGBA');im=im.crop(im.getbbox())
    if k=='h_m':im=chapeau(im)
    F[k]=[im.width,im.height,b64(teinte(im))]
def dos(f,h=None):
    im=Image.open('dres/'+f+'.png').convert('RGBA')
    if h is not None:  # casquette d'une autre couleur
        a=np.array(im);q=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV);m=(a[...,3]>0)&((q[...,0]<9)|(q[...,0]>170))&(q[...,1]>120);q[...,0]=np.where(m,h,q[...,0]);a[...,:3]=cv2.cvtColor(q,cv2.COLOR_HSV2RGB);im=Image.fromarray(a)
    im=im.resize((400,80),0);return b64(teinte(im))
G=dict(m=dos('trback002'),f=dos('trback003'),o_leaf=dos('POKEMONTRAINER_Leaf_back'),o_neige=dos('POKEMONTRAINER_Red_back'),o_bleu=dos('POKEMONTRAINER_Red_back',108),o_vert=dos('POKEMONTRAINER_Red_back',52),o_jaune=dos('POKEMONTRAINER_Red_back',24))
js='const DRF='+json.dumps(F,separators=(',',':'))+',DRD='+json.dumps(G,separators=(',',':'))+';\n';open('src/dresdata.js','w').write(js);print(len(F),'faces',len(G),'dos',len(js)/1e3,'ko')
Z=Image.new('RGB',(1500,1000),(112,136,104));x=y=0
for k,(w,h,b) in F.items():
    im=Image.open(io.BytesIO(base64.b64decode(b)));t=im.resize((w*2,h*2),0)
    if x+t.width>1500:x=0;y+=168
    Z.paste(t,(x,y+160-t.height),t);x+=max(t.width,70)+6
for i,b in enumerate(G.values()):
    t=Image.open(io.BytesIO(base64.b64decode(b))).crop((0,0,240,80));t=t.convert('RGBA');Z.paste(t,(i%6*245,840+i//6*80),t)
Z.save('/tmp/q.png')
