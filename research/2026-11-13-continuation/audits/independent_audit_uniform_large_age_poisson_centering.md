# Independent audit: uniform large-age Poisson centering and column gluing

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Candidate: MCS-A v1, exact blob 65b2b0a1008859729d4705fcea567274741ab1d9.
Source: notes/uniform_large_age_poisson_centering_and_column_gluing.md.
Verdict: **NO_GAP_FOUND for the stated uniform-M concentration, specified
classifier comparison, fine budget, bounded-field gluing, and positive
source estimate.** The full physical current remains open.

## 1. Exact scope and shared input

I read the candidate in full and reconstructed its Poisson concentration
argument, rather than relying on the earlier unsigned MCS estimate.
The exact MCS v1 input is 97c7fe17997ca77370752b28ca7d6184cc2b39a2.
Its actual common core, overlapping markings, full tails, genuine first
source, and ordinary spatial decoder are unchanged.

The family has h_z=M exp(-z), kappa_z=c_*exp(z), so
kappa_z h_z=c_*M. M is finite and selected before the native classical
passage. Uniformity is claimed over all M>=1, including h_z larger
than the physical horizon; the seed in A3 is retained in that case.

No conclusion below treats a marked count as independent of the
physical phase. Only its deterministic Poisson compensator is used.

## 2. Shot-noise moments and influence norm

For each fixed scale, direct compensation gives E L=1. Its variance is

    (c_*M)^(-2) kappa_z int_0^c exp[-2a exp(z)/M]da
       =[1-exp(-2c/h_z)]/(2c_*M).

This checks A4, including the finite-age seed.

Adding a point changes each L_z by its nonnegative shot contribution.
Since absolute value is 1-Lipschitz, the change in
F_Z=int_0^Z|L_z-1|dz is bounded by the positive W_Z in A5.
MCS's exponential localization gives W_Z<=C M^(-1)log(1/u).

Choose epsilon with 2epsilon<n/(n+sigma), and theta<=c1 M.
Then exp(theta W_Z)<=u^(-epsilon). The bound

    W_Z^2 exp(theta W_Z)
       <=(C/M)W_Z log(1/u)u^(-epsilon)

has exactly the needed M factor. Substituting W_Z, the u integration
is bounded by C p_z^(1-2epsilon), the physical age integration is
at most M exp(-z), and MCS's mark integral is at most C exp(z).
Therefore the full intensity integral is <=C Z/M, as in A7.
No small- or large-mark tail is omitted.

## 3. Reconstructing the self-contained Poisson bounded-difference proof

First restrict to a finite intensity set and, if desired, clip F to
a bounded interval. Clipping preserves its deterministic add-one bound.
Attach independent uniform reveal times to its Poisson points.

The Doob martingale of the final F under gradual revelation has
predictable compensated-Poisson integrand equal to the conditional
expected add-one difference, using the pre-reveal configuration
Pi_(r-). The candidate's H_r is understood in this predictable sense;
the post-reveal jump value produces the same difference. Future
unrevealed points have an independent Poisson law. Hence |H_r(x)|<=W(x)
pathwise.

For theta>=0 and |h|<=W,

    exp(theta h)-1-theta h
             <=exp(theta W)-1-theta W.

The compensated exponential-jump martingale, localized if necessary,
therefore gives

    E exp[theta(F-EF)]
       <=exp{int(exp(theta W)-1-theta W)dLambda}.

This is A8. Its proof does not require F to be monotone. The uniform
bound on absolute add-one differences is sufficient.

For the full core, choose increasing finite intensity truncations.
The truncated L_z increase to the full positive shot noise, while
their absolute deviations converge pointwise. More precisely,

    |F_Z^(trunc)-F_Z|
       <=A_Z-A_Z^(trunc),

whose expectation tends to zero by compensation and Tonelli.
Thus the means converge and Fatou passes the exponential estimate.
This justifies the full-core passage even though F_Z itself is not
monotone in the truncation. The reveal times are proof variables and
are not added to the native observation.

Using exp(r)-1-r<=r^2exp(r)/2 and A7 gives A9 with constants uniform
in M,c and the first-source data.

## 4. The random linear envelope

A4 gives E F_n<=C0 n/sqrt(M). Choose theta=theta0 sqrt(M) with
theta0<=c1. It is allowed for every M>=1. The exponential bound gives

    P(F_n>(K n+r)/sqrt(M))
       <=exp[-theta0 r
          +(-theta0(K-C0)+Ctheta0^2)n].

Choose one sufficiently large fixed K so the coefficient of n is
at most -2. A countable union over positive integers gives the
exponential tail for the displayed R_M. Since F_Z is nondecreasing
in Z, comparison with ceil(Z) proves A10 for every real Z>=0.

The extra K/sqrt(M) in R_M pays the noninteger interpolation.
Consequently E R_M<=C/sqrt(M), and its rescaled exponential moment
is uniform. A countable supremum of jointly measurable Poisson
integrals supplies joint measurability in c.

A10 is pathwise, so it can be evaluated at an arbitrary correlated
threshold T(c). No stopping-time hypothesis is needed for A12.

## 5. Native classifier and uniform-M fine budget

Use the ONE ordinary error D(c)=|theta_alpha(S+c,X)-I|, with its
integrated linear native budget. Substitution T=D/(b0 alpha) in
A12 proves A13 directly, including the residual e_j/alpha at a
fixed classical stage.

For displacement, Cauchy--Schwarz with A4 and the physical
2beta_0 velocity moment pays

    E|L-1||tau V|^beta_0<=C M^(-1/2)tau^beta_0.

For the independent copy, use instead
E|L-1| E|W_tau|^beta_0. Therefore the stated beta_0<sigma is sufficient;
a finite 2beta_0 copy moment is not being silently assumed.
Markov's inequality at the same separated-level distance
c exp(-z/4) gives the exponentially summable error in Section 4.

The specified nearest-level classifier has error contained in the
union of those two bad events. This proves A14. Adding its ordinary
same-prior classifier loss proves A15 uniformly over M>=1.
Equivalently A11 reproduces MCS's random-threshold layer cake
with uniform constants.

The author correctly does not identify A14 with an integrated
difference of optimal Brier risks. A measure change can alter the
optimal posterior even when it puts mass on points correctly
classified by this particular classifier.

LCT's local-window argument is valid for h>H as well: a past
window is simply shortened to the available prefix, and its
bounded compensator estimate only improves. Since kappa h>=c_*,
its SAME F/U pointwise fidelity and resulting C d_j Z_alpha
variance transfer are uniform in M.

## 6. Fixed columns and actual gluing cost

Let the deterministic finite log-columns have widths bounded above
by one fixed structural constant. Replacing z in the source parameters
by an endpoint moves the localization interval by at most that width.
The union of eligible column positions therefore has length at most
C[1+log(1/u)], regardless of the number or smaller widths of columns.
This proves the modified influence bound in Section 5.

The factors M exp(-z_j) and exp(z_j) from age and mark integration
still cancel exactly. A harmless fixed factor in
exp(theta W_Z)<=C u^(-epsilon) is absorbed in the constants.
Thus the concentration and fine-face estimates remain uniform
in the number of columns.

At a boundary both populations are evaluated at the same physical
age and under the same copied observation. Each L has mean one
and variance <=C/M, so the triangle inequality gives A16 on the
actual common probability space.

For a fixed bounded field G, every optimal unrestricted squared-loss
predictor can be chosen in [0,1]. Testing it under the other weighted
law changes its loss by at most E|L_left-L_right|. Applying this in
both directions proves A17. The source correctly excludes unbounded
polynomially constrained predictors from that assertion.

Summing K deterministic boundary jumps gives CK/sqrt(M), with the
stated amplification if boundary weights are bounded by G_max.
Inside a column h and ell are fixed, and the parameter changes
are exactly the paid jumps, so no h' or ell' term has been dropped.
At c=0 every seed is one and the coarse initial population is unchanged.

## 7. Positive source estimate and remaining limitation

In SFS's exact same-field decomposition,
(V_nu-V_mu)_+<=V_nu because true variance is nonnegative.
On a column,

    1/h_j<=C/(M tau).

Hence the integrated positive source piece is at most C/M times
the fixed-column log-scale variance integral. A15 and its SAME-field
transfer bound that integral uniformly, proving Section 6's C/M.
With bounded external amplification the cost is C G_max/M.

Choosing finite M_alpha much larger than G_max^2 K^2 before the
classical passage makes both this cost and the gluing cost vanish.
No derivative norm of the individual classical profile enters
those estimates.

The complete physical covariance/current and its full negative
square are still present. The source convolution debit also becomes
weaker by 1/M. Therefore concentration toward the ordinary
population has not supplied the missing physical-current bound,
and the source correctly claims no target resolution.
