"""Boundary-layer resolved variant of the unweighted Gaussian diagnostic.

In addition to each exact Gaussian-mixture crossing, insert its natural
1/|slope difference| transition scales. This matters for posterior second
derivatives at very widely separated source centers. The original module
and its less resolved numerical outputs are preserved unchanged.
"""
import importlib.util
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('unweighted_base',HERE/'root_unweighted_gaussian_current_probe.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

def resolved_crossings(centers,logweights):
    x=np.asarray(centers);a=np.asarray(logweights)-.5*x*x;out=[]
    for j in range(len(x)):
        for h in range(j):
            if x[j]!=x[h]:
                cross=(a[h]-a[j])/(x[j]-x[h]);width=1/abs(x[j]-x[h])
                out.extend(cross+width*np.array([-12.,-4.,-1.,0.,1.,4.,12.]))
    return np.unique(out)

base.crossings=resolved_crossings
Model=base.Model
GaussianRule=base.GaussianRule
crossings=resolved_crossings
