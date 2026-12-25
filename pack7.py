# suite de pack6 : palettes chromatiques completes et src/animdata.js
import pickle,json,numpy as np
from PIL import Image
R=pickle.load(open('/tmp/R.pkl','rb'));D={};rep=0
def coul(p):
    a=np.array(Image.open(p).convert('RGBA'));m=a[...,3]>127;return np.unique(a[m][:,:3].astype(np.int32)@[65536,256,1])
rgb=lambda v:np.array([v>>16,v>>8&255,v&255])
for n,out,_ in R:
    f,b=out
    if b[5]<.995:
        rep+=1;cf=coul(f'/home/claude/bvl/combat_src/{n}.webp');cb=coul(f'/home/claude/bvl/combat_src/{n}b.webp');F=np.stack([cf>>16,cf>>8&255,cf&255],1);P={}
        for c in cb.tolist():
            d=np.abs(F-rgb(c)).sum(1);j=int(d.argmin());o=int(cf[j]);v=f[6].get(o)
            if v is None:continue
            if d[j]==0:P[c]=v
            elif d[j]<90:q=np.clip(rgb(c)+rgb(v)-rgb(o),0,255);P[c]=int(q[0])<<16|int(q[1])<<8|int(q[2])
        b[6]=P
    D[n]=[[o[0],o[1],o[2],o[3],[x if i%2==0 else round(x/10)*10 for i,x in enumerate(o[4])],{str(k):v for k,v in o[6].items()}] for o in(f,b)]
js='const AND='+json.dumps(D,separators=(',',':'),default=int)+';\n';open('/home/claude/bvl/src/animdata.js','w').write(js);print(rep,'reprises,',len(js)/1e3,'ko, plus grand',max(max(o[0],o[1]) for v in D.values() for o in v),'sans changement',sum(not o[5] for v in D.values() for o in v))
# lots de 25 especes, en scripts : marchent aussi quand index.html est ouvert sans serveur
import base64,os,glob
for f in glob.glob('/home/claude/bvl/combat/*'):os.remove(f)
os.makedirs('/home/claude/bvl/combat',exist_ok=True)
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
for k in range(20):
    L={n:[b(f'/home/claude/bvl/combat_src/{n}.webp'),b(f'/home/claude/bvl/combat_src/{n}b.webp')] for n in range(k*25+1,min(493,k*25+25)+1)}
    open(f'/home/claude/bvl/combat/lot{k+1:02d}.js','w').write(f'cbLot({k+1},'+json.dumps(L,separators=(',',':'))+');\n')
print('lots',sum(os.path.getsize(f) for f in glob.glob('/home/claude/bvl/combat/*'))/1e6,'Mo')
