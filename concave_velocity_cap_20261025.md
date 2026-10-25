# A physical concave cap for the normalized lower envelope

Version CVC1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete auxiliary candidate, author-checked; whole review requested.**
The cap was proposed by `/root/backward_coupling`; this note checks its
construction, exact source loss, and the center-boundary conclusion.
It does not prove the full kinetic Holder estimate or resolve the
contact-face entropy defect in `normalized_log_contact_20261025.md`.

## CVC1 — Hypotheses and statement

Write sigma=2s in (0,2), and let O be a time-position region. Suppose
0<=u<=1 on O times R^d almost everywhere, u is classical on O times B_1,
and

    T u-L_Ku >=-H                                      (CVC1.1)

there almost everywhere. The kernel satisfies exactly the target
increment-even ellipticity assumptions on this equation region.
No regularity of K or its dependence on the base point is imposed.
The classical regularity used is local C1 in (t,x) and C2 in v, with
compact-continuous indicated derivatives. Exterior velocity values
need only be bounded and measurable.

Fix L>2 and epsilon>0. There is a function Ubar, classical on
O times R^d, such that

    epsilon <= Ubar <= L epsilon,
    Ubar=u+epsilon when |v|<=5/8 and u<=epsilon,
    Ubar=L epsilon when |v|>=3/4.                    (CVC1.2)

There is an increment-even elliptic auxiliary kernel Kbar, equal to K
at every original base with |v|<1, for which

    T Ubar-L_Kbar Ubar >=-H-C(d,sigma)Lambda L epsilon
                                                        (CVC1.3)

almost everywhere. The inequality holds pointwise on the region where
Ubar is locally the constant L epsilon. Constants do not depend on
derivatives of u, epsilon, or any modulus of K.

## CVC2 — An explicit smooth increasing concave cap

Choose a smooth nonincreasing function rho on R with

    0<=rho<=1, rho=1 on (-infinity,0], rho=0 on [1,infinity),
    rho(t)+rho(1-t)=1.

It can be obtained by integrating a nonnegative symmetric smooth
probability density supported in (0,1). In particular its integral
on [0,1] is 1/2. Define the smooth concave function chi_L by

    chi_L(a)=a                       for a<=2,
    chi_L(a)=2+integral_2^a
           rho((z-2)/(2L-4)) dz      for a>=2.

Then

    0<=chi_L'<=1, chi_L''<=0,
    chi_L(a)=L for a>=2L-2,
    chi_L(a)=a for a<=2.

The plateau value follows because the integral of the derivative on
[2,2L-2] is (2L-4)/2=L-2. Flatness of rho at its endpoints gives
smooth matching. Put chi_epsilon(a)=epsilon chi_L(a/epsilon).

Choose a fixed smooth cutoff theta(v), 0<=theta<=1, which is zero
on B_(5/8) and one outside B_(3/4), and put psi(v)=2L theta(v).
For |v|<1 define

    A(t,x,v)=u(t,x,v)+epsilon+epsilon psi(v),
    Ubar(t,x,v)=chi_epsilon(A(t,x,v)).              (CVC2.1)

Set Ubar=L epsilon outside B_(3/4). These definitions agree on their
overlap: there A>=epsilon(1+2L), which lies strictly inside the cap
plateau. Indeed they agree in an open annulus around |v|=3/4, so the
global definition is classical even though the original exterior
values need not be classical. The bounds and the exact identity at
central low points in CVC1.2 are immediate.

For the operator comparison one may also define A from the original
bounded measurable u on all velocities. Its capped value agrees
almost everywhere with Ubar, because A>=epsilon(1+2L) outside B_(3/4).
The possible exceptional exterior values have no effect on the
receiving-velocity integrals. This is not an assertion of pointwise
classical regularity for the original exterior u.

## CVC3 — Supersolution chain rule and the source loss

At a classical base point inside B_1, the tangent inequality for the
concave function chi_epsilon gives, for almost every receiving v',

    Ubar(v')-Ubar(v)
        <=chi_epsilon'(A(v))[A(v')-A(v)].

After integrating with the nonnegative kernel and passing to principal
values,

    L_K Ubar(v) <= chi_epsilon'(A(v)) L_K A(v).    (CVC3.1)

The principal values exist: near the base, the usual symmetric
second-difference bounds from classical C2 regularity apply; far from
the base all functions are bounded. No pair symmetry in (v,v') is
used. Since psi is independent of t,x,

    T A-L_K A = T u-L_K u-epsilon L_K psi.

Moreover increment evenness and the upper bound on K show

    |L_K psi(v)|
       <= (Lambda/2) integral_R^d
                   |delta_w^2 psi(v)| |w|^(-d-sigma) dw
       <= C(d,sigma)Lambda L.                    (CVC3.2)

Here the fixed cutoff has uniformly bounded Hessian and amplitude;
splitting at |w|=1 gives the displayed finite bound for every base
with |v|<1. From 0<=chi_epsilon'<=1, CVC1.1 and CVC3.1–2 imply
CVC1.3 inside B_1, with the same almost-everywhere scope as CVC1.1.

Extend the kernel at bases |v|>=1 by

    Kbar(t,x,v,v+w)=lambda |w|^(-d-sigma).

This preserves the full increment-even ellipticity bounds everywhere.
At any base where Ubar=L epsilon locally, its transport derivative
vanishes and it is a global maximum as a function of receiving
velocity. Therefore L_Kbar Ubar<=0 and

    T Ubar-L_Kbar Ubar >=0.                       (CVC3.3)

This also covers the bases where no original equation was assumed.
It proves the global auxiliary supersolution statement. The argument
requires no differentiability of K and no equation outside B_1.

## CVC4 — The logarithmic lower envelope has no center boundary flux

Fix 0<r<1/4 and define the normalized physical lower envelope for
EVERY center c in R^d by

    Fbar(t,x,c)=inf_(|v-c|<r)
               Ubar(t,x,v)/(1-|v-c|^2/r^2),
    q(t,x,c)=log(Fbar(t,x,c)/epsilon).             (CVC4.1)

The minimizers are interior because Ubar>=epsilon. Exactly as in NLE,

    epsilon<=Fbar<=L epsilon,    0<=q<=log L,
    phi_*>=1/L.

If |c|>=3/4+r, every velocity in the center window has Ubar=L epsilon.
The denominator is at most one, with equality at v=c. Hence

    Fbar(t,x,c)=L epsilon, q(t,x,c)=log L
                    for |c|>=3/4+r.              (CVC4.2)

In particular the center derivatives and the t,x derivatives of q
vanish on this open exterior center region. On a smooth contact
region in d=1, the exact NLC3 center flux is

    a_r(q_c) q_t
       +[c a_r(q_c)-a_r(q_c)^2/2]q_x.

It vanishes identically at both endpoints of any center interval
[-R,R] with R>3/4+r. Thus integration of the smooth NLC3 identity on
that fixed interval has no center-boundary contribution. If desired,
subtract the constant log L from the time density and its c-multiple
from the spatial flux; this changes no t,x divergence and makes those
renormalized quantities compactly supported in c.

The proof of NLE/NLC can be applied directly to the positive function
Ubar, using its lower and upper bounds epsilon and L epsilon and its
supersolution source

    H_cap=H+C(d,sigma)Lambda L epsilon.

In particular its logarithmic source loss is

    H_cap/epsilon <= H/epsilon+C(d,sigma)Lambda L. (CVC4.3)

It remains uniformly bounded as epsilon tends to zero with H/epsilon
bounded, for fixed L. This additional term is not zero and must be
retained in any subsequent comparison. No nonsmooth truncation of the
logarithmic envelope is needed: the cap is performed on the physical
supersolution before taking its envelope.

## CVC5 — Scope retained for a later entropy argument

The cap resolves a particular boundary defect. It does not prove the
coarea entropy identity across changes of minimizing contacts, nor
does it give a positive lower bound for the contact Jacobian. Those
obligations in NLC remain. The original high values of u are also
capped at a fixed multiple of epsilon; a subsequent use of the
physical receiver term must use Ubar, not silently replace it by u.

The source cost in CVC3.2 is of order L epsilon at a fixed physical
velocity radius. In the central small-center windows, the receiver
coefficient has size lambda r^(-sigma). This scaling distinction may
be useful, but no absorption of the cap error is asserted here.
