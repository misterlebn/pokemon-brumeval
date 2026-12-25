# V00.12 : matieres des volumes 3D (atlas 4x4 neutre, teinte par sommet) -> src/matieres.js. Tout est tire des textures du jeu ou calcule.
import re,base64,io,numpy as np,cv2,os
from PIL import Image
os.chdir('/home/claude/bvl');S=256;R=np.random.RandomState(5);src=open('src/assets.js').read()
def tex(k):
    m=re.search(r'"%s":\{"a":"data:image/\w+;base64,([^"]+)"'%k,src);return np.array(Image.open(io.BytesIO(base64.b64decode(m[1]))).convert('RGB')).astype(np.float32)
def gris(a,moy=205,con=1.,sat=.0):
    g=a@np.array([.3,.59,.11],np.float32);d=(a-g[...,None])*sat;g=(g-g.mean())*con+moy;return np.clip(g[...,None]+d,0,255)
def bruit(fx,fy,o=4):  # bruit raccordable
    s=np.zeros((S,S),np.float32);a=1;t=0
    for i in range(o):
        n=R.rand(fy*2**i,fx*2**i).astype(np.float32);n=np.pad(n,2,mode='wrap');k=(S*(fx*2**i+4)//(fx*2**i),S*(fy*2**i+4)//(fy*2**i));m=cv2.resize(n,k,interpolation=cv2.INTER_CUBIC);x=(k[0]-S)//2;y=(k[1]-S)//2;s+=a*m[y:y+S,x:x+S];t+=a;a*=.5
    s/=t;return (s-s.min())/(s.max()-s.min())
g3=lambda g:np.repeat(np.clip(g,0,255)[...,None],3,2)
B=tex('t_bati');bt=lambda i:B[i//4*S:i//4*S+S,i%4*S:i%4*S+S]
rs=lambda a,n=S:cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA)
Y,X=np.mgrid[0:S,0:S].astype(np.float32);T=[None]*16;al=[None]*16
r=tex('t_roche');T[0]=gris(rs(r),192,.72,.22)*.55+g3(bruit(3,3,5)*70+165)*.45
T[1]=g3(205+12*np.sin(X*np.pi/2)*np.sin(Y*np.pi/2)+(bruit(3,2,3)-.5)*34)
T[2]=gris(bt(6),190,1.05,.25)
w=bruit(24,3,3);T[3]=g3(120+w*120+(bruit(5,3)-.5)*40)
w=bruit(64,4,2);T[4]=g3(140+w*110)
T[5]=gris(bt(0),190,.8,.15)*.8+g3(bruit(4,4)*80+140)*.2
l=np.full((S,S),70,np.float32)
for i in range(1500):
    x,y=R.randint(0,S,2);a=R.randint(0,180);v=float(95+150*i/1500*R.uniform(.75,1.05));L=(int(R.randint(7,12)),int(R.randint(4,6)))
    for dx in(-S,0,S):
        for dy in(-S,0,S):
            if -16<x+dx<S+16 and -16<y+dy<S+16:cv2.ellipse(l,(int(x+dx),int(y+dy)),L,int(a),0,360,v,-1,cv2.LINE_AA);cv2.ellipse(l,(int(x+dx),int(y+dy)),L,int(a),0,180,v*.72,1,cv2.LINE_AA)
T[6]=g3(l)
w=bruit(3,3,3);T[7]=g3(190+50*np.abs(np.sin(w*9))+(bruit(8,8)-.5)*18)
T[8]=g3(222+(bruit(4,4,4)-.5)*22)
T[9]=gris(rs(tex('t_sable')),200,1,.1)
d=np.hypot(X-128,Y-128);T[10]=g3(188+34*np.sin(d*.42+bruit(4,4)*5)-(d>118)*70)
k=16;c=((X//k+Y//k)%2);T[11]=g3(150+c*(50*np.sin((Y%k)/k*np.pi)+30)+(1-c)*(50*np.sin((X%k)/k*np.pi)+30))
base=bruit(3,3,5)*60+165;gl=np.zeros((S,S),np.uint8);R2=np.random.RandomState(9)
for gy in range(4):
    for gx in range(4):
        cx,cy=gx*64+32,gy*64+32;t=R2.randint(0,6)
        if t<3:cv2.circle(gl,(cx,cy),9,255,3,cv2.LINE_AA)
        if t!=1:cv2.line(gl,(cx-14,cy+(-12 if t%2 else 12)),(cx+14,cy+(12 if t>2 else -12)),255,3,cv2.LINE_AA)
        if t in(1,4):cv2.line(gl,(cx,cy-18),(cx,cy+18),255,3,cv2.LINE_AA)
        if t in(0,3,5):cv2.circle(gl,(cx,cy),3,255,-1,cv2.LINE_AA)
T[12]=g3(base-gl.astype(np.float32)*.25);al[12]=255-gl.astype(np.float32)*.75
T[13]=gris(rs(tex('t_neige')),232,.5,.5);T[14]=gris(rs(tex('t_terre')),180,1,.1);T[15]=gris(bt(2),185,1.1,0)
im=np.full((1024,1024,4),255,np.float32)
for i,t in enumerate(T):
    y,x=i//4*S,i%4*S;im[y:y+S,x:x+S,:3]=t
    if al[i] is not None:im[y:y+S,x:x+S,3]=al[i]
q=Image.fromarray(np.clip(im,0,255).astype(np.uint8));b=io.BytesIO();q.save(b,'WEBP',quality=82,method=6,exact=True);q.convert('RGB').resize((768,768)).save('/tmp/vol.png')
open('src/matieres.js','w').write('ASSETS.t_vol={"a":"data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'"};\n');print(len(b.getvalue())//1000,'ko')
