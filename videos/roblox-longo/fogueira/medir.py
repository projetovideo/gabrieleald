import sys,json; sys.argv=['x']; sys.path.insert(0,'roteiro')
exec(open('roteiro/montar.py',encoding='utf-8').read().split('# ---------------- montagem')[0])
PL.sort(key=lambda p:p[0]); L=[]
for a,b in zip(PL,PL[1:]+[(FIM,)]):
    if b[0]-a[0]>3.6 and a[1]!='RW': L.append((round(b[0]-a[0],1),round(a[0],1),'3D' if a[1] is J3 else '2D'))
print('longos',sorted(L,reverse=True)[:30])
print('abertura: regra',S(1),'botão',S(3),'cabo',S(11),'andar 7',S(12),'gato',S(20))
mid=[round((a[0]+min(b[0],a[0]+3))/2+.1,2) for a,b in zip(PL,PL[1:]+[(FIM,)]) if b[0]-a[0]>.15]
json.dump(mid,open('mid.json','w')); print(len(mid))
for c in json.load(open('roteiro/capitulos.json',encoding='utf-8')): t=int(S(c['primeira'])); print(f"{t//60}:{t%60:02d} {c['titulo']}")
