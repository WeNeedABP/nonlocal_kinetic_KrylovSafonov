# Audit of the full scalar flux source and unnormalized birth budget

Date: 2026-11-09 UTC. Auditor: `/root`.
Verdict: **NO_GAP_FOUND in the stated auxiliary results** of the two
frozen sources below. Neither supplies the normalized positive-age
current estimate or the unrestricted target.

- FLS, `../notes/localized_full_scalar_flux_positive_lp_source.md`,
  blob `817f3d4f519649256f097195eefc1ded52737b12`.
- FBC, `../notes/full_scalar_flux_besov_born_current_and_potential_obstruction.md`,
  blob `d9cb6f9af96966330d863a87a00cc414aae1ad03`.

Both complete candidates were read. Their exact NAE, SRA, GSB, CBR,
RTC and SSR inputs were inspected at the recorded versions. The full
scalar flux is inherited NAE; the new claims are the faithful weighted
source, its Lp and native budgets, the explicit birth estimate and
the separately scoped potential obstructions.

## 1. Mark moment and the positive source population

For `1<sigma<2`, the full row kernel is comparable to
`|w|^(1-sigma)`. Its integral over any receiving interval of length
O(M) is bounded by `C M^(2-sigma)`, uniformly in the incoming
velocity. This verifies the normalization A_M and its subunit
incoming mass.

The gamma-stable source has the same near-zero singularity and a
stable far tail. Their quotient is bounded near zero and grows
like `(w/M)^2` for a distant incoming velocity landing in the
receiving cutoff. At `p_*=(1+sigma)/2`, the far part of the
dimensionless moment is bounded by the length of an interval:
the power `2p_*-1-sigma` is zero. This proves the uniform moment
bound. For a larger p, the inner receiving interval supplies the
matching growing power, so the stated uniform threshold is sharp.

The compensated weight's negative part is at most `int f`, and
its positive jumps are actual nonnegative event marks. For
`1<p<2`, the scalar Taylor remainder of `|x+y|^p` is at most
`C_p |y|^p`. Stopping and truncating first, the compensated jump
product gives precisely `C kappa^(1-p) int f^p`; the moment bound
permits passage in Lp. Conditional mean one, the ordinary floor
and tagged TV comparison follow. This argument needs no second
moment or endpoint/count independence.

The product with a physical test gives the weighted TRUE POSTbirth
`psi_M J/A_M` and the actual incoming factor h_t. Their tag masses
and spatial projections agree. Therefore the exact incoming-error
minus receiving-error identity pays positive logarithmic source
cost. The rest of the generator remains the weighted original
even row; no new even physical row is inferred from the generally
noneven receiving cutoff.

Global first velocity moments are sufficient for the signed spatial
flux in this scalar order range. Every positively weighted source
receiver has bounded velocity, and conditional actual stable-upper
moments after that receiver, followed by compensation with h_t<=1,
pay its future. The independent copy has a finite first moment as
well. This justifies the current cutoff and all four face limits
without an unproved L2 mark estimate.

## 2. Native fixed-horizon error and full-null invariance

For incoming `|v|<=K`, replacing the receiving cutoff by the full
even increment range `|w|<=2K` is allowed by nonnegativity of the
corrected deficit. The full row kernel there satisfies
`j(w)<=C K^2 nu(w)`. Its mass is `O(K^(2-sigma))`, bounded by
`C K^2` for K>=1. Even pairing then gives FLS15 using the FULL
raw curvature and the corrected Lyapunov bound.

For `|v|>K>=4M`, the receiver mass is at most `C M |v|^(1-sigma)`.
Multiplying by the actual weak-critical tail `P(|V|>K)<=C K^(-sigma)`
gives `C K^(1-2sigma)` for the clipped part. The range correction
is bounded by the ordinary q moment because the true receiver
velocity is bounded and h_t<=1. Balancing `alpha K^2` with
`K^(1-2sigma)` gives exactly

    K=alpha^(-1/(2sigma+1)),
    epsilon_alpha=alpha^((2sigma-1)/(2sigma+1)).

At each actual source event, its mark is measurable at the POSTtime
and nonnegative. Applying the conditional future ledger there before
compensating the marked sum proves the weighted future bounds.
Truncation and monotone convergence use the just-proved true birth
estimate. The statement is fixed-horizon and does not import a
uniform long-history constant from the separate Lp clock formula.

For a bounded signed even forward-null row, the full scalar flux
has zero second velocity derivative. After a compact position test
it is affine in velocity, while its absolute interval average is
bounded by `C L^(1-sigma)` times finite incoming mass. Letting the
interval length tend to infinity forces both affine coefficients
to vanish. This proves FLS19 without a compact-support assumption.
The actual incoming factor can still change and is correctly kept.

The L2 calibration has exponent `3-sigma` in the incoming velocity.
The actual stable velocity law has an infinite moment at and above
order sigma, so the second mark moment diverges for sigma<=3/2.
The mean source-mass calibration follows by stable scaling of its
Riesz potential and gives FLS20. It correctly warns that a small
long-history weight-variation certificate can coexist with a
vanishing positive full-flux cohort fraction.

## 3. Full-row translation gain and birth current

The full row primitive has derivative bounded by `C r^(-sigma)`
away from zero. Splitting a translation at radius `2|h|` gives
an L1 difference of size `C |h|^(2-sigma)`, despite the infinite
total mass of the unlocalized kernel. Integrating over the actual
incoming measure preserves this estimate. The smooth receiving
cutoff adds at most its Lipschitz constant times its uniformly
bounded local flux mass. This proves FBC3, with no translation of
the source row or history.

Velocity-only mollification at the copy scale separates a small
TV remainder from a smooth part. Derivative-kernel cancellation
pays the latter, and the joint copy's L1 derivative norm pays the
former. This gives both derivative orders in FBC4 without a
physical position density. The relative copy scores are separate
inputs and are retained.

Differentiating `p_1=p b` twice, using the L1 derivative gain and
the pointwise first posterior score, gives
`int p|b_vv|<=C M^(sigma-2) tau^(-1)`. Nearby-copy density
moderation pays the small-shift second difference. For all shifts,
the exact posterior difference identity bounds its incoming-mass
integral by the two density translation norms. These prove FBC7--8.

The CBR positive majorant is bounded by a structural constant times
the absolute centred posterior difference. Splitting the full
stable integral at the copy scale and M gives
`C M^(sigma-2) tau^(-2(sigma-1)/sigma)`. Its time exponent is
strictly below one for every sigma<2, and integration gives FBC10
with the stated scale powers. This is an **unnormalized** estimate;
division by a small risk is not justified by any of these steps.

## 4. Coefficient-potential diagnostics and remaining scope

For the atomic prior and Gaussian observation, the full flux stays
bounded below on `[1,2]` while the observed prior is exponentially
small. Its negative density power therefore gives the exponential
lower bound in FBC11, incompatible with any polynomially normalized
same-entropy bound. The prior is allowed for that auxiliary
comparison; it is not represented as a positive-age native law.

For an actual positive-age additive stable velocity law, the two
tails are `P~|v|^(-1-sigma)` and `Q~|v|^(1-sigma)`. Their quadratic
perspective has exponent `4-q(1+sigma)`, so its integral diverges
when `q<=5/(1+sigma)`. This checks the stated range and its
sigma<=3/2 consequence for every 1<q<2. A receiver cutoff removes
that infinite tail only by retaining its complementary flux in
the forward equation.

The exact gains are a faithful localized full-flux source, a paid
Lp comparison and fixed-horizon fidelity, and a direct unrevealed
birth-current integral. A normalized positive-age covariance bound
with the receiving complement remains to be established.
