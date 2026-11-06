"""Uncertified sign probe for KP6's exact sufficient coupling inequality.

Run: python coupling_grid_probe.py
The output is numerical evidence only. It cannot certify a continuum inequality.
"""
import json
import numpy as np


def angular(z, c, eta, M):
    """Return log(f), its derivative; f has exact |z| tails."""
    z = np.asarray(z)
    az = np.abs(z)
    y = np.clip((az-M)/M, 0, 1)
    cut = 1-(10*y**3-15*y**4+6*y**5)
    dcut = -(30*y**2-60*y**3+30*y**4)*np.sign(z)/M
    dcut = np.where((az>M)&(az<2*M), dcut, 0)
    core = np.sqrt(1+eta*(z+c)**2)
    dcore = eta*(z+c)/core
    f = cut*core+(1-cut)*az
    df = cut*dcore+(1-cut)*np.sign(z)+dcut*(core-az)
    return np.log(f), df/f


def evaluate(sigma, ratio, c, eta, mscale, nw=1800):
    M = mscale*(c+1)
    z = np.unique(np.concatenate((np.linspace(-2*M, 2*M, 181),
         np.array([0., -c]), np.array([-8.,-4.,4.,8.])*M)))
    g, dg = angular(z, c, eta, M)
    transport = (z-z*z*dg)/(1+sigma)
    # Logarithmic quadrature of I_+ = 2 int_0^infty (delta g)_+ w^-1-sigma dw.
    wmin, wmax = 1e-6, max(1e7, 1e6*M)
    logw = np.linspace(np.log(wmin), np.log(wmax), nw)
    w = np.exp(logw)
    gp = angular(z[:,None]+w[None,:], c, eta, M)[0]
    gm = angular(z[:,None]-w[None,:], c, eta, M)[0]
    delta = gp+gm-2*g[:,None]
    integ = 2*np.trapezoid(np.maximum(delta,0)*w[None,:]**(-sigma), logw, axis=1)
    # Leading asymptotic tail, with vanishing relative approximation error.
    integ += 4*wmax**(-sigma)*((np.log(wmax)-g)/sigma+1/sigma**2)
    a = np.exp(np.linspace(np.log(1e-5), np.log(100*M), 800))
    # Include the jump which lands exactly at the known core minimum.
    aa = np.broadcast_to(a[None,:], (len(z),len(a))).copy()
    aa = np.concatenate((aa, np.maximum(np.abs(z+c),1e-10)[:,None]), axis=1)
    dd = angular(z[:,None]+aa,c,eta,M)[0]+angular(z[:,None]-aa,c,eta,M)[0]-2*g[:,None]
    gain = (2**sigma/sigma)*np.min(dd*aa**(-sigma), axis=1)
    gain = np.minimum(gain, 0)  # synchronous coupling remains available
    total = transport+gain+(ratio-1)*integ/2
    i = int(np.argmax(total))
    return dict(sigma=sigma, ratio=ratio,c=c,eta=eta,mscale=mscale,
        max_generator=float(total[i]), worst_z=float(z[i]),
        transport=float(transport[i]), reset_gain=float(gain[i]),
        residual=float((ratio-1)*integ[i]/2),
        min_generator=float(np.min(total)))


if __name__ == '__main__':
    rows=[]
    for sigma in (.5,1.,1.5):
        for ratio in (1.,2.,10.):
            candidates=[]
            for c in (.25,1.,4.,16.):
                for eta in (.1,1.,10.):
                    for mscale in (1.25,2.,4.):
                        candidates.append(evaluate(sigma,ratio,c,eta,mscale))
            best=min(candidates,key=lambda x:x['max_generator'])
            rows.append(best)
            print(json.dumps(best),flush=True)
    with open('coupling_grid_results.json','w') as out:
        json.dump(dict(status='UNCERTIFIED_NUMERICAL_PROBE',
            formula='KP6 logarithmic beta->0 inequality; lambda normalized to 1',
            grid=dict(sigma=[.5,1.,1.5],ratio=[1.,2.,10.],c=[.25,1.,4.,16.],
                eta=[.1,1.,10.],mscale=[1.25,2.,4.],z_central=181,
                w_log=1800,reset_log=800),best_per_group=rows),out,indent=2)
