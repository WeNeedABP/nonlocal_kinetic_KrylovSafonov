"""Finite transport-policy diagnostic. All continuum errors remain unpaid.

The cell mass constraints are exact analytic stable masses; objective uses
mass-median representatives. Diagonal cells use exact synchronization.
"""
from pathlib import Path
import argparse,json,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
import projective_exact_overlap_corrected_probe_20261026 as old

ap=argparse.ArgumentParser()
ap.add_argument('--contrast',type=float,default=1.)
ap.add_argument('--nside',type=int,default=24)
ap.add_argument('--iterations',type=int,default=10)
ap.add_argument('--inner',type=float,default=.05)
ap.add_argument('--outer',type=float,default=64.)
ap.add_argument('--out',default='unequal_mass_assignment_policy_20261026b.json')
ap.add_argument('--cycles',action='store_true')
ap.add_argument('--quadrature',type=int,default=0)
ap.add_argument('--warmstart',default='')
ap.add_argument('--radius',type=int,default=10)
ap.add_argument('--angular-step',type=float,default=.25)
args=ap.parse_args()
started=time.monotonic(); sigma=old.sigma; lam=old.lam
if args.radius!=10 or args.angular_step!=.25:
    old.centers=np.arange(-args.radius,args.radius+1,dtype=float)
    old.widths=np.full_like(old.centers,2.)
    old.nb=len(old.centers)
    rad=args.radius+2
    old.z=np.unique(np.r_[np.arange(-rad,rad+args.angular_step/2,args.angular_step),[-8*rad,-4*rad,-2*rad,2*rad,4*rad,8*rad]])
    base=old.values(old.z)
    old.second=old.values(old.z[:,None]+old.w)+old.values(old.z[:,None]-old.w)-2*base[:,None,:]
    old.whole=old.z[:,None]*(-old.z[:,None]/old.m)*old.deriv(old.z)
    old.whole[:,0]+=old.z
    old.targets=np.r_[np.linspace(-rad,rad,13)]
    old.corrections=np.zeros((len(old.z),len(old.targets)+1,old.nb+1))
    for i,zi in enumerate(old.z):
        for j,target in enumerate(old.targets):
            D=zi-target
            if abs(D)<.2:continue
            rate=lam*abs(D)**(-sigma)*old.overlap_mass/2
            old.corrections[i,j]=rate*(old.values(target)+old.values(2*zi-target)-2*old.values(zi))
z=old.z; values=old.values; nb=old.nb; n=len(z); nw=len(old.w)
edges=np.geomspace(args.inner,args.outer,args.nside+1)
mass=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma*lam
rep=(.5*(edges[:-1]**(-sigma)+edges[1:]**(-sigma)))**(-1/sigma)
reps=np.r_[-rep[::-1],rep]; masses=np.r_[mass[::-1],mass]
left=np.r_[-edges[:0:-1],edges[:-1]];right=np.r_[-edges[-2::-1],edges[1:]]
nc=len(reps); nr=nc*nc
ri=np.repeat(np.arange(nc),nc);ci=np.tile(np.arange(nc),nc);v=np.arange(nr)
Aeq=coo_matrix((np.ones(2*nr),(np.r_[ri,nc+ci],np.r_[v,v])),shape=(2*nc,nr)).tocsr()
beq=np.r_[masses,masses]
diff=reps[:,None]-reps[None,:]
costs=np.stack([values(zi+diff)-values(zi) for zi in z])
if args.quadrature:
    from numpy.polynomial.legendre import leggauss
    nodes,qw=leggauss(args.quadrature);u=(nodes+1)/2;qw=qw/2
    positive=(edges[:-1,None]**(-sigma)*(1-u)+edges[1:,None]**(-sigma)*u)**(-1/sigma)
    samples=np.r_[-positive[::-1,::-1],positive]
    qdiff=samples[:,None,:,None]-samples[None,:,None,:]
    for i,zi in enumerate(z):
        costs[i]=np.einsum('a,b,ijabc->ijc',qw,qw,values(zi+qdiff))-values(zi)
for j in range(nc):costs[:,j,j,:]=0
extra=old.corrections
cycle_labels=[]
if args.cycles:
    cycles=[]
    for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
        for a in np.r_[-np.geomspace(.05,16,16),np.geomspace(.05,16,16)]:
            rate=lam*2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
            cycles.append(rate*((k-1)*(values(z-a)-values(z))+values(z+(k-1)*a)-values(z)))
            cycle_labels.append([int(k),float(a)])
    extra=np.concatenate([extra,np.stack(cycles,axis=1)],axis=1)

def choose(profile):
    out=[];plans=[];kinds=[];dualgaps=[]
    kp=extra@profile
    for i in range(n):
        matrix=costs[i]@profile
        rs=linprog(matrix.ravel(),A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
        if not rs.success:raise RuntimeError(rs.message)
        q=rs.x.reshape(nc,nc)
        ctrl=np.einsum('ij,ijb->b',q,costs[i])
        j=np.argmin(kp[i])
        if kp[i,j]<float(ctrl@profile):
            out.append(extra[i,j]);plans.append({'exact_control_index':int(j)});kinds.append('exact')
        else:
            out.append(ctrl);ii,jj=np.nonzero(q>1e-12)
            plans.append({'rows':ii.tolist(),'cols':jj.tolist(),'mass':q[ii,jj].tolist()});kinds.append('transport')
        dualgaps.append(float(np.max(np.abs(Aeq@rs.x-beq))))
    return np.asarray(out),plans,kinds,max(dualgaps)

prior=json.loads(Path('projective_exact_overlap_corrected_probe_20261026.json').read_text())
cc=np.asarray(min(prior['results'],key=lambda r:abs(r['contrast']-args.contrast))['history'][-1]['coefficients'])
if args.warmstart:
    ws=json.loads(Path(args.warmstart).read_text());oc=np.asarray(ws['history'][-1]['coefficients']);ocent=ws.get('centers',np.arange(-10,11).tolist())
else:oc=cc;ocent=np.arange(-10,11)
cc=np.array([oc[list(ocent).index(c)] if c in list(ocent) else 0 for c in old.centers])
hist=[]
for it in range(args.iterations):
    profile=np.r_[1.,cc]; chosen,plans,kinds,mass_error=choose(profile)
    linear=old.whole+chosen;naux=n*nw
    r=np.repeat(np.arange(n),nw);c=np.arange(naux)
    aaux=coo_matrix((np.tile((args.contrast-lam)*old.weights,n),(r,c)),shape=(n,naux)).tocsr()
    main=hstack([csr_matrix(linear[:,1:]),csr_matrix((1+z*z)**(-sigma/2)).T,aaux])
    eye=coo_matrix((-np.ones(naux),(np.arange(naux),np.arange(naux))),shape=(naux,naux)).tocsr()
    pos=hstack([csr_matrix(old.second[:,:,1:].reshape(naux,nb)),csr_matrix((naux,1)),eye])
    A=vstack([main,pos]).tocsr();b=np.r_[-linear[:,0],-old.second[:,:,0].ravel()]
    obj=np.zeros(nb+1+naux);obj[nb]=-1
    rs=linprog(obj,A_ub=A,b_ub=b,bounds=[(-80,80)]*nb+[(-100,100)]+[(0,None)]*naux,method='highs')
    if not rs.success:raise RuntimeError(rs.message)
    cc=rs.x[:nb];eta=float(rs.x[nb]);profile=np.r_[1.,cc]
    rec={'iteration':it,'eta':eta,'coefficients':cc.tolist(),'transport_points':kinds.count('transport'),'mass_constraint_error':mass_error,'elapsed_seconds':time.monotonic()-started}
    hist.append(rec);print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    Path(args.out).write_text(json.dumps({'status':'finite policy diagnostic; NOT certified','product_quadrature_order':args.quadrature,'contrast':args.contrast,'sigma':sigma,'lambda':lam,'centers':old.centers.tolist(),'widths':old.widths.tolist(),'edges':edges.tolist(),'representatives':reps.tolist(),'cell_masses':masses.tolist(),'collocation':z.tolist(),'history':hist,'plans_for_preceding_profile':plans,'basis_source':'projective_exact_overlap_corrected_probe_20261026.py','additional_exact_cycles':cycle_labels,'exact_kp6_targets':old.targets.tolist(),'elapsed_seconds':time.monotonic()-started},indent=2))
chosen,plans,kinds,mass_error=choose(profile)
base=old.whole@profile+(args.contrast-lam)*np.einsum('j,ij->i',old.weights,np.maximum(old.second@profile,0))
gen=base+chosen@profile
data=json.loads(Path(args.out).read_text());data.update(final_plans=plans,final_sampled_generators=gen.tolist(),final_sampled_margin=float(-np.max(gen/(1+z*z)**(-sigma/2))),elapsed_seconds=time.monotonic()-started)
Path(args.out).write_text(json.dumps(data,indent=2));print('FINAL',data['final_sampled_margin'],data['elapsed_seconds'],flush=True)
