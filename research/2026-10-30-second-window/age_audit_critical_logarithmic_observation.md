# Independent reconstruction of the critical logarithmic observation threshold

CANDIDATE_VERSION: `root_critical_logarithmic_path_observation.md`, Git blob
`2bda50e7d8f4fc92312e9e68dbccea78389e5909`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/age_entropy`, a separately spawned
worker, read the complete frozen proof and its CBP predecessor and
reconstructed the changes of law, time-zero trace, observable filters,
tail estimates, and product-law singularity argument. This is mathematical
review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The general nondecreasing-radius observation
theorem, its first/iterated logarithmic sufficient schedules, and the exact
first-log threshold for the stated weighted-Brownian observation of two
distinct additive scalar stable laws in dimension one. No original Holder
theorem, raw-path equivalence, unblurred source entropy, or classifier
stability is proved or imported by this audit.

VERDICT: NO_GAP_FOUND.

## 1. General radius and the zero-age Cameron--Martin trace

For nondecreasing `r`, the small martingale and its kinetic integral satisfy

    E|M_t|^2<=C t r(t)^(2-sigma),
    E|D_t|^2<=C t^3 r(t)^(2-sigma).

With `g=sqrt(t)r(t)`, the two terms in `(D/g)'` each have square expectation
bounded by `C(1+L^2)r(t)^(-sigma)`. This uses
`|g'/g|<=(L+1/2)/t` exactly; there is no unrecorded power of `t`.
Their integral is finite under the candidate's `Q_r(T)` premise.

Finite derivative energy gives a finite trace at zero. The additional
bound

    E|D_t/g(t)|^2<=C t^2r(t)^(-sigma)<=C t Q_r(t)->0

identifies that trace as zero. The inequality uses monotonicity of `r`
in the correct direction. Thus the conditional Brownian shift lies in
`H0^1`, not merely a locally defined derivative space.

The scalarization has finite integrated active intensity, uniformly bounded
positive likelihood ratios, and both relative entropies bounded by `C Q_r`.
Compensation changes occur only on finite annuli; their odd integral is
zero. Absolute time integrability follows from the active-rate bound on
marks below one and boundedness of `r(T)` on the remaining finite annulus.
The proxy's new small noise is independent of the original path, so the
union with the original scalarized large PRM is genuinely scalar under
the changed law. No false independence of the original small noise is used.

The two augmented entropy chain rules therefore pay the entire observation
path. Projection preserves equivalence. For the derivative statement,
`r=o(t^zeta)` and the dyadic Brownian bound
`B_t=O(t^(1/2-epsilon))`, with `epsilon<zeta`, give
`r B_t/sqrt(t)->0`; cadlag velocity gives the same original right derivative.

The critical schedule has

    Q_r(T)=epsilon^(-sigma)
       ell(T)^(1-b sigma)/(b sigma-1),

when `b sigma>1`. The iterated-log integral is also exactly the one stated.
The sufficiently small horizon ensures positivity of `r'`; constants are
allowed to depend on the fixed structural parameters and derivative bound.

## 2. Four-time extraction of independent coordinates

Put `H*=1+1/sigma` and `beta=H*-1/2>1`. At the four times
`t_n,2t_n,3t_n,4t_n`, the three equations

    sum c_j=0,       sum c_j u_j=0,       sum c_j g(t_n u_j)=0

with `c_4=1` uniquely determine bounded coefficients for large `n`.
After normalization, the limiting matrix has rows `1,u,u^beta`; strict
convexity of `u^beta` makes its determinant nonzero at three distinct
positive points. The limiting vector is therefore finite.

The first two equations eliminate the whole preinterval kinetic state:
`X_(t_n)` and `(t_j-t_n)V_(t_n)`. The third eliminates the common
Brownian value `B_(t_n)`. The remaining quantities depend only on the
stable and Brownian increments on `[t_n,4t_n]`. These intervals are
disjoint because `t_n=5^(-n)`. Hence the extracted coordinates are
independent under either additive multiplier, despite accumulation at zero.

For the stable part the normalization exponent is

    1+sigma(1-H*)=0,

so the characteristic exponent is exactly `a c_sigma A_n|xi|^sigma`.
For the Brownian part, `beta+1/2-H*=0`, leaving exactly the displayed
variance `epsilon^2 ell(t_n)^(2b)D_n`.

On `(3,4)`, the last coefficient alone remains. Thus `A_n` is bounded
below by `int_3^4(4-u)^sigma du`, and `D_n` has a positive lower bound
from its last Brownian increment. Bounded coefficients give upper bounds.
After division by `A_n^(1/sigma)`, the identical deterministic noise
amplitudes under both laws satisfy `M_n~c n^b`.

## 3. Hellinger separation, including the endpoint

For `b<=0`, the two fixed-frequency cosine expectations tend to different
limits. The bounded-test Cauchy--Schwarz inequality gives a fixed positive
Hellinger deficit. This includes both zero limiting observation noise and
a positive finite limiting noise amplitude.

For `b>0`, choose `delta>0` with

    a(1+delta)^(-sigma)>a0(1-delta)^(-sigma).

The Gaussian exceptional event at threshold
`delta sqrt(K log M_n)` is `o(R_n^(-sigma))` when
`R_n=M_n sqrt(K log M_n)` and `K delta^2/2>sigma+1`.
The two triangle-inequality tail sandwiches then give positive constants
`c,C,eta` such that

    c R_n^(-sigma)<=q_n<=p_n<=C R_n^(-sigma),
    p_n/q_n>=1+eta

for all large `n`. Thus the binary tail-event affinity deficit is at least
`c R_n^(-sigma)`. Discarding information increases affinity, so this
lower bound also applies to the full scalar observation.

The sum to check is exactly

    sum n^(-b sigma)(log n)^(-sigma/2).

It diverges if `b sigma<1`. At `b sigma=1`, it still diverges because
`sigma/2<1`. This is the decisive endpoint calculation; replacing the
stable tail by a central Gaussian approximation would not justify it.

Independence makes finite-coordinate affinities multiply. Once they
tend to zero, choose a subsequence of likelihood tests with summable
total errors. Borel--Cantelli produces an infinite-coordinate event of
probability one under one law and zero under the other. Pulling it back
through the measurable four-time filters proves observed-path mutual
singularity. This is stronger than merely proving infinite relative
entropy, and the candidate establishes the stronger claim correctly.

## 4. Stable-tail proof and scope checks

The candidate's elementary tail proof is sufficient. At cutoff `eta R`,
two or more large jumps have probability `O(R^(-2sigma))`. The small
compensated part has variance `O((eta R)^(2-sigma))`; its error probability
at `delta R` is `O(eta^(2-sigma)delta^(-2)R^(-sigma))`. When exactly one
large jump occurs, independence improves the simultaneous small-error
term to `O(R^(-2sigma))` for fixed `eta,delta`. First letting `R` grow,
then `eta` decrease, then `delta` decrease yields the stated linear-in-`a`
tail coefficient. The argument works at every `0<sigma<2` with the
consistent symmetric compensation convention.

The positive theorem concerns arbitrary existing controlled rows. The
negative theorem needs only two additive rows and dimension one, exactly
as stated. Neither turns a Borel physical-time label into a label of the
noisy observation. The observed noise preserves the initial derivative
but is present at each positive time. The original target, recent-base
uniform-integrability obligation, and singular-source trace remain open.

ISSUES: None found in the frozen scope. The endpoint and the source-application
limitations must remain in every summary.

MOST_FRAGILE_STEP_RECONSTRUCTED: The independent filtered coordinates and
the stable-tail Hellinger series at `b sigma=1`.

SOURCE_AND_HYPOTHESIS_CHECKS: The proof is self-contained apart from the
preceding CBP finite-rate likelihood/conditional Gaussian shift, which was
also read and reconstructed. No external regularity result is invoked.

## 5. Bounded-jump corollary independently checked

UPDATED_CANDIDATE_VERSION: `root_critical_logarithmic_path_observation.md`,
Git blob `cec9c7659e73bcfadecca0067cb9253aa0b2edbf`, adds section 8.
The earlier sections retain the scope audited above.

The bounded-jump extension is valid. For an additive scalar stable law,
conditioning on no jump with `|w|>R0` during a fixed finite horizon has
strictly positive probability. The independent small-jump component is
unchanged, and the finite annular compensation is zero by evenness.
Thus the conditional law is exactly the scalar law with marks restricted
to `|w|<=R0`. Adding the independent Brownian observation preserves
domination of its observed marginal by the full observed marginal.
The disjoint measurable observed carriers constructed in sections 4--5
therefore also carry the corresponding two truncated laws. This proves
the same singularity conclusion without claiming equivalence to the
unconditioned full law.

For the positive comparison, on a small horizon with `r(T)<R0`, scalarize
only the deterministic annulus `r(t)<|w|<=R0`. Its active-rate entropy is
bounded by the same `C Q_r(T)`. The added scalar small noise and retained
scalarized annulus form exactly the scalar law on the SAME truncated
support. The identical Cameron--Martin argument applies. No stable lower
bound beyond `R0` is used or asserted.

EXTENDED_VERDICT: NO_GAP_FOUND. GMS's bounded-jump moment reduction does
not remove this observation-protocol threshold. This corollary remains
separate from raw spatial-label rigidity and the original target.
