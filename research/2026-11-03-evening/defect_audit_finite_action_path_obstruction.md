# Independent reconstruction of the finite-response path-action obstruction

Date: 2026-11-03. Auditor: `/root/defect`.

CANDIDATE_VERSION: `comm_pointwise_finite_action_infinite_path_obstruction.md`,
Git blob `298984937fddb61be67643b08572b799661d9cf1`.
Required construction read completely:
`comm_profile_exact_finite_action_row_replacement.md`,
Git blob `19a38ef821bd3290851340dae72244961578fe2e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent mathematical
reconstruction from the complete written sources in the shared workspace.
The calculation below is not a formal proof-assistant certificate.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Finite-response selector

The full and truncated support functions `N(zeta)=int|zeta.G|` and
`N_n` are norms on their essential response spans. Finite-dimensional
compactness gives uniform tail control on the unit sphere. The strict
amplitude slack therefore places the desired moment inside a finite
cutoff response body. The clipped quadratic dual is coercive on that
span; its minimizer gives the exact bounded response and is the unique
minimum-`L2` correction. The normal direction is immaterial.

The countable rational support tests give a measurable first admissible
cutoff. Adding a strictly convex quadratic penalty, selecting rational
approximate minimizers, and letting the penalty decrease gives a
measurable minimum-norm dual minimizer without choosing a varying-rank
basis. Evenness follows directly from the formula. All kinetic response
integrals are absolutely convergent because the even increments are
second order at zero and the profile is bounded at infinity.

Exact preservation of `Lf` and `L(f^2)` gives the pointwise bracket
identity. It does not equate expectations under different laws, and
the source-dependent positive cutoff gives no path budget. The stated
all-tuples equivalence with the pointwise-cutoff subclass retains the
once-enlarged ellipticity tuple and the unchanged original solution.

## 2. Required action and smooth accumulating cores

At a cosine core the first response is proportional to
`cos(theta)(cos(omega w)-1)`. Its squared-response ratio is exactly a
fixed constant times `omega^sigma`, independent of amplitude and of
every nonzero phase factor. At a zero of `cos(theta)`, the `f^2`
response has frequency `2omega` and nonzero phase factor. Therefore
the action lower bound holds at EVERY source velocity. The same
response and the finite tail mass give the necessary cutoff upper
bound `delta<=C/omega`.

The disjoint spatial bump derivatives decay like
`2^(-n^4+jn+kn^2)`. They extend smoothly and flatly through their
accumulation point, uniformly over all receiving velocities. The
forcing is bounded on the original `|v|<1` equation domain. The core
action integral diverges because `sum 2^(-n+sigma n^2)=infinity`.

The stable maximal estimate is valid for each supplied original law
with even bounded jump compensator: exclude large marks and control
the remaining compensated small-mark martingale by its square
bracket. On the positive-probability bounded-velocity event, position
is strictly increasing and spends at least length divided by maximum
speed in every core. All cores lie inside the stated interior phase
box. Thus infinite path action follows without any density assumption.

The nonflat example is separate. At its limiting source the sine
profile has positive jump energy but zero first even response. The
second response remains nonzero; the tiny neighboring even modes
force collapsing cutoffs. The claim is a cutoff/rank obstruction,
not the whole-path conclusion of the first example.

## 3. Actual realization of the finite-action row

For PFO5--6 the final candidate explicitly fixes original bounds
`[1,3]`, `kappa=1`, reference `a0=2`, and enlarged bounds
`[1/2,7/2]`. This is sufficient for the claimed example and ensures
the symmetric correction box stays positive. An earlier unrestricted
positive-parameter reading of that symmetric-box invocation was
identified during review and repaired. PFO1--4's arbitrary distinct
positive-parameter obstruction is unaffected.

The scaled once-selected correction matches both cosine frequencies
on every bump, including their transition regions, because amplitude
factors cancel. Its action is finite at every source and has the
stated `omega_n^sigma` scale.

In the positive-velocity space clock, the tail inverse map pushes
the stable mark measure exactly to `k_hat(x,w)/v` times that measure.
Uniform positive tail bounds give `F=O(|z|)` and a uniform Lipschitz
constant `C|z|` in velocity after clamping to a positive interval.
These facts use no spatial regularity of the Borel coefficient.
Small marks admit the usual direct `L2` Picard construction; large
marks have finite count and are interlaced. Symmetry eliminates the
drift difference between the mark truncations.

The increasing clock `dt=dq/W_q` then has inverse `dq=V_t dt`.
It yields the stated ORIGINAL physical compensator and `X'=V`
through the genuine velocity stop. The crossing event has positive
probability by the same small-mark maximal estimate. No post-stop
continuation has been used. This proves an actual stopped realization
with finite action at every source and infinite path action with
positive probability.

MOST_FRAGILE_STEP_RECONSTRUCTED: the inverse-tail pushforward,
its velocity Lipschitz estimate, and the physical time change were
rederived explicitly; the stopping and symmetry truncation terms
were retained.

SOURCE_AND_HYPOTHESIS_CHECKS: the supplied additive kernel, smooth
profile, bounded original forcing, fixed contrast enlargement,
prescribed-reference quantifier, and interior crossing geometry were
checked. The original constant row remains an action-zero alternative
reference. No optimized-reference or normalized sharp-family
counterexample, general rough-law existence theorem, or target
resolution is claimed.
