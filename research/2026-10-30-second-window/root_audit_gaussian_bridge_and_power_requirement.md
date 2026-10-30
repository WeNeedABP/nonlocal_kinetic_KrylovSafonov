# Independent reconstruction of the Gaussian bridge and power closing gate

Date: 2026-10-30. Auditor: `/root`.
Status: scoped independent mathematical reconstruction, not formal verification.
The unrestricted target remains unresolved.

## Frozen sources

- GHO, `flux_gaussian_small_heavy_observation.md`, Git blob
  `7a6bd2f51cba276795072c1a020949ff80f05ae9`.
- OCL, `age_old_coefficient_linear_heat_identity.md`, Git blob
  `8001060d2abef3b0f6d9862c37370e3d6d745613`.
- WPP, `geometry_weighted_power_production_requirement.md`, Git blob
  `ef23a53e0fd2edf01863248debf6b5ee0c6aca26`.

Conclusion: **NO_GAP_FOUND in the exact auxiliary scopes below.** In
particular none of these scopes includes a simultaneous source/space
observation estimate, a paid covariance rectangle, or a target proof.

## GHO: kernel, source and exact current

The IMO exponent `|xi|-log(1+|xi|)` is infinitely divisible because its
scale derivative has the explicit positive Levy kernel already proved
in IMO. Integrating that kernel from zero to one gives a symmetric
finite-second-moment Levy measure with tail comparable to
`|w|^(-d-3)`. The upper small-mark bound of order one suffices here.

Write `H(z)=(1+|z|^2)^(-(d+3)/2)`. Splitting the Levy law into its
bounded-jump part and finite large-jump part proves `H*P_t<=C H` for
`0<=t<=1`: the former has all fixed exponential moments, while the
latter follows from `H*H<=C H` and its Poisson expansion. For every
fixed Gaussian derivative, the centered small-mark Taylor estimate
and the large-mark polynomial convolution give
`|L_nu D^j g|<=C_j H`. The Duhamel formula therefore proves the uniform
pointwise estimate `|D^j(g*P_eta-g)|<=C_j eta H`, including `j=0`.

For the Gaussian lower bound, Jensen is applied to
`g(z) exp(z.Z-|Z|^2/2)`; symmetry makes `E Z=0` and the exact covariance
gives `E|Z|^2=eta d`. The lower polynomial bound follows by retaining
one large jump and a fixed positive amount of the other noise inside
a ball. Its coefficient is uniformly comparable to eta. The remaining
compact set is covered by the Gaussian lower bound. This reconstructs
the claimed two-sided `g+eta H` comparison.

The derivative ratio has maximal size of order
`log(e/eta)^(j/2)` near the Gaussian/tail crossover. The elementary
division into `|z|<=C sqrt(log(e/eta))` and its complement proves the
global bound; the polynomial shift bound also follows directly from
the two-sided comparison. Both increasing scale and increasing eta
are common positive convolutions. Their convex-perspective signs do
not require changing the source or the latent law.

The different-row power estimate retains the common-row negative
Bregman term. The small-mark Taylor estimate needs the power-ratio
shift comparison, which contributes `eta^(-2a)`; it is included. The
large-mark logarithm has an integrable stable radial tail for the
stated fixed small a. Thus the coefficient
`C p a log(e/eta) eta^(-2a) R^(-sigma)` is valid.

One correction was required during this audit. A fourth derivative in
SMR's Taylor remainder is evaluated at a shifted kernel argument.
The relative score bounds insert
`exp(C delta_cut sqrt(log(e/eta)))` in addition to the logarithmic
fourth-derivative factor. The frozen candidate explicitly includes
this factor. With `eta=h^A` and
`R=h^((1-2Aa)/sigma) log(e/h)^b`, multiplication by h leaves the
positive power `h^(2Aa)`, which pays that subexponential factor.
The logarithmic factor alone was not sufficient. The small power is
fixed after A, and all of its structural smallness constraints are
compatible.

For the fixed transverse source, the receiving velocity starts a fixed
distance from the old hyperplane. Outside the exceptional observation
event, the Gaussian term is dominated by the heavy tail under
`R^2 log(e/eta)->0`. Both numerator and denominator then contain the
same factor `eta R^3`, which cancels exactly in their ratio. The HSC
small exponential envelope applies with GMS's old moments. On the bad
event, the noise-displacement estimate is
`C(eta R^3+exp(-c/R^2))`, and the exact cap is `r<=1/h`.
This proves GHO14 with the actual fixed-source escape estimate
`N_h(E)<=C h`. Its birth term divided by h is integrable under the
displayed conditions. This is a raw-base statement followed by the
fixed-parameter base-observation limit; it supplies no rate for that
limit.

Finally Gaussian integration by parts gives
`J=y m+R^2 grad m-B_m` and the analogous recent current. The remaining
latent noise is the heavy component only and has covariance
`eta R^2 I`. Cauchy--Schwarz with `r0<=M` gives, for the power entropy
flux, the bound `C R sqrt(eta) M^(p/2) H_p^(1/2)`. Substitution of
`M=1/h` and `H_p<=L h^(1-p)` gives exactly GHO17. A small L1 current
does not control its divergence against an arbitrarily sharp spatial
test. The candidate retains that limitation.

## OCL: signed linear potentials and covariance faces

Under one common directional heat flow, differentiate
`H=n^p m^(1-p)` and `H B=H(g_m/m)` separately. Their Hessian forms are
`p(p-1)H(D log r)^2` and
`H[2p(DB)(D log r)+p(p-1)B(D log r)^2]`.
Subtracting and multiplying by `p-1` gives OCL2--3 with the stated sign.
The endpoint is indeed `O(p-1)H` and the remaining relative Fisher
coefficient is `O((p-1)^2)`. No convexity of the linear potential is
needed or claimed.

The fixed rank-one decomposition of a symmetric matrix is exact,
including the signed diagonal coefficients. Each coefficient numerator
is linear, so it shares the common auxiliary heat equation. The three
Lagrange weights reproduce every quadratic polynomial at zero; two
oblique slopes generally cannot do this. Negative weights are retained.

The covariance-box integration is ordinary integration by parts in
each independent parameter. It has two faces per parameter and an
interior term differentiating the weight. The displayed face bound is
of order `(p-1)/eta` times the finest-corner entropy, not a uniform
bound as the box shrinks at fixed cohort age. Accordingly the candidate
does not absorb it into age damping or discard an adverse fine face.
This is a correct algebraic improvement with an unpaid assembly step.

## WPP: the exact weighted transport gate

The fixed TSE source is nonzero and singular relative to the whole
old phase occupation: over E the latter lies in the old hyperplane,
and the former has a fixed transverse gap. The observed recent cohort
converges narrowly to that source. Weak lower semicontinuity of the
nonnegative power perspective therefore gives `H_p(h)->infinity` for
every vanishing common observation, with no asserted rate.

The inverse-age cap gives `H_p(h)<=L h^(1-p)`, so
`h^(p/2)H_p(h)->0` for `p<2`. The PCE damping and TSE birth estimate,
integrated on a fixed positive age interval, give exactly WPP5.
The physical cutoff can equal one on every retained recent trajectory
time; otherwise the explicitly retained cap estimate pays its trace.
GMS first moments pay spatial exhaustion before observation removal.
At fixed age, the capped posterior convergence pays entropy endpoints
and the source test. It does not justify a different joint limit.

Taking first the base-observation limit and then the lower age cutoff
produces `I(b)>=b^(p/2)H_p(b)-C b^(p/2+p-1)`. Division by `b^(p/2)`
proves divergence to positive infinity. No existence or absolute
integrability of the signed zero-age production is assumed. The
proposed upper estimate `I(b)<=C b^(p/2)` is correctly left as the
remaining sufficient obligation.

## AJO: actual finite-activity failure of the joint-source shortcut

Additional frozen source: `flux_actual_finite_activity_joint_source_obstruction.md`,
Git blob `9d82e6530dfd845314bcca137b92234dc6da56d1`.
Conclusion: **NO_GAP_FOUND in this counterdiagnostic**, which explicitly
lacks the stable lower bound and is not a target counterexample.

The law is one constant-rate compound-Poisson kinetic martingale.
Weighting by `2-2^(-N_t)` gives the exact positive source and the fixed
first-jump transverse subsource. Acceptance is explicitly between zero
and one. The no-jump atom is the entire old phase over the source base
line; every positive-jump component has an absolutely continuous spatial
marginal. Every strictly positive-age retained cohort also has a spatial
density, so its raw carrier mass is exactly zero.

On paths with no later jump the birth-age integral gives
`(q/(2h)) exp(-qt) Gamma(v) eta(v) 1_(0<x<hv)/v`.
For the old law with n jumps, at least one mark has modulus at least
`|v|/n`. Integrating that jump age gives `n/(t|v|)`; summing over the n
possible indices and using the bounded convolution density proves the
stated `n^2/(t|v|)` bound. Poisson summation is finite. The separate
uniform velocity-density bound pays the neighborhood of v=0.

These facts give a bounded old observed density and a recent density
at least `c/h` on a region with fixed positive observed-source mass.
For product observations, the old atom costs `b_R/ell`, with
`ell=h R` and `b_R=R^3` for IMO. This tends to zero for sigma<2.
For GHO the additional heavy factor only improves the bound. For KOU,
the off-velocity atom bound is `R^(tau-sigma)`, and the emitted-law
split at `|v|=R^sigma` gives `C+C R^tau(1+log(1/R))`.
The positive kernel core pays the recent and source lower bounds even
when position and velocity observation are correlated.

Thus the positive power source test is at least `c h^(-a)`, and the
positive logarithmic source test at least `c log(1/h)-C`, although both
vanish at the exact source base. All populations and continuations are
actual. The example excludes an inference based only on carrier
geometry, the stable upper bound, moments, or actual marking. It leaves
an argument using the stable lower bound fully open.
