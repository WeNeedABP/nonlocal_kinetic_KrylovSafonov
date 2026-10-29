# Independent audit of the uniform-threshold full-Airy countertest

Date: 2026-10-28. Auditor: /root/final_eut_audit.
Source: entropy_compatibility_uniform_threshold_countertest.md, Git blob
7967b159a7a0dfcbeb434e958dce2c5bd96ed23f.
Verdict: **NO GAP FOUND** in the geometric statement EUT1 and its new
quantitative construction. This is not a kinetic counterexample and does
not establish finite positive physical hinge production.

I read the entire EUT source, the root reconstruction, EWS and EGS,
and independently retrieved the Liu--Maly primary PDF, checking its
Lemma1 (3.2), Sections4.2--4.6, Section7 and Section8. The primary URL is
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf.
The existing MAR/MDI identities and EWS's final critical-set transport
remain imported, previously audited interfaces. The new estimates below
were reconstructed directly.

## EUA1. Quantitative monotonicity is compatible with the induction

At a stage with minimum Hessian eigenvalue Lambda_j, the local quadratic
form estimate is

    |D2g_j[e,e]| <= A_Q[e,e]/2 + epsilon_0.

The frozen-stage Hessian differs from A_Q by less than delta_j, and
epsilon_0<=delta_j. Hence the next minimum is at least
Lambda_j/2-2delta_j. Imposing delta_j<=Lambda_j/8 gives Lambda_j/4.
This is an allowed further upper smallness constraint in the primary
construction; it leaves all rank-decay and Sobolev estimates intact.
Starting with D2f_0=Id gives D2f_j>=4^(-j)Id. The source does not use the
incorrect stronger last displayed line in the PDF's positivity calculation.

The mesh may always be further refined, so epsilon_j<=2^(-j-4) can be
combined with the separate Section8 upper constraints producing a C1,3/4
limit. Nested mesh boundaries are frozen in both value and gradient.
For r=|x-y| and j=max(1,ceil(log2(1/r))), each relevant cell has diameter
at most r/16. The segment's exit and entry points are separated by at
least r/2. Convexity brackets the endpoint directional derivatives by
the derivatives at these two frozen points. The stage lower Hessian
bound consequently gives

    (grad U(y)-grad U(x)).(y-x) >= c r^4.

For r near1 the fixed minimum j=1 only changes c. Points on mesh
boundaries cause no problem: the same bracketing permits an exit point
to equal the original endpoint. This proves the power modulus rather
than incorrectly deriving it from the forward Holder upper bound.

## EUA2. The slope/intercept measure has uniform positive energy

A generic rotation ensures rho>0 at trace-almost every point where the
Hessian is nonzero. Where the Hessian vanishes, arbitrary definitions of
b and f have no effect on m=(b,f)_#(trace D2U dz). For a ball centered at
(b0,f0) of radius r, its preimage lies in a band of width Cr for
(1,b0).grad U. After normalizing this direction, the width is at most Cr;
there is no loss as |b0| grows.

Along any line in this direction the preceding monotonicity gives an
increase at least c h^3 over distance h. The band's section has diameter
at most C r^(1/3). The convex compact rectangle has uniformly bounded
orthogonal projection length in every direction, so its band area is
at most C r^(1/3). Holder with trace D2U in L^(3/2) yields

    m(B(z,r)) <= C r^(1/9),

uniformly in every center z. Layer cake therefore gives finite I_delta(m)
for delta<1/9. This does not require compact slope/intercept support:
distances at least1 cost at most the square of the total mass.

## EUA3. Pair energy yields a simultaneous, uniform threshold bound

On any fixed bounded epsilon interval, for v=(a,b) nonzero,

    |{epsilon: |a+epsilon b|<r}| <= C min(1,r/|v|).

When |v| is much larger than r and cancellation occurs in this interval,
|b| is a fixed positive proportion of |v|. Otherwise the bound follows
from the interval's length. This also handles b=0. For delta=1/12,
integration against m times m bounds the average pair-close mass by
C r^delta I_delta(m).

If any interval of radius r has projected mass exceeding r^beta, its
pair-close mass at radius3r exceeds r^(2beta). Thus the exceptional set
of epsilon at dyadic scale r has measure at most C r^(delta-2beta).
The sum is finite for beta=1/36. Borel--Cantelli and monotonicity between
dyadic scales give one finite C_epsilon controlling all centers and all
0<r<=1. This avoids an uncountable union of center-dependent null sets.
The layer-cake integral is finite uniformly in c whenever q<beta;
in particular q=1/72 works. All exponents in EUT are strictly inside
the required inequalities.

## EUA4. One shear simultaneously retains the singular curvature projection

Adding Mt makes U_t>=1 on the larger compact patch and changes none of
the Hessian or monotonicity estimates. The map R(t,y)=(y,U(t,y)) is
biLipschitz on a compact rectangle: comparison at fixed y followed by
comparison at fixed t gives

    |Delta t| <= |Delta U| + ||U_y||_infinity |Delta y|.

For a compact positive-mass Monge--Ampere piece mu, the C1,3/4 gradient
implies mu(B_r)<=C r^(3/2), hence finite I_1(mu). The biLipschitz map R
retains finite1-energy. The Fourier/polar identity therefore gives an
L2 density for the projection (y+epsilon U)_#mu for almost every epsilon
in any fixed small interval. Parametrization by epsilon covers an open
arc of directions with bounded nonzero Jacobian, so the almost-every-
direction conclusion is indeed an almost-every-epsilon conclusion.

For F_epsilon(t,y)=(t,y+epsilon U), D=1+epsilon U_y stays positive.
The gradient identity is

    grad U_epsilon(F_epsilon z) = p/(1+epsilon p_y), p=grad U(z).

The derivative determinant of this projective map in dimension2 is
D^(-3). Both the original gradient and the projective map are injective
on the retained compact region. Applying smooth change of variables to
the gradient image proves, for Borel A,

    MA_Uepsilon(F_epsilon A) = integral_A D^(-3) dMA_U.

No area formula is applied to the rough forward gradient. The resulting
spatial projection is a bounded positive weighted submeasure of the
previous L2 projection and is nonzero, hence also L2. The same epsilon
may be chosen from this full-measure set and EUA3's full-measure set.

The ordinary Hessian calculation gives rho_epsilon dz'=rho D^(-2)dz,
which is bounded by a multiple of the original trace measure. It therefore
transfers EUA3's all-threshold inverse potential to the entire final
patch. The source's choice of a larger rectangle K0 and a common smaller
convex image patch pays this localization; restricting only the
Monge--Ampere piece would not by itself pay the whole-patch potential.

## EUA5. Conclusion and limits of the countertest

The retained C1,3/4, W2,3/2 strict convexity and rank-one Hessian meet the
existing EWS/MDI input. The Lipschitz Minty and triangular area formulas
therefore turn the singular Monge--Ampere piece into a positive-area
critical set for the dual F whose pushforward has nonzero L2 density.
The continuous injective dual curve obtained by varying physical t at
fixed y lies in one F-level component and has positive diameter, which
pays the positive-length-level convention as well.

The new negative-power estimate is integrated over spacetime. It gives
neither a uniform bound on each deterministic time slice nor an actual
stable martingale representation. In particular no finite Radon hinge
boundary, nonnegativity of that boundary, or identification with stable
production has been proved. The countertest rules out the proposed
geometry-plus-uniform-inverse-gap implication and preserves the actual
source-sensitive bottleneck. It does not disprove or solve the original
unrestricted kinetic Holder problem.
