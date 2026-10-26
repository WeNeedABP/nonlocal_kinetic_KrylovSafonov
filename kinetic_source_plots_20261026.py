#!/usr/bin/env python3
"""Scientific panels and refinement plot for the zero-data source probe."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root='kinetic_source_m6_c16_20261026_dynamic'
data=np.load(root+'.npz');info=json.loads(Path(root+'.json').read_text())
x,v,t,f,source=(data[k] for k in ('x','v','time','f','source'))
fig,axes=plt.subplots(2,3,figsize=(13,7),constrained_layout=True)
amplitude=float(np.max(abs(f)));j0=np.argmin(abs(v))
for ax,field,xx,yy,title,limit in [
    (axes[0,0],f[-1].T,x,v,'f(.75,x,v)',amplitude),
    (axes[0,1],f[:,:,j0],x,t,'f(t,x,0)',amplitude),
    (axes[0,2],source[-1].T,x,v,'Optimized h(.75,x,v)',1),
    (axes[1,0],source[:,:,j0],x,t,'Optimized h(t,x,0)',1)]:
    im=ax.pcolormesh(xx,yy,field,shading='nearest',cmap='RdBu_r',vmin=-limit,vmax=limit)
    ax.set(title=title,xlabel='x',ylabel='t' if len(yy)==len(t) else 'v',xlim=(-.5,.5))
    if len(yy)!=len(t):ax.set_ylim(-1,1)
    fig.colorbar(im,ax=ax,shrink=.8)
bases=data['pde_bases'];k=data['selected_kernel']
for ax,a,radius in [(axes[1,1],0,1/6),(axes[1,2],8,1.5)]:
    field=np.full((len(x),len(v)),np.nan)
    for row,(n,i,j) in enumerate(bases):
        if n==len(t)-1:field[i,j]=k[row,a]
    im=ax.pcolormesh(x,v,field.T,shading='nearest',cmap='magma',vmin=.25,vmax=4)
    ax.set(title=f'Late kernel coefficient, radius {radius:g}',xlabel='x',ylabel='v',xlim=(-.5,.5),ylim=(-1,1))
    fig.colorbar(im,ax=ax,shrink=.8)
fig.suptitle('Zero initial/exterior/spatial data, optimized |h|≤1, λ=.25, Λ=4\n'
             'Finest tested finite grid: Δx=1/36, Δv=1/6, Δt=1/24; no continuum certificate',fontsize=12)
fig.savefig('kinetic_source_m6_c16_20261026_panels.png',dpi=170);plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(10.3,4),constrained_layout=True)
rows=[]
for m in (3,4,5,6):
    d=json.loads(Path(f'kinetic_source_m{m}_c16_20261026_dynamic.json').read_text());rows.append(d)
dx=[d['grid']['dx'] for d in rows]
axes[0].loglog(dx,[d['constant_lambda_objective'] for d in rows],'o:',label='constant λ kernel')
axes[0].loglog(dx,[d['static_objective'] for d in rows],'o--',label='optimized time-independent kernel')
axes[0].loglog(dx,[d['validation']['objective'] for d in rows],'s-',label='optimized time-dependent kernel')
axes[0].set(xlabel='Δx',ylabel='adjacent jump J at .75',title='Observed local source-driven optima');axes[0].legend(fontsize=8)
for m in (3,6):
    d=json.loads(Path(f'kinetic_source_m{m}_c16_20261026_dynamic.json').read_text())
    axes[1].plot(np.linspace(0,.75,d['configuration']['nt']+1),d['time_series_adjacent_jump'],label=f'm={m}')
axes[1].set(xlabel='t',ylabel='adjacent jump at v=0',title='Growth from zero initial data');axes[1].legend()
for ax in axes:ax.grid(alpha=.2)
fig.savefig('kinetic_source_refinement_20261026.png',dpi=170)
