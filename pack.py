import json,re,base64,io,numpy as np,cv2,glob
from PIL import Image
old=open('/home/claude/bv/src/assets.js').read();A=json.loads(old[len('const ASSETS='):old.rindex(';')])
drop='moussard sylvard cendrelle beliardent ondelin mareval herbelette gresillon cairnou lanterlune nenucrabe pissenplume papillune brumecerf hero orelie basile sorbe aldric pim maelle'.split()
A={k:v for k,v in A.items() if k not in drop}
def enc(im,**k): b=io.BytesIO();im.save(b,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def sheet(name,im,kind,rows=4,cols=4,wpp=.0262,em=26,tr=None):
    im=np.array(im.convert('RGBA')); H,W=im.shape[:2];S=W//cols
    if name=='noel': im=np.concatenate([im[:,:S]]*4,1);W=S*4
    # ombre grise incrustee : pixels semi transparents
    a=(im[...,3]>200).astype(np.uint8)*255; im[...,3]=a
    base=max(np.where(a[r*S:(r+1)*S].any(1))[0].max() for r in range(rows))+1
    N=np.zeros((H,W,3),np.uint8);N[...,:2]=128;N[...,2]=em
    for r in range(rows):
        for c in range(cols):
            m=a[r*S:(r+1)*S,c*S:(c+1)*S]
            d=cv2.distanceTransform(cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]
            h=cv2.GaussianBlur(np.sqrt(np.clip(d,0,14)*(28-np.clip(d,0,14))),(0,0),2.2)
            gx=cv2.Sobel(h,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1)/8
            nx,ny=-gx*.75,gy*.75;l=np.sqrt(nx*nx+ny*ny+1)
            q=N[r*S:(r+1)*S,c*S:(c+1)*S];q[...,0]=np.clip(128+127*nx/l,0,255);q[...,1]=np.clip(128+127*ny/l,0,255)
    # couleur des bords : evite un halo noir
    rgb=im[...,:3].copy();o=a==0
    for _ in range(3):
        dl=cv2.dilate(np.where(o[...,None],0,rgb),np.ones((3,3)));z=o&(dl.any(2));rgb[z]=dl[z];o=o&~z
    im=np.dstack([rgb,a]);e=S*wpp/2
    top=min(np.where(a[r*S:(r+1)*S].any(1))[0].min() for r in range(rows))
    A[name]=dict(a=enc(Image.fromarray(im),lossless=True,exact=True),n=enc(Image.fromarray(N),quality=90),ext=round(e,4),cy=round(e*(1-2*(S-base)/S),4),pitch=0,f=cols,v=rows,k=kind,S=S,q=1,H=round((base-top)*wpp,3))
    if tr:A[name]['p']='data:image/png;base64,'+base64.b64encode(open(tr,'rb').read()).decode()
G='/home/claude/everything-is-metamorph/sprites/Gen 1-7 OV SPrites/'
for i in re.findall(r'^\[(\d+),',open('src/data.js',encoding='utf8').read(),re.M):
    f=glob.glob(G+f'gen */{int(i):03d}.png')[0];im=Image.open(f);sheet('p'+i,im,'c',wpp=.0285)
C=lambda n:Image.open(f'ch/{n}.png')
sheet('hero',C('trchar000'),'h');sheet('herorun',C('boy_run'),'h')
for k,f,t in[('orelie','BW-oak','PROFESSOR'),('sorbe','BW_Erika','LEADER_Erika'),('basile','BWLeaderMisty','LEADER_Misty'),('aldric','BW_brock','LEADER_Brock'),('maelle','BWNurse','NURSE'),('pim','BWBoy','YOUNGSTER'),('noel','santa_claus',None)]:sheet(k,C(f),'h',tr=t and f'tr/{t}.png')
b=Image.open('/home/claude/party/gfx/POKEBALL.png').convert('RGBA');print('ball',b.size)
b=b.crop(b.getbbox());s=max(b.size);q=Image.new('RGBA',(s+4,s+4));q.paste(b,((s+4-b.width)//2,s+2-b.height));sheet('ball',q,'h',1,1,.42/s,60)
def ico(n):return 'data:image/png;base64,'+base64.b64encode(open(f'/home/claude/party/gfx/{n}.png','rb').read()).decode()
js='const ASSETS='+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+';\nconst IT='+json.dumps(dict(ball=ico('POKEBALL'),baie=ico('ORANBERRY')))+';\n'
open('src/assets.js','w').write(js);print(len(js)/1e6,len(A))
for k in['p1','p25','p95','p130','p245','hero','orelie','sorbe']:print(k,{x:A[k][x] for x in('ext','cy','S','H')})
