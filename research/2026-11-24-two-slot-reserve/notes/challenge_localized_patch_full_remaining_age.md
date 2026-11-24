# The localized reference patch can persist through the full remaining observer age

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **RPF38**, version 1.
Status: written corollary of the reference-law construction; audit pending.

Use the exact RPH38 source
notes/challenge_localized_patch_reference_history.md,
blob 6cf874c54ccfe8565e95d61bbfd8880388170d3f.
The present extension preserves that source unchanged.

## 1. Why a separate interval matters

RPH places compact terminal data at the end of a fixed normalized
lookback interval. One could object that the actual Gaussian observer
still has a future endpoint T, so its native fields must remain
defined until T. This corollary moves the compact terminal data to
that actual observer endpoint.

It still does not construct the original fixed macroscopic native
stage or prove the optimized-current asymptotics. The improvement
is a genuine full-remaining-age extension of the reference history.

## 2. General one-large-jump hitting bound

Use the same exact normalized kinetic direction

    l(u)=(1-(m+2)u/2, sqrt(m(m+2))u/2),

now on a fixed interval u in [-theta,1], with u=1 corresponding
to the actual observer endpoint T. Its norm is bounded above
and below, and det(l,l') is the same nonzero constant as before.

The endpoint Lévy measure still has the explicit density

    n(z)=C |h(z)|^(-2-sigma)1_{u(z) in[-theta,1]}.

Its truncation to |z|>a is bounded for every fixed a>0.
The one-jump cone now contains directions that were excluded in
RPH; therefore the off-cone epsilon^2 bound need not hold.

For a target ball B_rho(z) whose center stays a fixed distance
from zero, the same Poisson decomposition proves instead

    P(X_epsilon in B_rho(z))
                       <=C_N epsilon rho^2+C_N epsilon^N.      (1)

Indeed the compound Poisson component with AT LEAST ONE jump above
a has a density bounded by C_a epsilon, and convolution with the
independent small-jump law preserves this bound. The component
with no such jump requires a fixed displacement by the small
martingale. The Chernoff estimate from RPH makes its probability
O(epsilon^N), after choosing the fixed cutoff a sufficiently small.
No unproved pointwise bound for the full small-jump density is used.

The rare exit estimate remains
P(|X_epsilon|>=rho)<=C epsilon rho^(-sigma).

## 3. Compact classical fields until the actual terminal

Put RPH's smooth compact terminal function F at u=1 and define

    U(u,z)=E[F(z+X_(u,1))], -theta<=u<=1.

Use the same two compact active fields

    v_0=[(U-delta)_+/(1-delta)]^alpha,
    v_1=[(-U-delta)_+/(1-delta)]^alpha.

They remain classical, disjoint, bounded by one and globally
source-feasible with A_(q_0)v_i>=0 throughout the full interval.
They are compact because U tends uniformly to zero at phase
infinity on this closed interval. The law is the same constant
even reference row, with all physical tails retained.

Start the two balanced original cohorts at u=-theta in the same
rare/common/spectator positions. Formula (1), the rare exit bound,
and the actual outer/spectator tails give

    D_in<=C_N[w epsilon rho^(-sigma)
                      +epsilon rho^2+epsilon^N]+small tails.    (2)

As in RPH, this initial budget controls the reference fidelity
throughout the full interval and bounds the integrated actual
native energy by 2D_in. Source forcing is zero.

## 4. The optimized scale remains cheaper than 1/k

For the enhanced observer eta=pk, the exact normalized activity
is epsilon=C k^(-beta). Choose

    w=1/k, rho=k^(-1/(sigma+2)).

The two principal terms in (2) then have the same order:

    D_in=O(k^(-e_sigma))+smaller tails,
    e_sigma=beta+2/(sigma+2)
                     =1+sigma^2/[2(sigma+2)]>1.     (3)

Choose N and the true cutoff distances after the fixed exponents
so all remaining errors are smaller. For every

    1<h<e_sigma, H=k^h,

the complete reference history has D_in=O(1/H), zero scalar
forcing, and k times its full native energy tending to zero.
The patch radius is larger than the normalized native jump scale
k^(-1/2), since 1/(sigma+2)<1/2.

This conclusion holds at every fixed stable order 0<sigma<2.
It removes the need for the one-jump cone exclusion when testing
fidelity costs alone. RPH's off-cone formula remains a sharper
bound on its original shorter interval.

## 5. The exact remaining history interface

The constructed cohorts are born at a time whose lookback to T
is a fixed multiple of tau_0. Their normalized observer geometry
can therefore depend on k. This does not establish the original
required birth at a fixed coarse macroscopic stage.

In addition, the reference row is not asserted to be the declared
raw optimizer, and the nonlinear source/receiving current on its
continuous evolved prior has not been identified with the atomic
ZBS formulas. These obligations remain explicit even though the
native fields and reference law are now defined until the actual
observer terminal.

For the natural observer eta=p, epsilon is fixed structurally.
The rare escape contribution at a shrinking patch is not o(w).
Thus this full-age corollary does not bypass RSE's natural-observer
fidelity obstruction.

