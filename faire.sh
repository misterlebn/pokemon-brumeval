cd /home/claude/bvl && python3 patch2.py && python3 patch3.py && cp monde.js src/world.js && for f in src/*.js;do node --check $f||exit 1;done; python3 build.py
