# animations d'attaque (dossiers de Nolan : Graphics/Animations et Effect and Bullet 16x16, copies dans anim/) -> src/fxdata.js
import json,io,base64,numpy as np,cv2
from PIL import Image
P=lambda n:'anim/PRAS- '+n+'.png'
def R(a,b):return list(range(a,b+1))
# nom : (planche, images, cellule, transformation)
PX={
'choc':(P('Strike'),[21,0,4,3,4]),'etoiles':(P('Spectral Thief'),R(9,13)),'coupe':(P('Slash'),R(17,20)),'griffes':(P('Slash'),R(31,34)),'arc':(P('Slash'),R(9,12)),'poing':(P('Strike'),[1,1,2]),'patte':(P('Strike'),[10]),'pied':(P('Strike'),[16]),'onde':(P('Strike'),[23,24,23]),'hyper':(P('Hyper Beam'),R(0,7)),'expl':(P('Explosions'),R(0,3)),'fumee':(P('Explosions'),R(5,7)),
'flammes':(P('Fire'),R(6,13)),'jetfeu':(P('Fire'),R(0,5)),'braise':(P('Fire'),R(19,23)),'feusol':(P('Fire'),R(24,31)),'cercle':(P('Fire'),R(32,35)),'boum':(P('Fire'),R(44,49)),'gerbe':(P('Fire'),R(50,54)),'feubleu':(P('Fire'),R(60,65)),'blast':('anim/fire blast.png',R(0,9)),
'boule_e':(P('Water'),R(43,46)),'trombe':(P('Water'),R(8,18)),'jeteau':(P('Water'),R(19,23)),'colonne':(P('Water'),R(24,27)),'eclat_e':(P('Water'),R(31,35)),'bulle':(P('Water'),[2]),'plouf':(P('Water'),[34,35,38,39,40]),'goutte':(P('Water'),[41]),'tourb':(P('Whirlpool'),R(0,8)),
'choc_l':(P('Electric'),R(0,8)),'arcs':(P('Electric'),[43,45,47,43,45]),'segm':(P('Electric'),R(48,52)),'etinc':(P('Electric'),R(9,19)),'boule_l':(P('Electro Ball'),R(0,3)),'fin_l':(P('Electro Ball'),R(4,8)),'orage':(P('Electric'),R(53,57)),
'feuille':(P('Grass'),R(8,16)),'fouet':(P('Grass'),[23,24,26,25,27]),'pousse':(P('Grass'),R(28,34)),'racine':(P('Grass'),R(18,22)),'boule_p':(P('Energy Ball'),R(0,3)),'fin_p':(P('Energy Ball'),R(4,7)),'tornf':(P('Leaf Tornado'),R(23,33)),'eclat_p':(P('Leaf Tornado'),[34,35,34,35]),'petale':(P('Petal Blizzard'),R(2,12)),'tornp':(P('Petal Blizzard'),R(13,23)),'eclat_r':(P('Petal Blizzard'),[1,0,1,0]),
'neige':(P('Ice'),R(0,6)),'cristal':(P('Ice'),R(7,11)),'pic':(P('Ice'),R(13,16)),'bloc':(P('Ice'),[12]),'aurore':(P('Ice'),R(23,28)),'souffle':(P('Frost Breath'),R(0,8)),'grelon':(P('Glaciate'),R(0,9)),
'roc':(P('Rock'),R(0,5)),'lave':(P('Rock'),R(6,14)),'caillou':(P('Stealth Rock'),R(0,7)),'boue':(P('Mud Bomb'),R(0,3)),'eclat_s':(P('Mud Bomb'),[4]),
'vent':(P('Gust'),[0]),'tornade':(P('Twister'),R(0,10)),'lame':(P('Air Slash'),R(0,7)),'nuage':(P('Glaciate'),R(20,23)),
'ombre':('anim/shadowball.png',R(4,9)),'fin_o':('anim/shadowball.png',R(12,17)),'spectre':(P('Devastating Drake'),R(0,5)),'draco':(P('Devastating Drake'),[9]),'griffe_o':(P('Shadow Claw'),R(0,3)),'larmes':(P('Spectral Thief'),R(15,20)),'brume':(P('Spectral Thief'),R(1,5)),
'anneau':(P('Psybeam'),R(0,3)),'psycho':(P('Psycho Boost'),R(4,7)),'sphere':(P('Psycho Boost'),[8,9]),'frappe':(P('Psystrike'),R(1,4)),'trou':(P('Psystrike'),[0]),
'croix':(P('X Scissor'),R(0,7)),'cri':(P('Bug Buzz'),R(3,14)),'etin_i':(P('Struggle Bug'),R(1,7)),'toile':(P('Twinkle Tackle'),[7]),
'bulle_p':(P('Poison'),[0,1]),'poison':(P('Poison'),R(3,6)),'nuage_p':(P('Poison'),R(7,15)),'smog':(P('Smog'),R(0,8)),'coule':(P('Poison'),R(19,26)),'ordure':(P('Gunk Shot'),[3,4,6]),
'aura':(P('Aura Sphere'),R(0,3)),'mains':(P('Strike'),[18,19,18]),'crocs':(P('Bite'),R(5,10)),'croc_h':(P('Bite'),[0]),'croc_b':(P('Bite'),[1]),'nuit':(P('Dark Pulse'),[0,1]),
'metal':(P('Metal Burst'),[39,38,39,38]),'epee':(P('Swords Dance + Signal Beam'),[0]),'eclair_m':(P('Judgement'),R(0,9)),
'coeur':(P('Love'),R(1,5)),'fee':(P('Twinkle Tackle'),R(0,6)),'lune':(P('Moonblast'),[0]),'boule_d':(P('Dragon Pulse'),R(5,8)),'anneau_d':(P('Dragon Pulse'),R(1,4)),'griffe_d':(P('Dragon Claw'),R(0,4)),
'soin':(P('Recovery'),R(0,6)),'abri':(P('Protect'),R(0,4)),'mur':(P('Light Screen'),R(0,6)),'miroir':(P('Mirror Shot'),R(0,6)),'note':(P('Sound'),R(30,35)),'colere':(P('Sound'),R(0,7)),'dodo':(P('Status'),[17,18]),'cercles':(P('Stats'),R(3,13)),'fleche':(P('Stats'),[14]),'poudre':(P('Weatherball'),R(16,20)),'fige':(P('Status'),[24,25,24,25]),
}
# projectiles 16x16 : colonnes de la planche, une par couleur
for t,f in(('f','Fire'),('p','Green'),('v','Purple'),('e','Water')):
    PX['spir_'+t]=(f'anim/b_{f}.png',[(480+16*i,0,16,16) for i in range(6)]);PX['pof_'+t]=(f'anim/b_{f}.png',[(480+16*i,48,16,16) for i in range(6)]);PX['comete_'+t]=(f'anim/b_{f}.png',[(384+16*i,0,16,16) for i in range(5)])
    PX['crois_'+t]=(f'anim/b_{f}.png',[(160,48,16,32),(176,48,16,32),(192,48,16,32)]);PX['fus_'+t]=(f'anim/b_{f}.png',[(480+16*i,176,16,32) for i in range(6)]);PX['etin_'+t]=(f'anim/b_{f}.png',[(384+16*i,16,16,16) for i in range(5)])
LZ={'l_expl':('anim/Fire3.png',[5,7,9,10,11,12,13,15,17,19,20,21,22,23]),'l_lum':('anim/Light1.png',R(3,14)),'l_glace':('anim/Ice1.png',[5,6,7,8]),'l_terre':('anim/Earth1.png',R(2,6)),'l_elec':('anim/Thunder2.png',[0,1,2,3,4,5]),'l_foudre':('anim/017-Thunder01.png',[2,3,4,5]),'l_nuit':('anim/022-Darkness01.png',[10,11,12,13]),'l_trou':('anim/022-Darkness01.png',[0,1,2]),'l_vent':('anim/Wind1.png',R(0,13)),'l_tox':('anim/Special5.png',R(0,13)),'l_bulles':('anim/State1.png',R(2,13)),'l_soin':('anim/Heal3.png',[15,20,21,22,23,24,16,17]),'l_lame':('anim/Sword5.png',[4,5,8,9,13,14,17,18,19]),'l_coupe':('anim/Sword6.png',R(1,12)),'l_feu':('anim/Firebird.png',[14,15,16,18]),'l_oiseau':('anim/Firebird.png',[19]),'l_sceau':('anim/efftest4.png',[11,12]),'l_fumee':('anim/Ice1.png',[0,1,2,3,4]),'l_mete':('anim/Cosmo-01.png',[11]),'l_eau':('anim/018-Water01.png',[6,8,7]),'l_colf':('anim/015-Fire01.png',[8,9]),'l_boum':('anim/030-Explosion01.png',[0,1,4,5,6])}
# versions recolorees : meme dessin, autre matiere (degrade selon la luminosite)
RAMP={'terre':[(52,34,24),(120,78,44),(176,124,72),(226,186,128),(250,232,196)],'roc':[(48,42,38),(98,84,70),(150,130,106),(198,178,150),(236,224,204)],'vert':[(20,64,20),(50,132,34),(116,200,56),(190,240,110),(240,255,210)]}
RC={'terre':('gerbe','terre'),'poussiere':('fumee','terre'),'picroc':('pic','roc'),'croix_v':('croix','vert')}
def teinte(t,r):
    a=np.array(t);l=a[...,:3].astype(np.float32)@np.array([.35,.5,.15],np.float32)/255;m=a[...,3]>0
    if m.any():l=(l-l[m].min())/max(.01,l[m].max()-l[m].min())
    R_=np.array(RAMP[r],np.float32);x=np.clip(l,0,1)*(len(R_)-1);i=np.minimum(x.astype(int),len(R_)-2);f=(x-i)[...,None];a[...,:3]=(R_[i]*(1-f)+R_[i+1]*f).astype(np.uint8);return Image.fromarray(a)
def img(f,c={}):
    if f not in c:c[f]=Image.open(f).convert('RGBA')
    return c[f]
def pack(D,larg,red,near):
    F=[];fr={}
    for k,(f,L) in [*D.items(),*((k,(*D[q][:1],D[q][1])) for k,(q,_) in RC.items() if q in D)]:
        im=img(f);C=im.width//192;fr[k]=[]
        for i in L:
            if isinstance(i,tuple):x,y,w,h=i;t=im.crop((x,y,x+w,y+h));z=1
            else:t=im.crop(((i%C)*192,(i//C)*192,(i%C)*192+192,(i//C)*192+192));z=red
            if z>1:
                a=np.array(t).astype(np.float32)
                if near:t=Image.fromarray(np.array(t)[z//2-1::z,z//2-1::z])
                else:
                    a[...,:3]*=a[...,3:]/255;a=cv2.resize(a,(192//z,192//z),interpolation=cv2.INTER_AREA);al=a[...,3:]/255;a[...,:3]=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0);t=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
            if k in RC:t=teinte(t,RC[k][1])
            b=t.getbbox()
            if not b:continue
            r=[len(F),0,0] if k in('note','epee','coeur','fleche') else [len(F),(b[0]+b[2])/2-t.width/2,t.height/2-(b[1]+b[3])/2];F.append(t.crop(b));fr[k].append(r)
    o=sorted(range(len(F)),key=lambda i:-F[i].height);pos={};seen={};x=y=1;hl=0
    for i in o:
        t=F[i];key=(t.size,t.tobytes())
        if key in seen:pos[i]=pos[seen[key]];continue
        seen[key]=i
        if x+t.width+1>larg:x=1;y+=hl+2;hl=0
        pos[i]=(x,y);x+=t.width+2;hl=max(hl,t.height)
    H=y+hl+1;A=Image.new('RGBA',(larg,H))
    for i in o:A.paste(F[i],pos[i])
    return A,{k:[[*pos[i],F[i].width,F[i].height,round(ox,1),round(oy,1)] for i,ox,oy in L] for k,L in fr.items()}
def dbl(f):
    im=img(f);im=im.crop((0,0,im.width//2*2,im.height//2*2))
    a=np.array(im);a[a[...,3]==0]=0;return bool((a[::2,::2]==a[1::2,1::2]).all())
print('pixels doubles :',{f.split('/')[-1]:dbl(f) for f,_ in PX.values() if 'b_' not in f and not dbl(f)})
def enc(im,**k):b=io.BytesIO();im.save(b,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
a,fa=pack(PX,1024,2,1);b,fb=pack(LZ,1024,2,0);a.save('/tmp/ax.png');b.save('/tmp/bx.png')
sa,sb=enc(a,lossless=True),enc(b,quality=82)
open('src/fxdata.js','w').write('/* animations d\'attaque : [x,y,largeur,hauteur,decalage x,decalage y] par image */\nconst FXA='+json.dumps({'px':{'w':a.width,'h':a.height,'src':sa,'fr':fa},'lz':{'w':b.width,'h':b.height,'src':sb,'fr':fb}},separators=(',',':'))+';\n')
print(a.size,b.size,len(sa)//1000,len(sb)//1000,'ko',len(fa),len(fb),sum(map(len,fa.values())),sum(map(len,fb.values())))
