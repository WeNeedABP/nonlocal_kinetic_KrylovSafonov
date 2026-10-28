# Adversarial audit of angular control retention and radial-window closure

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the changed angular-control interfaces and
their RWV composition, with the exact proper-class scope below.

Frozen sources read:

- `original_classical_angular_row_budget_realization.md` (AOC),
  `a3f4a9886ab4fb8fa37928281a8c32f70c542f99`.
- `entropy_approximation_radial_window_variance_holder.md` (RWV),
  `dcb5eaffe46c3680088b57c524be6320218c0a7b`.
- `entropy_approximation_angular_remainder_entropy.md` (ARE),
  `80f27c89b8ba4381093aac254b18ec0273b12e6d`.
- Scalar OCM's fixed-lambda actual-law/null-set construction and
  paired-control passage were reopened in
  `original_classical_row_budget_martingale_realization.md`.

Scope of this audit: the new angular control topology, measurable radial
means, original-law preservation, inner/outer limit order and exact
communication interface. It uses the separately audited original OCM
test-martingale/color estimates and ARE entropy theorem. It does not
present those inherited analytic derivations as newly independently
re-proved here. ARE's fresh full audit is
`entropy_approximation_angular_remainder_entropy_audit.md`
(019062950067555a00ae8b3946d7a0da48677c97).

## 1. Optimized windows and original normalization

At each base and direction, the radial average over one log window
minimizes squared error. Expanding the square gives the exact variance
identity with the extra nonnegative term L||C-A_mean||_L2(sphere)^2.
No measurable optimizer theorem is needed. Fubini supplies the joint
measurability of the mean, and the bounded kernel gives continuity of
the optimized cost in the log-window center. Rational centers suffice
to define a Borel good-base set.

Kinetic dilation shifts log radius and leaves direction and dq dtheta
unchanged. Therefore the all-window condition survives normalization,
after which ONE central-window mean is chosen. The means before and
after normalization need not agree. AOC correctly requires only that
central-window bound for the subsequent realization. A bound on a
longer window also bounds any shorter window by using the longer mean
as a competitor before minimizing, so RWV's failure classes are nested.

## 2. Actual finite laws keep the original equation

The angular reference is only an additional control coordinate; it is
not inserted into a state-dependent infinite-activity small-jump SDE.
The actual approximation uses the original repaired k above delta_j
and the FIXED lambda below it. Individual classical Hessians choose
delta_j so the test-generator error vanishes. The finite cutoff need
not satisfy the central-window or global angular remainder budget.

The scalar OCM null-set payment remains valid without alteration:
between finite proposal times the additive truncated stable kinetic
noise has a smooth phase density at every positive duration, by its
integrable characteristic function. Conditional on the last proposal,
future additive noise is independent and has a positive time to act.
Thus every fixed-j conservative law has phase density at every positive
time; Fubini pays all joint PDE and representative-repair null sets.
No uniform entropy bound for these finite laws is assumed.

The angular field is reset to lambda on the same exceptional/outside
bases as the multiplier. Polar increment-null repairs do not alter its
variance integrals. All original stopped-test source, overshoot and
square-uniform-integrability estimates depend only on the actual stable
bounds and the original classical test, so adjoining the angular
coordinate does not change those estimates.

## 3. Angular topology and the closed pair constraint

The bounded even angular functions form a weak-star compact metrizable
set because L1 of sphere surface measure is separable. The same is
true for the stable multiplier control space based on the finite
measure m=(1 wedge |w|^2)nu. Their PRODUCT is compact metrizable.

For a fixed compact log annulus E_R, lifting A(theta) to A(w/|w|)
is weak-star continuous. Pairing against psi(w) is exactly pairing A
against the angular L1 function

    theta -> int_(-log R)^(log R) psi(exp(q)theta)dq.

Fubini proves its integrability. A weak-star k test on the same annulus
is also legitimate in the m topology after multiplying by dmu_log/dm;
its L1 norm is precisely the original annular L1 norm. Thus paired
weak-star convergence implies weak L2 convergence of k-A(theta) on
E_R. Its squared norm F_R is jointly lower semicontinuous AND convex.
This is the correct topology; neither pointwise angular convergence
nor separate unrelated reference/kernel subsequences are used.

For every fixed R, eventually the central window contains E_R and
delta_j<1/R. The actual cutoff therefore agrees with the original
coefficient throughout E_R, giving F_R<=B for every actual paired
control. Closed support constraints survive the relaxed-control limit.
Intersecting over integer R and exhausting the annuli gives the global
angular remainder bound. There is no need to coordinate delta_j with
the much smaller exp(-L_j/2).

## 4. Predictable barycenters and actual characteristics

The maps from base points into angular/kernel weak-star coordinates
are measurable because countably many L1 dual evaluations generate
the bounded weak-star Borel structures. Evaluation at elapsed time
and the left-limit phase gives predictable controls.

After predictable disintegration, the barycenters are defined through
dual tests, not ill-defined point evaluation of L-infinity classes.
Nested finite antipodally compatible partitions give bounded jointly
predictable representatives by martingale convergence. On each annulus,
Hilbert-space Jensen applies to the linear difference k-A(theta), so
the barycenter still has F_R<=B. Annular exhaustion gives the exact
global bound with the same B.

The controlled generator only depends on k, so its inherited joint
continuity in phase and weak-star kernel automatically extends to the
larger paired space. The time marginal remains dt, and past tests retain
the initial tag and control history. The unchanged OCM passage therefore
gives the actual jump compensator and exact sharp-profile martingale.
The uniform small-jump second moment tending to zero still excludes
an added continuous velocity covariance. No common state-only Markov
kernel is inferred from a predictable barycenter.

## 5. Outer limit and the exact residual representation

For EACH fixed alpha, the original failures first have L_j tending to
infinity, then STF/AOC produce the exact profile martingale with global
budget B and the uniform small-alpha color bounds. Only after completing
that construction may alpha tend to zero in LSP. This is the correct
order; there is no variable-alpha Arzela compactness shortcut.

Retaining the ORIGINAL paired angular/kernel controls through the outer
limit preserves all the same closed convex F_R constraints. Removal of
the fixed testing channel J gives

    k_res = A(theta) - j(w) + r(w),
    int |r(w)|^2 dmu_log <= B,

with full residual stable bounds lambda/2 and Lambda. The deterministic
correction -j is kept separate. It cannot generally be absorbed into
the radius-independent angular field, but ARE explicitly permits it
and its posterior displacement is zero. Conditional averaging of the
angular field preserves radius independence; Jensen preserves the
remainder budget. Hence ARE6 applies to the ACTUAL LSP residual law
and excludes its nontrivial spatial tag.

## 6. Failure quantifier and resulting scope

If every finite window class lacked every positive uniform Holder
estimate, then for each fixed small alpha, STF2 allows the required
original failures with L_j tending to infinity and divergent weighted
same-time seminorm. The preceding inner construction and then outer
tag contradiction therefore prove existence of one finite sufficient
L_* and one positive exponent. This argument does not require an
unjustified uniform estimate on the prelimit angular cutoff laws.

The theorem allows arbitrary measurable dependence on base, direction
and chosen window. Only optimized radial variation is restricted. Pure
angular kernels have zero cost, while full-amplitude radial oscillation
whose optimized cost grows proportionally to window length remains
outside the theorem. The exact unrestricted research target is not
resolved by this proper-class result.
