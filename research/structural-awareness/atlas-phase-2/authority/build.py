"""Non-destructive overlay of the public Perspective Beyond portal, 3d22597."""
from data import *
from html import escape as h
import sys
out=root/('release' if len(sys.argv)>1 else 'site')
out.mkdir(exist_ok=True)
branch='atlas/authority-kernel-g0-20261230'
repo='https://github.com/dakleyer/structural-awareness-contributions/blob/'+branch+'/research/structural-awareness/atlas-phase-2/authority/'
base=sys.argv[1] if len(sys.argv)>1 else None
if base and not (base.startswith('https://') and base.endswith('/')):raise ValueError('HTTPS directory required')
def put(file,body): (out/file).write_text(body,encoding='utf-8')
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def href(url,label):return '<a href="'+h(url)+'">'+h(label)+'</a>'
def title(k):return cards[k]['title'] if k in cards else n[k][0]
def node(k):return href(k+'.html',n[k][0])
def source(z):
    v=refs.get(z,s[z]); x=href(v[1],v[0])
    if len(v)>2:x+=' <small>'+h(v[2])+'</small>'
    if v[1]!=s[z][1]:x+=' · '+href(s[z][1],'Ficha de fuente')
    return x
def page(file,name,body,domain=None,graph=None,metadata=None):
    canonical=(base+file if base else repo+'site/'+file)
    robots='<meta name="robots" content="noindex">' if not base else '<link rel="canonical" href="'+h(canonical)+'">'
    nav=href('index.html','Perspective Beyond')+' '+href('az.html','Conceptos A–Z')+' '+href('routes.html','Recorridos A/B/C/D')
    if domain:nav+=' '+href(domain+'.html',sites[domain]['name'])+' '+href(domain+'-concepts.html','Conceptos principales')
    nav+=' '+href((domain+'.html' if domain else 'index.html')+'#connect','Conecta tu bot')
    extra='<script type="application/ld+json">'+js(metadata)+'</script>' if metadata else ''
    scripts='<script defer src="records.js"></script><script defer src="graph.js"></script>' if graph else ''
    put(file,'<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'+robots+'<title>'+h(name)+' · Perspective Beyond</title><link rel="stylesheet" href="portal.css">'+extra+scripts+'<body class="pb-page"><main><nav class="pb-nav">'+nav+'</nav><small>ATLAS DE PENSAMIENTO　 /　 EDICIÓN EXPERIMENTAL 01　 /　 30 DIC 2026</small><h1>'+h(name)+'</h1>'+body+'<footer>'+href('https://dakleyer.github.io/perspective-beyond/atlas/','Atlas de origen')+' · '+href('https://integralmanagement.ch/atlas-reader/','Lector completo')+' · '+href('atlas.json','Datos JSON')+'</footer></main></body></html>')
def plot(k):
    return '<div class="pb-stage" data-start="'+k+'" lang="es"><div class="pb-plot"><div class="pb-bar"><label>Buscar <input type="search" placeholder="Concepto, tema o ID"></label><button data-home>Inicio</button></div><div class="pb-list"></div><div class="pb-net">'+node(k)+'</div><div class="pb-controls"></div></div><article class="pb-card" aria-live="polite">'+node(k)+'</article></div>'
def tiles(ids):
    return '<div class="pb-grid">'+''.join('<a href="'+k+'.html"><small>'+h(k)+' · '+h(n[k][0])+'</small><br>'+h(title(k) if k in cards else n[k][1])+'</a>' for k in dict.fromkeys(ids))+'</div>'
def domlink(d):return href(d+'.html',sites[d]['name'])
def domains(ds):return '<div class="pb-grid">'+''.join(domlink(d) for d in ds)+'</div>'
def bot(d):
    return '<section id="connect"><h2>Conecta tu bot</h2><p>'+href('entry.txt','Instrucciones para esta edición')+'</p><p>Abre la '+href('https://integralmanagement.ch/atlas-reader/entrada.txt','entrada pública al lector')+' o comparte el '+href((d or 'atlas')+'.json','mapa de esta edición')+' junto con tu pregunta. El lector público conserva la edición anterior hasta la integración.</p><blockquote>Empieza en '+h(paths[d]['position']['origin'] if d else 'EA-NFC')+'. Recorre las relaciones en su sentido documentado. Vuelve a cada fuente, indica qué queda sin resolver y conserva el límite de cada conclusión.</blockquote></section>'
def route(d):
    v=paths[d];p=v['position']
    return '<section id="walk"><h2>'+h(p['question'])+'</h2><p>'+h(p['activity'])+' · '+h(p['scope'])+'</p><p>'+h(p['capability'])+'</p><small>EJEMPLO CONSTRUIDO · ORIGEN '+node(p['origin'])+'</small><ol>'+''.join('<li><b>'+x['abcd']+'</b> '+node(x['to'])+' · '+h(x['abcd_reason'])+' <small>'+x['edge_id']+' · '+x['direction']+'</small></li>' for x in v['steps'])+'</ol><p>'+('La rama termina en D bajo las condiciones indicadas.' if v['terminal_kind']=='D' else 'Fin del ejemplo. La investigación puede continuar.')+'</p></section>'
def sitemap(file,names):
    if base:put(file,'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+h(base+x)+'</loc></url>' for x in sorted(set(names)))+'</urlset>')
def description(k):return cards[k]['definition'] if k in cards else n[k][1]
def chain(k):
    z=[chain for chain in ed['chains'] if set(chain)&set(n[k][4])]
    return ''.join('<h3>Recorrido documental</h3><ol>'+''.join('<li>'+source(i)+'</li>' for i in chain)+'</ol>' for chain in z)
put('portal.css',read('input/portal.css')+"""
html{scroll-padding-top:12px}body{overflow-wrap:anywhere}.pb-page main{padding-block:26px}.pb-page h1{max-width:29em;font-size:clamp(2rem,4vw,3.8rem)}.pb-page section,.pb-page footer{border-top:1px solid #b0bbb7;margin-top:30px;padding:15px 0}.pb-page small{font:600 12px/1.5 system-ui;letter-spacing:.035em;color:#476468}.pb-page .essay{max-width:710px;font:21px/1.55 Georgia;margin:38px auto}.pb-page blockquote{margin:18px 0;padding:14px 22px;background:#e1eee9;border-left:4px solid #147560;max-width:800px}.pb-page li{margin:10px 0}.pb-page b{color:#943b1e}.pb-page .pb-grid a{line-height:1.35}.pb-page .pb-net a{padding:0}.pb-page .pb-card a{overflow-wrap:anywhere} .pb-page .pb-card{max-height:510px} .pb-page .pb-card p{margin:10px 0}
""")
client=read('input/graph.js').replace("const cite='Perspective Beyond · '+name+' ('+focus+'). '+url;", "const cite='Perspective Beyond · '+name+' ('+focus+'). '+new URL(url,location.href);")
client=client.replace("link(base+'mapa/?centro='+focus+'&red=ideas&radio=1',tr('Ampliar grafo','Expand graph'))","(focus.startsWith('EA-')?link('routes.html','Recorridos A/B/C/D'):link(base+'mapa/?centro='+focus+'&red=ideas&radio=1',tr('Ampliar grafo','Expand graph')))")
client=client.replace("esc(nodes[k][3])","esc(new URL(nodes[k][3],location.href).href)").replace('const exported=svg.replace','const exported=svg.replace(\'href="\'+url+\'"\',\'href="\'+esc(new URL(url,location.href).href)+\'"\').replace')
put('graph.js',client)
graph={k:[v[0],description(k),cards[k]['title'] if k in cards else v[2],k+'.html',v[4]] for k,v in n.items()}
put('records.js','window.PB_RECORDS='+js([graph,e,s,t])+';')
roles='A · resultado entregado. B · base evaluable. C · exploración fundada. D · influencia material fuera del alcance efectivo. La falta de datos para asignar un papel deja la evaluación pendiente.'
index='Selecciona un vecino para cambiar el centro del grafo. Pulsa el centro para leer su ficha, seguir el argumento y abrir las fuentes.'
def thematic(d):
    entries=[(label,k) for label,k,domain in t if domain==d]
    return '<details><summary>'+h(sites[d]['name'])+' · '+str(len(entries))+' temas</summary><ul>'+''.join('<li>'+href(k+'.html',label)+'<br><small>'+h(title(k))+'</small></li>' for label,k in entries)+'</ul></details>'
assert all(k in cards and domain in sites for _,k,domain in t)
topics='<section id="temas"><h2>Buscar por tema</h2>'+''.join(thematic(d) for d in sites)+'</section>'
continuity_ids=[l.split('|')[0] for l in read('continuidad.txt').splitlines()[::5]]
cycle={a:b for a,b,_,_ in (l.split(' ',3) for l in read('continuidad-bridges.txt').splitlines())}
sequence=[]
cursor='G18'
while cursor not in sequence:
    sequence.append(cursor)
    cursor=cycle[cursor]
assert cursor=='G18' and len(sequence)==16 and set(sequence)==set(continuity_ids)
feature='<section id="continuidad"><h2>Quién sostiene el servicio</h2><p>Dieciséis preguntas sobre el trabajo que permite mantener una operación en marcha. Empieza por el recorrido completo o entra por uno de sus casos.</p>'+tiles(['G18','G47','G52','G40'])+'</section>'
limits_ids=[l.split('|')[0] for l in read('limites.txt').splitlines()[::5]]
feature='<section id="limites"><h2>Lo que el expediente deja fuera</h2><p>¿Quién decidió comprar la nube? ¿Por qué sigue pendiente una reparación que ya se hizo? Sigue las dieciocho fichas desde la primera pregunta o entra por uno de estos casos.</p>'+tiles(['dg-frame_change','G46','G45','G39'])+'</section>'+feature
page('index.html','¿Qué podemos decidir con lo que sabemos?',plot('EA-NFC')+'<p>'+index+'</p><h2>Nueve puntos de entrada</h2>'+domains(sites)+feature+topics+'<h2>De la pregunta al criterio</h2>'+tiles(['EA-ABCD','EA-DET','EA-RI','EA-NFC','EA-REQ','EA-DIST'])+'<h2>Fichas desarrolladas</h2>'+tiles([k for k in cards if not k.startswith('EA-')])+bot(None),graph=True)
page('az.html','Conceptos A–Z','<p>Un ID por concepto. Las distintas entradas temáticas llevan a la misma ficha.</p><ol>'+''.join('<li>'+node(k)+' · '+k+(' · Desarrollo editorial' if k in cards else '')+'</li>' for k in sorted(n,key=lambda k:n[k][0].casefold()))+'</ol>')
page('routes.html','Una relación, distintas lecturas','<blockquote>'+roles+'</blockquote><p>La ficha conserva la idea. El recorrido añade quién pregunta, qué puede comprobar y cuándo. B y C permiten continuar. D cierra esa rama. Una parada por presupuesto se registra por separado.</p>'+''.join('<h2>'+domlink(d)+'</h2>'+route(d) for d in sites))
membership={d:list(dict.fromkeys([v['key']]+[k for _,ids in v['routes'] for k in ids]+paths[d]['prefix'])) for d,v in sites.items()}
menus={}
for d,v in sites.items():
    label=v['name']; ids=membership[d]
    menu=[(d+'.html','Proyecto Atlas'),(d+'-concepts.html','Conceptos principales'),(d+'.html#walk','Recorrido'),(d+'.html#connect','Conecta tu bot'),(d+'-map.html','Mapa del sitio')]
    menus[d]=[dict(url=(base or '')+k,label=l) for k,l in menu]
    put(d+'.json',js(dict(domain=d,positioned_path=paths[d],ids=ids,menu=menus[d],atlas='atlas.json',revision=rev)))
    page(d+'.html',label+' · Atlas','<nav class="pb-nav">'+''.join(href(k,l) for k,l in menu)+'</nav><p class="pb-q">'+h(v['question'])+'</p>'+plot(v['key'])+'<p>'+index+' El mapa permite contrastar la pregunta del sitio con otros ámbitos de trabajo.</p>'+route(d)+thematic(d)+'<h2>Conceptos principales</h2>'+tiles(ids)+bot(d),d,True)
    page(d+'-concepts.html',label+' · Conceptos principales',''.join('<section><h2>'+h(l)+'</h2>'+tiles(keys)+'</section>' for l,keys in v['routes']),d)
    page(d+'-map.html',label+' · Mapa del sitio','<nav>'+''.join(href(k,l)+' · ' for k,l in menu)+'</nav><ol>'+''.join('<li>'+node(k)+'</li>' for k in ids)+'</ol><h2>Otros sitios</h2>'+domains([q for q in sites if q!=d]),d)
    sitemap(d+'-sitemap.xml',[k for k,l in menu if '#' not in k]+[k+'.html' for k in ids])
put('menus.json',js(menus))
put('entry.txt','Perspective Beyond · 2026-12-30 · G0\nAbra atlas.json. Use nodes[id], item_refs y relationships. Conserve los identificadores, dirección y revisión. Para recorridos use paths[domain] y su posición. Los roles A/B/C/D sólo valen en ese prefijo. Vuelva al original. No traslade autoridad entre fuentes.\n'+''.join(d+' · '+d+'.json · '+paths[d]['position']['question']+'\n' for d in sites))

def diagram(k,near):
    order=sorted(near,key=lambda x:(x[3] not in why,x[3]))
    order=list(dict.fromkeys(x[1] if x[0]==k else x[0] for x in order))[:5]
    H=72+52*len(order)
    def row(i,y,active=False):
        label=h(n[i][0])
        return f'<a href="{i}.html"><rect x="22" y="{y}" width="326" height="42" rx="7" fill="{("#f4cd91" if active else "#e2efea")}"/><text x="34" y="{y+14}" fill="#42585c" font-size="9">{i}</text><text x="34" y="{y+31}" font-size="{min(13,485/len(label))}" fill="#103138">{label}</text></a>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {H}" width="720" height="{2*H}" style="width:100%;height:auto;max-width:480px" font-family="Arial,sans-serif" aria-label="Entorno de {k}"><rect width="360" height="{H}" rx="9" fill="#122f37"/>'+''.join(f'<path d="M22 30H11V{85+j*52}H22" fill="none" stroke="#90cbbb"/>'+row(i,64+j*52) for j,i in enumerate(order))+row(k,10,True)+'</svg>'
records={}
series_ids={line.split('|')[0] for book in ['voces','movilidad','decisiones','continuidad','limites'] for line in read(book+'.txt').splitlines()[::5]}
further={a:(b,w) for a,b,_,w in (l.split(' ',3) for l in read('decisiones-bridges.txt').splitlines()+read('continuidad-bridges.txt').splitlines()+read('limites-bridges.txt').splitlines())}
for k,(label,desc,limit,url,ids) in n.items():
    c=cards.get(k)
    article='<p class="pb-q">'+h(label)+' · '+k+'</p><blockquote>'+h(description(k))+'</blockquote>'
    if k in limits_ids:
        article+='<p>'+href('index.html#limites','Lo que el expediente deja fuera')+' · '+str(limits_ids.index(k)+1)+' de 18</p>'
    if k in sequence:
        article+='<p>'+href('index.html#continuidad','Quién sostiene el servicio')+' · '+str(sequence.index(k)+1)+' de 16</p>'
    if c:article+='<div class="essay">'+''.join('<p>'+h(p)+'</p>' for p in c['body'])+'</div>'
    else:article+='<p>'+h(limit)+'</p>'
    if k in series_ids:
        article+='<p><b>Fuentes de esta ficha</b></p><ul>'+''.join('<li>'+href(refs[z][1],('Nueva Perspectiva · '+z+' · ' if z.startswith('D-') else refs[z][1].split('/')[2]+' · ')+refs[z][0])+'</li>' for z in c['sources'])+'</ul>'
    if k in further:
        other,reason=further[k]
        article+='<p><b>Para seguir leyendo</b></p><p>'+h(reason)+' '+href(other+'.html',title(other))+'</p>'
    if url:article+=href(url,'Abrir registro de origen')+' · '
    article+=href('index.html#node='+k,'Centrar en el grafo')+' · '+href(k+'.json','Ficha JSON')
    if k in ('C120','G17','EA-DET','C86'):
        article+='<p>'+href('a22-results.json','A22 · resultados reproducibles y contraejemplos')+'</p>'
    if k=='EA-NFC':
        article+='<p>Las tres respuestas son A para quienes las producen. Expedición comprueba su procedencia y sus condiciones y las utiliza como B para esta pregunta. No ha recibido una decisión de expedición. '+href('recepcion.json','Ver el cotejo por fuente')+'</p>'
        article+='<section><h2>¿Qué cubren las tres respuestas?</h2>'+''.join('<p><b>'+x['producer']+'</b> · '+x['proposition']+'</p>' for x in example['source_positions'])+'<blockquote>'+example['status']+' · Falta '+', '.join(example['missing'])+'. '+example['self_limit']+'</blockquote></section>'
    near=[x for x in e if k in x[:2]]
    svg=diagram(k,near);put(k+'.svg',svg)
    article+='<section><h2>Relaciones</h2>'+svg+'<p>'+href(k+'.svg','Abrir gráfico SVG')+'</p><ul>'
    for a,b,p,i in sorted(near,key=lambda x:x[3] not in why):
        article+='<li>'+node(a)+' → '+h(p)+' → '+node(b)+' <small>'+i+'</small>'+('<br>'+h(why[i]) if i in why else '')+'</li>'
    article+='</ul></section>'
    ds=[d for d in sites if k in membership[d]]
    if ds:article+='<h2>En qué sitios se utiliza</h2>'+domains(ds)
    uses=[d for d in paths if k in paths[d]['prefix']]
    if uses:article+='<h2>Lecturas según la pregunta</h2>'+''.join('<details><summary>'+h(sites[d]['name'])+' · '+h(paths[d]['position']['question'])+'</summary>'+route(d)+'</details>' for d in uses)
    more=[z for z in ids if k not in series_ids or z not in c['sources']]
    if more:article+='<section><h2>'+('Lecturas relacionadas' if k in series_ids else 'Fuentes')+'</h2><ul>'+''.join('<li>'+source(z)+'</li>' for z in more)+'</ul>'+chain(k)+'</section>'
    canonical=base+k+'.html' if base else repo+'cards.md#'+k.lower()
    article+='<section><h2>Citar</h2><p>Perspective Beyond. «'+h(label)+'». Atlas, '+k+', edición experimental 01, 30 diciembre 2026. '+href(canonical,canonical)+'</p></section>'
    record=dict(id=k,record_type='node',label=label,description=description(k),version='0.1.0',dictionary_ref=dictionary,
        evidence_status='editorial_proposal' if c else 'existing_public_record',
        item_refs=[dict(item_id=z,locator=refs.get(z,s[z])[1],role=refs[z][2] if z in refs else 'source_record') for z in ids],
        etiquetas=[dict(key='node:distinction' if c else 'node:condition',value=description(k) if c else limit or desc,basis='editorial' if c else 'published',item_refs=c['sources'] if c else ids)],
        original_url=url,original_definition=desc,boundary=limit,relationships=[x[3] for x in near],positioned_paths=uses)
    if c:record.update(editorial=c,example_status='constructed_or_documentary_as_cited')
    records[k]=record
    put(k+'.json',js(record))
    page(k+'.html',title(k),article,metadata={'@context':'https://schema.org','@type':'DefinedTerm','name':label,'termCode':k,'description':description(k),'url':canonical})
put('atlas.json',js(dict(source_revision=rev,nodes=records,edges=edges,annotations=why,paths=paths,topics=t,sources=s,example=example)))
sitemap('sitemap.xml',[k+'.html' for k in n]+['index.html','routes.html','az.html']+[d+x+'.html' for d in sites for x in ('','-map','-concepts')])
md=['# Perspective Beyond · Fichas y fuentes','[Lo que el expediente deja fuera · 18 fichas](limites.md) · [Quién sostiene el servicio · 16 fichas](continuidad.md) · [Decisiones en la práctica · 13 fichas](decisiones.md) · [Movilidad y tiempo · 17 fichas](movilidad.md) · [Nueva Perspectiva y oficio · 19 fichas](voces.md) · [Cartera y transferencia · 18 fichas](portfolio.md) · [Suplemento DDS · 25 desarrollos](dds.md) · [Ejemplo A22](a22-results.json)','Edición experimental 01 · 30 de diciembre de 2026. Ejemplos construidos para examinar las ideas. Las intervenciones documentadas conservan su autor y su alcance. Los textos editoriales en primera persona están en revisión.','\n'.join('- ['+title(k)+'](#'+k.lower()+')' for k in cards)]
for k in list(cards)+[i for i in n if i not in cards]:
    md+=['## '+k,'### '+title(k),description(k)]
    if k in cards:md+=cards[k]['body']
    else:md+=[n[k][2]]
    if k in series_ids:
        md+=['**Fuentes de esta ficha**','\n'.join('- ['+z+' · '+refs[z][0]+']('+refs[z][1]+')' for z in cards[k]['sources'])]
    else:md+=[' · '.join('['+z+']('+refs.get(z,s[z])[1]+')' for z in n[k][4])]
    md+=[' · '.join('['+i+'](#'+i.lower()+')' for i in dict.fromkeys(b if a==k else a for a,b,p,j in e if k in (a,b)))]
(root/'cards.md').write_text('\n\n'.join(md))
print(len(records),'nodes',len(e),'edges',len(t),'entries',len(cards),'essays')
from lineage import history
put('evidence.json',js(history(cards,refs)))

put('a22-results.json',read('a22-results.json'))
put('recepcion.json',js(dict(policies=list(policies.values()),composition=example)))

(root/'dds.md').write_text('# Atlas · 25 fichas sobre DDS, transferencia y capacidad humana\n\nEjemplos editoriales G0. [Resultados A22](a22-results.json) · [Recalificación de expedición](site/recepcion.json) · [Atlas](cards.md)\n\n'+'\n\n'.join('## '+i+' · '+v['title']+'\n\n'+v['definition']+'\n\n'+'\n\n'.join(v['body'])+'\n\n'+' · '.join('['+z+']('+refs[z][1]+')' for z in v['sources']) for i,v in list(cards.items())[40:65]))

new=list(cards)[65:83]
assert len(new)==len(set(new))==18
doc=['# Qué se conserva al cambiar de sistema, de equipo o de territorio','Perspective Beyond · G0.3 · 30 de diciembre de 2026 · [Atlas completo](cards.md)','Los ejemplos son situaciones construidas. Las notas de campo y el artículo de investigación que orientan cada lectura figuran al pie de la ficha.','\n'.join('- ['+title(k)+'](#'+k.lower()+')' for k in new)]
for k in new:
    v=cards[k]
    doc.extend(['## '+k,'### '+v['title'],v['definition'],*v['body'],' · '.join(href(refs[z][1],refs[z][0]) for z in v['sources']),'\n'.join('- ['+b+'](#'+b.lower()+') · '+w for a,b,_,w in (l.split(' ',3) for l in read('bridges.txt').splitlines()[-16:]) if a==k) or '[Relaciones en el Atlas](cards.md#'+k.lower()+')'])
(root/'portfolio.md').write_text('\n\n'.join(doc))

for book,heading,intro,count in [
    ('limites','Lo que el expediente deja fuera','Una compra que se da por decidida, un autor que pierde el acceso a su obra y una orden que puede deshacer una reparación. ¿En qué momento se perdió la información que habría cambiado la decisión?',18),
    ('continuidad','Quién sostiene el servicio','Una encajonadora se atasca, un equipo de intervención se retira y dos servicios necesitan el mismo puente. ¿Qué trabajo queda fuera de las cifras y quién está en condiciones de hacerlo?',16),
    ('decisiones','Cómo se comprueba una decisión','Una cámara en un autobús, una entrega pendiente y dos avisos que parecen independientes. Trece preguntas para seguir el camino desde la experiencia de campo hasta una decisión que otros puedan comprobar.',13),
    ('voces','Nueva Perspectiva, oficio y memoria','¿Qué aprende un ingeniero en un almacén? ¿Cómo se conserva un oficio cuando cambia la herramienta? Los diálogos de Nueva Perspectiva reúnen recuerdos, conversaciones y escritos de Iván Abril Palma sobre el aprendizaje y el trabajo en común.',19),
    ('movilidad','Del billete vendido al viaje realizado','En el Caribe mexicano, xSeil organizaba viajes que ya se habían vendido. Los ejemplos de Car Evolution trasladan el problema a otros entornos. Una tercera lectura, a partir de Phylons, pregunta qué podía saberse en el momento de decidir.',17)]:
    group=[l.split('|')[0] for l in read(book+'.txt').splitlines()[::5]]
    if book=='continuidad':group=sequence
    links={a:(b,w) for a,b,_,w in (l.split(' ',3) for l in read(book+'-bridges.txt').splitlines())}
    assert len(set(group))==len(group)==count and set(group)==set(links)
    doc=['# '+heading,intro,'[Atlas completo](cards.md) · Perspective Beyond · 30 de diciembre de 2026','\n'.join('- ['+title(k)+'](#'+k.lower()+')' for k in group)]
    for k in group:
        v=cards[k]; b,w=links[k]
        assert b in group and any(x==k and y==b for x,y,*_ in e)
        headings=['<a id="'+k.lower()+'"></a>\n\n## '+v['title']] if book in ('continuidad','limites') else ['## '+k,'### '+v['title']]
        doc.extend([*headings,v['definition'],*v['body'],'**Fuentes**\n\n'+'\n'.join('- ['+('Nueva Perspectiva · '+z+' · ' if z.startswith('D-') else refs[z][1].split('/')[2]+' · ')+refs[z][0]+']('+refs[z][1]+')' for z in v['sources']),w+' ['+title(b)+'](#'+b.lower()+')'])
    (root/(book+'.md')).write_text('\n\n'.join(doc))
