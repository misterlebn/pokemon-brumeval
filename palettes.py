# V00.10 : une palette par personnage, la meme pour le petit sprite (m), le grand (G) et le dos (D).
# ligne : nom | ROLE=couleur ... | m ROLE:couleurs d'origine ... | G ... | D ...
# couleur d'origine = debut du code hexa ; <n ou >n : seulement au-dessus ou en dessous de n % de la hauteur ; }n : seulement a droite de n % ; * : suit le role voisin
import numpy as np,re,cv2
T='''
orelie|H=d6cfbf A=d9c9a0 B=2f6b66 C=7a4a30|m H:c0b4,9088 A:c8c8,89a2,6a6a B:9464,8048 C:a685,e8ae
sorbe|H=7a4a2a A=5f957c B=7f3a5e C=e3b878|m H:3131,5a5a,8888,2121 A:c8c4,5855,908b B:a530<62,7515<62 A:a530>62,7515>62 C:0095,58b4|G H:1f1f,4242,736a A:c5b2,5a4a,8d7c B:7c0d C:e273,b23b
basile|H=d9b45e A=c2604a|m H:dd89,b563,9d56,5330 A:2581,0057,0042|G H:bb73,7342*,e29f A:6a96,257c,9fd8,1933,4a62
aldric|H=4a4654 A=3f7088 P=94734a|m H:7c5f,3d2e*,6049,9d80<50 A:eb81,cb57,2830,3f3f,6868 P:6361,8684,4442,9d80>70|G H:624a,3b2c,846a A:d86a,b242,622c P:628d,3b6a,2c3b
maelle|H=a8582f A=7db8ab|m H:8549,9731,662e,7148*,b150,2e22* A:e06b,f8a0
pim|H=c99b4c A=4f7d4c P=7a5a3a|m H:7148*,a36f,c38b,4930*,8b66* A:8e28,4d18,d34c P:2943,2f4d
assist|H=8a4632 A=d8dcc4|m H:2a2f,4d4d,8c89<52 A:c8c8,8c89>52
marchand|H=5a5660 A=80533a|m H:1828<52,2f2e A:1828>52,1623
pecheur|A=ab6b4c V=c9a84c|m A:c4a5,a685,6266 V:6068,8898|G A:9888,d0b8,6860 V:5890,78c0,3858
fille|H=3b3640 A=bb584a C=e2b34c|m H:7148*,a36f,4930*,c38b A:6ba2,cbc6,4b43 C:c858,f683
v_fillette|H=c67a3a A=5c7fa8 S=8c4a54 C=e6c56a|m H:7148*,a36f,4930*,c38b A:6ba2,4b43 S:cbc6 C:c858,f683|G H:5838,4028 A:c0b0,e8f0,9088 S:c0c0,6868,9898
papy|A=4c6684 P=6a5238|m A:6d65>62,a36f>64,4930>64 P:8d31
mamie|H=d8d1c4 A=c27a88 S=7d5a48|m H:4949,9088,a6a6,2f2e A:6638,a245 S:6266
v_mamie|H=8a6048 A=4a6c8e S=ba8d4a|m H:4949,9088,a6a6,2f2e A:6638,a245 S:6266|G H:4038<25,7860<25 A:3030,5050,2020 S:b048,7840>60
rangerf|H=bd8846 A=4f7c4c B=70543a|m A:a838,da50,4018* H:3028,6040,7038* B:3435>76,2223>76 A:3435<76,2223<76|G A:d850,a838 B:1820,3040,5838 H:7030,3018,5028*
rangerm|H=92502f A=4f7c4c B=70543a|m A:1621<88,2e43<88,4969<88,bb83,8059,3435<88,2223<88 B:1621>88,2e43>88,4969>88,3435>88,2223>88 H:c8c8,8080,5040|G A:d050,a838,7030 B:1820,3040 H:c8c8,8080
sage|H=5a4c40 A=c2822f C=8c3030|m H:ad4c,834a<22 A:834a>22,5018>22,4b43 C:dc9a,e9e0|G H:848d,6262 A:423b,2525,1913 C:b225,3b0d
marin|A=2f6c7a W=e8dcc0 C=c9803a|m W:f8f8,d0c8 A:2829>45,3839,5050,8080>45 C:a880,e0b8|G A:c5c5>20,ffff>38,7b7b>20 W:ffff<38,c5c5<20,7b7b<20
capitaine|A=84343e W=e6dfcc H=a39c92 C=cf9a3c|m W:e8e8<40,d8d8 A:4848>45,2828>50 H:8888>25,c0c0,6060>25 C:b898,f8f85|G A:c5c5>20,ffff>38,7b7b>20 W:ffff<38,c5c5<20,7b7b<20 H:2939<30
femme|H=c78e50 A=3f8074 S=90503f|m H:834a,b268,4b43 A:af70,6d4b S:dc9a,8549|G H:5028<44,7848<38,2848 A:d890,a868 S:e0b8
homme|H=403a3e A=b8763e P=4e5e4a|m H:8950,9071,4b43,7148* A:89a2,4f6f P:2f2e,1623|G H:a878<35,7848<30*,4028<30 A:68a8,4860<54* P:3848,2830,4860>54
v_homme|H=964630 A=4f7d5a C=dcb86c P=3f5e4c|m H:8950,9071,4b43,7148* A:89a2,4f6f P:2f2e,1623|G H:4078,50a8 A:5060,3038,2020 C:e890
ouvrier|H=d9b03c A=904d38 P=4f6684|m H:6d4b,462d<48,8975,2f2e<45,4949<40 A:2f2e>45,4949>40 P:c070,6844,dc9a>70|G H:7848<28,4830<40 A:4058,2830,3040 P:e898>50,c868,9848
auguste|W=dcc9a4 R=2f6080 P=5e5866|m W:c8c8,eeee>55,8c89 R:566c,40b0,3888 P:6068,8890,2943|G W:e2e2,bbbb R:8419,6a0d,4207 P:734a,966a,5233
jasmine|H=4a4250 A=d98f9c C=e2b33c|m H:5850,8078,b098 A:e8e8>70,a8a8>66,d0d0,70d8,10a8 C:d880,c840|G H:5a42,8462,3b25 A:84cf,629f,2c5a C:b24a,ec7c
peter|H=c08a3a A=2f644e B=56446a|m H:c850,b030,d878 A:1828 B:2030,2048|G A:5213,2c07,6a25>14 H:963b,6a25<14 B:030d,1f1f,0319
mortimer|H=8a4a38 C=3f8c7c A=5c6888 P=cdb88e|m H:c8c0,6050,a8a02,e8e0 C:8868,5848 A:4040,6060 P:a8a0c,8080|G H:b2b2,6a62 C:4a33 A:2519,621f P:9f9f,e2e2,4a4a
fredo|H=e6dfd2 A=8e4438 C=e0c48a P=5a5148|m H:e8e8,c0c0<62,6060 A:5878,3048 C:c0c0>62,30a0|G H:e2ec,7c7c<48 A:1952,0d25,3373 C:b2c5 P:5a5a,3333
skieuse|H=90502f A=5a9c90|m A:e078,b050,9878,d8b8,5830 H:5060<62,3838,4c54|G A:eaae,a46e,e06e,653d,ae4c H:2d54<40,1326<35
silver|H=44566f A=8c6c3c P=5c5248|m H:9612<52,d915,d94d A:424d,2c33,536 P:9612>52|G H:ac31,8b18<30,6218<30,cd52 A:2018,6218>30,8b18>30 P:4a4a9,3131,3129,3939
rocketm|U=53446a R=dda040 H=8e5e38|m U:2828,4040,1919>55 H:2b15,4623 R:a015|G U:1919,3333,4242 R:8d3b,ec4a H:ec42,962c<25
rocketf|U=53446a R=dda040 H=b8683e|m U:2828,4040,1919>55 H:a082,c8a3,785e,2b15 R:a015|G U:1919,3333,4242 R:8d3b,ec4a H:ec42,962c<25
rocketr|U=70567e R=dda040 H=d8b46c|m U:2828,4040,1919>55 H:a038,c848,7820,2b15 R:a015|G U:b8b8,ffff>28,6e6e R:c126 H:9b1a,651a,4413
amos|U=70567e R=dda040 H=a04c36|m U:2828,4040,1919>55 H:70b8,4858<60,5888 R:a015|G U:b8b8,ffff>24,6e6e R:c126 H:5492,356e,1a4c
lambda_|U=70567e R=dda040 H=728c4c|m U:2828,4040,1919>55 H:b890,9060,6060,3030 R:a015|G U:2020,3d3d R:c13d,cb9b H:7635,8954,5420
giovanni|A=6e3a44 H=66544a|m A:2828,4040 H:413c,2522,201f|G A:3030,4848,6060
policier|A=557258 P=4a4650|m A:1038<84,2f4d<84,638d P:1038>84,2f4d>84,1314>84|G A:5070,7890,3840 P:3030,2020>50
lila|H=b8723c A=9c82ba|m H:1623,2d49,5151 A:ad4c,e150,6d2f
hero|A=8c4460 J=4c5e50|m A:b92e,ee5d,7e20 J:3636,2e36
herorun|A=8c4460 J=4c5e50|m A:b92e,ee5d,7e20 J:3636,2e36
o_bleu|A=40708f J=7a5a40 S=d8c49a|m A:2e6e,3da5,203c J:3636 S:b1a8>50|D A:f870,c860 J:3838,5860
o_vert|A=6a8c48 J=6a4a5c S=e0cfa8|m A:2eb9,55ee,207e J:3636 S:b1a8>50|D A:f870,c860 J:3838,5860
o_jaune|A=d2a63c J=3f6470 S=e6dcc4|m A:b9a2,eedc,7e66 J:3636,b92e,ee5d,7e20 S:b1a8>50|D A:f870,c860 J:3838,5860
o_neige|A=d6c296 J=3f828c H=8a5030|m A:f048,c038,711e J:ff94,da62,8230 H:6a3f,7746,9863,b37c|D A:f870,c860 J:3838,5860 H:5840
o_blanc|A=dde2de J=70507e H=5a4a48|m A:c8c8,e8e8<40,b1ab,867f J:ff94,da62,8230 H:6a3f,7746,9863,b37c
o_or|A=4c4458 J=8e323e H=8a5a3a|m A:3840,4860 J:ff94,da62,8230 H:6a3f,7746,9863,b37c
o_guilde|A=dcc88e C=2f6080 J=2f6080 H=6a4634|m A:a8b8,c8d8,f8f8 C:e858,8040,c050 J:ff94,da62,8230 H:6a3f,7746,9863,b37c
o_leaf|H=c28c4c A=4f806c B=d2a252|m H:4930,2e22<60,7148*,4527,8850,5536 A:ee5d,ad44 B:5088,78b8,3068|D H:8860<76,5840,b080 A:c860,f870 B:70a0,3838>62
o_rival|H=b4643c A=46664f P=8a7350|m H:e0a0,5830<65,a868<65,f0c0,c888<65 A:4848,3030 P:a868>65,5830>65,c888>65
o_kimono|H=5c4038 A=4a6ea0 C=cfa548|m H:5a5a,2121,3131,8888 A:f838,9114,cc1c C:48a0,3151
o_karate|H=74503a A=e2d6b8 C=406c8c|m H:2f2e<45,4949<45 A:c2b8,6950,eeee>58,9088 C:e150,8e28
v_garcon|H=443e44 A=4f8c9c P=8c7a5a|m H:7148*,a36f,c38b,4930*,8b66* A:8e28,4d18,d34c P:2943,2f4d|G A:e868,b050,7038 P:3030,5050
v_dame|H=443c48 A=e4c97c C=5f8c7a|m H:a36f,4930,c38b,7148*,2e22 A:eeee>60,c8c8,6950 C:c080,ab98,f098|G H:9870,5030,7848<60* A:f8f8,e0c8 C:d098,a080
v_monsieur|A=5e6478 C=ba7c40|m A:6266,b18a,9071,4930* C:6142,462d|G A:a898,8878,6058 C:4848,9860
v_burt|A=74734a P=7e4e3c|m A:424b,2226,606d P:5f58,a59a|G A:3030,5050,3830<25 P:5048,3830>25
v_guitare|H=b8583c A=3f5e70 C=cda04e|m H:9071<50,c4a5<48,6266<48,4930<50 A:a6a6,2d49,2970 C:c4a5>48,9071>50,6266>48,662e|G H:5050,3838<38 A:3838>38,6020,c828,a020 C:8068,6838
v_danse|H=9a7440 A=c2683c C=4a6c8c|m H:462d,6d65,4b43<45 A:488e,346c,55b5 C:9071>62,a685,c4a5|G H:6040<42,4030<42 A:60b0,5060,3048 C:c8a8,7868,9860
v_ombrelle|H=7e4e32 A=4f909c|m H:1623,4949 A:d858,f683,9731,6638,a058|G H:3030,5048 A:b850,e888,c850,9838,7040,b868
v_ecoliere|H=d2a254 A=5f905c C=90603c|m H:6d2f,4930*,8950,ac6c A:ff8b,c562,b0c6|G H:6840,4828,9058 A:6068,8898,4040 C:9838,d048
v_ecolier|H=48404a A=9c4844 P=5c667c|m H:8b66,4930,a685,2e22,e8ae A:114f,1868,1430 P:834a>60|G H:8068<38,5040<38,a888 A:3890,1858 P:8068>38,5040>38
morgane|H=94463a A=406c7e P=4c7384 C=c49be0|m H:4455,1f22,323c,3c46,5f72 A:6f39,ac4f,572b,9541|G H:4c6e,263d A:922d,541a,c14c P:ffff>50,c1c1 C:0dd6
h_f|C=943a58 H=b9824a J=557f5c P=4a5c80 K=efc09a|m C:d850,a830,7818,5311,e27e K:b57e,dab0 H:9863,6a3f,7746,b37c J:ff94,da62,8230 P:4665,2834|G C:eb68,673a<20,fad9 H:5150<45,2524<45 J:f9fa,e2ef,9a88 P:63bf,4264|D C:c040<47,f860<47 J:c040>47,f860>47 H:a068,4830<55*,7858<50*,2838
h_m|S=dccda8 W=e8dcbe H=48404c J=7a4c72 P=5e5e4a C=d9a646 K=f0c6a4 B=bfa985|m W:e8e8<45,c8c8<45,a8a0<45,776e<45,c7be C:c068,e890 K:b57e,dab0 H:9863,6a3f,7746,b37c J:ff94,da62,8230 P:4665,2834|G B:627b<14,4a5a<24,1829<15 W:dee6<20,ffff<18 H:1829>15 C:ff62<20,c541<20,bd9c,ffc5 J:1829>25,4a5a>25,627b>25 S:c541>25,ff62>25 P:1829>55,4a5a>55,627b>50 J:c541>88,ff62>88|D W:d8e0,f8f8 B:3040<44,1828<30,6078<30 J:3040>44,6078>44,4858>44 C:c040,f860
jeannine|H=66803e A=4c5444 C=d2883e|m H:7050,4838<50,9870 A:3030,4848,4838>50 C:9838,d858|G H:5d44,4c35<35,3520 A:1a1a,2d2d,4c35>35 C:c126,6e20
inezia|H=ae4c40 A=3f8c82 C=daaa44|m H:418d<42,023e<42,1755<42,4088 A:418d>42,023e>42,1755>42 C:8c17>42 H:8c17<42|G H:3030<38,2020<38 A:28a8,3058 C:f8e8,9888,c8b0
bardane|W=8e5e3e A=5a6c84 C=c9553e O=dac69c|m W:eeee<40,a6a6,958c A:a36f>45,662e,4a29>45,7148>62 C:306a,3890|G W:f8f8,c0c0 A:8068,a088,5040 O:c868,8848 C:3090,3060
sandra|H=b45c3c A=4c825c K=664a3a|m H:2840<52,58b0<52,3880<52,70d8<52 A:2840>52,58b0>52,3880>52,70d8>52 K:5028,3838|G H:3bb2<36,1352<36,3384<30,256a<30 A:3bb2>36,1352>36,3384>30,256a>30 K:1f1f,2533,1325,3313
carolina|H=dbaa4c A=8c6c9e|m H:8d31,5018,c133,cf2a A:8ed4,50a0,2d49|G H:b838,6030<30,9038 A:4898,3060,3040,a0d8,a0e0,2030
goyah|H=dcd5c8 A=3f608e C=dba844|m H:dc9a<60,af0d<56,e730<56,f56c<56 C:dc9a>60,af0d>56,e730>56,f56c>56 A:d6ea,b8c8|G H:e880<40,c848<40,9830<40,a048<40,7030<30 C:e880>40,c848>40,9830>40,a048>40 A:e0f0,b0c0,8080
noe|H=9d8cb8 C=414e6c A=8a3f4e B=d9b45c P=6a5a48|m H:4d96<78,94b1,2943 C:2f2e<48,4949<48,8975<48,6d4b<48 B:cce3<45,dc9a A:c0b4>58,cce3>58,6950>62 P:cf96>78,6d4b>68,4d96>86|G H:98d0,78a0,4058<70 C:8888<20,4848<16,2828<16 A:c8c0>27 B:c8c0<18,c8b8>30 A:f8f8>27,8888>27 P:c8c0>42,a898>40,9068>42,4058>86
firmin|H=ece5d6 A=6f82a0|m H:958c,c0b4,a6a6,6950<55 A:6eb3,b0e0,97b7,346c|G H:a8a8,7080 A:70a0,3858,b8d8,28a0,2070
e_combat|H=74402c A=4f72a2|m H:2f2e,1828,4949,6e6e A:6d2f,e848,c133|G H:3830 A:b048,e050,7838
e_insecte|H=c88c5c A=7c629c P=4c6880|m H:e0c5<78,b59f<78,fcde,7058 P:e0c5>78,b59f>78 A:0094,00b8|G H:f6b4<28,bd83<28 A:5a7b,5aa4,4a5a,c5c5>45,eeee>45 P:315a>50,398b>50
e_riche|H=44424c A=8e4454|m H:a36f,7148*,c38b,4930,2e22 A:c8c8,6950,ab98|G H:8868,6040<26,5030<26 A:c8c0,e8f0,a890,5850
e_montagne|A=5a808c C=daaa40 B=8e4440|m A:a080,c0a0,6860 C:d868,9850 B:3060,4898|G A:c0a8,8878 C:e870,a850 B:2860
e_feu|H=b8582f A=63405a C=dab870|m A:f1ac,1623,2d49,4f6f C:f170 H:ece4,e9e0|G H:ecbb<17}45,a98d<17}45 A:ecbb>17}45,a98d>17}45,6a52,ecbb>60,a98d>60 C:e22c}45,842c,b21f}45,e22c>62,b21f>62
e_sac|H=ac6c3e A=c28c38 P=5c627e|m H:5050,3830 A:3040,5870,60b0 P:6878,4850|G H:5050,38302<35 A:38306,5870,60b0 P:4850,6878
'''
BALLES=dict(h_m=[(72,28,100,46)],aldric=[(0,85,21,100)],rocketr=[(0,25,17,38)],rangerm=[(75,26,100,48)],e_riche=[(66,28,100,44)])   # les Poke Balls gardent leur rouge
S={}
for l in T.strip().split('\n'):
    p=l.split('|');k=p[0];c={a.split('=')[0]:np.array([int(a.split('=')[1][i:i+2],16)/255 for i in(0,2,4)]) for a in p[1].split()}
    S[k]=(c,{q[0]:[(w.split(':')[0],t) for w in q[2:].split() for t in w.split(':')[1].split(',')] for q in p[2:]})
LU=np.array([.299,.587,.114]);P=re.compile(r'([0-9a-f]+)([<>]\d+)?(\}\d+)?(\*)?$')
def rampe(c,L,L0):
    'nuances de la couleur c : meme relief que la matiere d\'origine'
    l=float(c@LU);t=np.clip(L/max(L0,.05),.2,2.4)[:,None]
    o=np.where(t<=1,c*t**1.05,c+(1-c)*np.clip((t-1)*l/(1-l+1e-6),0,1)*.6)
    return np.clip(o*(1+np.where(t<1,(1-t)*np.array([-.05,-.02,.10]),0)),0,1)
def habille(im,k,v,base,nx=1,ny=1):
    'im : image d\'origine, base : version teintee, v : m, G ou D, nx x ny images dans la planche'
    if k not in S or v not in S[k][1]:return base
    C,R=S[k];a=np.array(im.convert('RGBA'));o=np.array(base);H,W=a.shape[0]//ny,a.shape[1]//nx;op=a[...,3]>90
    y=np.zeros(op.shape);x=np.zeros(op.shape)
    for j in range(ny):
        yy=np.nonzero(op[j*H:j*H+H].any(1))[0]
        if len(yy):y[j*H:j*H+H]=((np.arange(H)-yy[0])/(yy[-1]-yy[0]+1)*100)[:,None]
    x[:]=np.arange(a.shape[1])%W/W*100
    code=np.array(['%02x%02x%02x'%tuple(c) for c in a[...,:3].reshape(-1,3)]).reshape(op.shape);names=sorted(C);role=np.zeros(op.shape,int);flou=np.zeros(op.shape,int);vu={c for c in np.unique(code[op])};mq=[]
    for r,t in R[v]:
        h,z,xx,f=P.match(t).groups();cs=[c for c in vu if c.startswith(h)]
        if not cs:mq.append(t);continue
        m=op&np.isin(code,cs)
        if z:m&=(y<int(z[1:])) if z[0]=='<' else (y>=int(z[1:]))
        if xx:m&=x>=int(xx[1:])
        (flou if f else role)[m]=names.index(r)+1
    if flou.any():   # couleurs partagees : le pixel suit la matiere qui le touche
        rgb=a[...,:3].astype(float);lum=rgb@LU/255;autre=op&(role==0)&(flou==0)&(lum>.45)
        for _ in range(4):
            n=lambda m:cv2.filter2D(m.astype(np.float32),-1,np.ones((3,3),np.float32),borderType=cv2.BORDER_CONSTANT)
            nr=np.zeros(op.shape)
            for i in range(1,len(names)+1):u=n(role==i);nr=np.where((flou==i)&(u>=n((role>0)&(role!=i))),u,nr)
            ok=(flou>0)&(nr>0)&(nr>=n(autre));role[ok]=flou[ok];flou[ok]=0
    L=(a[...,:3]/255)@LU
    for i,r in enumerate(names):
        m=role==i+1
        if m.any():
            l=L[m];hi=l[l>=np.percentile(l,35)];o[m,:3]=(rampe(C[r],l,hi.mean())*255+.5).astype(np.uint8)
    for x0,y0,x1,y1 in BALLES.get(k,()) if v=='G' else ():
        m=op&(x>=x0)&(x<=x1)&(y>=y0)&(y<=y1);o[m]=np.array(base)[m]
    if mq:print('  introuvable',k,v,mq)
    return Image.fromarray(o)
from PIL import Image
