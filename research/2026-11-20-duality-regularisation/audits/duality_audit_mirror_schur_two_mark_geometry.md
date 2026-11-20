# Audit of the complete-current mirror Schur geometry

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Candidate: `notes/mollification_mirror_schur_two_mark_geometry.md`, exact
Git blob **616a33b81a313985455bd5f4588a0ac6f3de2456**, 9038 bytes.
Verdict: **NO GAP FOUND in the stated scalar-clock and bounded-core
conditional Hellinger theorem.** The native core/receiving obligations
in its final section remain open. This is not an audit of an unstated
full native application or of a later core-mass refinement.

## A1. Covariance and normalization

The covariance uses the original exogenous stable clock and an original
remaining mark amount q. If a physical row transports the exogenous
mark Q to a row-dependent variance, that variance is only structurally
comparable to Q. This affects the SDR marginal constants, not the
independently chosen observation covariance or the scalar clock
identities. In particular no assertion that the transported Q has the
unweighted stable Levy law is needed.

For Sigma_q = [[S2,-S1],[-S1,S0+q]], direct inversion gives the velocity
score leverage [2b(q+c0)]^(-1), where c0=S0-S1^2/S2. The output shear
beta=S1/(S0+q) diagonalizes the spatial/velocity covariance and gives
spatial variance 2b D_q, D_q=S2-S1^2/(S0+q). All factors 2 and b agree
with the actual Gaussian covariance convention. Positive clock masses
on two separated lag intervals make both Schur complements positive.

Tonelli applied to Q=q+eta gives exactly

    int c_a Q^(-1-a)dQ int_0^Q f(Q-eta)deta
      =(c_a/a) int_0^infinity q^(-a)f(q)dq.

The candidate explicitly restricts this reduction to nonnegative
bounds that have already removed arbitrary Q,eta dependence of the
actual source population. It does not factor a posterior source
through an independent future clock.

## A2. Trimmed-clock tail

The split at z/2 is valid for infinite activity because the smaller
clock sum has finite first moment and finite exponential moments at
this fixed truncation. With theta=r z^(-a), the N>=2 event costs
O(theta^2); on N=1 the trimmed sum is exactly the smaller sum and the
independent truncated first-moment bound costs O(theta^2).

On N=0, the claimed Chernoff parameter t=(2/z)log(1/theta) is positive
in the only regime where it is used. For 0<=Q<=z/2,

    exp(tQ)-1 <= (2Q/z)(exp(tz/2)-1).

Its integrated Poisson exponential is bounded by a structural constant
because r z^(-a) exp(tz/2)=1. The Chernoff factor is theta^2. This proves
the full trimmed-sum tail; merely controlling the second largest atom
would not suffice. The variance-minimization substitution at the
largest atom's time then proves K<=r^2 R_* without a clock first moment.

## A3. Complete mirror tail

The identities

    D_q=K+(S1^2/S0)q/(q+S0)
        <=K+r^2 min(q,S0),
    c0=S0 K/S2 >= K/r^2

are exact or have the indicated direction. Thus with z=h/(2r^2),
D_q>h implies K>h/2 or both q>z and S0>z. The mixed branch is bounded
by C z^(-a)P(S0>z)<=C r z^(-2a).

For the first branch the complete q integral is
B(1-a,a)c0^(-a), hence at most C z^(-a) on K>h/2.
The trimmed tail gives C r^2 z^(-3a), which is no larger than the mixed
branch when theta<=1. When theta>=1, the total mirror mass C/r is
bounded by C r z^(-2a). The total mass constant is finite: restricting
the variance minimization for c0 to two fixed separated subintervals
bounds c0 below by a structural multiple of the harmonic mean of their
independent stable masses, whose negative moments are finite. Stable
scaling then gives E c0^(-a)=C/r.

Consequently G8 holds for every h,r>0, including both tail regimes.
The layer-cake representation of exp(-H/D_q) is nonnegative and leaves
the finite Gamma integral with exponent 2a. Inserting H=c delta_x^2/b
and the score factor 1/(2b) gives the stated power

    C b^(sigma-1) r^(1+2sigma) delta_x^(-2sigma).

The separately retained two-strict-future branch has the stated
additional factor r(r^2/H)^a. No square root of a stable-clock averaged
tail has appeared.

## A4. Conditional Hellinger use

Under the candidate's fibrewise support conditions, the means after
shearing lie in sets at distance at least delta_x-2r V_*>=delta_x/2.
A nearest-set classifier has each colour error bounded by its own mass
times a Gaussian length tail. Splitting Hellinger affinity across the
two decision regions and applying Cauchy--Schwarz on each region gives
C sqrt(M0 M1) exp[-c delta_x^2/(bD_q)] with modified structural constants.
This estimate precedes averaging over the original clock, so it retains
the full two-mark exponent. The uniform fibrewise mass bound then
legitimately allows the scalar Palm reduction.

The positive-tail decomposition G20 is valid by pointwise square-root
subadditivity followed by output Cauchy--Schwarz. Its remaining
mirror-weighted square-root tail masses are real terms. A uniform small
tail proportion alone gives a logarithmically divergent fine-age
integral; the candidate correctly does not omit that cost.

## A5. Exact remaining native obligation

The theorem does not prove that actual low-height colour populations
have spatially separated support or bounded intermediate Stein
velocity. Native opposite cohorts may be separated mainly in velocity.
A full application therefore requires an actual-source-paid removal or
purification estimate on the SAME observed population and Palm carrier.
The original SDR marginal upper bound can improve the bounded-velocity
core's mass at large elapsed variance, but that is an additional lemma
and cannot discard its complementary tail. Likewise a lower conditional
transition law for W_1 given the entire Stein past does not follow from
the one-time dilation marginals alone.
