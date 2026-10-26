#!/usr/bin/env python3
"""Reproduce compact scientific panels for the finite-grid probe."""
import argparse
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def panels(prefix):
    prefix=Path(prefix)
    info=json.loads(prefix.with_suffix('.json').read_text())
    data=np.load(prefix.with_suffix('.npz'))
    x,v,t,f,far=(data[k] for k in ('x','v','time','f','far'))
    p=info['configuration']; j0=np.argmin(abs(v))
    using_policy='selected_kernel' in data.files
    kernel=data['selected_kernel' if using_policy else 'kernel']
    bases=data['pde_bases']; final=bases[:,0]==len(t)-1
    fig,axes=plt.subplots(2,3,figsize=(13.2,7.0),constrained_layout=True)
    im=axes[0,0].pcolormesh(x,v,f[-1].T,shading='nearest',vmin=0,vmax=1,cmap='viridis')
    axes[0,0].axhline(-1,color='white',ls='--',lw=.8)
    axes[0,0].axhline(1,color='white',ls='--',lw=.8)
    axes[0,0].set(title='Late profile f(t=.75,x,v)',xlabel='x',ylabel='v')
    fig.colorbar(im,ax=axes[0,0],shrink=.8)
    im=axes[0,1].pcolormesh(x,t,f[:,:,j0],shading='nearest',vmin=0,vmax=1,cmap='viridis')
    axes[0,1].set(title='Time–space slice at v=0',xlabel='x',ylabel='t')
    fig.colorbar(im,ax=axes[0,1],shrink=.8)
    im=axes[0,2].pcolormesh(x,t,far,shading='nearest',vmin=0,vmax=1,cmap='viridis')
    axes[0,2].set(title='Far-velocity exterior control',xlabel='x',ylabel='t')
    fig.colorbar(im,ax=axes[0,2],shrink=.8)
    # Plot actual policy coefficients where saved, otherwise the canonical
    # pointwise realizing coefficient reconstructed by the independent check.
    radii=np.arange(1,3*p['vm']+1)/p['vm']
    choices=[0,int(np.argmin(abs(radii-.5))),int(np.argmin(abs(radii-1.5)))]
    for ax,a in zip(axes[1],choices):
        field=np.full((len(x),len(v)),np.nan)
        for row,(n,i,j) in enumerate(bases):
            if final[row]:field[i,j]=kernel[row,a]
        im=ax.pcolormesh(x,v,field.T,shading='nearest',vmin=p['lam'],vmax=p['upper'],cmap='magma')
        ax.set(ylim=(-1,1),title=f'Kernel coefficient at increment radius {radii[a]:g}',xlabel='x',ylabel='v')
        fig.colorbar(im,ax=ax,shrink=.8)
    method='selected policy' if using_policy else 'canonical realizing kernel'
    fig.suptitle(f"Finite-grid exploratory solution: λ={p['lam']:g}, Λ={p['upper']:g}, "
                 f"Δx={info['grid']['dx']:.5g}, Δv={info['grid']['dv']:.5g}, "
                 f"late adjacent jump={info['validation']['objective']:.6f}\n"
                 f"h=0; {method}; floating-point finite-stencil feasibility, no continuum certificate",fontsize=12)
    fig.savefig(prefix.with_name(prefix.name+'_panels').with_suffix('.png'),dpi=160)
    plt.close(fig)
    center=(len(x)-1)//2
    return {'prefix':str(prefix),'time':t.tolist(),
            'adjacent_jump_at_v0':(f[:,center+1,j0]-f[:,center,j0]).tolist()}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('prefix',nargs='+')
    args=parser.parse_args()
    print(json.dumps([panels(prefix) for prefix in args.prefix],indent=2))


if __name__=='__main__':main()
