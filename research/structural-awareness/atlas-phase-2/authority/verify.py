from kernel import JF
from data import *
from html.parser import HTMLParser
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
import jsonschema,sys
out=root/'site'
atlas=load('site/atlas.json')
schema=jsonschema.Draft202012Validator(load('../node_card_v0.2.schema.json'))
assert len(atlas['nodes'])==278 and len(atlas['edges'])==1128
assert len(t)==129 and len({k for _,k,_ in t})==82
for label,k,domain in t:
    assert 'editorial' in atlas['nodes'][k]
    for f in ['index',domain]:
        from html import escape
        assert 'href="'+k+'.html">'+escape(label)+'</a>' in read('site/'+f+'.html'), (f,label,k)
assert len(paths)==len(sites)==9
for x in atlas['nodes'].values():
    schema.validate(x)
    assert 'abcd' not in x
a,b,c,t0=json.loads(read('input/records.js').split('=',1)[1].strip()[:-1])
assert b==e[:981] and all(s[k]==v for k,v in c.items())
assert all(n[k][:4]==v[:4] and n[k][4][:len(v[4])]==v[4] for k,v in a.items())
assert all(k in n and j in n for k,j,p,i in e)
seen={next(iter(n))}
while True:
    delta={i for x,y,p,q in e if x in seen or y in seen for i in [x,y]}-seen
    if not delta:break
    seen.update(delta)
assert len(seen)==278
class Check(HTMLParser):
    def handle_starttag(self,tag,attrs):
        z=dict(attrs)
        if 'id' in z:ids[f.name].add(z['id'])
        for key in ['href','src']:
            if key not in z:continue
            u=urlsplit(z[key])
            if not u.scheme:refs0.append((f.name,u.path or f.name,u.fragment))
refs0=[];ids={}
for f in out.glob('*.html'):
    ids[f.name]=set()
    blob=f.read_text()
    assert all(t not in blob for t in ['sameAs','private.json','docs.google.com','workbench','drive.google.com'])
    Check().feed(blob)
for orig,dst,frag in refs0:
    assert (out/dst).is_file(),(orig,dst)
    if frag and not frag.startswith('node='):assert frag in ids[dst],(orig,dst,frag)
for f in out.glob('*.svg'):ET.parse(f)
for f in out.glob('*.xml'):ET.parse(f)
print(len(ids),'HTML',len(refs0),'local links',len(seen),'connected')
p=paths['tegrity.ai'];steps=p['steps'];pos=p['position']
assert p['terminal_kind']=='D' and len(walk(pos,edges,steps+steps)['steps'])==3
assert walk(pos,edges,steps,1)['terminal_kind']=='BUDGET'
for patch,result in [({'relevant':False},'CUT_NO_RELEVANCE'),({'abcd':'UNKNOWN'},'REVIEW_PENDING'),({'basis':{}},'REVIEW_PENDING')]:
    assert walk(pos,edges,[steps[0]|patch])['terminal_kind']==result
revstep=steps[0]|dict(prefix=p['prefix'][:2],direction='reverse')
assert walk(pos,edges,[steps[0],revstep])['terminal_kind']=='CYCLE'
assert paths['jubap.us']['steps'][0]['edge_id']==steps[0]['edge_id']
assert paths['jubap.us']['steps'][0]['abcd']!=steps[0]['abcd']
assert [x['abcd'] for x in paths['totonacapan.com']['steps']]==['C','C','B']
assert all(x['eligible_jf']==JF.get(x['abcd'],[]) for v in paths.values() for x in v['steps'])
x=example['source_positions'][0]
def probe(offers):
    return compose(question,'L7',10,['lote'],offers,policies)
assert example['status']=='INSUFFICIENT' and not example['grants_authority']
assert probe([x]*3)['roots']==[x['lineage']]
for offers,status in [([x],'COVERED'),([x,x|dict(value=False)],'INCOMPATIBLE'),([x|dict(scope='L8')],'NOT_COMPOSABLE'),([{}],'UNKNOWN'),([x|dict(received=11)],'INSUFFICIENT'),([x|dict(expires=10)],'INSUFFICIENT'),([x|dict(role='D')],'INSUFFICIENT')]:
    assert probe(offers)['status']==status and not probe(offers)['grants_authority']
print('ABCD, JF, scope, lineage, non-substitution, time and preservation OK')
if '--browser' in sys.argv:
    from playwright.sync_api import sync_playwright
    import shutil
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=('/tmp/chromium' if Path('/tmp/chromium').exists() else shutil.which('chromium')),args=['--no-sandbox'])
        for w in [390,1440]:
            page=browser.new_page(viewport={'width':w,'height':920})
            errs=[];page.on('pageerror',lambda error:errs.append(str(error)))
            for key in ['index',*sites,'routes','az','EA-NFC','C72','C123',*list(cards)[65:]]:
                page.goto((out/(key+'.html')).as_uri())
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,key)
                if key in sites or key=='index':assert page.locator('.pb-net svg').count()==1
            page.goto((out/'index.html').as_uri())
            assert page.locator('#temas details').count()==9
            page.locator('#continuidad a[href="G18.html"]').click()
            visited=set()
            for step in range(16):
                current=page.url.split('/')[-1][:-5]
                assert current not in visited
                visited.add(current)
                assert page.locator('.essay p').count()==3
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(current,w)
                page.locator('p:has(b:text-is("Para seguir leyendo")) + p a').click()
            assert page.url.endswith('/G18.html') and len(visited)==16
            print('Reading cycle',w,len(visited))
            page.goto((out/'index.html').as_uri())
            page.locator('#limites a[href="dg-frame_change.html"]').click()
            visited=set()
            for step in range(18):
                current=page.url.split('/')[-1][:-5]
                assert current not in visited
                visited.add(current)
                assert page.locator('.essay p').count()==3
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(current,w)
                page.locator('p:has(b:text-is("Para seguir leyendo")) + p a').click()
            assert page.url.endswith('/dg-frame_change.html') and len(visited)==18
            print('Reading cycle',w,len(visited))
            page.goto((out/'index.html').as_uri())
            page.eval_on_selector_all('#temas details','els=>els.forEach(el=>el.open=true)')
            assert page.locator('#temas a:visible').count()==129
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
            page.locator('#temas a[href="G42.html"]').first.click()
            assert 'DesignView' in page.locator('.essay').inner_text()
            page.goto((out/'index.html').as_uri())
            assert page.evaluate("""() => Object.keys(PB_RECORDS[0]).every(id=>{
              history.replaceState(null,'','#node='+id); dispatchEvent(new HashChangeEvent('hashchange'));
              return document.querySelector('.pb-card h2').textContent===PB_RECORDS[0][id][0] &&
              document.querySelector('.pb-net a:last-child').getAttribute('href')===id+'.html'
            })""")
            page.locator('.pb-net a').first.click()
            page.wait_for_timeout(100)
            page.locator('.pb-net a').last.click()
            assert 'index.html' not in page.url
            assert not errs,errs
            print(w,'OK')
        browser.close()
evidence=load('site/evidence.json')
assert all(link['source'] in evidence['items'] and link['target'] in evidence['items'] for link in evidence['links'])
assert not evidence['institutional_adoption_inferred']
assert all(i['mentions'] for i in evidence['items'].values())
assert all(y['sender_role']=='A' and y['receiver_role']=='B' and y['unreported']==['B','C','D'] for y in example['receiver_reviews'])
assert probe([x|dict(value=False)])['negative']==['lote']
for patch in [dict(profile_version='old'),dict(authority='different'),dict(proposition='other lot'),
              dict(lineage='copy'),dict(unknown_qualifiers=['vigencia']),dict(value=0),dict(role='C'),dict(role='D')]:
    assert probe([x|patch])['coverage']==[]
assert compose('another question','L7',10,['lote'],[x],policies)['coverage']==[]
assert compose(question,'L7',10,['lote'],[x],{('Almacén','lote')})['coverage']==[]
assert probe([{k:v for k,v in x.items() if k!='unknown_qualifiers'}])['status']=='UNKNOWN'
assert probe([x|dict(received=0,effective=0)])['status']=='COVERED'
print('EHD projection and receiver-side qualification OK')
