"""Periodic Fourier diagnostic for signed quadrant collision; not a proof."""
import numpy as np, json

def evaluate(kind,width,na=512,nv=2048):
 a=np.arange(na)*2*np.pi/na;v=(np.arange(nv)-nv//2)*2*np.pi/nv
 if kind=='gaussian_mean':b=.9*np.cos(a);components=[(b,np.ones(na))]
 elif kind=='symmetric_two':b=.65+.3*np.cos(a);components=[(b,np.ones(na)*.5),(-b,np.ones(na)*.5)]
 elif kind=='asymmetric_centered':
  b=.65+.3*np.cos(a);c=.7+.3*np.sin(2*a);components=[(b,c/(b+c)),(-c,b/(b+c))]
 elif kind=='changing_width':
  b=np.zeros(na);width=width*np.exp(2*np.sin(a));components=[(b,np.ones(na))]
 elif kind=='phase_mixtures':
  t=1/(1+np.exp(-12*np.sin(a)));b=.5+.4*np.sin(3*a);c=.8+.15*np.cos(2*a)
  components=[(b,t/2),(-b,t/2),(c,(1-t)/2),(-c,(1-t)/2)]
 else:raise ValueError(kind)
 density=np.zeros((na,nv))
 width=np.broadcast_to(width,(na,))
 for center,weight in components:
  for shift in [-2*np.pi,0,2*np.pi]:
   density+=weight[:,None]*np.exp(-.5*((v[None,:]-center[:,None]+shift)/width[:,None])**2)/(np.sqrt(2*np.pi)*width[:,None])
 density/=density.sum(1)[:,None]*(2*np.pi/nv)
 n=np.fft.fftfreq(na,1/na)[:,None];xi=np.fft.fftfreq(nv,1/nv)[None,:]
 symbol=np.zeros((na,nv));mask=(n*xi<0);symbol[mask]=np.broadcast_to(2/np.maximum(np.abs(xi),1),(na,nv))[mask]
 potential=np.fft.ifft2(symbol*np.fft.fft2(density)).real
 product=density*potential
 measure=(2*np.pi/na)*(2*np.pi/nv)
 pos=np.maximum(product,0).sum()*measure;neg=np.maximum(-product,0).sum()*measure
 return dict(kind=kind,width_min=float(width.min()),width_max=float(width.max()),na=na,nv=nv,positive=pos,negative=neg,total=pos-neg,contrast_threshold=pos/neg if neg else None)
if __name__=='__main__':
 out=[evaluate(k,w) for k in ['gaussian_mean','symmetric_two','asymmetric_centered','changing_width','phase_mixtures'] for w in [.1,.05,.025,.0125]]
 open('quadrant_collision_probe_output_20261025c.json','w').write(json.dumps(out,indent=2)+'\n')
 print([(x['kind'],x['width_min'],round(x['positive'],5),round(x['negative'],5)) for x in out])
