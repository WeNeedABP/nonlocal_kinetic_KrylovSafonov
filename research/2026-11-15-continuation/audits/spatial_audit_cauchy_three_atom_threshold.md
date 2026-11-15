# Independent audit of the Cauchy threshold in the three-atom family

Date: 2026-11-15 UTC. Auditor: `/root/spatial_trace`.
Candidate: `../notes/alternate_cauchy_threshold_for_the_three_atom_shannon_family.md`,
CTS version 1, exact Git blob `d64d7c7ae0ca04acb15eafa0ba62829b644a2d29`.
Verdict: **CHECKED / NO_GAP_FOUND** for the analytical claims CTS1--10.
This audit does not certify the numerical experiment or any universal
source-monotonicity statement at order at most one.

## Sources and exact scope

I read the complete candidate; SSN Sections 1--3 through the exact
four-term source decomposition, from
`../notes/shannon_compensated_source_is_negative_above_order_one.md`,
blob `f4e679dec4d6639b1a59ac38cb424c19f0a45554`; and SVS Sections 1--4,
including its complete subordination proof of the lower kernel bound,
from `../../2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
blob `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`.

The parameters c>1 and m,kappa,n>0 are fixed independently of L.
The satellite mass is exactly kappa/L. The result does not cover
L-dependent parameters, different colored geometries, or general priors.

## Exact source decomposition

Differentiating the finite stable-face Shannon loss at its already
present color-zero source gives SSN4. Combining the source's own
stable-face term with its own part of the posterior derivative gives
`phi(r)=log(1+r)-r/(1+r)`. The remaining same-color satellite has the
negative sign, and the opposite-color face the positive sign. Thus
CTS1 has all four signs and factors correct. All four terms are finite
at every fixed L; `P_0>=m K_s` dominates the rational terms by stable
probability densities. In particular

    N_L <= (kappa/(mL)) int p(x+L)dx = kappa/(mL).

No tail is removed by this estimate. The elementary inequality
`0<=phi(r)<=r^2/2` follows from `phi'(r)=r/(1+r)^2`.

## Cauchy calculation and remainder bounds

For the convention `hat p_t(xi)=exp(-t|xi|)`, direct integration gives
`K(x)=atan(|x|)/(pi|x|)` and `K(0)=1/pi`. Hence

    p(u)/K(u)=2/(pi|u|)+O(|u|^-2)

at both tails, so the two-sided truncated integral in CTS4 has
coefficient `4/pi` and a bounded error.

On `|x|<=cL/2`, the bound `P_1/P_0<=C(1+|x|)/L`, followed by the
quadratic bound on phi and `p(x)<=C/(1+|x|)^2`, costs O(1/L).
On `|x-cL|<=cL/2`, the Cauchy density is O(L^-2), and the displayed
logarithmic majorant has integral O(L): after scaling, its singularity
is the integrable function `log(1+C/|u|)`. On the complement of these
two intervals, both distances are at least cL/2, their ratio is bounded,
and the remaining Cauchy mass is O(1/L). This verifies CTS6 with the
entire real line covered.

For CTS7, dropping `P_1/P` and using `P_0>=mK_s` gives exactly the
stated upper bound for `L E_L`. The convolution

    int [(1+|x|)(1+|x+L|)]^-1 dx

is at most `C log(2+L)/(1+L)`: the two radius-L/2 neighborhoods give
the logarithms, and the exterior tails give O(1/L). Therefore
`E_L=O(log L/L^2)`. Together with the exact N_L bound, these checks
make `R_L+E_L-N_L=o(log L/L)` without requiring a sign cancellation.

## Opposite-face asymptotic

For a fixed `0<delta<c/2`, on `x=cL+u`, `|u|<=delta L`, the source
kernel satisfies

    L K_s(x) in [(1-o(1))/(2(c+delta)),
                 (1+o(1))/(2(c-delta))].

The error is uniform because x stays at a positive multiple of L.
The denominator ratio is at least one and at most
`1+C delta+o(1)`: its main correction is
`m K_s/(nK(u))<=C(1+|u|)/L`, while the satellite correction is
smaller. Inserting these bounds and CTS4 into the central O_L
integral gives a squeeze whose upper and lower limits approach
`2/(pi c)` as delta decreases to zero. The omitted part is at most
`(n/m) int_(|u|>delta L) p(u)du=O_delta(1/L)`, so it disappears
after multiplication by `L/log L`.

This proves `D_L~[2/(pi c)]log L/L`. For symbol
`-ell|xi|`, the critical kernel still has far coefficient 1/2,
whereas `p/K~2ell/(pi|x|)`, confirming the stated alternative
coefficient `2ell/(pi c)`.

## Orders below one and remaining scope

SVS13 gives the required full stable lower tail. On the interval
`x=cL+u`, `L<=u<=2L`, every distance to the three centers is a fixed
positive multiple of L. Thus `K_s>=c/L`, `P<=C/L`, and
`p(u)>=c L^(-1-sigma)`, including the light satellite in P.
The resulting `O_L>=c L^-sigma` dominates
`N_L<=kappa/(mL)` when `0<sigma<1`. Since R_L and E_L are
nonnegative, eventual positivity follows exactly as claimed.

The analytical threshold is therefore established for this precise
fixed-parameter family. It neither proves positive-source monotonicity
for arbitrary critical-kernel priors nor addresses the chronological
native law and common classical field required by the main research
problem. No change to the target status follows.
