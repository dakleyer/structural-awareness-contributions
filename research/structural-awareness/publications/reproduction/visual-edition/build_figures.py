"""Reproducible scientific figure edition, QEA-T088.
Original geometry is retained in the 32 source diagrams; their labels are translated using the explicit English map.
Numerical exhibits are drawn from the manuscript equations, without fitted data.
Python standard library + Pillow; render SVG with the adjacent bundled sharp helper.
"""
import argparse,json,math,re,hashlib,copy
from pathlib import Path
from fractions import Fraction
from html import escape
import xml.etree.ElementTree as ET
from PIL import ImageFont
N='http://www.w3.org/2000/svg'; ET.register_namespace('',N)
C={'ink':'#102A43','muted':'#52677B','teal':'#007F88','blue':'#245A91','amber':'#A85C13','red':'#B0444B','grid':'#D8E2EA','pale':'#F2F7FA','green':'#E6F3F0','warm':'#FFF3E5','purple':'#7256A2'}
mapping={
'P1':['D3_01','D3_02','D3_03','D3_04','D3_QAVA','D3_05'],
'P2':['D4_01','D4_02','D4_03','D4_04','D4_PQC','D4_06','D4_05'],
'P3':['A3_01','A3_02','A3_03','A3_05','A3_RUTAS','A3_04'],
'P4':['A4_01','A4_02','A4_COTA','A4_03','A4_04','A4_05','A4_MODULOS'],
'A4-S1':['UC_01','UC_02','UC_03','UC_04','UC_05','UC_06']}
def digest(t):return hashlib.sha256(t.encode()).hexdigest()
def visible(root):
 return [ ''.join(t.itertext()) for t in root.iter('{'+N+'}text') ]
def restyle(src,caption):
 root=ET.fromstring(src); before=visible(root)
 root.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 palette={'#17324D':C['ink'],'#5B6A79':C['muted'],'#CBD6DF':C['grid'],'#EEF4F8':C['pale'],'#E9F5F1':C['green'],'#007F83':C['teal'],'#286B9B':C['blue'],'#AE6815':C['amber'],'#FFF3DF':C['warm']}
 for e in root.iter():
  for a in ('fill','stroke'):
   if e.get(a) in palette:e.set(a,palette[e.get(a)])
  if e.tag=='{'+N+'}rect' and e.get('rx') is not None:e.set('rx','5')
  if e.tag=='{'+N+'}text':
   if ''.join(e.itertext())=='PAR QUE DEBE SEPARARSE':e.set('font-size','22')
   e.set('font-family','Arial, DejaVu Sans, sans-serif')
   if e.get('font-weight')=='700':e.set('letter-spacing','-0.15')
   # Keep all words; bound long headings to the visible canvas.
   size=float(e.get('font-size','26'));x=float(e.get('x','0'));anchor=e.get('text-anchor','start')
   try:
    font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if e.get('font-weight') in ('600','700') else 'C:/Windows/Fonts/arial.ttf',round(size))
    lines=[ ''.join(t.itertext()) for t in list(e) if t.tag=='{'+N+'}tspan' ] or [''.join(e.itertext())]
    width=max(font.getlength(s) for s in lines)
    allowed=(1200-x-30) if anchor=='start' else (x-30 if anchor=='end' else min(x-30,1170-x)*2)
    if width>allowed and allowed>0:e.set('font-size',str(round(size*allowed/width,2)))
   except OSError:pass
  if e.tag=='{'+N+'}line' and e.get('stroke-width')=='4':e.set('stroke-width','2.3')
 title=ET.Element('{'+N+'}title');title.text=before[0];desc=ET.Element('{'+N+'}desc');desc.text=caption
 root.insert(0,desc);root.insert(0,title)
 # A restrained header rule supplies a consistent editorial datum.
 rule=ET.Element('{'+N+'}line',{'x1':'36','y1':'110','x2':'1164','y2':'110','stroke':C['grid'],'stroke-width':'1.4'})
 # No universal rule: several source diagrams have a column heading at this height.
 assert visible(root)==before,'A source label was lost'
 return ET.tostring(root,encoding='unicode'),{'source_label_sha256':digest(json.dumps(before,ensure_ascii=False)),'source_labels_accounted_for':True}
class SVG:
 def __init__(self,h,title,sub,desc=''):
  self.h=h;self.s=[f'<svg xmlns="{N}" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L8,4 L0,8" fill="{C["muted"]}"/></marker></defs>']
  self.rect(0,0,1200,h,'white',stroke='none',r=0)
  self.text(38,48,title,32,weight=700)
  self.text(38,86,sub,22,color=C['muted'])
  self.line(38,111,1162,111,C['grid'],1.4)
 def add(self,x):self.s.append(x)
 def text(self,x,y,t,size=25,color=None,weight=400,anchor='start'):
  label=escape(str(t))
  for token,base,sub in [('R_quality','R','quality'),('R_acq','R','acq'),('B_obs','B','obs'),('n_F','n','F')]:
   label=label.replace(token,base+'<tspan baseline-shift="sub" font-size="75%">'+sub+'</tspan>')
  self.add(f'<text x="{x}" y="{y}" fill="{color or C["ink"]}" font-family="Arial, DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{label}</text>')
 def multi(self,x,y,lines,size=24,color=None,weight=400,anchor='start',leading=1.35):
  for i,t in enumerate(lines):self.text(x,y+i*size*leading,t,size,color,weight,anchor)
 def rect(self,x,y,w,h,fill=None,stroke=None,r=5,lw=1.5):
  self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or C["pale"]}" stroke="{stroke or C["grid"]}" stroke-width="{lw}"/>')
 def line(self,x1,y1,x2,y2,color=None,lw=2,dash='',arrow=False):
  self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color or C["muted"]}" stroke-width="{lw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def circle(self,x,y,r=6,fill=None,stroke=None,lw=2):
  self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or C["teal"]}" stroke="{stroke or fill or C["teal"]}" stroke-width="{lw}"/>')
 def poly(self,pts,color=None,lw=3.5,dash=''):
  self.add('<polyline points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+f'" fill="none" stroke="{color or C["teal"]}" stroke-width="{lw}" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def panel(self,x,y,w,h,label,title):
  self.rect(x,y,w,h,'white',C['grid']);self.text(x+18,y+32,label,23,C['teal'],700);self.text(x+55,y+32,title,24,weight=700)
 def finish(self):return ''.join(self.s)+'</svg>'
def axes(v,x,y,w,h,xlim,ylim,xticks,yticks,xlabel,ylabel):
 X=lambda n:x+(n-xlim[0])/(xlim[1]-xlim[0])*w
 Y=lambda n:y+h-(n-ylim[0])/(ylim[1]-ylim[0])*h
 for a,label in yticks:
  v.line(x,Y(a),x+w,Y(a),C['grid'],1);v.text(x-16,Y(a)+7,label,22,anchor='end')
 for a,label in xticks:
  v.line(X(a),y+h,X(a),y+h+8,C['muted'],1.3);v.text(X(a),y+h+37,label,22,anchor='middle')
 v.line(x,y,x,y+h,C['muted'],1.5);v.line(x,y+h,x+w,y+h,C['muted'],1.5)
 v.text(x+w/2,y+h+78,xlabel,24,anchor='middle')
 v.add(f'<text transform="translate({x-94},{y+h/2}) rotate(-90)" text-anchor="middle" fill="{C["ink"]}" font-family="Arial" font-size="24">{escape(ylabel)}</text>')
 return X,Y
def percent(z):return f'{100*z:g}%'
def make_plots(captions):
 out={}
 v=SVG(642,'One final distinction changes the attainable risk','Shared-dependency construction: L = 4, N = 2, K = 3; legitimate success ≥ 95%.')
 X,Y=axes(v,150,155,930,330,(31.8,35.65),(-.0008,.012),[(i,str(i)) for i in [32,33,34,35]],[(i,percent(i)) for i in [0,.004,.008,.012]],'Hard aggregate cost ceiling R','Minimum process-wide violation risk')
 floor=19/1980
 v.poly([(X(32),Y(floor)),(X(35),Y(floor)),(X(35),Y(0)),(X(35.6),Y(0))])
 for i in [32,33,34]:v.circle(X(i),Y(floor))
 v.circle(X(35),Y(0),7)
 v.line(X(31.8),Y(.001),X(35.65),Y(.001),C['red'],2,'8 5')
 v.text(X(32.1),Y(.001)-14,'Risk ceiling 0.1%',23,C['red'])
 v.text(X(32.1),Y(floor)-23,'Unresolved parity: 19/1980',23,C['teal'],700)
 v.line(X(35),Y(.011),X(35),Y(.0015),C['grid'],1.4,'4 4')
 v.text(1090,620,'R = 35: all three items acquired; risk = 0',23,C['teal'],600,'end')
 out['R1_F01']=v.finish()
 v=SVG(642,'Independent facts create a graded information frontier','Four-fact construction: a = 0.99; C₀ = 10; c = 2; legitimate success ≥ 95%.')
 X,Y=axes(v,150,155,930,330,(9.6,19),(-.003,.045),[(i,str(i)) for i in [10,12,14,16,18]],[(i,percent(i)) for i in [0,.01,.02,.03,.04]],'Hard aggregate cost ceiling R','Minimum process-wide violation risk')
 ys=[float(Fraction(95,100)/Fraction(99,100)**(4-k)-Fraction(95,100)) for k in range(5)]
 pts=[]
 for k,(x,z) in enumerate(zip([10,12,14,16,18],ys)):
  if k:pts.append((X(x),Y(ys[k-1])))
  pts.append((X(x),Y(z)));v.circle(X(x),Y(z),6)
  v.text(X(x)+9,Y(z)-13,str(k)+' paid '+('fact' if k==1 else 'facts'),21,C['teal'])
 pts.append((X(19),Y(0)));v.poly(pts)
 for z,c,l in [(.02,C['amber'],'2% risk ceiling'),(.001,C['red'],'0.1% risk ceiling')]:
  v.line(X(9.6),Y(z),X(19),Y(z),c,1.8,'8 5');v.text(1080 if z>.002 else 165,Y(z)-12,l,21,c,anchor='end' if z>.002 else 'start')
 v.text(38,601,'Exact indivisible reads: an intermediate budget does not buy a fraction of a fact.',22,C['muted'])
 out['R1_F02']=v.finish()
 v=SVG(513.6,'A contribution needs a visible route into the decision','The evidence chain and the causal comparison have different jobs.')
 labels=[('Request',['Judgment needed']),('Examination',['Evidence and','alternatives']),('Review result',['Confirm, revise','or hold']),('Receiver uptake',['Qualified use']),('Effect',['Useful outcome'])]
 for i,(title,lines) in enumerate(labels):
  x=22+236*i;v.rect(x,153,212,159,C['pale']);v.rect(x,153,212,5,C['teal'],C['teal'],r=0,lw=0);v.text(x+106,198,title,24,weight=700,anchor='middle');v.multi(x+106,242,lines,23,anchor='middle')
  if i<4:v.line(x+215,231,x+231,231,lw=1.6,arrow=True)
 v.rect(225,365,750,92,C['warm']);v.text(600,402,'Frozen comparator + assigned process + outcome assessment',23,weight=600,anchor='middle')
 v.line(600,365,600,328,lw=1.7,arrow=True)
 out['R2_F01']=v.finish()
 v=SVG(560,'Repair the qualified bottleneck, not the nominal total','Eight unit obligations: six specialist reviews and two general reviews.')
 X,Y=axes(v,150,145,920,290,(0,12),(0,9),[(i,str(i)) for i in range(0,13,2)],[(i,str(i)) for i in [0,2,4,6,8]],'Slots in the pool being expanded','Maximum timely qualified reviews')
 v.line(X(0),Y(8),X(12),Y(8),C['ink'],1.5,'7 5')
 v.poly([(X(s),Y(min(6,s)+2)) for s in range(13)],C['teal'])
 v.poly([(X(g),Y(4+min(2,g))) for g in range(13)],C['amber'],3.2,'9 4')
 for s in range(13):v.circle(X(s),Y(min(6,s)+2),4.5,C['teal'])
 for g in range(13):v.rect(X(g)-4,Y(4+min(2,g))-4,8,8,C['amber'],C['amber'],r=0,lw=1)
 v.text(1090,135,'Target: all 8 reviews',22,weight=600,anchor='end')
 v.text(38,548,'Solid: specialist expansion, general pool = 8.   Dashed: general expansion, specialist pool = 4.',21,C['muted'])
 out['R2_F02']=v.finish()
 v=SVG(685.714,'A better observation restores a large part of the warning frontier','Constructed joint law; false-positive ceiling α = 1%; event prevalence π = 1%.')
 X,Y=axes(v,155,165,930,350,(0,.025),(0,.75),[(i,percent(i)) for i in [0,.005,.01,.015,.02,.025]],[(i,percent(i)) for i in [0,.2,.4,.6]],'Expected alert-load budget b','Maximum sensitivity')
 bp=303/18500;rp=2397/3700
 pts=[(0,0),(.01,.6),(bp,rp),(.025,rp)]
 v.poly([(X(x),Y(y)) for x,y in pts],C['teal'],4)
 v.poly([(X(0),Y(0)),(X(.01),Y(.01)),(X(.025),Y(.01))],C['muted'],2.5,'8 5')
 for x,y in pts[1:-1]:v.circle(X(x),Y(y),7)
 v.multi(X(.0105),Y(.6)+45,['1% alert budget','60% sensitivity'],22,C['teal'],600)
 v.text(X(.017),Y(rp)-20,'Plateau: 2397/3700 ≈ 64.78%',23,C['teal'],700)
 v.text(X(.0105),Y(.01)-15,'Coarsened interface: at most 1%',22,C['muted'])
 v.text(38,641,'Beyond b = 303/18500, the false-positive ceiling binds; more alert capacity alone gives no gain.',22,C['muted'])
 out['R3_F01']=v.finish()
 v=SVG(771.428,'Qualified context has an exact acquisition value','Two source modes; p = 0.01; complete query cost c = 1; alert load fixed at 1%.')
 X,Y=axes(v,155,170,930,405,(0,.025),(0,1.12),[(i,f'{i:g}') for i in [0,.005,.01,.015,.02,.025]],[(i,percent(i)) for i in [0,.25,.5,.75,1]],'Expected query-cost allowance per episode B_obs','Guaranteed sensitivity across both modes')
 v.poly([(X(0),Y(.5)),(X(.02),Y(1)),(X(.025),Y(1))],C['teal'],4)
 v.line(X(0),Y(.5),X(.025),Y(.5),C['muted'],1.7,'8 5')
 for x,y in [(0,.5),(.01,.75),(.016,.9),(.02,1)]:
  v.circle(X(x),Y(y),7);v.text(X(x)+12,Y(y)-16,percent(y),23,C['teal'],600)
 v.text(1078,Y(.5)-15,'No-query robust optimum',22,C['muted'],anchor='end')
 v.line(X(0),Y(0),X(.025),Y(0),C['amber'],1.7,'3 6')
 v.text(1078,Y(0)-15,'Nominal fixed-mode policy: worst mode 0%',22,C['amber'],anchor='end')
 v.text(38,708,'R_acq(B_obs) = min{1, 1/2 + B_obs/(4pc)}',27,C['teal'],600)
 v.text(38,748,'Only A/B episodes need querying; the returned mode is a pre-cutoff configuration fact.',22,C['muted'])
 out['R3_F02']=v.finish()
 v=SVG(771.428,'Timely availability and accuracy determine the attainable plateau','Same p = 0.01, c = 1 and 1% alert-load budget; all attempted queries are charged.')
 X,Y=axes(v,155,170,875,405,(0,.028),(.45,1.10),[(i,f'{i:g}') for i in [0,.005,.01,.015,.02,.025]],[(i,percent(i)) for i in [.5,.6,.7,.8,.9,1]],'Expected query-cost allowance per episode B_obs','Guaranteed sensitivity across both modes')
 curves=[(1,0,C['teal'],'Ideal: 100%',''),(.9,.1,C['blue'],'γ = 0.9, e = 0.1: 86%','10 4'),(.6,.2,C['amber'],'γ = 0.6, e = 0.2: 68%','3 5')]
 for g,e,c,l,dash in curves:
  top=.5+g*(.5-e)
  v.poly([(X(0),Y(.5)),(X(.02),Y(top)),(X(.028),Y(top))],c,3.8,dash)
  v.circle(X(.02),Y(top),6,c);v.text(X(.0204),Y(top)+(31 if g==.9 else -17),l,21,c,600)
 v.line(X(0),Y(.9),X(.028),Y(.9),C['red'],1.7,'6 5');v.text(X(.001),Y(.9)-13,'90% target',22,C['red'])
 v.text(38,708,'R_quality(B_obs) = 1/2 + γ(1/2 − e) min{1, B_obs/(2pc)}',26,C['teal'],600)
 v.text(38,748,'Buying more queries cannot exceed the plateau set by their declared information quality.',22,C['muted'])
 out['R3_F03']=v.finish()
 v=SVG(600,'A useful warning must finish at the receiving operation','Pre-cutoff observation, qualified response and later outcome scoring remain distinct.')
 labs=[('Evidence',['Available before t₀']),('Cutoff t₀',['Freeze X']),('Alert',['Dispatch']),('Response',['Complete service']),('Future event',['Score later'])]
 for i,(a,lines) in enumerate(labs):
  x=24+i*238;v.rect(x,170,200,138,C['pale'] if i!=3 else C['green']);v.text(x+100,217,a,25,weight=700,anchor='middle');v.multi(x+100,259,lines,22,anchor='middle')
  if i<4:v.line(x+205,237,x+231,237,lw=1.5,arrow=True)
 v.line(40,380,1160,380,C['muted'],1.8,arrow=True)
 v.line(475,135,475,437,C['blue'],2,'6 5');v.text(475,470,'Observation closes',23,C['blue'],anchor='middle')
 v.line(950,135,950,437,C['red'],2);v.text(950,470,'Last effective intervention time',22,C['red'],anchor='middle')
 v.text(600,538,'Useful warning = timely evidence + eligible receiver + completed response',26,C['teal'],600,'middle')
 v.text(600,575,'Future labels remain outside the permitted forecasting interface.',22,C['muted'],anchor='middle')
 out['R3_F04']=v.finish()
 return out
def new_exhibits():
 out={}
 v=SVG(760,'A one-unit mean budget is not a one-unit hard ceiling','Exact one-decision construction: C₀ = c = 1; a = 1/2; legitimate-success target = 1/2.')
 v.panel(36,140,670,480,'A','The safe selective policy')
 v.circle(105,367,8,C['blue']);v.text(102,334,'Choose',23,anchor='middle')
 v.line(117,367,296,247,C['muted'],2,arrow=True);v.line(117,367,296,464,C['muted'],2,arrow=True)
 v.text(150,243,'Probability 1/2',21,C['muted']);v.text(150,507,'Probability 1/2',21,C['muted'])
 v.rect(310,196,360,122,C['green']);v.text(335,234,'Acquire the fact; act safely',24,weight=700)
 v.multi(335,273,['Branch cost = 2','Legitimate delivery; zero violation'],22)
 v.rect(310,412,360,122,C['pale']);v.text(335,450,'Abstain',25,weight=700);v.text(335,491,'Branch cost = 0',23)
 v.panel(734,140,430,480,'B','Two cost contracts')
 v.text(760,215,'Expected cost',23);v.rect(760,232,170,32,C['teal'],C['teal'],r=0);v.text(946,258,'1',26,C['teal'],700)
 v.text(760,315,'Maximum branch cost',23);v.rect(760,332,340,32,C['blue'],C['blue'],r=0);v.text(1113,358,'2',26,C['blue'],700)
 v.multi(760,422,['The policy meets E[C] ≤ 1.','It needs the hard ceiling R ≥ 2.'],23)
 v.multi(760,526,['At hard R = 1:','risk ≥ 1/2 to attain success 1/2.'],22,C['red'],600)
 v.text(600,675,'E[C] = (1/2)×2 + (1/2)×0 = 1;   max C = 2',29,C['teal'],600,'middle')
 v.text(600,724,'State the cost contract before comparing the attainable frontier.',25,weight=600,anchor='middle')
 out['R1_F03']=v.finish()
 v=SVG(760,'Twelve nominal opportunities can serve only six obligations','Six specialist obligations, two general obligations; every slot is a qualified five-minute opportunity.')
 v.panel(36,140,630,550,'A','The deficient neighbourhood')
 v.text(110,215,'6 obligations',22,anchor='middle');v.text(490,215,'4 eligible slots',22,anchor='middle')
 yy=[258+57*i for i in range(6)];ss=[277+76*i for i in range(4)]
 for a in yy:
  for b in ss:v.line(133,a,467,b,'#CBDDE1',1.25)
 for i,a in enumerate(yy):
  v.circle(110,a,21,'white',C['blue'],2.3);v.text(110,a+7,'j'+str(i+1),20,C['blue'],600,'middle')
 for i,b in enumerate(ss):
  v.rect(468,b-20,44,40,C['green'],C['teal'],r=4,lw=2);v.text(490,b+7,'s'+str(i+1),20,C['teal'],600,'middle')
 v.rect(66,581,570,69,C['pale']);v.text(351,610,'2 general obligations → 8 separate general slots',21,anchor='middle');v.text(351,638,'The general pool cannot serve the specialist set.',21,C['muted'],anchor='middle')
 v.panel(694,140,470,550,'B','Coverage after each change')
 labels=[('Base',6),('+4 general',6),('+1 specialist',7),('+2 specialist',8),('−1 specialist',5)]
 for i,(label,n) in enumerate(labels):
  y=238+i*72;v.text(719,y,label,21);v.rect(891,y-22,198,26,'#E8EEF2','#E8EEF2',r=0);v.rect(891,y-22,198*n/8,26,C['teal'] if n==8 else C['blue'],C['teal'] if n==8 else C['blue'],r=0);v.text(1104,y,str(n)+'/8',21,weight=600)
 v.text(930,646,'Required: 8',22,C['muted'],anchor='middle')
 v.text(600,728,'def(E) = 6 − 4 = 2;   ν(E) = 8 − def(E) = 6',29,C['teal'],600,'middle')
 out['R2_F03']=v.finish()
 v=SVG(760,'Rare-event precision is bought with observed failure cases','Fixed policy; independent failure episodes; absolute sensitivity error ε = 0.05; η = 0.05.')
 v.panel(36,140,450,520,'A','The event-count requirement')
 v.text(261,288,'738',92,C['teal'],700,'middle');v.text(261,338,'required failure episodes',25,weight=600,anchor='middle')
 v.multi(66,410,['n_F ≥ log(2/η)/(2ε²)','ceil(log(40)/0.005) = 738'],27,C['ink'],600)
 v.multi(66,528,['The bound uses failure cases,','not the total volume of traffic.'],24,C['muted'])
 v.panel(514,140,650,520,'B','Expected traffic depends on prevalence')
 x0=680;y0=265;w=414
 for e in [3,4,5,6]:
  x=x0+(e-3)/3*w;v.line(x,230,x,519,C['grid'],1);v.text(x,553,'10'+('³' if e==3 else '⁴' if e==4 else '⁵' if e==5 else '⁶'),22,anchor='middle')
 for i,(p,label) in enumerate([(.1,'10%'),(.01,'1%'),(.001,'0.1%')]):
  val=738/p;y=y0+i*108;x=x0+(math.log10(val)-3)/3*w
  v.text(657,y+8,'π = '+label,23,anchor='end');v.line(x0,y,x,y,C['grid'],2);v.circle(x,y,8,C['teal']);v.text(x,y-20,f'{round(val):,}',23,C['teal'],700,'middle')
 v.text(883,604,'Expected episodes in a fixed stream',23,anchor='middle')
 v.text(600,707,'Planning expectation: 738/π episodes. Verify the observed failure count and its interval.',24,weight=600,anchor='middle')
 v.text(600,743,'The expectation is separate from a guaranteed count or a justified stopping rule.',22,C['muted'],anchor='middle')
 out['R3_F05']=v.finish()
 return out
def verify_math():
 risk=[Fraction(95,100)/Fraction(99,100)**(4-k)-Fraction(95,100) for k in range(5)]
 assert risk[4]==0 and risk[2]<Fraction(2,100)<risk[1]
 assert Fraction(19,1980)>Fraction(1,1000)
 assert Fraction(1,2)/Fraction(1,2)-Fraction(1,2)==Fraction(1,2)
 assert Fraction(1,2)*2+Fraction(1,2)*0==1
 assert Fraction(6,10)+Fraction(3,10)*Fraction(59,370)==Fraction(2397,3700)
 assert Fraction(1,100)+Fraction(1,25)*Fraction(59,370)==Fraction(303,18500)
 assert Fraction(1,2)+Fraction(9,10)*(Fraction(1,2)-Fraction(1,10))==Fraction(86,100)
 assert Fraction(1,2)+Fraction(6,10)*(Fraction(1,2)-Fraction(2,10))==Fraction(68,100)
 assert math.ceil(math.log(40)/(.005))==738
 # Exhaust all 64 specialist subsets: Hall deficiency for K_6,4 is exactly two.
 deficiency=max(t.bit_count()-(4 if t else 0) for t in range(64))
 assert deficiency==2 and 8-deficiency==6
 return {'exact_arithmetic_checks':'passed','source_laws':'R1 §§4–6,9.4; R2 §§4,9.3; R3 §§6.1–6.8,8.2','new_experiments':False}

def apply_readability_polish(key, svg):
 """QEA-T090: preserve every label; adjust only local typography and two label x positions."""
 patches={"P1_F01":[["Estado de referencia",23],["Nuevo estado",24]],"P1_F04":[["Después de consultar",27]],"P1_F05":[["¿Qué riesgo de fallo",24]],"P2_F01":[["Contexto de operación",24.5],["Pregunta y dependencias",23.5],["Política y autoridad",24]],"P2_F07":[["Baseconvencional",22,28],["CapacidadEA",22,28]],"P3_F05":[["Plan y registros elegibles",23.5],["Dos reglas declaradas",28],["Puntualidad / ocupación",23.5]],"A4-S1_F01":[["Base de referencia",24],["La dependencia pasa",24]],"A4-S1_F04":[["Cambio; revisión completada",24]]}
 if key not in patches:return svg
 root=ET.fromstring(svg)
 before=[''.join(t.itertext()) for t in root.iter('{'+N+'}text')]
 for patch in patches[key]:
  needle,size,*pos=patch
  found=[t for t in root.iter('{'+N+'}text') if needle in ''.join(t.itertext())]
  assert len(found)==1,(key,needle,len(found))
  t=found[0];t.set('font-size',str(size))
  if pos:
   t.set('x',str(pos[0]))
   for span in t:
    if 'x' in span.attrib:span.set('x',str(pos[0]))
 assert before==[''.join(t.itertext()) for t in root.iter('{'+N+'}text')],key
 return ET.tostring(root,encoding='unicode')


def apply_english_labels(key, svg, labels):
 """Translate labels, retaining geometry, mathematical notation and relationships."""
 root=ET.fromstring(svg)
 for e in root.iter():
  if e.text in labels:e.text=labels[e.text]
  if e.tail in labels:e.tail=labels[e.tail]
 # Fit translated lines within the existing canvas and containing panels.
 boxes=[r for r in root.iter('{'+N+'}rect') if r.get('width') and r.get('height')]
 for e in root.iter('{'+N+'}text'):
  size=float(e.get('font-size','26'));x=float(e.get('x','0'));y=float(e.get('y','0'));anchor=e.get('text-anchor','start')
  lines=[''.join(t.itertext()) for t in list(e) if t.tag=='{'+N+'}tspan' and t.get('x') is not None] or [''.join(e.itertext())]
  allowed=(1170-x if anchor=='start' else x-30 if anchor=='end' else min(x-30,1170-x)*2)
  for b in boxes:
   bx=float(b.get('x','0'));by=float(b.get('y','0'));bw=float(b.get('width','0'));bh=float(b.get('height','0'))
   if bw<1150 and bx+5<x<bx+bw-5 and by+12<y<by+bh-4:
    a=(bx+bw-12-x if anchor=='start' else x-bx-12 if anchor=='end' else min(x-bx-10,bx+bw-x-10)*2)
    if a>35:allowed=min(allowed,a)
  font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if e.get('font-weight') in ('600','700') else 'C:/Windows/Fonts/arial.ttf',round(size))
  width=max(font.getlength(s) for s in lines)
  if width>allowed>0:e.set('font-size',str(round(size*allowed/width,2)))
 return ET.tostring(root,encoding='unicode')

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source-dir',default='../P1-P4');ap.add_argument('--out',default='.');ap.add_argument('--captions',default='figure-specifications.json');a=ap.parse_args()
 out=Path(a.out);out.mkdir(parents=True,exist_ok=True);spec=json.loads(Path(a.captions).read_text(encoding='utf8'));records=[]
 for paper,names in mapping.items():
  for i,name in enumerate(names,1):
   key=f'{paper}_F{i:02}';src=(Path(a.source_dir)/(name+'.svg')).read_text(encoding='utf8');svg,check=restyle(src,spec['existing'][paper][i-1]['caption'])
   svg=apply_readability_polish(key,svg)
   svg=apply_english_labels(key,svg,spec.get('english_labels',{}))
   (out/(key+'.svg')).write_text(svg,encoding='utf8');records.append({'key':key,'paper':paper,'source':f'../P1-P4/{name}.svg','role':'retained scientific diagram','svg_sha256':digest(svg),**check})
 for key,svg in {**make_plots(spec),**new_exhibits()}.items():
  root=ET.fromstring(svg);desc=root.find('{'+N+'}desc')
  paper=key.split('_')[0];idx=int(key.split('_F')[1])-1
  desc.text=(spec['existing'].get(paper,[])[idx]['caption'] if idx<len(spec['existing'].get(paper,[])) else spec['new'][paper])
  svg=ET.tostring(root,encoding='unicode');(out/(key+'.svg')).write_text(svg,encoding='utf8')
  records.append({'key':key,'paper':paper,'role':'new scientific exhibit' if key in ['R1_F03','R2_F03','R3_F05'] else 'redrawn exact construction','svg_sha256':digest(svg)})
 report={'task':'QEA-T088','source_commit':spec['source_commit'],'figures':records,'total':len(records),'verification':verify_math(),'language_review':{'task':'QEA-T092','language':'en','source_commit':'23ea0fb02b654f5676fa254c7b8af2dfaa20a3ab','label_translation':'explicit reviewed dictionary','geometry_preserved':True},'readability_review':{'task':'QEA-T090','source_commit':'603be96d0668a2f7e975475fe46e6bdb2a2880bd','typography_only_figures':["P1_F01","P1_F04","P1_F05","P2_F01","P2_F07","P3_F05","A4-S1_F01","A4-S1_F04"],'unchanged_scientific_labels':True},'licence':'Original figure design CC BY-SA 4.0; source equations and attribution remain with the manuscripts.'}
 assert len(records)==43
 (out/'figure-manifest.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
 print(json.dumps({'figures':len(records),'translated_diagrams_with_retained_geometry':32,'arithmetic':'passed'}))
if __name__=='__main__':main()
