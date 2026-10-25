# Direct repair of the expanding kinetic barrier parameters

Date: 2026-10-25. Author: `/root`. Complete auxiliary derivation; separate
review requested. This note repairs a parameter mismatch in the Section 7
construction used by the balanced-class candidate. It proves no full-class
measure-to-pointwise estimate by itself.

## Source check and the problematic parameter

Primary source: Imbert--Silvestre, arXiv:1608.07571v3, 21 February 2019,
https://arxiv.org/pdf/1608.07571, printed pages 37--39. Root read the complete
relevant text and rendered page 37 to check that this was not an OCR error.
With sigma=2s, the printed Lemma 7.8 sets A=5+1/sigma, but its spatial term is

    T2=psi(v-Ax) grad psi(x).[-(1+1/sigma)x+t0 v].

The sign estimate in the proof omits t0. The final Lemma 7.1 construction
then chooses t0 small. These displayed choices do not give the claimed
boundary sign: take v=Ax, |x| tending to 1 from below, and
t0 A<1+1/sigma. T2 is positive of order 1-|x|, whereas the other term is
of order (1-|x|)^2. A bounded amplitude exponent cannot absorb this near
the spatial support boundary. The following repair makes A depend on t0.
This is a local check of the displayed construction, not a claim that the
source's theorem is false.

## Corrected boundary differential inequality

Put a=1+1/sigma, b=1/sigma, choose 0<t0<=1, and set

    A=(a+4)/t0,       Phi2(x,v)=psi(x)psi(v-Ax).

Choose a radial nonincreasing C^(1,1) cutoff psi, positive in B1, equal to
1 on B_(1/2), zero outside B1, and exactly a positive multiple of
(1-|x|)^2 near its boundary. It is smooth strictly inside B1. For the
increment-even stable kernel class, the lower extremal operator satisfies

    M^- psi >=theta>0 where 0<psi<delta0,
    |M^- psi|<=C,

with structural constants. Indeed at a boundary point psi=0, the stable
lower bound gives a fixed positive contribution from B_(1/2). The outgoing
second-difference estimate and a small/large-increment split give continuity
of M^- psi there, uniformly over the class. This works for every 0<sigma<2.

Write y=v-Ax and consider

    D Phi2=-a x.grad_x Phi2-b v.grad_v Phi2
                               +t0 v.grad_x Phi2-t0 M^-_v Phi2.

Since psi(x)>=0, this is the sum

    T1=psi(x){grad psi(y).[A a x-(t0 A+b)v]-t0 M^- psi(y)},
    T2=psi(y) grad psi(x).[4x+t0 y].

On the support, |x|,|y|<=1 and |v|<=A+1. If psi(y) is sufficiently small,
grad psi(y) is sufficiently small that

    T1<=-t0 theta psi(x)/2.

This threshold may depend on t0; that dependence is permitted and retained.
In fact T2<=0 everywhere: where grad psi(x) is nonzero, |x|>=1/2 and
its radial direction is negative, while `4|x|-t0>=1`. This simplification
was independently observed by `/root/radial_physical_entropy` and checked
by root. In the remaining region where psi(y) is bounded below, the
bracket in T1 is bounded above by a finite C(t0). Thus a finite
p=p(d,sigma,lambda,Lambda,t0), larger than C(t0) divided by that lower
bound for psi(y), gives

    -p Phi2+D Phi2<=0 everywhere.

No uniform-in-t0 bound for p is claimed or needed.

## Evolution and kinetic rescaling

Define

    Phi3(t,x,v)=(t0/(t+t0))^p Phi2(X,V),
    X=(t0/(t+t0))^a x,        V=(t0/(t+t0))^b v.

Homogeneity of the extremal kernel class gives exactly

    (T-M^-)Phi3=(t0/(t+t0))^p/(t+t0)
                                      [-p Phi2+D Phi2](X,V)<=0.

This proves the outgoing barrier inequality at every base point for every
increment-even stable kernel, including arbitrary dependence on (t,x,v).
At the support boundary it follows by the C^(1,1) interpretation or weak
convex approximation; no transpose property is used.

Fix 0<r<=1 and choose

    rho=r/[2(A+1)],       eta=rho^sigma t0,
    Phi(t,x,v)=Phi3(rho^(-sigma)t,rho^(-1-sigma)x,rho^(-1)v).

Initially Phi is supported in B_r x B_r, because
rho^(1+sigma)<=r and rho(A+1)<=r. Its transformed coordinates at time t
simplify to

    X=[t0/(t+eta)]^a x,       V=[t0/(t+eta)]^b v,
    Phi=(eta/(t+eta))^p psi(X)psi(V-A X).

For any specified 0<tau<=T and R>=1, choose t0 small enough that

    (t0/tau)^b R<=1/4,
    (a+4)t0^(a-1) tau^(-a) R^(1+sigma)<=1/4.

These conditions are possible since a-1=b>0. For tau<=t<=T,
|x|<=R^(1+sigma), |v|<=R they give |V|<=1/4 and |AX|<=1/4. Also
|X|<=1/(4A)<=1/2. Both cutoff factors equal 1, so

    Phi(t,x,v)>=(eta/(T+eta))^p>0.

For t<=T its support lies in the fixed bounded box determined by

    |x|<[(T+eta)/t0]^a,
    |v|<(A+1)[(T+eta)/t0]^b.

All parameters are finite and depend only on the specified geometry and
d,sigma,lambda,Lambda. The support bound depends on geometry,d,sigma;
only the amplitude exponent and lower value need ellipticity constants.
This supplies exactly the expanding-support, later-positive barrier needed
by the propagation step, with the formerly missing t0 dependence explicit.

## Remaining interface

Comparison with a supersolution still needs a suitable classical maximum
principle or energy framework; the balanced-class proof supplies that
separately. The barrier itself is available for the entire increment-even
target class. A full-class first De Giorgi or other quantitative
measure-to-pointwise lemma is not established here.
