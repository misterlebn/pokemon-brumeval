# fonctions globales declarees deux fois : la seconde ecraserait la premiere sans prevenir
import re,glob,collections,sys
O=open('build.py').read();O=O[O.index("('assets'"):];L=re.findall(r"'(\w+)'",O[:O.index('))')]);D=collections.defaultdict(list)
for f in L:
    if f in('assets','sprites2','sprites3','matieres','sheets','fxdata','ombres','animdata','dresdata'):continue
    for l in open(f'src/{f}.js',encoding='utf8'):
        m=re.match(r"(?:async )?function (\w+)\(",l)
        if m:D[m[1]].append(f)
        for n in re.findall(r"(?:^|[;}])(?:async )?function (\w+)\(",l)[0:]:
            if f not in D[n]:D[n].append(f)
X={k:v for k,v in D.items() if len(set(v))>1}
print('FONCTIONS EN DOUBLE',X) if X else None
