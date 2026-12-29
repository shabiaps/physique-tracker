"""python3 tools/draw/render.py, from the repo root: draws every exercise in moves.py into ex/ and links it in exercises.json."""
import json,moves as mv
from body import *
from concurrent.futures import ProcessPoolExecutor as PE
uniq={}
for q in mv.M:
    if id(mv.M[q]) not in uniq or uniq[id(mv.M[q])][:2]=='p_':uniq[id(mv.M[q])]=q  # name files after a list entry when there is one
def go(q):
    a,b,p,c=mv.M[q]
    try:return q,frames([a,b],p,c),None
    except Exception as e:return q,None,repr(e)
if __name__=='__main__':
    name=lambda q:'d-'+uniq[id(mv.M[q])]
    with PE() as ex:
        for q,f,e in ex.map(go,uniq.values(),chunksize=8):
            assert not e,(q,e)
            for i in(0,1):f[i].convert('RGB').save(f'ex/{name(q)}-{i}.webp',quality=55,method=6)
    rows=json.load(open('exercises.json'))
    for r in rows:
        k=r[0] if r[0] in mv.M else r[0][1:]
        if not r[5] or r[5][:2]=='d-':r[5]=mv.SAME.get(k) or name(k)
    open('exercises.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rows)+'\n]\n')
    print({q:name(q) for q in mv.M if q[:2]=='p_'},len(uniq))
