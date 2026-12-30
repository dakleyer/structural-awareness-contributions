from pathlib import Path
import subprocess,sys,json
import xml.etree.ElementTree as ET
target='https://dakleyer.github.io/perspective-beyond/atlas/knowledge/'
subprocess.run([sys.executable,'build.py',target],check=True)
d=Path('release')
maps=list(d.glob('*.xml'))
assert len(maps)==10
for f in maps:
    locs=[x.text for x in ET.parse(f).iter() if x.tag.endswith('}loc')]
    assert locs and len(locs)==len(set(locs))
    if f.name=='sitemap.xml':assert len(locs)==308
    for u in locs:
        assert u.startswith(target)
        s=(d/u[len(target):]).read_text()
        assert 'rel="canonical" href="'+u+'"' in s and 'noindex' not in s
for entries in json.loads((d/'menus.json').read_text()).values():
    for entry in entries:
        assert (d/entry['url'].removeprefix(target).split('#')[0]).exists()
print('10 sitemap candidates and menu targets OK')
