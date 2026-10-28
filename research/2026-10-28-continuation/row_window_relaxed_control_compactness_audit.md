# Independent audit of row-window relaxed-control compactness

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_window_relaxed_control_compactness.md`, blob
`0dfee25cd2776db1ec0aafe0ca448dabf98a2b7b`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction
of the complete candidate, with MRP3--MRP4 read for the exact path/control
compactness and martingale-passage argument. The RGL application was checked
against this reviewer's separate RGL audit. This is not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** RWC1--RWC5's closure of the actual-law
row-window constraint, plus the conditional logical implication in RWC6.
The construction of a sharp failure family inside the row class is not
provided by this note or certified here. LSP's visible-label theorem and
EAD's entropy theorem retain their own source dependencies and review scopes.

**VERDICT: NO_GAP_FOUND**, in this scope.

## Hypothesis checks

There is one deterministic baseline `a_n` for all rows of the nth actual
law, one fixed finite budget `B`, and window lengths `L_n` tending to
infinity. The row inequality holds simultaneously for all windows outside
one time-probability null set; the stated countable-endpoint construction
gives that interpretation. The velocity multipliers are predictable, even
and bounded between fixed positive constants, with no continuous velocity
martingale and zero symmetric-truncation drift. Initial beta moments are
uniform for one `0<beta<min(1,sigma)`. The retained finite tag is measurable
at time zero in those same filtrations.

The logarithmic measure is dilation invariant. Accordingly, preassigned
kinetic radii can change `a_n(w)` to `a_n(r_n w)` without changing the row
bound or deterministic nature of the baseline. A normalization also has to
satisfy the stated initial-moment hypothesis; scaling invariance of the
row bound alone does not prove that separate hypothesis.

## Most fragile step reconstructed: a pointwise global budget survives

The finite reference measure

    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw

is equivalent to Lebesgue measure away from zero. Its `L1` space is
separable. The bounded even elliptic subset `U` of `L_infinity(m)` is
weak-star compact and metrizable. After one subsequence, the deterministic
baselines converge to a deterministic `a in U`.

Fix `R>1`. For every test `g in L2(A_R,dmu_log)`, the function
`g 1_(A_R) dmu_log/dm` belongs to `L1(m)`: its `L1(m)` norm is the
`L1(dmu_log)` norm of `g`, finite by Cauchy--Schwarz on the finite annulus.
Thus weak-star convergence in `U` gives weak `L2` convergence on `A_R`.
It follows that

    F_R(a,u)=integral_(A_R) |u-a|^2 dmu_log

is lower semicontinuous jointly in `a,u`. The supremum-of-affine-forms
representation in RWC2 also proves this directly with countably many tests.

For all sufficiently large `n`, the annulus `A_R` fits inside one window
of length `L_n`, so `F_R(a_n,k_n(t))<=B` almost everywhere. Retaining the
random relaxed measures `eta_n(dt,du)=dt delta_(k_n(t))(du)` is crucial:
an assertion only about their mean squared energy would not by itself
give the desired almost-sure row bound after conditioning on history.

Joint convergence of the random measures and deterministic baselines gives
weak convergence of the finite measures

    Pi_n=E integral delta_(a_n)(da) eta_n(dt,du)

to `Pi=E integral delta_a(da) eta(dt,du)`. For each continuous bounded test
on `U x U`, this follows from continuity of integration against `eta` and
boundedness. Each measure has the same total mass `T`. The sublevel set
`C_R={F_R<=B}` is closed, so the closed-set Portmanteau inequality reads

    T=limsup Pi_n(C_R) <= Pi(C_R) <= T.

Hence the limiting random control measure gives zero expected mass to
`C_R^c`, and therefore zero mass almost surely. Intersect over integer
`R>=2`. These annuli exhaust all nonzero increments monotonically. Tonelli
and monotone convergence now yield

    integral |u-a|^2 dmu_log <= B

for `eta`-almost every `(t,u)`, almost surely. The bound is `B`, rather
than a multiple growing with the number of annuli, because every fixed
annulus already has the same bound before the limit. The order of limits
in the candidate is correct: fix the annulus, pass `n`, then exhaust it.

For the predictable barycenter `k_t=integral u q_t(du)`, annular Jensen
gives the same bound on every annulus. A second monotone limit proves
the global row constraint almost everywhere in time and probability.
Optional conditional averaging on `(t,Z_t)` is another Jensen contraction;
it is not a claim about Markov uniqueness.

## Actual-law compactness and martingale passage

The required path tightness can be checked without regularity of the
controls. Split jumps at size one. Small compensated jumps have bounded
quadratic-variation rate, while large jumps have bounded rate and finite
beta moment. Since `beta<1`, the beta power of a finite sum is at most
the sum of beta powers. This gives uniform moments of the phase supremum
on the finite horizon. Splitting instead at a multiple of `r` gives, at
bounded stopping times, an increment-probability bound
`C h r^(-sigma)` over time `h`. Symmetry removes annular drift. These
bounds give compact containment, Aldous tightness and no deterministic
jump times in the limit. The position processes are their transport
integrals and remain continuous.

The space of relaxed control measures with time marginal `dt` is compact.
Joint tightness therefore retains the entire tagged path and control
measure. For a smooth compactly supported phase test, its controlled
generator is bounded and jointly continuous in the state and weak-star
control. The normalized second difference belongs to `L1(m)`, continuously
in the state, by the quadratic small-increment bound and integrable tail.
The transport part is bounded because of the test's compact phase support.

Under a Skorokhod representation, path convergence holds at almost every
time. On the compact range of a convergent path, generator continuity is
uniform over `U`. The difference of the integrands evaluated at the two
paths tends to zero in time integral, since every `eta_n` has time marginal
`dt`. The remaining integral against the weakly convergent relaxed measures
converges because its only time discontinuities are the countably many
jumps of the limiting path, a set of zero mass for every such measure.
The same argument permits bounded continuous tests of past path/control
restrictions and the initial tag. At deterministic times the restriction
of `eta` has no boundary atom; the path has no fixed-time jump. A countable
core and monotone class give the martingale problem in the joint natural
filtration.

For each continuous test on `U`, left time averages of the accumulated
control measure are predictable and converge almost everywhere to its
time derivative. Taking a countable separating family constructs the
predictable disintegration `q_t`. Refining finite partitions of the finite
increment-measure space gives a jointly measurable representative of its
weak-star barycenter. Evenness and the interval bounds are preserved.
Thus the characteristic kernel is an actual predictable multiplier, rather
than merely a formal averaged operator.

Localized coordinate/product tests and tests away from the jump diagonal
identify the characteristics. The uniform bound
`integral_(|w|<epsilon)|w|^2 k nu <= C epsilon^(2-sigma)` tends to zero,
so small jumps cannot create an extra Brownian covariance. Symmetry and
the generator identify zero symmetric drift. The transport integral passes
under the same path convergence. No uniqueness or Markov-selection result
is used.

## Channel removal and the conditional application

For the finite deterministic testing channel, set
`j(w)=J(w)|w|^(d+sigma)`. Subtracting it from both `k_n` and `a_n` preserves
their difference exactly, and changes the lower ellipticity bound only
from `lambda` to `lambda/2`. Its no-selected-jump likelihood is bounded
on the fixed horizon and has conditional mean one given initial data;
the finite tag and initial law are therefore retained. Uniform tightness
passes under this uniformly bounded change of measure. One must retain
the shifted baseline; the channel's limiting nonzero size at large
increments would otherwise have infinite global logarithmic square cost.

Adding the baseline/control variables when extracting LSP's subsequence
does not invalidate its tagged-path conclusion. Thus, if an actual family
already satisfies both LSP1 and RWC1, the same subsequence can carry the
visible label and the global row constraint. The separate RGL theorem,
conditional on EAD, then excludes that family. RWC6 states precisely this
conditional implication and leaves the original-classical realization
bridge unpaid.

## Issues and repairs

No material gap or repair was found. This audit does not supply the initial
sharp family, and it does not permit replacing a single deterministic
baseline by a history-dependent one. The result remains conditional on
the exact input laws satisfying RWC1.1; a selector obtained from an
unrestricted extremal operator does not automatically do so.
