import docx,glob,os,difflib,html,re,sys
PUB='/home/claude/work/pubs/repo/research/structural-awareness/publications'
OUT='/home/claude/work/cmp'
CSS="""
@page{size:A4 landscape;margin:12mm}
body{font-family:'DejaVu Serif',serif;font-size:8.6pt;line-height:1.35;color:#111}
h1{font-size:15pt;margin:0 0 2mm}
.meta{font-size:8pt;color:#444;margin-bottom:4mm}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin-bottom:0}
th{font-size:8pt;text-align:left;padding:2mm;background:#222;color:#fff}
td{vertical-align:top;padding:2mm;border-bottom:0.4pt solid #bbb}
td.n{width:7mm;color:#777;font-size:7pt}
tr{page-break-inside:avoid}
tr.h td{background:#e8eef7;font-weight:bold;font-size:9pt;border-top:1pt solid #567}
del{background:#fbd5d0;text-decoration:none;color:#7a1208}
ins{background:#cfeccd;text-decoration:none;color:#0b4a12}
"""
def toks(s): return re.findall(r'\s+|[^\s]+',s)
def tk(s): return re.findall(r"\w+(?:[\-\.'’/^_]\w+)*|[^\w\s]",s)
NOSP=re.compile(r'^[,.;:!?)\]}”%]$')
def render(toks,flags,tag):
    o='';open_=False
    for k,(w,f) in enumerate(zip(toks,flags)):
        sp = k>0 and not NOSP.match(w) and toks[k-1] not in '([{“'
        if open_ and not f:
            o+='</'+tag+'>';open_=False
        if sp: o+=' '
        if f and not open_:
            o+='<'+tag+'>';open_=True
        o+=html.escape(w)
    if open_: o+='</'+tag+'>'
    return o
def diff(a,b):
    A=tk(a);B=tk(b)
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    fa=[0]*len(A);fb=[0]*len(B)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal':
            for i in range(i1,i2): fa[i]=1
            for j in range(j1,j2): fb[j]=1
    return render(A,fa,'del'),render(B,fb,'ins')
def run(f):
    base=os.path.basename(f).replace('_Readable','')
    A=docx.Document(PUB+'/'+base).paragraphs; B=docx.Document(f).paragraphs
    A=[p for p in A if p.text.strip()]; B=[p for p in B if p.text.strip()]
    assert len(A)==len(B)
    title=A[0].text
    rows=[];nchg=0
    pending=None
    for i,(p,q) in enumerate(zip(A,B),1):
        if p.style.name.startswith('Heading'):
            pending=f'<tr class="h"><td class="n">{i}</td><td colspan="2">{html.escape(p.text)}</td></tr>'; 
            if p.text!=q.text: pending=pending.replace(html.escape(p.text),html.escape(p.text)+' &rarr; '+html.escape(q.text))
            continue
        if p.text==q.text: continue
        nchg+=1
        if pending: rows.append(pending); pending=None
        l,r=diff(p.text,q.text)
        rows.append(f'<tr><td class="n">{i}</td><td>{l}</td><td>{r}</td></tr>')
    h=f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><h1>Before / after: {html.escape(title)}</h1><div class="meta">{html.escape(base)} (original, left) vs readable edition (right). {nchg} of {len(A)} paragraphs changed; the rest are identical and omitted. Red = words in the original that were replaced or removed; green = words added in the readable edition. Numbers at the left are paragraph indices.</div><table><thead><tr><th style="width:7mm">#</th><th>BEFORE (original v)</th><th>AFTER (readable)</th></tr></thead><tbody>{"".join(rows)}</tbody></table></body></html>'
    name=base.replace('.docx','')+'_BeforeAfter'
    open(f'{OUT}/{name}.html','w',encoding='utf-8').write(h)
    os.system(f'wkhtmltopdf -q -O Landscape -s A4 --margin-top 10 --margin-bottom 10 --margin-left 10 --margin-right 10 {OUT}/{name}.html {OUT}/{name}.pdf')
    print(name,nchg,len(A))
for f in sorted(glob.glob(PUB+'/readable-edition/*_Readable.docx')): run(f)
