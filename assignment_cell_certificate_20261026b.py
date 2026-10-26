"""Outward Decimal interval certificate for one sigma=1 product-bin action.

Uses exact rational cell endpoints/masses/flow repair and UBA2 on adaptive
product rectangles. Decimal ln/exp/sqrt and elementary arithmetic results
are expanded by one representable neighbor in both directions. This is
a reproducible numerical interval certificate, not formal verification.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from dataclasses import dataclass
import argparse,json,heapq,time
getcontext().prec=48

@dataclass(frozen=True)
class I:
    lo:D;hi:D
    @staticmethod
    def exact(x):
        if isinstance(x,I):return x
        if isinstance(x,F):
            a=D(x.numerator)/D(x.denominator)
            return I(a.next_minus(),a.next_plus())
        a=D(str(x));return I(a,a)
    def __add__(a,b):
        b=I.exact(b);return I((a.lo+b.lo).next_minus(),(a.hi+b.hi).next_plus())
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+-I.exact(b)
    def __rsub__(a,b):return I.exact(b)+-a
    def __mul__(a,b):
        b=I.exact(b);v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
        return I(min(v).next_minus(),max(v).next_plus())
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I.exact(b)
        if b.lo<=0<=b.hi:raise ZeroDivisionError
        return a*I((D(1)/b.hi).next_minus(),(D(1)/b.lo).next_plus())
    def __rtruediv__(a,b):return I.exact(b)/a
    def square(a):
        lo=D(0) if a.lo<=0<=a.hi else min(a.lo*a.lo,a.hi*a.hi).next_minus()
        return I(lo,max(a.lo*a.lo,a.hi*a.hi).next_plus())
    def exp(a):return I(a.lo.exp().next_minus(),a.hi.exp().next_plus())
    def ln(a):return I(a.lo.ln().next_minus(),a.hi.ln().next_plus())
    def sqrt(a):return I(a.lo.sqrt().next_minus(),a.hi.sqrt().next_plus())
    def pair(a):return [str(a.lo),str(a.hi)]

ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--z',default='5.75');ap.add_argument('--tolerance',type=float,default=.005);ap.add_argument('--max-boxes',type=int,default=12000);args=ap.parse_args()
s=json.loads(Path(args.source).read_text());assert s['sigma']==1 and s['lambda']==1
assert s['contrast']==1,'This certificate deliberately excludes an unpaid residual integral.'
zi=F(args.z);z=I.exact(zi);index=s['collocation'].index(float(zi));plan=s['final_plans'][index]
assert 'rows' in plan,'Choose a product-plan angular point.'
coeff=[I.exact(v) for v in s['history'][-1]['coefficients']]
centers=list(range(-10,11));width=I.exact(2);sqrt3=I.exact(3).sqrt()

def g(x):
    x=I.exact(x);v=(1+x.square()).ln()
    for c,a in zip(centers,coeff):v+=a*(-((x-c)/2).square()/2).exp()
    return v
def gp(x):
    x=I.exact(x);v=2*x/(1+x.square())
    for c,a in zip(centers,coeff):v+=a*(-((x-c)/2).square()/2).exp()*(-(x-c)/4)
    return v
g0=g(z)

def hbound(l,r):
    # The second derivative of log(1+x^2) has extrema at 0,+-sqrt(3).
    ll=float(l);rr=float(r);cand=[I.exact(l),I.exact(r)]
    for q in [I.exact(0),sqrt3,-sqrt3]:
        if float(q.hi)>=ll and float(q.lo)<=rr:cand.append(q)
    vv=[2*(1-q.square())/(1+q.square()).square() for q in cand]
    low=min(q.lo for q in vv);high=max(q.hi for q in vv)
    # Gaussian second derivative extrema have standardized coordinates 0,+-sqrt(3).
    for c,a in zip(centers,coeff):
        pts=[I.exact(l),I.exact(r)]
        for q in [I.exact(c),c+2*sqrt3,c-2*sqrt3]:
            if float(q.hi)>=ll and float(q.lo)<=rr:pts.append(q)
        vv=[]
        for q in pts:
            u=(q-c)/2;vv.append(a*(u.square()-1)*(-u.square()/2).exp()/4)
        low=(low+min(v.lo for v in vv)).next_minus()
        high=(high+max(v.hi for v in vv)).next_plus()
    return I(low,high)

def mass(l,r):
    if r<0:return mass(-r,-l)
    assert l>0;return 1/l-1/r
def moments(l,r):
    if r<0:
        c,v=moments(-r,-l);return -c,v
    m=I.exact(mass(l,r));c=(I.exact(r)/I.exact(l)).ln()/m
    v=I.exact(r-l)/m-c.square()
    return c,I(max(D(0),v.lo),max(D(0),v.hi))

edges=list(map(lambda x:F(str(x)),s['edges']));cells=list(zip([-x for x in edges[:0:-1]],[-x for x in edges[-2::-1]]))+list(zip(edges[:-1],edges[1:]))
masses=[mass(l,r) for l,r in cells];rr=masses.copy();cc=masses.copy();flows=[]
# Round proposed positive flows down to 1e-12, cap by exact residual masses,
# then complete the exact rational marginal demands by a northwest fill.
scale=10**12
for i,j,q in sorted(zip(plan['rows'],plan['cols'],plan['mass']),key=lambda t:-t[2]):
    a=min(F(int(F(str(q))*scale),scale),rr[i],cc[j])
    if a>0:flows.append((i,j,a));rr[i]-=a;cc[j]-=a
i=j=0
while i<len(rr) and j<len(cc):
    if rr[i]==0:i+=1;continue
    if cc[j]==0:j+=1;continue
    a=min(rr[i],cc[j]);flows.append((i,j,a));rr[i]-=a;cc[j]-=a
assert not any(rr) and not any(cc)
checkr=[F(0)]*len(cells);checkc=checkr.copy()
for i,j,q in flows:checkr[i]+=q;checkc[j]+=q
assert checkr==masses and checkc==masses

def boxbound(box):
    la,ra,lb,rb,factor=box
    ca,va=moments(la,ra);cb,vb=moments(lb,rb);h=hbound(zi+la-rb,zi+ra-lb)
    central=g(z+ca-cb)-g0;var=va+vb
    lo=(central+I.exact(h.lo)*var/2).lo
    hi=(central+I.exact(h.hi)*var/2).hi
    result=I(lo,hi)*I.exact(factor*mass(la,ra)*mass(lb,rb))
    return result

heap=[];serial=0;started=time.monotonic()
for i,j,q in flows:
    if i==j:continue
    box=(*cells[i],*cells[j],q/(masses[i]*masses[j]));b=boxbound(box)
    heapq.heappush(heap,(-float(b.hi-b.lo),serial,box,b));serial+=1
def total():return sum((v[3] for v in heap),I.exact(0))
action=total();initial_boxes=len(heap)
while float(action.hi-action.lo)>args.tolerance and len(heap)<args.max_boxes:
    _,_,box,b=heapq.heappop(heap);la,ra,lb,rb,factor=box
    if ra-la>=rb-lb:
        mid=(la+ra)/2;children=[(la,mid,lb,rb,factor),(mid,ra,lb,rb,factor)]
    else:
        mid=(lb+rb)/2;children=[(la,ra,lb,mid,factor),(la,ra,mid,rb,factor)]
    for child in children:
        cb=boxbound(child);heapq.heappush(heap,(-float(cb.hi-cb.lo),serial,child,cb));serial+=1
    if serial%100==0:action=total()
action=total();transport=z-z.square()*gp(z)/2;full=action+transport
out={'status':'outward Decimal interval enclosure for one actual finite product channel plus transport; no global theorem','source':args.source,'z':args.z,'precision_decimal_digits':getcontext().prec,'exact_flow_constraints':True,'initial_boxes':initial_boxes,'final_boxes':len(heap),'action_interval':action.pair(),'transport_interval':transport.pair(),'generator_interval':full.pair(),'strictly_negative':full.hi<0,'elapsed_seconds':time.monotonic()-started,'flow_denominator_floor':scale,'flows':[{'i':i,'j':j,'numerator':str(q.numerator),'denominator':str(q.denominator)} for i,j,q in flows],'limitations':['sigma=1 and contrast=1 only','one angular point','linearized alpha=0 profile','finite-annulus exact product class','trusts Decimal arithmetic and elementary-function implementation; not formal verification']}
path=Path(args.source).with_name(Path(args.source).stem+'_certificate_z'+args.z.replace('.','p').replace('-','m')+'.json');path.write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='flows'}),flush=True)
