# Actual mode laws for the original-velocity bump system

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **BSL32**, version 1.
Status: actual auxiliary source law and native Gamma-limit occupation
consequences. A common occupation theorem for two fields is open.

The complete BPM32 source, `native_velocity_bump_ratio_positive_system.md`,
blob `007a622276bde25c03554d27a083e2320602782a`, is the algebraic input.
The source-before-contact-averaging construction follows VCP32 v1.1,
blob `2cf0556cd4aa8f9ec357dc1e27e8d71b5031173a`, and its explicit NSE
provenance. Original spatial coordinates and all original receiving
tails are retained throughout.

## 1. Fixed classical stage and a genuine mode generator

Take one nonnegative classical field h_n from EPI32, on a source
domain where its original equation has source at most A. Choose a
finite family of the pairwise disjoint compact bumps in BPM32. Write

    m_k(t,x)=inf_(v in B_k) [1+h_n(t,x,v)]/psi_k(v),
    q_kl=c_kl/2  (k!=l),
    (Qf)_k=sum_(l!=k)q_kl(f_l-f_k),
    D=A+max_k C_k.

At a true minimizing velocity v for mode k, put

    R_k(t,x,v)=(lambda/(4psi_k(v))) A_(h_n)(t,x,v)
          +(lambda/(8psi_k(v))) integral g_(k,v,w) nu(dw).

Here g is the actual nonnegative receiving gap in BPM8; it is not a
new observer gap. The scalar ratio branch, the retained gap, and the
original full curvature are evaluated at the same true contact.

BPM15, with half its transition coefficient assigned to Q, says

    D_v m_k+(Qm)_k+sum_(l!=k)q_kl m_l+R_k
                       <=(A+C_k-sum_(l!=k)q_kl)m_k
                       <=D m_k.                       (BSL1)

The derivative notation in BSL1 means the upper increment furnished
by the fixed minimizing original branch. It does not presume that
m_k is differentiable at a tie. The additional positive term
`sum q_kl m_l` is deliberately kept as a receiving reserve.

## 2. Construct the law at the classical stage

Let K be the finite-state continuous-time chain with generator Q,
driven by fresh constant-rate clocks. At a time mesh, from state
(t,x,k), choose an actual ratio minimizer v in B_k and advance the
spatial coordinate by `Delta v` during that mesh interval. The mode
chain runs with its genuine clocks. A jump inside an interval changes
the selected spatial velocity at the next mesh point. The resulting
error is at most a constant times the mesh times the number of jumps,
and vanishes in probability and expectation.

At fixed n, on a compact source region, every m_k is bounded and
locally Lipschitz. Its minimizing velocities stay in a compact
interior part of B_k since `1+h_n>=1` and `psi_k` vanishes at the
boundary. The conditional one-step increment is therefore

    E[m_(K_next)(t+Delta,x+Delta v) | t,x,k]-m_k(t,x)
       <=Delta [D_v m_k+(Qm)_k]+o(Delta),             (BSL2)

uniformly on that compact. For the no-mode-jump term use the fixed
original minimizing branch, exactly as in VCP5. For a single mode
jump, its probability is `q_kl Delta+O(Delta^2)`; replacing the new
mode's value at the endpoint by its value at the entrance costs
`O(Delta^2)` by local Lipschitz continuity. Two or more jumps have
probability `O(Delta^2)`. Thus BSL2 is a source calculation for the
actual mode law, not a declaration of a projected PDE law.

Insert BSL1 and sum the conditional estimates. Take the mesh to zero
at this fixed n. Spatial paths are uniformly Lipschitz, with speed
at most `V=max_k(|a_k|+r_k)`, while K has a fixed finite-rate law.
The retained contact measures have a weakly convergent subsequence.
One obtains a law and a predictable probability kernel mu_t(dv)
supported on the true ratio minimizers in the current mode, with

    X'(t)=integral v mu_t(dv),
    K has generator Q in the joint filtration.        (BSL3)

No mean contact is substituted into R_k. Fixed-stage full-tail
domination and local smoothness make the original curvature and gap
continuous on the compact contact graph, so their nonnegative
integrals pass in this mesh limit. Equivalently one may first retain
fixed receiving annuli and then increase the positive costs.

For initial mode k0 and `m_(k0)(t0,x0)<=B`, the resulting ledger is

    E[e^(-Ds) m_(K_s)(t0+s,X_s)]
     +E integral_0^s e^(-Dr)
          [sum_(l!=K_r)q_(K_r,l) m_l(t0+r,X_r)
              +integral R_(K_r)(t0+r,X_r,v) mu_r(dv)] dr
                                    <=B.             (BSL4)

In particular the expected terminal height and the unweighted total
positive costs up to s are at most `B e^(Ds)`.

The same inequality holds at a bounded honest source stopping time,
with the literal mode-dependent terminal ratio kept. At fixed n this
follows from the conditional mesh estimate and bounded localization;
the terminal ratio is continuous between the finitely many actual
mode jumps. Increasing the compact localization uses nonnegativity.
A conditional restart can instead be made explicitly: given an
actual entrance state and mode, run a fresh construction above and
use BSL4 with that entrance ratio. This preserves all actual entrance
costs. It does not require a uniqueness assertion for the relaxed
contact dynamics.

## 3. Native Gamma passage without inventing contact regularity

Let H be one simultaneous native spacetime Gamma limit in EPI32.
Assume m_(k0)^H(t0,x0)<infinity, with the ratio defined literally
from `1+H`. Choose a minimizing original velocity in B_(k0), then
its EPI recovery sequence along the already fixed index sequence.
The corresponding classical ratio entrance satisfies

    limsup m_(k0,n)(t_n,x_n)<=m_(k0)^H(t0,x0).          (BSL5)

All paths up to a fixed duration remain in a common spatial compact
because their speeds are bounded by V. For large n the exhausting
native source domains contain this compact and the fixed velocity
balls. Construct the fixed-stage laws first, then extract their
joint path and contact-measure limits.

The ratio envelopes have the required varying-integrand lower bound:
if `(t_n,x_n)->(t,x)`, then

    liminf m_(k,n)(t_n,x_n)>=m_k^H(t,x).               (BSL6)

If the left side is finite, its minimizing velocities remain in a
compact interior subset of B_k because the ratios dominate 1/psi_k.
The Gamma lower bound for h_n at those actual original points proves
BSL6. If the left side is infinite there is nothing to show.

The nonnegative varying-integrand Fatou argument therefore gives,
for every deterministic duration s,

    E[m_(K_s)^H(t0+s,X_s)]<=B e^(Ds),

    E integral_0^s sum_(l!=K_r)q_(K_r,l)
                         m_l^H(t0+r,X_r) dr<=B e^(Ds). (BSL7)

The first statement uses that a fixed-rate chain has no jump at a
prescribed deterministic time. The second uses weak convergence of
the time occupations and BSL6. The current-mode time integral is
also finite by integrating the first bound. Consequently, on the
actual limiting time occupation, every mode ratio m_l^H is finite
almost everywhere. These values refer to the exact same original
(t,x), not a spatially proximal center.

The original A_(h_n) reserve also supplies the stronger full-velocity
statement. Since psi_k<=1, BSL4 bounds the integrated original A_h.
For |w|>rho the nonnegative original receiver sum is bounded by

    A_(h_n)(t,x,v)+2 h_n(t,x,v) nu{|w|>rho},

and `h_n(t,x,v)<=m_(k,n)(t,x)` at a retained contact. The expected
right side is integrable. Apply the same original-coordinate
Gamma/Fatou argument as VCP11--13, first for fixed rho and then for
countably many rho decreasing to zero. It follows that

    H(t0+t,X_t,u)<infinity for Lebesgue-almost every u,

for almost every t and almost every path in this auxiliary law.
No limiting lower jet, contact Jacobian, or original phase density
is assumed. An exact limiting formula for g is not asserted: its
negative m_k psi_k subtraction needs additional convergence if one
wants to identify that gap itself, and is unnecessary for BSL7 or
the original full-fiber consequence.

## 4. Exact scope and the remaining overlap step

The mode chain is a genuine constant-rate chain, and X is an actual
continuous spatial path with its original selected velocities.
This is an auxiliary law, not the original kinetic jump law. Two
native colors generally have different contact drifts even when
their original physical coefficient row is the same. BSL4 is a
separate valid source ledger for each such actual auxiliary law.

The rates q_kl, source D, and drift cones depend only on the fixed
chosen velocity balls and the original structural tuple. These
facts do not prove that two resulting spatial-time occupations
have a common nonzero submeasure, or that either occupation is
absolutely continuous. Bounded cone uncertainty by itself permits
strong spatial compression; no uniform endpoint density is imported.

A successful next step must either prove common occupation for the
actual contact-driven family using additional native structure, or
produce a crossing measure absolutely dominated by both original
time/contact occupations. A single path crossing, endpoint proximity,
or a generic smooth approximation of the drift does not supply that
domination. BSL7 and the full-fiber consequence make precise what a
proved occupation theorem would receive as input.
