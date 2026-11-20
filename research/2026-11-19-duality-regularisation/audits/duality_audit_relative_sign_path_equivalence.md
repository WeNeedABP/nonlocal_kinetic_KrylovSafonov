# Independent audit: relative sign action and a common terminal component

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

CANDIDATE_VERSION: `../notes/mollification_relative_sign_path_equivalence.md`,
Git blob `5769a666ea8dd0ae5c56fc226b76b6c9ae0417be`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, its
complete remaining-time smoothing input
`mollification_remaining_time_stable_smoothing.md`, blob
`c4d19502b439f8e5c936203ae15d5316093458c6`, and the matching independent
audit `90f82f2b13da1e0808a9772a3ac2674f6fb60d85`. Reconstructed the
full-mark integrals, likelihoods, terminal extension and common-component
calculation directly. Reopened the Hou--Zhang primary theorem at
<https://arxiv.org/html/2410.18614v2> on this date, checking Theorem 1.1,
equations (1.12)--(1.14), for the compact reference lower bound and the
explicit small-time power. The inherited contact/source premise is
retained as such; this audit does not replace it with an original-center
source.

SCOPE_CHECKED_AND_NOT_CHECKED: P1--P16, at fixed declared source, metric,
smoothing and native parameters, including the SAME globally specified
union-feedback row for both entrance populations. The stopped source
inequality and full-law continuation are different operations and remain
so here. The result does not assert full-horizon equivalence to the
reference, terminal density, an outer-native terminal trace, or that its
common mass dominates the original receiving/source losses.

VERDICT: **NO_GAP_FOUND in this stated auxiliary scope.** This is an
independent mathematical reconstruction, not formal verification.

## 1. Relative curvature and the two complete radial integrals

The positive floor and cap give V>=(Sc)^beta before T, since ST<M/2.
The relative directional kernel derivatives pass through convolution
with the nonnegative F. Along |w|<=l, the first derivative gives a
bounded ratio on the receiving segment; the second then yields
`|delta^2 V|<=C V |w|^2/l^2`.

The sign loss is bounded by the minimum of this curvature and eV.
Splitting at `|w|=sqrt(e)l` gives

    int min(CV |w|^2/l^2,eV) |w|^(-d-sigma)dw
                  <=C V e^(1-sigma/2)l^(-sigma).

Both the interval between sqrt(e)l and l and the entire exterior
tail are included. Similarly the squared row perturbation is bounded
on the inner ball by
`C min(1,|w|^4/(e^2 l^4))`; splitting at sqrt(e)l and retaining the
outer tail gives `C e^(-sigma/2)l^(-sigma)`. Thus P5 and P6 have the
stated powers, for every sigma<2. The cap M does not enter these
relative bounds.

With e=e0(c/T)^k, integrability of P5 requires exactly
`k(1-sigma/2)>r sigma`, which is P7. The logarithmic factor is harmless
after this strict positive power. On t<=T/2 the remaining age c is
between T/2 and T, so P6 integrates to `C D0 e0^(-sigma/2)`. The
full reaction integrates to `C D0 e0^(1-sigma/2)`. Eliminating e0
from a prescribed small reaction budget gives P16 with the stated
exponents. This is a sufficient certificate, not an action lower bound.

## 2. Preterminal change of measure

On each fixed preterminal interval the deterministic quadratic-action
bound and the strict lower bound on q/b imply that the finite-annulus
likelihoods have uniformly bounded second moments. All likelihoods are
formed using the SAME reference canonical path and the SAME predictable
feedback; only the mark integral is truncated. Their omitted-core
quadratic integral tends to zero, uniformly in the sender on this
preterminal interval, by the |w|^2 curvature estimate. The stochastic
integrals and their exponentials therefore converge in L2 after the
usual localized product estimate. The finite logarithmic quadratic
variation and 1+theta bounded away from zero give strict positivity.

For the inverse likelihood under the reference measure, the jump
product rule has drift

    L^(-1) theta^2/(1+theta) b(t)nu(dw)dt.

Localization, Gronwall and Fatou give P11. This argument does not
mistake inverse expectation under the tilted law for inverse expectation
under the reference law; the latter is the quantity needed later.

Tilting gives compensator q nu. The possible small-jump velocity drift
correction is the symmetric annular integral of w(q-b), which is zero.
On a fixed preterminal interval it also has an absolutely convergent
small-mark interpretation because q-b=O(|w|^2). Large jumps retain
their ordinary uncompensated convention; no first moment at infinity
is assumed. The physical relation X'=V and the absence of continuous
velocity noise are preserved.

Conversely, under any q-law, the inverse row change b/q-1 has the
same deterministic finite quadratic-action bound up to the fixed
ellipticity constants. It returns the unique additive reference law.
The likelihood is a functional of the canonical phase path and its
jumps, so this proves law uniqueness on every preterminal interval,
not pathwise uniqueness of a driving-noise realization.

## 3. Terminal law and common continuation

The consistent preterminal laws have a well-defined terminal left
limit. One can see this directly from the uniform characteristics:
there are finitely many jumps above unit size on a finite interval,
and the compensated smaller-jump martingale has bounded integrated
second characteristic. Its terminal martingale limit is finite.
The integral of V defines the terminal X. Defining the value at T
by these left limits gives no deterministic-time jump, and the
martingale problem extends through T by the same bounded test and
characteristic limits. Hence uniqueness of all preterminal restrictions
also fixes the terminal law, even when the reference likelihood has
no integrable full-horizon limit.

At each deterministic restart before T, the conditional law solves
this same uniquely specified feedback martingale problem. It gives
the common transition kernel used to propagate a common component.
Only this deterministic-time consistency is needed; a strong Markov
selection or strong solution is not silently imported.

## 4. Reference overlap and its inverse-moment transfer

The deterministic reference row b=m+a splits into a constant isotropic
stable kinetic process and an independent nonnegative-intensity
remainder. The remainder has a uniformly positive mass in a fixed
compact set. The primary homogeneous heat-kernel theorem gives a
positive lower density on the corresponding compact difference set.
Its profile N_(d+sigma) is bounded below by
`(1+|z|)^(-2(d+sigma))`. Applying the kinetic scaling on a fixed
physical compact gives precisely the crude power

    2(d+sigma)(1+1/sigma)-d-2d/sigma=d+2sigma+2,

so P13 follows, with constants depending on the declared entrance
compact. No time-dependent version of the primary theorem is used.

If r_i is the endpoint likelihood, conditional Jensen gives
`E_reference[1/r_i(Z_t0)]<=E_reference[1/L_t0]`.
Using each reference lower component beta0 nu0 then yields
`int 1/r_i dnu0<=beta0^(-1) exp(C A_I)`. At the displayed threshold
delta0, each bad set has nu0-mass at most 1/4. Their complement has
mass at least 1/2, and BOTH actual endpoint laws dominate
`delta0 beta0 nu0` there. Its mass is exactly the lower bound
`beta0^2 exp(-C A_I)/8` in P14.

Propagation by one common terminal transition kernel preserves this
mass, even if its terminal image is singular. Separate row choices
would not supply that common kernel; the candidate explicitly requires
the same union row. The entire q-law is continued after the source
stop, while the source estimate is merely stopped. These choices are
compatible and are necessary for the terminal common-component claim.

## 5. Source and scope boundaries

The row change adds only the multiplicative P5 source to the already
retained focusing source and averaged original contact costs. Discounting
by its finite integral gives P9. Literal exit values and the original
noncompact-copy cutoff charge remain present. Allowing fixed M>1 changes
the inherited metric reaction but not the relative sign estimates.

Nothing in the likelihood argument bounds the probability of wrong
original colour by the exponentially small common mass. In particular
the ST source and the metric/source/action parameter dependence survive.
The candidate accurately retains this calibration and native-trace
obligation. No target resolution follows solely from preterminal law
equivalence or from a positive terminal common component.
