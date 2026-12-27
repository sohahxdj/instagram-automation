import json,sys
n=sys.argv[1];j=json.load(open(f't{n}.json'))
open(f'../tpl/w{n}.js','w').write('const W='+json.dumps([round(w['t'],3) for w in j['words']])+';const VDUR='+str(round(j['duration'],3))+';\n')
