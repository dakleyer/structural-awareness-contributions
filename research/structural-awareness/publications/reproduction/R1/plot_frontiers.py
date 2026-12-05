from pathlib import Path
import sys, json
root=Path(__file__).parent
sys.path.insert(0,str(root/'plot_deps'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction

plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.labelcolor':'#233044','text.color':'#233044',
                     'axes.edgecolor':'#9aa7b5','savefig.facecolor':'white'})
r=json.loads((root/'verification_results.json').read_text())
fig,ax=plt.subplots(figsize=(7.1,3.8),layout='constrained')
floor=19/1980
ax.step([32,33,34,35,35.6],[floor,floor,floor,0,0],where='post',color='#166d9a',lw=2.4)
ax.scatter([32,33,34,35],[floor,floor,floor,0],color='#166d9a',zorder=3)
ax.axhline(.001,color='#b5503b',ls='--',label='Accepted risk ceiling: 0.001')
ax.axvline(35,color='#88919a',ls=':',lw=1)
ax.text(32.12,floor+.0006,'All proper parity projections retain the same posterior',fontsize=9)
ax.annotate('Final item acquired',xy=(35,0),xytext=(33.6,.0045),arrowprops={'arrowstyle':'->','color':'#536273'},fontsize=10)
ax.set(xlim=(31.8,35.7),ylim=(-.0008,.012),xticks=[32,33,34,35],xlabel='Hard aggregate cost ceiling R',ylabel='Minimum probability of any violation',title='Shared dependency: one acquisition threshold')
ax.legend(loc='upper right',frameon=False,fontsize=9)
fig.savefig(root/'parity.png',dpi=180)
plt.close(fig)
rows=r['independent_fact_example']
x=[v['cost'] for v in rows];y=[float(Fraction(v['risk'])) for v in rows]
fig,ax=plt.subplots(figsize=(7.1,3.8),layout='constrained')
ax.step(x+[19],y+[0],where='post',color='#166d9a',lw=2.4)
ax.scatter(x,y,color='#166d9a',zorder=3)
ax.axhline(.02,color='#b5503b',ls='--',label='Risk ceiling 0.02: two paid facts suffice')
ax.axhline(.001,color='#aa8b2a',ls=':',label='Risk ceiling 0.001: all four facts required')
for xx,yy,k in zip(x,y,range(5)):
    label=f'{k} fact' if k == 1 else f'{k} facts'
    ax.annotate(label,xy=(xx,yy),xytext=(5,7 if k<4 else 12),textcoords='offset points',fontsize=9)
ax.set(xlim=(9.6,19.1),ylim=(-.003,.048),xticks=x,xlabel='Hard aggregate cost ceiling R',ylabel='Minimum probability of any violation',title='Independent facts: a graded information frontier')
ax.legend(loc='upper right',frameon=False,fontsize=8.5)
fig.savefig(root/'independent.png',dpi=180)
print(json.dumps({'figures':['parity.png','independent.png'],'basis':'exact model values; no fitted data'}))
