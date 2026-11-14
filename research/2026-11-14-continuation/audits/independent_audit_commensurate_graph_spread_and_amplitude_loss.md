# Independent audit of the commensurate graph calibration

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS, including the all-age likelihood conclusion and the
full-denominator amplitude conclusion, within the frozen-prior scope.**

Audited source:
`../notes/commensurate_graph_has_all_scale_likelihood_spread_and_linear_amplitude_loss.md`,
CGL version 1, exact blob
`f5d27575512523cac3abdef2197696128e1e7d06`.

The design provenance is shared and explicit. This auditor proposed
the general graph rounding, independently checked root's commensurate
geometry and residual law, and independently reconstructed the source
author's projection argument before auditing this complete saved version.
This is not represented as an independently invented construction.

## 1. Initial alignment, periodic seam, and full descendants

With odd m, r=1/m, delta_n=m^(-2n), h_n=m^(-n), and D=5/2,
h_n D/delta_n is always a half integer. The two shifted rounding
grids therefore preserve V_1^n-V_0^n=D exactly, including every
subsequent parent partition. On the initial interval J the first
pre-round coordinate starts at a rounding boundary for both colors
and crosses exactly m^2-m complete cells. This count is correct;
only later levels have m^2 children per parent.

At either boundary of a complete level-n parent, direct substitution
gives CGL7. Modulo one it equals theta_i+1/2 for both theta_0=0 and
theta_1=1/2 because m is odd. The next pre-round slope is 1-r and
its total increase across the parent is delta_n, which is exactly
m^2 new grid spacings. Thus all children are complete and the
parent lengths and counts in CGL8 follow by induction.

Restricting the initial functions B_i-x to J and extending them
periodically is legitimate. The period seam adds a positive jump
of one. The recursive pre-round maps remain monotone degree-one
lifts; all interior alignment formulas remain unchanged. There is
no omitted negative seam jump or unaccounted partial parent.

## 2. Exact conditional residual law

On a level-n parent, the normalized input U is uniform. The jth
future rounding error is exactly 1/2-{m^(2j)U}, outside the null
set of digit ambiguities. For digits d_j of U in base m^2,

    sum_(k>=0) m^(-k){m^(2k)U}
        =[sum_(j>=1)d_j m^(-j)-U]/(m-1).

This follows by summing, for each fixed digit j, the finite
geometric series over k=0,...,j-1. The U coefficient from this
identity cancels the inherited affine parent slope exactly.
The remaining constant is rho_n/[2(m-1)], as in CGL10.

Splitting d_j=m a_j+b_j gives mutually independent uniform base-m
digits a_j,b_j, so A and B are genuinely independent uniforms.
The identities for U and Y in CGL11 are exact. In particular the
proof does not assume that either A or B is independent of U.

## 3. Every residual projection has a power small-ball bound

After conditioning on B, the projection aU+bY is a translated copy
of a T_A(A)+L A, with L=b m/(m-1). On an m-adic A interval of
length ell, the Cantor term has oscillation O_m(ell^2). Choosing
ell comparable to sqrt(epsilon), the event in an epsilon slab
restricts the linear term to an interval of length O_m(epsilon).
There are O_m(epsilon^(-1/2)) such cells. For
|b|>=epsilon^(1/3), summing gives O_m(epsilon^(1/6)). This estimate
does not require monotonicity of the sum or a particular sign of
either coefficient.

For |b|<epsilon^(1/3), the unit-vector hypothesis bounds |a| below
at small epsilon. The perturbation L A has uniformly bounded
amplitude O_m(epsilon^(1/3)). The Cantor marginal T_A has the
elementary 1/2-Frostman interval bound, obtained from its separated
equal-mass cylinders. The enlarged interval therefore again has
probability O_m(epsilon^(1/6)). The moderate-epsilon range is paid
by enlarging the constant. Conditioning and then integrating in B
proves the full projection assertion, including cancellations.

## 4. Every age and the actual posterior denominator

For h_(n+1)<h<=h_n, the coefficient map in CGL14 has singular
values bounded above and below by positive constants depending
only on m. The same is true using level one on h_1<h<=1.
Every chosen parent has diameter O_m(h^2) in position and O_m(h)
in velocity. The global normalized log-gradient bound on L hence
gives a structural upper/lower likelihood ratio within each parent.

The source first normalizes on that parent and color, proves its
small-ball bound, and only then mixes with the actual posterior
parent weights. This retains the complete denominator. It does
not compare an arbitrary normalized posterior directly with the
unweighted probability of a slab.

For an independent phase convolution, conditioning on the phase
shift translates both the likelihood and the slab center. The
log-gradient hypothesis and the bound are unchanged. Mixing with
weights proportional to the shifted likelihood masses proves the
asserted convolution stability whenever those masses are integrable.

## 5. The same prior has linear logarithmic amplitude loss

The extension of GLB's numerical velocity centers to CGL15 is valid:
bounded velocity controls boundary speed, and a fixed positive
cross-color velocity gap controls the signed phase sweep. These
are the only uses of the near-zero/near-one normalization in the
audited GLB proof. Here D=5/2 and the rounding deviations give
uniform constants c_v=1, C_v=4 for sufficiently large m.

The parent count, slope, positive jumps, integer grid, and periodic
lift hypotheses of GLB all hold. Its circle lower bound is uniform
as m becomes large. The single-graph limit costs O(1/m) by the
full Cauchy L1 translation estimate; the real-line representative
costs O(h), including the complete Cauchy tail. Those errors are
paid at both amplitudes through the full binary perspective before
summing the nonnegative whole-channel gaps. The bands are genuinely
geometric and disjoint, so their count is logarithmic in the cutoff.

Independent compact phase smoothing preserves the bit plateaus
and the all-age likelihood bound. Its finite-prefix amplitude
comparison costs C_H eta h_min^(-2), so arbitrarily many bands
survive in smooth priors with common compact support. This is
correctly limited to a finite-prefix smooth statement.

No correction is required. CGL excludes an amplitude conclusion
based only on this strong frozen posterior-spread premise. It does
not construct an admissible kinetic evolution, an actual native
source sequence, or a bounded classical counterexample to the
authoritative Holder target.
