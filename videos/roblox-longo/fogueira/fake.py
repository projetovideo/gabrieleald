import json,re
F=json.load(open('roteiro/falas.json',encoding='utf-8')); F=F if isinstance(F,list) else F['falas']
t=0;T=[]
for f in F:
    p=[]
    for w in f['texto'].split(): p.append({'w':w,'t':round(t,3)}); t+=.31
    T.append({'id':f['id'],'papel':f['papel'],'t0':p[0]['t'],'palavras':p}); t+=.15+f.get('pausa',.4)
 #json.dump(T,open('roteiro/tempos.json','w',encoding='utf-8'),ensure_ascii=False); json.dump({'total':t},open('roteiro/offsets.json','w')); print(t)
src=open('roteiro/montar.py',encoding='utf-8').read(); n={int(x['id'][1:]):[q['w'] for q in x['palavras']] for x in T}
for a,b in sorted({(int(a),int(b)) for a,b in re.findall(r'(?:W|dt=|MV\(\d, |SOM|EX\(\d, |SPOT|FL)\(?\(?(\d{2,3}), (\d+)\)',src) if int(a) in n}): print(a,b,n[a][b] if b<len(n[a]) else 'FORA!','|',' '.join(n[a]))
