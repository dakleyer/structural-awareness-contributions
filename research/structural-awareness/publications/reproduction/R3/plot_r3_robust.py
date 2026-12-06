"""R3 v0.3 context-switch acquisition frontier. CC BY-SA 4.0.
SVG uses the Python standard library. Optional PNG export uses Pillow.
All plotted values are analytic, not observations.
"""
from pathlib import Path
from html import escape
import json
W,H=1120,720
out=Path(__file__).parent
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
try:
 from PIL import Image,ImageDraw,ImageFont
 im=Image.new("RGB",(W,H),"white");dr=ImageDraw.Draw(im)
 def font(n,bold=False):
  p=Path("C:/Windows/Fonts")/("arialbd.ttf" if bold else "arial.ttf")
  return ImageFont.truetype(str(p),n) if p.exists() else ImageFont.load_default()
except ImportError:im=None
def line(x1,y1,x2,y2,c="#334155",width=2,dash=False):
 svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{width}"'+(' stroke-dasharray="8 6"' if dash else '')+'/>')
 if im:
  if dash:
   import math
   d=math.hypot(x2-x1,y2-y1)
   for j in range(0,int(d),14):
    a=j/d;b=min(j+8,d)/d;dr.line((x1+a*(x2-x1),y1+a*(y2-y1),x1+b*(x2-x1),y1+b*(y2-y1)),fill=c,width=width)
  else:dr.line((x1,y1,x2,y2),fill=c,width=width)
def text(x,y,s,n=18,c="#334155",bold=False,anchor="start"):
 svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial, sans-serif" font-size="{n}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>')
 if im:
  ft=font(n,bold);tw=dr.textlength(s,font=ft);xx=x-(tw/2 if anchor=="middle" else tw if anchor=="end" else 0)
  dr.text((xx,y-n),s,font=ft,fill=c)
def point(x,y,c="#0e7490"):
 svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
 if im:dr.ellipse((x-6,y-6,x+6,y+6),fill=c)
L,R,T,B=105,1050,150,575
X=lambda b:L+(R-L)*b/.025
Y=lambda r:B-(B-T)*r
text(65,49,"Recovering a warning after a context switch",30,"#0f172a",True)
text(65,82,"Exact construction: 1% prevalence, 1% alert-load budget; context query cost c = 1",19)
text(L,T-25,"Guaranteed sensitivity across both modes",18,"#0f172a",True)
for y in [0,.25,.5,.75,1]:
 line(L,Y(y),R,Y(y),"#e2e8f0",1);text(L-15,Y(y)+6,str(round(100*y))+"%",18,anchor="end")
for x in [0,.005,.01,.015,.02,.025]:
 line(X(x),T,X(x),B,"#eef2f6",1);text(X(x),B+29,f"{x:.3f}",17,anchor="middle")
line(L,T,L,B,"#64748b");line(L,B,R,B,"#64748b")
line(L,Y(.5),R,Y(.5),"#64748b",2,True)
line(L,Y(0),R,Y(0),"#b45309",3,True)
line(L,Y(1),R,Y(1),"#94a3b8",2,True)
line(X(0),Y(.5),X(.02),Y(1),"#0e7490",5);line(X(.02),Y(1),X(.025),Y(1),"#0e7490",5)
for b in [0,.005,.01,.015,.02]:point(X(b),Y(min(1,.5+b/.04)))
text(X(.01)-14,Y(.75)-16,"75%",20,"#0e7490",True,anchor="end")
text(R-10,Y(1)+50,"100% at B = 0.02",20,"#0e7490",True,anchor="end")
text(X(.014),Y(.5)-14,"No-query robust optimum: 50%",17,"#475569")
text(X(.011),Y(0)-15,"Nominal fixed-mode policy: worst mode 0%",17,"#b45309")
text((L+R)/2,B+70,"Expected query-cost allowance per episode",20,"#0f172a",True,"middle")
text(65,690,"Solid curve: selective acquisition. Dashed upper reference: mode already known. Analytic values.",16)
svg.append("</svg>")
(out/"robust_context_recovery.svg").write_text("\n".join(svg),encoding="utf-8")
if im:im.save(out/"robust_context_recovery.png")
print(json.dumps({"svg":"robust_context_recovery.svg","png":bool(im),"values":"min(1,1/2+B/0.04)"}))
