b='/home/claude/bvl/src/';t=open(b+'index.tpl.html',encoding='utf8').read()
s=''.join('<script>\n'+open(b+f+'.js',encoding='utf8').read()+'</script>\n' for f in('assets','sprites2','sheets','engine','dex','regions','world','data','story','audio','game','battle','legende','main','cine','aventure'))
open('/home/claude/bvl/index.html','w',encoding='utf8').write(t.replace('<!--SCRIPTS-->',s));print(len(t+s)/1e6,'Mo')
