"""R3 v0.4 imperfect-service acquisition frontier. CC BY-SA 4.0.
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

L,R,T,B=105,1050,160,575
X=lambda b:L+(R-L)*b/.025
Y=lambda r:B-(B-T)*(r-.5)/.5
text(65,49,"Useful context information: accuracy and timely return",29,"#0f172a",True)
text(65,82,"Exact service-quality trade-off at 1% prevalence and 1% alert load",19)
text(L,T-25,"Guaranteed sensitivity across both source modes",18,"#0f172a",True)
for r in [.5,.6,.7,.8,.9,1]:
 line(L,Y(r),R,Y(r),"#e2e8f0",1);text(L-15,Y(r)+6,str(round(100*r))+"%",18,anchor="end")
for b in [0,.005,.01,.015,.02,.025]:
 line(X(b),T,X(b),B,"#eef2f6",1);text(X(b),B+29,f"{b:.3f}",17,anchor="middle")
line(L,T,L,B,"#64748b");line(L,B,R,B,"#64748b")
line(L,Y(.9),R,Y(.9),"#be123c",2,True)
text(X(.003),Y(.9)-12,"90% target",17,"#be123c")
for availability,error,color,label in [(1,0,"#0e7490","Ideal: 100%"),
                                      (.9,.1,"#4338ca","Timely 90%, error 10%: 86%"),
                                      (.6,.2,"#b45309","Timely 60%, error 20%: 68%")]:
 endpoint=.5+availability*(.5-error)
 line(X(0),Y(.5),X(.02),Y(endpoint),color,4)
 line(X(.02),Y(endpoint),X(.025),Y(endpoint),color,4)
 for b in [0,.005,.01,.015,.02]:point(X(b),Y(.5+availability*(.5-error)*min(1,b/.02)),color)
 text(R-10,Y(endpoint)+(28 if endpoint>.99 else -14),label,17,color,True,"end")
text((L+R)/2,B+70,"Expected query-cost allowance per episode (c = 1)",20,"#0f172a",True,"middle")
text(65,690,"Solid lines: analytic frontiers. Dotted line: 90% target. Every query attempt is charged.",16)
svg.append("</svg>")
(out/"imperfect_context_frontier.svg").write_text("\n".join(svg),encoding="utf-8")
if im:im.save(out/"imperfect_context_frontier.png")
print(json.dumps({"svg":"imperfect_context_frontier.svg","png":bool(im),"profiles":3}))
