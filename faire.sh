cd /home/claude/bvl && python3 patch2.py && python3 patch3.py && python3 patch4.py && cp monde.js src/world.js && for f in src/*.js;do node --check $f||exit 1;done; python3 build.py
# noms declares deux fois : une page aurait un script muet
python3 - <<'P'
import re
o=re.search(r"for f in\((.*?)\)",open('/home/claude/bvl/build.py').read()).group(1).replace("'","").split(',')
open('/tmp/tout.js','w').write('\n'.join(open(f'/home/claude/bvl/src/{f}.js',encoding='utf8').read() for f in o))
P
node --check /tmp/tout.js || { echo "NOMS EN DOUBLE"; exit 1; }
python3 doublons.py
