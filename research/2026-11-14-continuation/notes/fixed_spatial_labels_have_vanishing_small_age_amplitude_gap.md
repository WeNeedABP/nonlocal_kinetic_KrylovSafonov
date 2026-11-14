# Fixed spatial labels have vanishing small-age amplitude gap

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **SPL**, version 1.
Status: complete general-prior scope theorem; independent audit requested.

The fixed graph obstruction concerns an auxiliary coefficient label that
depends on velocity. For a label measurable in the spatial coordinate
alone, a much simpler positive conclusion holds for EVERY fixed phase
prior. There is no quantitative native rate without further information.

## 1. General phase prior, full velocity tails, and L2 labels

Let mu be any probability on R_x^d times R_v^d, with no moment, density,
product, or self-similarity assumption. Fix 0<sigma<2 and kappa>0.
For an independent full stable noise S_a define

    Y_(h,kappa)=X+hV+S_(kappa h^(sigma+1)).

For any label c in L2(mu), let

    V_c(h,kappa)=E[ E(c|Y_(h,kappa))^2 ].              (SPL1)

This equals the usual quadratic density perspective, since stable
convolution gives a strictly positive output density. If c=phi(X) is
measurable in X alone, then

    V_c(h,kappa) -> ||c||2 squared  as h decreases to zero. (SPL2)

Indeed hV tends to zero in probability for EVERY probability law of V:
P(h|V|>epsilon)=P(|V|>epsilon/h) tends to zero by tightness. The stable
noise tends to zero in probability by its exact scaling. Thus Y_h-X
tends to zero in probability, without discarding a velocity tail or
assuming its first moment finite.

Given eta>0, choose a bounded uniformly continuous function g on R^d
with ||phi(X)-g(X)||2<eta. Such functions are dense in L2 of every
finite Borel spatial marginal. The least-squares projection property
and the L2 triangle inequality give

    ||c-E(c|Y_h)||2
       <=||c-g(Y_h)||2
       <=eta+||g(X)-g(Y_h)||2.

The last term tends to zero because g is bounded and uniformly
continuous and Y_h-X tends to zero in probability. Letting eta tend
to zero proves SPL2 through the exact conditional-variance identity.

For fixed 0<kappa_0<kappa_1, stable data processing gives

    Delta_c(h)=V_c(h,kappa_0)-V_c(h,kappa_1)>=0.

Both terms have the same limit in SPL2, so Delta_c(h) tends to zero.
For every fixed H>0, logarithmic Cesaro averaging therefore yields

    [1/log(H/h_f)] int_(h_f)^H Delta_c(h)dh/h ->0.     (SPL3)

This is pointwise in the fixed prior and fixed spatial label. It does
not assert a finite infinite-prefix integral or a structural convergence
rate for a varying native family.

## 2. A precise approximation inequality

For ANY label c in L2(mu) and any bounded uniformly continuous spatial
function g, the coarser observation's least-squares error gives

    Delta_c(h)
       <=E|c-g(Y_(h,kappa_1))|^2
       <=2E|c-g(X)|^2
                     +2E|g(X)-g(Y_(h,kappa_1))|^2.  (SPL4)

Thus a spatial approximation error is multiplied by the actual
logarithmic prefix length, while the second term retains the true
displacement modulus. It cannot be replaced by a structural constant
for an arbitrary sequence of rapidly varying spatial decoders.

A sharper qualitative residual statement follows by approximating
m(X)=E(c|X):

    limsup_(h downarrow0) Delta_c(h)
                             <=E Var(c|X).           (SPL5)

To see this, the best predictor from Y_h has error at most the error
of g(Y_h), and the latter tends to E|c-g(X)|^2 for bounded uniformly
continuous g (use Cauchy--Schwarz for the cross term with c). Let g
approach m in L2. Since Delta_c is at most this prediction error,
SPL5 follows. The same right side bounds the limsup of the normalized
logarithmic integral. SPL2 is the zero-residual case.

For a bounded eta-Holder spatial label, one may obtain a quantitative
finite integral if a positive velocity moment is supplied: take
0<p<min(2eta,sigma), use the bounded Holder modulus and the full stable
p moment, and obtain Delta_c(h)<=C[h^p E|V|^p+h^((1+1/sigma)p)] on
bounded age intervals. Integrating dh/h gives the explicit factor 1/p.
The label modulus and moment dependence remain part of this bound.
No such uniform modulus is inferred for a native approximating family.

## 3. The coefficient label is not automatically the native bit

CGL's two graph colors have the SAME uniform X marginal, and its
displayed smooth velocity label c is a fair independent bit conditional
on X. Consequently

    E(c|X)=1/2,       E Var(c|X)=1/4.

If this particular label were required to be a native immutable bit I,
every spatial decoder theta(X) in [0,1] would have

    E|I-theta(X)|=1/2,
    E|I-theta(X)|^2>=1/4.                            (SPL6)

It therefore has no vanishing spatial-fidelity budget with that choice
of bit. This does NOT exclude CGL as a countertest for an auxiliary
coefficient potential. In BSD the coefficient label may instead be
q(t,x,v,w), and a different native bit may be present. Identifying
those two labels would add an unsupported hypothesis.

There is also a simple finite-annulus energy check when the graph
color IS the intended bit. Suppose 0<=H(x,v)<=1, the two graph
velocities stay in a fixed compact interval, and let

    e=E|H(X,V)-I|.

Choose one fixed compact receiving-velocity interval separated from
both graph ranges. A full stable-comparable natural jump row has a
uniformly positive lower rate on that finite interval (the ground
ratio is bounded above and below there). The common receiver then
gives, at each x,

    Gamma_Q H(x,V_0(x))+Gamma_Q H(x,V_1(x))
                           >=c|H(x,V_1(x))-H(x,V_0(x))|^2.

Integrating and applying Jensen proves

    E Gamma_Q H(X,V)>=c(1-2e)^2,      0<=e<=1/2.      (SPL7)

Only a positive finite annulus is used for this lower bound; no tail
of the actual row is removed. Thus near-bit values on these two
overlapping spatial colors cannot simultaneously have vanishing full
native square work. Again this observation applies only when their
graph color is the SAME immutable native bit, not to an unrelated
bounded coefficient label.

## 4. Scope and provenance

SPL2--5 hold for general fixed priors and all full velocity tails.
They do not solve the nonuniform native spatial-tag passage, supply a
receiving transport trace, or remove the original signed covariance
and reaction obligations. CGL remains a valid coefficient-potential
countercalibration at its explicitly stated scope.

Exact related source: CGL
`f5d27575512523cac3abdef2197696128e1e7d06`.
This author proposed the spatial-label limit after the graph construction;
root requested the full-tail L2 proof and the explicit distinction between
the auxiliary coefficient label and the native immutable bit.
