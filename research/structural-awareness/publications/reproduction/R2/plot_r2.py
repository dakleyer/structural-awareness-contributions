"""Plots for the declared constructed instance. Requires matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
root=Path(__file__).parent
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(8,3.8))
x=list(range(13))
ax.plot(x,[min(6,s)+2 for s in x],color='#215c9b',marker='o',label='Specialist slots; general pool fixed at 8')
ax.plot(x,[4+min(2,g) for g in x],color='#a84829',marker='s',label='General slots; specialist pool fixed at 4')
ax.axhline(8,color='#333333',ls='--',label='All 8 required reviews')
ax.axvline(6,color='#215c9b',lw=.8,ls=':')
ax.set(xlabel='Slots in the pool being expanded',ylabel='Maximum timely qualified reviews',
       ylim=(0,8.7),xticks=[0,2,4,6,8,10,12])
ax.legend(loc='lower right',fontsize=9,frameon=False)
ax.grid(axis='y',alpha=.15)
fig.tight_layout()
for ext in ['png','svg']:fig.savefig(root/('capacity_recovery.'+ext),dpi=180,bbox_inches='tight')
plt.close(fig)

fig,ax=plt.subplots(figsize=(8,3.5));ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off')
labels=[('Request','Judgment needed'),('Examination','Evidence and alternatives'),('Review result','Confirm / revise / hold'),('Receiver uptake','Qualified use'),('Effect','Useful outcome')]
for i,(title,sub) in enumerate(labels):
    xx=.08+i*2
    ax.add_patch(FancyBboxPatch((xx,2.1),1.75,1.35,boxstyle='round,pad=.06',
                               fc='#edf4fa',ec='#215c9b',lw=1))
    ax.text(xx+.875,3.1,title,ha='center',va='center',weight='bold',fontsize=10)
    if i==1:sub='Evidence and\nalternatives'
    elif i==2:sub='Confirm /\nrevise / hold'
    elif i==3:sub='Qualified\nuse'
    ax.text(xx+.875,2.6,sub,ha='center',va='center',fontsize=9)
    if i<4:ax.annotate('',(xx+2,2.77),(xx+1.79,2.77),arrowprops={'arrowstyle':'->','color':'#215c9b'})
ax.add_patch(FancyBboxPatch((2.1,.35),5.8,.85,boxstyle='round,pad=.08',
                           fc='#fff5ed',ec='#a84829',lw=1))
ax.text(5,.78,'Frozen comparator + assigned process + outcome assessment',
        ha='center',va='center',fontsize=10)
ax.annotate('',(5,2.0),(5,1.23),arrowprops={'arrowstyle':'->','color':'#a84829'})
ax.text(5,3.82,'Feasible route and contribution record answer different questions',
        ha='center',va='center',fontsize=11)
fig.tight_layout()
for ext in ['png','svg']:fig.savefig(root/('contribution_chain.'+ext),dpi=180,bbox_inches='tight')
