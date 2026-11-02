# Independent audit of the changing Student scale identity

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_spatial_student_chronology.md`, Git blob
`2a26a132568ca0c35b1cd0ba6d93741f83c43f6a`.
Verdict: **NO_GAP_FOUND in PSC1--4**, with the stated actual-family
and no-closure qualifications retained.

## A. Generator, finite-cap derivative and signs

The spatial Student factor has Fourier transform
`(1+S|xi|)exp(-S|xi|)`. Its logarithmic S derivative is
`-S|xi|^2/(1+S|xi|)`, precisely the symbol of
`S Delta_x(I+S|D_x|)^(-1)`. RCA supplies its nonnegative symmetric
jump kernel. Common relative perspective entropy is nonincreasing
under this same generator. At fixed positive S the rational relative
test derivatives and finite cap justify the derivative; RCA gives
`0<=J_S<=C N/S`. These are observation derivatives with the physical
prior held fixed, even if the prior depends on the revealed clock.

For S=(t-s)^beta the two explicit kernel contributions are
`+S'J_S` in partial_s and `-S'J_S` in partial_t. FWC can be applied
directly to this smooth kernel on compact positive-lag strips, so
the derivative statement is not obtained by restriction of an
unrelated Sobolev equivalence class to a possibly exceptional graph.
Adding both derivatives along fixed lag cancels the contributions
exactly. The signs and the retained incoming bare-Palm term agree
with FCB and the audited actual future-label deletion identity.

## B. Scale telescope and its normalization

Rearranging the terminal equation gives
`D_S=T_weight-L_tilt-partial_t F`. Direct integration yields PSC4;
integration by parts against w yields the positive `integral w'F`
term in PSC5. Both signs are correct. For a fixed prior without the
future clock, these equations reduce to the elementary decreasing-
scale entropy identity. The fine endpoint enters with coefficient
one. The estimate `D_S<=C N/ell` alone has a logarithmically divergent
integral in the fixed-h fine limit and does not replace that endpoint.

## C. Same-prior amplitude defect

For theta0<=theta1, the covariance increment is positive
semidefinite on each fixed clock fiber. Data processing gives
`E=F_theta0-F_theta1>=0`. The physical weights and their conditional
priors are the same at both auxiliary amplitudes; they do not depend
on the independent observation Gaussian. PSG4 therefore gives its
uniform mass bound, using the actual bounded conditional recent mass.

Subtracting the two terminal equations gives PSC7 exactly. TSO's
terminal source formula is `T_theta=-F_theta/h+e_theta`, with each
`e_theta` bounded by the same old/recent mass budgets divided by h.
It follows that `T_theta0-T_theta1=-E/h+O(1/h)` after those masses
are included, without differentiating any amplitude-dependent prior.

The remaining signed tilted-heat difference in PSC7 is not discarded.
Relative heat dissipation for arbitrary pairs has no asserted
monotonicity under additional common smoothing. Bounding the
amplitude defect itself therefore does not bound either individual
physical current or turn this identity into a strict entropy gain.
This exact limitation is correctly stated in the source.
