import json,re,base64,io,sys,os,glob,numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/bv/bake')
os.chdir('/home/claude/bvl');src=open('pack.py').read()
G='/home/claude/everything-is-metamorph/sprites/Gen 1-7 OV SPrites/'
exec(src[:src.index("for i in re.findall")])
C=lambda n:Image.open(f'ch/{n}.png')
sheet('hero',C('trchar000'),'h');sheet('herorun',C('boy_run'),'h')
PN=dict(orelie=('BW-oak','PROFESSOR'),sorbe=('BW_Erika','LEADER_Erika'),basile=('BWLeaderMisty','LEADER_Misty'),aldric=('BW_brock','LEADER_Brock'),maelle=('BWNurse','NURSE'),pim=('BWBoy','YOUNGSTER'),noel=('santa_claus',None),assist=('BWAssistant_female',0),marchand=('BWClerk',0),pecheur=('BWFisherman',0),fille=('BWGirl',0),papy=('BWOldMan',0),mamie=('BWOldWoman',0),rangerf=('BWRanger_female',0),rangerm=('BWRanger_male',0),sage=('BWSage',0),marin=('BWSailor',0),femme=('BWWoman1',0),homme=('BWMan1',0),ouvrier=('BWWorker',0),auguste=('BW_Blaine','LEADER_Blaine'),jasmine=('BW_Jasmine','LEADER_Jasmine'),peter=('BW_Lance','ELITEFOUR_Lance'),mortimer=('BW_Morty','LEADER_Morty'),fredo=('BW_Pryce','LEADER_Pryce'),skieuse=('BW_Skier',0),silver=('BW_silver','RIVAL1'))
for k,(f,t) in PN.items():sheet(k,C(f),'h',tr=t and f'tr/{t}.png')
b=Image.open('/home/claude/party/gfx/POKEBALL.png').convert('RGBA')
for nm,f in(('ball','POKEBALL'),('ball2','GREATBALL'),('ball3','ULTRABALL')):
    b=Image.open(f'/home/claude/party/gfx/{f}.png').convert('RGBA');b=b.crop(b.getbbox());s=max(b.size);q=Image.new('RGBA',(s+4,s+4));q.paste(b,((s+4-b.width)//2,s+2-b.height));sheet(nm,q,'h',1,1,.42/s,60)
sys.argv=['x']
def bleed(rgb,a):
    m=(a>40).astype(np.float32);acc=rgb.astype(np.float32)*m[...,None];w=m.copy();out=rgb.astype(np.float32).copy();done=m.copy()
    for k in(3,9,27,81):
        ca=cv2.blur(acc,(k,k));cw=cv2.blur(w,(k,k));z=(done==0)&(cw>1e-4);out[z]=ca[z]/cw[z][:,None];done[z]=1
    return np.clip(out,0,255).astype(np.uint8)
for n,e,c in(('palmier',1.75,1.6),('cerisier',1.75,1.6),('mort',1.75,1.6),('algue',.88,.6)):
    W=np.load(f'/home/claude/bv/out/{n}.npy');a=W[...,3];rgb=bleed(W[...,:3],a);nr=bleed(W[...,4:7],a);nr[...,2][a<=40]=0
    A[n]=dict(a=enc(Image.fromarray(np.dstack([rgb,a])),quality=74,alpha_quality=80,exact=True),n=enc(Image.fromarray(nr),quality=66),ext=e,cy=c,pitch=0,f=1,v=1,k='t',S=W.shape[1])
IG='/home/claude/everything-is-metamorph/sprites/Graphics/Items/'
def ico(p):return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
P='/home/claude/party/gfx/';IT=dict(ball=ico(P+'POKEBALL.png'),super=ico(P+'GREATBALL.png'),hyper=ico(P+'ULTRABALL.png'),master=ico(P+'MASTERBALL.png'),baie=ico(P+'ORANBERRY.png'),sitrus=ico(P+'SITRUSBERRY.png'),eclat=ico(P+'STARPIECE.png'),rubis=ico(P+'RUBY.png'),poussiere=ico(P+'STARDUST.png'))
js='const ASSETS='+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+';\nconst IT='+json.dumps(IT)+';\n';open('src/assets.js','w').write(js);print('assets',len(js)/1e6)
# planches Pokemon : cellules reduites de moitie, base64 brut
M={};B={}
for i in range(1,494):
    f=glob.glob(G+f'gen */{i:03d}.png')[0];o=[]
    for f2 in(f,f.replace('.png','s.png')):
        if not os.path.exists(f2):continue
        im=np.array(Image.open(f2).convert('RGBA'))[::2,::2].copy();im[im[...,3]<128]=0;im[im[...,3]>0,3]=255
        b=io.BytesIO();Image.fromarray(im).save(b,'WEBP',lossless=True,method=6,exact=False);o.append(base64.b64encode(b.getvalue()).decode())
        if f2==f:
            S=im.shape[0]//4;a=im[...,3]>0;base=max(np.where(a[r*S:(r+1)*S].any(1))[0].max() for r in range(4))+1
            q=a[:S,:S];ys,xs=np.where(q);M[i]=[S,int(base),int(xs.min()),int(ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)]
    B[i]=o
js='const PM='+json.dumps(M,separators=(',',':'))+';\nconst PS='+json.dumps(B,separators=(',',':')).replace('],"','],\n"')+';\n';open('src/sheets.js','w').write(js);print('planches',len(js)/1e6,M[1],M[130],M[483])
