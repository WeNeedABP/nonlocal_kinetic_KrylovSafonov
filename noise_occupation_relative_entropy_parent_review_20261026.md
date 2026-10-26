# Complete parent review of the all-clock relative-entropy bridge

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Source read completely: `noise_occupation_relative_entropy_bridge_20261026.md`,
frozen `782e51dba195d6c51f2967ebd54f087d2804187f`.

**Verdict: NO_GAP_FOUND in NRE1--NRE5 within the stated actual one-coordinate
graph lift, predictable pre-exit convention, and bounded prevelocity scope.**
The reviewer participated in GCL/NIO/NGE and discussed the entropy route;
this is a complete parent checking pass with that provenance disclosed.

The marked compensator gives `projection N_Q=J_Q mu` exactly, because
physical time and position remain fixed during a graph-noise interval
and the q mark has deterministic intensity independent of the prestate.
Including the complete interval attached to an exit-triggering event
is the correct predictable pre-exit convention.

For a fixed prestate and q, the interpolated map is increasing and
bi-Lipschitz with derivative in [ell,L]. Its pushforward of N(0,s)
therefore has differential entropy
`(1/2)log(2pi e s)+Elog H'`. Oddness gives zero mean before adding
the source velocity, and the second moment is at most R_0^2+L^2s.
This proves NRE2.1 with a fixed standard-Gaussian reference on the whole
velocity line. All logarithmic Jacobian terms are bounded.

Under normalized clock occupation `nu(dq) ds/J_Q`, direct integration
gives

    E s=Q(1-alpha)/(2(2-alpha)),
    E log s=log Q-1/(1-alpha)-1.

These values yield exactly C_Q in NRE2.4, including cancellation of
the two constant 1/2 terms. The weighted logarithmic singularity is
integrable since alpha<1. Conditional on physical (r,x), the same clock
weight is used, and the remaining mixture is only over admitted
prestated histories. Convexity of relative entropy thus proves the
uniform conditional-velocity KL bound without requiring a pointwise
density bound.

The entropy chain rule is correct for finite subprobability measures.
On a finite physical reference region its negative part is integrable.
If the physical marginal is singular, so is the joint measure relative
to the product reference; if its entropy is infinite, adding the finite
conditional-KL contribution leaves it infinite. Thus NRE3.1 is an
extended-valued equality, not subtraction of two infinities. NRE3.2
follows in every case.

For NRE5, `A_s=E[T'(B_q)|F_s]` is a bounded positive martingale and
`dM_s=A_s dB_s`. Change of variables against N(0,L^2s) gives

    D_s=log L-Elog A_s+E M_s^2/(2L^2s)-1/2.

Ito's formula for log A gives the first nonnegative production term.
Since `E M_s^2=integral_0^s E A_u^2 du` and martingale second moments
are nondecreasing, differentiation gives the second nonnegative term
displayed in NRE5.2. The bound `0<=D_s<=log(L/ell)` follows from
nonnegativity of KL, the Jacobian bounds and `E M_s^2<=L^2s`.

The s=0 endpoint follows from smoothness of P_q T. At s=q, bounded
martingale convergence gives A_s to T'(B_q); the almost-everywhere
derivative suffices because B_q has a density. Dominated convergence
then gives the endpoint entropy. Integrating the nonnegative derivative
proves NRE5.3. Multiplication by q before Palm summation gives precisely
the second bound in NRE5.4; the first uses the interval length q.

The component reference N(v,L^2s) in NRE5 is explicitly distinguished
from the fixed Gaussian reference of NRE2--3. A linear frozen map with
prestate-dependent slope has zero within-map production while its
mixture can retain coefficient/color covariance. Finally, all Palm
bounds here carry the interval-length weight q; they do not control
bare event increments at the infinite intensity nu(dq).

The note therefore proves an exact entropy equivalence and a positive
within-interval entropy budget. It gives no dynamical bound on spatial
entropy and no full-target conclusion.
