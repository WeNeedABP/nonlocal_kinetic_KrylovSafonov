# AFG35 — Averaged Fenchel gaps control contact gradients without a Hessian bound

20 November 2026. Author: `/root/envelope`.
**Written convex estimate and conditional contact regularization;
independent review requested.** The target remains open.

Prior exact sources checked: SLR
`0bddb9445689d0e905ad653a3fd5798300a6ca6a` and LJB
`68b5987ca80d97481fdbbdb2e6ebe62a4d53c182`.
Their pointwise squared-gradient estimates require an upper Hessian bound
on the relevant convex function (or the stated smooth original obstacle).
The estimate here replaces that hypothesis by integration over ordinary
normal Lebesgue measure. It proves an L1 gradient estimate with a square-root
loss, which is sharp. A carrier/density requirement remains explicit.

## 1. An elementary quantitative Fenchel lemma

Let g be convex and L-Lipschitz on an open set containing the closed ball
B_(2r) in R^m. Its values outside this set may be defined by any proper
lower-semicontinuous convex extension; alternatively, define the restricted
conjugate over B_(2r). For a measurable vector field a(p), p in B_r, suppose

    E(p)>=g(p)+g^*(a(p))-p dot a(p)>=0.                    (F1)

The conjugate convention must use at least every point p+-h e_j tested
below. No differentiability or convexity of a is assumed. Then

    integral_(B_r) |a(p)-grad g(p)|dp
       <=C_m[ sqrt(L r^(m-1) integral_(B_r) E)
                              +r^(-1)integral_(B_r) E ]. (F2)

The gradient is defined at its ordinary a.e. convex differentiability
points. The conclusion is meaningful whenever the right side is finite.

For a direct proof, fix 0<h<=r/2 and a coordinate direction e. Fenchel's
inequality applied to p+-he gives

    +-h e dot(a-grad g)
       <=E(p)+g(p+-he)-g(p)-grad g(p) dot(+-he).

The two remainders are nonnegative by convexity. Consequently

    h |e dot(a-grad g)|
       <=E(p)+R_(+,h)(p)+R_(-,h)(p).                     (F3)

First suppose g is smooth. Integrating its Taylor remainder along the
segments, and then over B_r, gives

    integral_(B_r) [R_(+,h)+R_(-,h)]dp
              <=h^2 integral_(B_(3r/2)) partial_ee g dp. (F4)

For a convex Lipschitz g the same statement follows by local convolution
and weak convergence of its nonnegative Hessian measures. The total trace
mass on B_(3r/2) is bounded by C_m L r^(m-1): choose a smooth cutoff equal to
one there, supported in B_(2r), and use

    integral cutoff Delta g
                  =-integral grad g dot grad cutoff
                  <=C_m L r^(m-1).

This argument also constructs the relevant Hessian measure from smooth
convex approximants and does not assume a pointwise second derivative bound.

Summing F3 over coordinates and using F4 gives the more useful parameter
version

    integral_(B_r)|a-grad g|
       <=C_m[h^(-1) integral_(B_r)E+L r^(m-1)h].          (F5)

Optimize at h comparable to
sqrt(integral E/(L r^(m-1))) when that is at most r/2; otherwise use h=r/2.
If L=0, use h=r/2 directly. This proves F2.

Only a bounded normal neighborhood is used. In particular no whole-space
normal boundary flux is being suppressed.

## 2. The square-root loss is real

In one dimension let

    g(p)=|p|,       f_delta(p)=|p-delta|,
    a(p)=f_delta'(p),       0<delta<1/2,

and work on (-1,1). For a=+-1, g^*(a)=0. Hence the Fenchel gap is

    E(p)=2p on 0<p<delta,       E=0 elsewhere.

Therefore

    integral E=delta^2,
    integral |a-g'|=2delta.                               (F6)

Thus a universal estimate linear in integral E cannot replace F2 under
only a slope bound. This is a convex diagnostic, not a PDE counterexample.
It explains why one cannot silently upgrade F2 to the pointwise
co-coercivity estimate used under SLR's additional bounded-Hessian premise.

## 3. Direct application to genuine spatial Legendre receivers

Let Omega be a bounded spatial domain contained in B_R. For a continuous
field u(t,x,v) on its closure define

    F(t,p,v)=sup_(x in closure Omega)[u(t,x,v)-p dot x].    (F7)

For each (t,v), F is convex and R-Lipschitz in p. At p-differentiability
points its unique spatial maximizing point is

    x(t,p,v)=-grad_p F(t,p,v).                            (F8)

At a genuine sender contact x=x(t,p,v), the ORIGINAL receiving loss is

    W(t,p,v;w)
       =F(t,p,v+w)-u(t,x,v+w)+p dot x>=0.                 (F9)

Take g(p)=F(t,p,v+w) and a(p)=grad_p F(t,p,v)=-x(t,p,v).
By the definition of g,

    g^*(a)<=-u(t,x,v+w).

Indeed g(q)>=u(t,x,v+w)-q dot x for every q, so
q dot(-x)-g(q)<=-u(t,x,v+w); take its supremum. Thus

    g(p)+g^*(a)-p dot a<=W(t,p,v;w).                      (F10)

The same conclusion holds with a restricted conjugate, since the upper
bound remains true. F2 therefore proves

    integral_(B_r normal)
         |x(t,p,v+w)-x(t,p,v)|dp
      <=C[ sqrt(R r^(d-1) integral_(B_r)W(t,p,v;w)dp)
                              +r^(-1) integral_(B_r)W dp]. (F11)

This estimate allows nonsmooth dual potentials and jumping contact
gradients. It does not require a chosen receiving contact normal q,
invertibility of the normal map, or a bound on F_pp.

The actual receiver u in F9 is unchanged. Replacing it by a concave majorant
would reduce W, but the inequality is already proved with the original
receiver loss. This is the precise relation to SLR's retained loss.

## 4. A conditional fractional velocity estimate

Fix compact time and velocity regions I,V0, with V0+B_(w0) contained in
a larger velocity region V1. Suppose the following particular positive
carrier budget has actually been proved:

    mathcal E =
      integral_I integral_(V0) integral_(B_r normal)
          integral_(|w|<w0) W(t,p,v;w)
                    |w|^(-d-sigma)dw dp dv dt < infinity. (F12)

It is ordinary Lebesgue measure in the PHYSICAL source velocity v and
in the spatial normal p. A source-dependent even row with lower bound
lambda pays F12 if its corresponding budget is available on this same
carrier. F12 is not granted by a budget on some different contact law.

Integrate F5 over I and V0, applying the same receiver-potential estimate
at each (t,v,w), then optimize its normal step. With
E(w)=integral_(I x V0 x B_r)W, this gives

    A(w):=integral_(I x V0 x B_r)
                       |x(t,p,v+w)-x(t,p,v)|
                   <=C [sqrt(E(w))+E(w)].                 (F13)

The constants retain the fixed domain sizes and R. For every 0<s<sigma/2,
Cauchy--Schwarz yields

    integral_(|w|<w0) A(w)|w|^(-d-s)dw
                      <=C_s[mathcal E^(1/2)+mathcal E].   (F14)

Indeed write the square-root part as the product of
sqrt(E(w)|w|^(-d-sigma)) and
|w|^((-d-2s+sigma)/2); the second factor is square integrable exactly when
2s<sigma. The E(w) term is controlled since s<sigma.

Thus a paid F12 gives local W^(s,1) velocity regularity, averaged in time
and normals, of the actual spatial contact map. Convexity also gives its
usual BV bound in the normal variable. This is a valid compactness mechanism
under the stated carrier budget.

The current DKN/SRD budgets integrate full PHASE normals (p_x,p_v), whose
gradient selects a physical velocity. They are not automatically F12:
changing p_v to physical v needs the appropriate Jacobian or a separate
density/occupation estimate. No such change of carrier is asserted here.

## 5. Finite Bregman budget still permits a contact shock

There is a sharp obstruction to inferring continuity merely from F12.
Take d=1 and

    F(p,v)=|p-v|.

It is convex in p with slopes in {-1,1}. On compact p,v regions its contact
map is

    x(p,v)=-sign(p-v).

For a velocity increment w, the Fenchel receiver gap between the sender
slope and the receiving convex potential is supported on the interval
between v and v+w. For w>0 it equals 2(v+w-p) on v<p<v+w; the case w<0 is
the reflected interval. Hence its integral over p is exactly w^2 whenever
that interval stays inside the normal patch, and at most w^2 after a
restriction. Consequently

    integral_(|w|<w0) integral_p W(p,v;w)
                          |w|^(-1-sigma)dpdw < infinity

for EVERY sigma<2. But x jumps in v across p=v.

This example can be realized as the spatial Legendre transform of the
two-point obstacle u(x,v)=xv on x in {-1,1}, or as its linear extension
over [-1,1]. Its receiver loss F9 is exactly the Fenchel gap above at the
genuine endpoint contacts. It is a contact-geometry example. It does not
satisfy the complete native source/anchor hypotheses and is not a target
counterexample.

The example shows that the finite receiving loss and convex normal slope
bound alone do not regularize away all contact shocks, even after normal
averaging. The original kinetic source identity must contribute a further
estimate. A successful use of F11–F14 must retain that source information
and the correct physical-velocity carrier.
