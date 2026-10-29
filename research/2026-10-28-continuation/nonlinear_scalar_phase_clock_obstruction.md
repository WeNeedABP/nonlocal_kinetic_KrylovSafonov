# Which nonlinear scalar phases preserve a velocity-only clock?

Date: 2026-10-28. Author: `/root/coupling`.
Status: elementary local rigidity statement and exact obstruction to
one proposed extension; not an obstruction to the original Holder
theorem. A structured quadratic phase is treated separately.

## NSP1. The actual time-change coefficient

For a kinetic law X'=V with coefficient kappa(phi(t,X),V,w), let phi
be C2 and use Y=phi(t,X) as a clock on a region where

    a(t,x,v)=phi_t(t,x)+grad_x phi(t,x) dot v>0.

The unchanged velocity has clock-time jump kernel

    kappa(Y,v,w)/a(t,x,v).                              (NSP1.1)

Time change itself introduces no velocity drift. Unless a depends only
on (Y,v), the denominator retains the transverse spacetime coordinates
as hidden state. The common velocity continuation used by NDF/VCF then
does not follow. This issue already precedes any coordinate-induced drift.

For example phi(t,x)=x+t^2 in dimension one gives denominator 2t+v.
At the same (Y,v), different t on the level curve have different rates.
Even a smooth phase does not make this a velocity-only Markov family.
This is an obstruction to this clock reduction, not a counterexample:
if kappa is constant in Y, the original law is already in XIH.

## NSP2. Local rigidity of exact phase-only clock closure

Suppose on an open spacetime region grad_(t,x) phi is nonzero and, for
every v in an open velocity set,

    phi_t+grad_x phi dot v=A(phi,v).                    (NSP2.1)

Then locally phi is a smooth reparametrization of a single affine form:

    phi(t,x)=psi(a0 t+b0 dot x+c0).                     (NSP2.2)

Proof. Evaluate the affine function of v in (NSP2.1) at d+1 affinely
independent velocities in that open set. Its coefficients are functions
of phi alone. Writing spacetime coordinates as z_0,...,z_d gives
partial_i phi=A_i(phi). These one-variable A_i are C1 locally: choose
a smooth local section of phi through a noncritical point and restrict
partial_i phi to that section. Choose k with A_k nonzero on the local
range. Equality of mixed partials gives

    A_i'(y)A_k(y)=A_k'(y)A_i(y),

so A_i/A_k is constant. If H'=1/A_k, then all partial derivatives of
H(phi(z)) are constant. Hence H(phi) is affine, and the inverse function
theorem gives (NSP2.2).

Conversely every such locally monotone reparametrization admits the
original affine form as clock. More generally any measurable composition
kappa(psi(a0 t+b0 dot x),v,w) is already in ASC, whether or not psi is
globally invertible. Thus exact phase-only closure with unchanged
velocity gives no genuinely curved new class for arbitrary kappa.

## NSP3. Why changing velocity does not automatically repair it

In one dimension the natural geometric velocity is
W=phi_t+phi_x V. Since X is continuous and W is affine in V, its exact
continuous drift in physical time is

    B=phi_tt+2V phi_tx+V^2 phi_xx,

and a velocity jump w gives Delta W=phi_x w. There is no additional
quadratic jump correction in this affine-in-V change. Both the
transformed jump kernel and B usually depend on the transverse
spacetime coordinate, even after (Y,W) is specified.

For phi=x+g(t), for example, the clock-time coefficients are

    drift g''(t)/W,
    jump kernel kappa(Y,W-g'(t),w)/W.

The arbitrary original velocity dependence retains the unobserved t.
An invertible velocity change cannot remove this for every measurable
kappa unless its inverse V is already a function of (Y,W): arbitrary
measurable tests of V would otherwise distinguish two states with the
same (Y,W). Such a phase-dependent velocity change leaves the denominator
obstruction of NSP2 in place.

There are useful structured exceptions. If kappa is independent of the
accelerated velocity and g'' is constant, then the displayed coefficients
DO close in (Y,W). The remaining drift is bounded on a positive W slab.
This yields the separate quadratic-phase candidate for sigma>=1.

## NSP4. Small curvature does not justify freezing a rough coefficient

Let epsilon_n decrease to zero and put

    phi_n(t,x)=x+epsilon_n t^2,
    a_n(y)=1+eta sign(sin(y/epsilon_n)),     0<eta<1,
    kappa_n(y,w)=a_n(y)|w|^(-1-sigma).

The phases converge to x in C2 on every compact set and the kernels
have fixed even stable bounds. Nevertheless

    a_n(phi_n(t,x))=1+eta sign(sin(x/epsilon_n+t^2))

does not approach a_n(x) in local L1. For t in [1,sqrt(2)], the phase
shift t^2 lies in [1,2] inside (0,pi). Averaging over many periods in
x in [0,1], the fraction of sign disagreement tends to t^2/pi, so the
mean absolute difference tends to 2eta t^2/pi, uniformly away from
period-end errors of order epsilon_n. Its spacetime integral has a
strictly positive lower limit. The same holds after integrating the
kernel difference over any fixed finite jump annulus.

Thus replacing a curved argument by its affine tangent cannot be paid
by a coefficient-norm error when kappa is merely measurable. Exact
straightening retains the denominator in NSP1; proving stability under
that remaining small multiplicative clock error is a distinct task.
Neither calculation disproves regularity for a curved phase.
