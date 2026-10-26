#!/usr/bin/env python3
"""Plot the fixed-input time-dependent kernel comparison; no fitted exponents."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig,axes=plt.subplots(2,2,figsize=(10.8,7.3),constrained_layout=True)
colors={4:'#2463a6',16:'#b34d18'}
for contrast in (4,16):
    series=[]
    for m in (3,4,5,6):
        root=f'kinetic_temporal_fixed_m{m}_c{contrast}_20261026'
        static=json.loads(Path(root+'_static.json').read_text())
        dynamic=json.loads(Path(root+'_dynamic.json').read_text())
        series.append((static,dynamic))
    dx=[d['grid']['dx'] for s,d in series]
    axes[0,0].loglog(dx,[s['validation']['objective'] for s,d in series],'o--',
                     color=colors[contrast],alpha=.65,label=f'Λ/λ={contrast}: static kernel')
    axes[0,0].loglog(dx,[d['validation']['objective'] for s,d in series],'s-',
                     color=colors[contrast],label=f'Λ/λ={contrast}: dynamic kernel')
    axes[0,1].semilogx(dx,[d['amplification'] for s,d in series],'s-',color=colors[contrast],
                       label=f'Λ/λ={contrast}')
    root=f'kinetic_temporal_fixed_m6_c{contrast}_20261026'
    for mode,style in (('static','--'),('dynamic','-')):
        data=np.load(root+'_'+mode+'.npz');j0=np.argmin(abs(data['v']))
        center=(len(data['x'])-1)//2
        jump=data['f'][:,center+1,j0]-data['f'][:,center,j0]
        axes[1,0].plot(data['time'],jump,style,color=colors[contrast],
                       label=f'{contrast}, {mode}')
axes[0,0].loglog(dx,[d['initial_adjacent_jump'] for s,d in series],':',color='gray',label='initial jump, same g(x)')
axes[0,0].set(xlabel='spatial mesh Δx',ylabel='late adjacent jump J',title='Joint refinement: observed local optima')
axes[0,0].legend(fontsize=8)
axes[0,1].set(xlabel='spatial mesh Δx',ylabel='J(.75) / J(0)',title='Interior steepening from fixed smooth data')
axes[0,1].legend()
axes[1,0].set(xlabel='t',ylabel='adjacent jump at v=0',title='Finest grid: time evolution')
axes[1,0].legend(fontsize=8,ncol=2)
root='kinetic_temporal_fixed_m6_c16_20261026'
s=np.load(root+'_static.npz');d=np.load(root+'_dynamic.npz')
difference=d['f'][-1]-s['f'][-1]
amplitude=max(float(np.max(abs(difference))),1e-12)
im=axes[1,1].pcolormesh(d['x'],d['v'],difference.T,shading='nearest',
                       cmap='coolwarm',vmin=-amplitude,vmax=amplitude)
axes[1,1].set(xlim=(-.5,.5),ylim=(-1,1),xlabel='x',ylabel='v',
              title='Late profile difference: dynamic − static (contrast16)')
fig.colorbar(im,ax=axes[1,1],shrink=.85)
for ax in axes.flat:ax.grid(alpha=.2)
fig.suptitle('Exactly fixed smooth initial/exterior/spatial data: g(x)=(1+tanh(4x))/2\n'
             'Finite-grid policy searches; no global optimization or continuum certificate',fontsize=12)
fig.savefig('kinetic_temporal_fixed_comparison_20261026.png',dpi=170)
