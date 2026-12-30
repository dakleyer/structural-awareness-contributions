from pathlib import Path
import json, hashlib
from kernel import walk,compose
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text()
def load(p):return json.loads(read(p))
def chunks(p):return [x.splitlines() for x in read(p).strip().split('\n') if x]
rev='3d22597fbb293070aabc9f61115c1645682b82d8'
dictionary=dict(id='perspective-beyond-atlas-tags',version='0.2.0',blob_sha='4da85bb6ab30a565a36cde3e385165d0080edb70')
n,e,s,t=json.loads(read('input/records.js').split('=',1)[1].strip()[:-1])
sites=load('input/navigation.json')['sites']
ed=load('editorial.json')
refs=ed['refs']|load('references.json')|load('dds-refs.json')|load('portfolio-refs.json')|load('voces-refs.json')|load('movilidad-refs.json')|load('decisiones-refs.json')|load('continuidad-refs.json')|load('limites-refs.json')
cards=ed['cards']
for k in ['E1563','E1560','GH050','T2776']:refs[k]=s[k]+['Ficha de fuente · antecedente temático']
lines=read('ideas.txt').splitlines()+read('portfolio.txt').splitlines()+read('voces.txt').splitlines()+read('movilidad.txt').splitlines()+read('decisiones.txt').splitlines()+read('continuidad.txt').splitlines()+read('limites.txt').splitlines()
for j in range(0,len(lines),5):
    k,label,title,ids=lines[j].split('|')
    body=lines[j+2:j+5]
    if k not in n:n[k]=[label,lines[j+1],'Propuesta experimental · consulte las condiciones del ejemplo.',None,[]]
    cards[k]=dict(title=title,body=body,definition=lines[j+1],sources=ids.split(),canonical=n[k][0],url=n[k][3])
for k,c in cards.items():
    for z in c['sources']:
        if z not in n[k][4]:n[k][4].append(z)
for z,v in refs.items():s.setdefault(z,v[:2])
why={}
for l in read('bridges.txt').splitlines()+read('voces-bridges.txt').splitlines()+read('movilidad-bridges.txt').splitlines()+read('decisiones-bridges.txt').splitlines()+read('continuidad-bridges.txt').splitlines()+read('limites-bridges.txt').splitlines():
    a,b,p,w=l.split(' ',3)
    ed['edges'].append(dict(verb=p,why=w,**{'from':a,'to':b}))
for i,x in enumerate(ed['edges']):
    a,b=x['from'],x['to']
    old=[y[3] for y in e if y[:2]==[a,b]]
    if not old:
        old=['PBX-'+str(i+1).zfill(3)]
        e.append([a,b,x['verb'],old[0]])
    for oid in old:why[oid]=x['why']
edges={i:[a,b,p] for a,b,p,i in e}
assert len(edges)==len(e) and len(n)==278
for l in t:
    if l[0]=='Non-fungible composition':l[1]='EA-NFC'
    if l[0]=='Residual Indeterminacy':l[1]='EA-RI'
for title,ids in sites['tegrity.ai']['routes']:
    for term,i in [('Non-fungible composition','EA-NFC'),('Residual Indeterminacy','EA-RI')]:
        if title==term:ids.insert(0,i)
for k in ['EA-ABCD','EA-DET','EA-REQ','EA-DIST']:
    sites['tegrity.ai']['routes'].append([n[k][0],[k]])
    t.append([n[k][0],k,'tegrity.ai'])
paths={}
for block in read('positions.txt').splitlines():
    if '|' in block:
        domain,origin,activity,question,scope,capability=block.split('|')
        position=dict(origin=origin,activity=activity,question=question,scope=scope,capability=capability,
          as_of='2026-12-30',dictionary_version=dictionary['version'],graph_revision=rev+'+G0.2',scenario='constructed_illustration')
        prefix=[origin];steps=[]
    else:
        dest,role,reason=block.split(' ',2)
        a=prefix[-1]
        q=next((x for x in e if x[:2]==[a,dest]),None)
        if not q:q=next(x for x in e if x[:2]==[dest,a])
        steps.append(dict(edge_id=q[3],direction='forward' if q[0]==a else 'reverse',prefix=prefix,abcd=role,abcd_reason=reason,
            item_refs=list(dict.fromkeys(cards[a]['sources']+cards[dest]['sources']+['M1','F2'])),
            reviewer='Codex · G0',confidence='Condicionada a los supuestos del ejemplo construido.',
            basis={dict(A='delivered',B='method',C='route',D='material_barrier')[role]:reason}))
        paths[domain]=walk(position,edges,steps)
        prefix=prefix+[dest]
        assert paths[domain]['prefix']==prefix
def compose_example():
    offers=[]
    for owner,key,fact in [('Almacén','lote','Existe el lote L7'),('Calidad','ensayo','El ensayo cubre L7'),('Compras','pedido','El pedido se refiere a L7')]:
        offers.append(dict(producer=owner,function=key,authority='Atestiguar sólo '+key,scope='L7',predicate=key,proposition=fact,
            effective=8,received=9,expires=12,role='A',profile_version='logistica/1',determination='established',unknown_qualifiers=[],lineage=owner+'/L7',basis='Registro local del ejemplo',value=True))
    return offers
offers=compose_example()
question='¿Constan todas las condiciones para el segundo destino?'
# Source contracts are specified by the receiver independently of incoming values.
contracts={('Almacén','lote'):('Existe el lote L7','Almacén/L7'),
           ('Calidad','ensayo'):('El ensayo cubre L7','Calidad/L7'),
           ('Compras','pedido'):('El pedido se refiere a L7','Compras/L7')}
policies={(owner,key):dict(receiver='Expedición',question=question,scope='L7',
    capability='Cotejar identificadores de lote en tres registros',role='B',
    basis='La declaración acota '+key+' para el lote de la expedición',
    profile_version='logistica/1',function=key,authority='Atestiguar sólo '+key,
    proposition=fact,lineage=origin,valid_until=12)
    for (owner,key),(fact,origin) in contracts.items()}
example=compose(question,'L7',10,['lote','ensayo','pedido','permiso de destino'],offers,policies)
