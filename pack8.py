# grands sprites de dresseurs : faces (depot smogon/sprites, series 4 et 5) et dos du joueur (dossier Trainers), teintes comme le reste -> src/dresdata.js
import io,json,base64,os,numpy as np,cv2
from PIL import Image
from teinte import teinte
from palettes import habille
C='/tmp/smo/src/_uncategorized/canonical/trainers/';N='/tmp/smo/src/_uncategorized/noncanonical/trainers/';H=C+'gen4/heartgold-soulsilver/';B=C+'gen5/black-white/';W=C+'gen5/black2-white2/';D=C+'gen4/diamond-pearl/'
L=dict(sorbe=H+'Erika',basile=H+'Misty',aldric=H+'Brock',mortimer=H+'Morty',jasmine=H+'Jasmine',auguste=H+'Blaine',fredo=H+'Pryce',peter=H+'Lance',silver=H+'Silver',jeannine=H+'Janine',inezia=W+'Elesa',bardane=B+'Clay',sandra=H+'Clair',carolina=B+'Skyla',goyah=B+'Alder',firmin=B+'Janitor',morgane=H+'Sabrina',giovanni=H+'Giovanni',rocketm=H+'Rocket_Grunt',rocketf=H+'Rocket_Grunt~F',rocketr=H+'Ariana',amos=H+'Archer',lambda_=H+'Petrel',e_insecte=H+'Bug_Catcher',e_combat=B+'Battle_Girl',e_riche=B+'Rich_Boy',v_guitare=W+'Guitarist',e_montagne=B+'Hiker',ouvrier=B+'Worker',skieuse=H+'Skier',e_sac=B+'Backpacker',v_ombrelle=B+'Parasol_Lady',e_feu=H+'Firebreather',v_dame=B+'Lady',v_homme=B+'Ace_Trainer',v_monsieur=B+'Gentleman',v_danse=B+'Dancer',v_ecolier=B+'School_Kid',v_ecoliere=B+'School_Kid~F',marin=D+'Sailor',v_burt=B+'Veteran',v_garcon=B+'Youngster',v_fillette=B+'Lass',v_mamie=B+'Veteran~F',homme=B+'Poke__0301fan',femme=B+'Poke__0301fan~F',pecheur=B+'Fisherman',rangerm=B+'Poke__0301mon_Ranger',rangerf=B+'Poke__0301mon_Ranger~F',policier=B+'Policeman',capitaine=D+'Sailor',sage=H+'Sage',h_f=N+'gen7/sun-moon/Selene',h_m='dres/gba/brendan_rs',noe=B+'N')
def b64(im):
    b=io.BytesIO();im.save(b,'WEBP',lossless=True,method=6,quality=100);return base64.b64encode(b.getvalue()).decode()
F={}
for k,p in L.items():
    if not os.path.exists(p+'.png'):print('ABSENT',k,p.split('/')[-1]);continue
    im=Image.open(p+'.png').convert('RGBA');im=im.crop(im.getbbox())
    F[k]=[im.width,im.height,b64(habille(im,k,'G',teinte(im)))]
def dos(f,k):
    im=Image.open('dres/'+f+'.png').convert('RGBA').resize((400,80),0);return b64(habille(im,k,'D',teinte(im),5,1))
G=dict(m=dos('trback002','h_m'),f=dos('trback003','h_f'),o_leaf=dos('POKEMONTRAINER_Leaf_back','o_leaf'))
for k in('o_neige','o_bleu','o_vert','o_jaune'):G[k]=dos('POKEMONTRAINER_Red_back',k)
js='const DRF='+json.dumps(F,separators=(',',':'))+',DRD='+json.dumps(G,separators=(',',':'))+';\n';open('src/dresdata.js','w').write(js);print(len(F),'faces',len(G),'dos',len(js)/1e3,'ko')
Z=Image.new('RGB',(1500,1000),(112,136,104));x=y=0
for k,(w,h,b) in F.items():
    im=Image.open(io.BytesIO(base64.b64decode(b)));t=im.resize((w*2,h*2),0)
    if x+t.width>1500:x=0;y+=168
    Z.paste(t,(x,y+160-t.height),t);x+=max(t.width,70)+6
for i,b in enumerate(G.values()):
    t=Image.open(io.BytesIO(base64.b64decode(b))).crop((0,0,240,80));t=t.convert('RGBA');Z.paste(t,(i%6*245,840+i//6*80),t)
Z.save('/tmp/q.png')
