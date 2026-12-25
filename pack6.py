# sprites de combat animes (Noir 2 / Blanc 2, depot PokeAPI) -> combat/N.webp : face puis dos, images identiques regroupees ; src/animdata.js : tailles, ordre et durees
import io,os,json,sys,numpy as np
from PIL import Image
from multiprocessing import Pool
A='/home/claude/pokeapi/sprites/pokemon/versions/generation-v/black-white/animated/';O='/home/claude/bvl/combat_src/'
def lit(p):
    im=Image.open(p);F=[];D=[]
    for i in range(im.n_frames):
        im.seek(i);f=np.array(im.convert('RGBA'));f[f[...,3]<128]=0;f[...,3]=np.where(f[...,3]>0,255,0);F.append(f);D.append(im.info.get('duration',100))
    return F,D
def un(n):
    P=[];M=[]
    for d in('','back/'):
        F,D=lit(A+d+f'{n}.gif');S,_=lit(A+d.replace('back/','back/shiny/')+('shiny/' if not d else '')+f'{n}.gif')
        al=np.max([f[...,3] for f in F],0);ys,xs=np.where(al>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        U={};seq=[]
        for i,f in enumerate(F):
            f=f[y0:y1,x0:x1];k=f.tobytes()
            if k not in U:U[k]=(len(U),f,i)
            if seq and seq[-1][0]==U[k][0]:seq[-1][1]+=D[i]
            else:seq.append([U[k][0],D[i]])
        P.append(([u[1] for u in U.values()],[u[2] for u in U.values()],S,(x0,y0,x1,y1),F[0].shape));M.append((x1-x0,y1-y0,seq,F[0].shape[1],F[0].shape[0],int(x0),int(y0)))
    return n,P,M
def planche(L,w,h):
    c=max(1,round((len(L)*h/w)**.5));c=min(len(L),c);r=-(-len(L)//c);Q=np.zeros((r*h,c*w,4),np.uint8)
    for i,u in enumerate(L):Q[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=u
    return Q,c
def fait(n):
    n,P,M=un(n);out=[];t=0
    for j,(L,I,S,(x0,y0,x1,y1),sh) in enumerate(P):
        w,h,seq,W,H,ox,oy=M[j];Q,c=planche(L,w,h);b=io.BytesIO();Image.fromarray(Q).save(b,'WEBP',lossless=True,method=6,quality=100);open(O+f'{n}{"b" if j else ""}.webp','wb').write(b.getvalue());t+=b.tell()
        # chromatique : meme dessin, autre palette ; table de couleurs si elle est exacte
        pal={};bon=len(S)==max(I)+1 or len(S)>max(I)
        if bon:
            for u,i in zip(L,I):
                s=S[i]
                if s.shape!=sh:bon=False;break
                s=s[y0:y1,x0:x1];m=u[...,3]>0
                a=(u[m][:,:3].astype(np.int32)@[65536,256,1]);bb=(s[m][:,:3].astype(np.int32)@[65536,256,1]);v=s[m][:,3]>0
                ab=np.unique(np.stack([a[v],bb[v]],1),axis=0,return_counts=True)
                for (x,y),k in zip(ab[0],ab[1]):pal.setdefault(int(x),{}).setdefault(int(y),0);pal[int(x)][int(y)]+=int(k)
        tb=tm=0;pp={}
        for x,q in pal.items():
            y=max(q,key=q.get);tb+=sum(q.values());tm+=q[y]
            if x!=y:pp[x]=y
        out.append([w,h,c,len(L),[v for s in seq for v in(s[0],s[1])],round(tm/max(tb,1),4),pp,H-(oy+h)])
    return n,out,t
if __name__=='__main__':
    with Pool(2) as p:R=p.map(fait,range(1,494),chunksize=8)
    print('total',sum(r[2] for r in R)/1e6,'Mo ; max',max(r[2] for r in R)/1e3,'ko');bad=[(r[0],j,o[5]) for r in R for j,o in enumerate(r[1]) if o[5]<.995];print('palettes imparfaites',len(bad),bad[:20])
    import pickle;pickle.dump(R,open('/tmp/R.pkl','wb'))
