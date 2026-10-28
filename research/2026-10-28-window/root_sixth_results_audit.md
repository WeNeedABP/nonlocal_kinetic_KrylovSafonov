# Sixth root reconstruction: recurrence entropy and the remaining actual-law debt

Date: 2026-10-28. Author: `/root`. Status: active reconstruction record;
the unrestricted authoritative target remains unresolved. This is written
mathematical scrutiny, not formal verification. The exact final source
versions and separate audit files are indexed in SOURCE_INDEX.md.

## R6A1. Log-periodic radial fields really reuse one bounded label

I read LPE in full (`entropy_approximation_log_periodic_entropy.md`,
7889a684e44c9703589e8abe30d22333e194ab45), the complete LPR realization
(`original_classical_log_periodic_realization.md`,
7c4c13f36ccfd97fc72d37da0fc283f02020e3ac), and LPW's full theorem and
strictness argument. The later LPW scope corrections make the chosen
window strictly longer than P0 and state the strictness conclusion with
finite PRIOR-AVERAGED remainder cost. Those corrections are necessary.

For one global period P, the elementary identity q=a+jP decomposes the
radial Levy measure into geometric atomic channels with weights
exp(-sigma(a+jP)). A channel's mass on a fixed-ratio annulus is bounded by
C(1+1/P) times the usual stable scale. The two-edge intermediate-ball
argument turns this into the required short-mark density domination.
For long marks, the same label's cross-scale posterior variance applies
pointwise before summing marks; logarithmic telescoping then integrates
the scale loss. Integrating a over [0,P) gives P(1+1/P), hence a uniform
bound C(1+P0). It would be incorrect to count every phase/radius pair as
a separate independent label. The actual positive full kernel supplies
ellipticity; neither the reference nor a substituted process does so.

The compactness interface preserves ONE deterministic global period.
If P_j tends to a positive P, translated L1 dual tests pass periodicity.
If P_j tends to zero, integer multiples of P_j approximate every fixed
log displacement, so the bounded weak-star limit is angular homogeneous.
The period-zero fiber must mean homogeneity, not the empty identity under
zero displacement. Only a fixed-period fiber is barycentered. Allowing
random unrelated periods at different bases would invalidate this proof.

The explicit finite-fiber mean minimizes the logarithmic-window square
error and gives a jointly measurable reference. Fixed-annulus square
costs are jointly lower semicontinuous in the reference and actual kernel.
Original classical laws are realized at each FIXED exponent before the
outer exponent-zero limit. The microscopic additive-noise cutoff need
not preserve the window hypothesis; each fixed annulus eventually avoids
it. The retained deterministic correction from removing the finite
testing channel has zero posterior displacement and is not charged as an
infinite logarithmic remainder.

These arguments prove the exact classical Holder conclusion in the LPW
class, with the extra global period bound and long-window approximation
budget. They do not prove the unrestricted theorem. In particular every
arbitrary row fits a P0-periodic reference on any interval of length at
most P0, since the phase map is injective there. The proved sufficient
window is existentially longer; choosing a period after the window would
reverse the required quantifiers. Independent full and interface audits
are `counterexample_probe_log_periodic_holder_audit.md`,
`entropy_approximation_log_periodic_entropy_audit.md`, and
`label_rigidity_log_periodic_realization_audit.md`.

## R6A2. General deterministic radial channels and their complexity

I read and reconstructed all of `radial_channel_entropy_extension.md`
(initial frozen version 2a76edc3f9e01af8677fdbdc7f11df06e2387a6f).
The analytic proof uses only a disintegration

    dr/r^(1+sigma) = integral kappa_s(dr) mu(ds),
    kappa_s([R,2R]) <= C_s R^(-sigma),
    integral C_s mu(ds) <= C0,

and one bounded predictable label per channel. Its radial conditional
probability pi_r is deterministic. Posterior displacement of the mixed
reference is bounded by Jensen against pi_r on the SAME actual phase
prior. A state-dependent disintegration would not justify that step.
Short-mark density domination and long-mark variance telescoping depend
only on C_s, so integration in s pays C0. Kinetic dilation preserves C0.

For logarithmic tiles of lengths ell_n <= P0, the channel at normalized
tile phase phi has marks exp(s_n+ell_n phi) with weights
ell_n exp(-sigma(s_n+ell_n phi)). The sum of the lengths of tiles meeting
a unit-size log interval is at most its length plus 2P0. This proves the
shell estimate without a lower tile-length bound or a periodic tiling.

The quantitative limitation is equally important. For N orthogonal
spatial Rademacher labels on disjoint unit log blocks, Bessel's inequality
and the shell estimate give

    (epsilon sqrt(N) - sqrt(E_total))_+^2 <= C M^2 C0.

Here M bounds the channel labels and E_total is the prior-averaged square
approximation error on those blocks. Thus a uniformly bounded channel
cost cannot approximate arbitrary independent full-amplitude radial
activity with error below a fixed fraction of its total variance. This
is a restriction on this entropy mechanism, not a counterexample to the
classical target and not a lower bound for every possible proof method.

The Borel two-frequency warning is also exact. An irrational line in a
two-dimensional torus is a Borel, Haar-null, injective image of the real
line with a Borel inverse. An arbitrary radial coefficient can therefore
be encoded in an arbitrary Borel torus field on that orbit. Haar norms
of the field miss the entire actual coefficient. I read the complete
diagnostic `borel_quasiperiodic_reference_scope_obstruction.md`; its
separate audit and quantitative Sobolev alternative are preserved.

## R6A3. Fixed-smoothing tail estimate for the pending direct closure

The following calculation was reconstructed separately while the direct
conditional-entropy closure was being written. Put

    W_epsilon(r) = integral_epsilon^1 min(1,r^2 h^(-2/sigma)) dh.

For fixed 0<epsilon<1 and small a, and for R>=1,

    integral_0^a W_epsilon(r) dr/r^(1+sigma)
        <= C epsilon^(-(2-sigma)/sigma) a^(2-sigma),
    integral_R^infinity W_epsilon(r) dr/r^(1+sigma)
        <= C R^(-sigma).

Also W_epsilon(r)<=C min(1,r^sigma), uniformly in epsilon. Consequently
a bounded error outside a central logarithmic window of length L has
truncated-smoothing cost bounded by

    C epsilon^(-(2-sigma)/sigma) exp(-(2-sigma)L/2)
      + C exp(-sigma L/2).

A bounded microscopic cutoff contributes at most
C epsilon^(-(2-sigma)/sigma) delta^(2-sigma). Inside the window, a
critical logarithmic square budget B pays the remainder uniformly.
Thus, for EACH fixed epsilon, these tails vanish as L tends to infinity
and delta tends to zero, with no synchronization between L and delta.
The order of limits must be original-classical index first, auxiliary
smoothing epsilon second. I subsequently read the COMPLETE CWH theorem
(`entropy_approximation_channel_window_holder.md`, final
18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04) and UCE interface
(`uniform_conditional_entropy_closure.md`, final
c62c68e07c0ff1aea103ba2bf5902daa6be474ae), and reconstructed their composition.

Continuous bounded past weights with a compact restart cutoff pass under
the tagged path/control limit. Convex entropy lower semicontinuity first
passes the fixed smoothing estimate, then removes smoothing. Arbitrary
past events follow by L1 cylinder approximation and total-variation
convergence of the corresponding occupations. Their positive probability
affects approximation accuracy, never the resulting entropy constant.
Retained controls and optional right-continuous augmentation are treated
explicitly; the density-cylinder contradiction only needs raw deterministic
tag/state entrance events.

Removing the finite testing channel also preserves the estimate without
identifying a coefficient class. If L_t=exp(qt)1_{N_t=0}, then L is a
bounded martingale and, conditionally on a past event E at s, the future
residual law up to s+h is dominated by exp(qh) times the original law
conditioned on E intersect {N_s=0}. The normalization is exact, with no
rare-event divisor. Independent marking reduces its past events to
bounded original-past weights. Entropy under this bounded domination
has the normalized time-mass correction, distinct from physical h.

Repeat conditional entropy closure in the OUTER exponent-zero limit.
The actual immutable-tag law then has uniform normalized conditional
entropy, stable confinement and tagged full support. The saved RCE
density-cylinder contradiction applies. This proves the exact classical
estimate for CWH's supplied measurable window data with bounded channel
cost and square error, even when channel geometry varies across windows
and original coefficients. No geometric closure is needed. Full fresh
audits are `entropy_approximation_channel_window_holder_audit.md`
(c2b38e559a6f92ea1d15acb3a7e87bd4244e8bdb) and
`reset_trace_uniform_conditional_entropy_audit.md`
(7f99515e1f980d1b89c043e311ae26df8fe96a0f). The earlier explicit periodic
control proof is retained as an independent proof of that subclass.

## R6A4. Two precise routes beyond coefficient-class membership

I read the complete `reset_trace_weighted_selector_budget_bridge.md`
(f03f7b1e1fa7f4f51ff9a5cc0ae5673f5dd2db76). For the test-weighted positive
collision density h=(delta_w G)^+ |w|^(-sigma), the exact minimizer under
the constraint integral |k-Lambda|^2 dlog <= B is

    k_B = Lambda - min(Lambda-lambda, tau h).

Pointwise quadratic duality proves optimality. The relevant residual is
the positive part of its Pucci debit MINUS the supersolution's existing
slack. Estimating the full debit without that slack is unnecessarily
strong. A fixed budget gives a uniform actual occupation entropy bound;
Young duality then pays the residual if it tends to zero in the stated
exponential Orlicz sense. The optimizer and implication are proved; the
required PDE estimate for an unrestricted sharp failure family is not.

I also read `label_rigidity_conditional_pair_trace_obstruction.md`
(984b43bfb17bd8acf98fb6fbd81defc50a7ffecc). Uniform integrability of the
conditional mollified rank derivatives on FIRST-PATH TIMES TIME would
give a W1,1 rank trace by weak L1 compactness, hence the saved rank-label
exclusion. Averaged Rice bounds do not suffice: complementary singular
base-4 digit laws have a uniform cross-difference law, and rational
mixtures make both singular laws full-support. Their free two-velocity
kinetic mixture has uniformly bounded averaged mollified Rice densities
but singular-BV rank on every path. It lacks stable velocity production
and is not a target counterexample. The example identifies the exact
conditional information an actual-law estimate must retain.

## R6A5. Scope and continuation

The exact target still has no complete unrestricted proof or admissible
classical counterexample. Finite channel entropy and its window variants
are additional premises. The concrete next full-target work is a bound
for the weighted-selector residual using the sharp profile's source and
supersolution slack, or a conditional/product-space crossing-current
estimate using actual stable production. Generic fixed-time smoothing,
averaged covariance, unconditioned Rice bounds, and unrestricted Borel
quasiperiodic notation have all been ruled out as shortcuts in their
precisely stated scopes.

I also read the full actual-law scalar replacement obstruction LRO and
the exact rank-derivative identity RDM. The former uses one deterministic
log-periodic Levy kernel, Haar velocity modulo a period, and Fejer-source
tests. A bounded nonconstant log-periodic Fourier multiplier has
nonconvergent Cesaro means, whereas the Fourier coefficients of a finite
measure have convergent such means. This forces unbounded L1 scalar
replacement despite small actual one-color source and energy. It lacks
two sharp anchors and a bounded pointwise source, so it is not a target
counterexample. The latter identity isolates the remaining conditional
trace debt as the nonlinear transport term E[Phi'(q_r) partial_x a_r];
the actual positive stable production is retained, but the available
absolute transport estimate loses C/r.
