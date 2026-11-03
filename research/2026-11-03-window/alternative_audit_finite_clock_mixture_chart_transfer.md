# Independent audit: finite-clock mixture chart transfer

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND in the stated scalar, conservative, no-fidelity-death, positive-age-buffer scope.**

Audited complete candidate:
`pairing_finite_clock_mixture_chart_transfer.md`,
Git blob `cbfe557ea3e55d2d4292d04f6a526e060bfdd828` (MCT).
Re-read complete MC,
`../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md`,
`ca74c551d2bc91ec3c3e46a48b05ecfc784914e8`,
and the relevant complete source/current construction in BCM,
`alternative_finite_clock_broad_cohort_mixture.md`,
`207d3b3f9874271190e66aa64703f9c5b06465f9`.
The actual fixed-time PTC conclusion is the inherited original-law
positive-age concentration bound; no such bound is asserted for a
changed residual law.

## 1. The injective Lipschitz pushback lemma is sufficient

For a compact normal 1-current T, finite mass and boundary mass give
continuity of T(f dg) under UNIFORM convergence of g when f is one
fixed Lipschitz function. Indeed the normal-current Leibniz identity
writes it as boundary(T)(fg)-T(g df). This is the feature needed in
MCT2; no uniform derivative bound on the approximating inverse
coordinates is needed.

If G is Lipschitz and injective on the relevant compact, its inverse
there is continuous. Uniform smooth approximation on the compact
image supplies psi_n with psi_n composed with G tending uniformly
to the source coordinate y_j. The zero pushforward annihilates
T((phi composed with G)d(psi_n composed with G)); the preceding
identity then annihilates T((phi composed with G)dy_j). Smooth phi
are uniformly dense on the compact image, and inverse continuity
makes these pullbacks dense in continuous functions on the source
compact. All component measures of T vanish. Cutoffs outside the
compact make every displayed test admissible without altering its
action. This proves the lemma for general normal 1-currents, not
only rectifiable currents.

The application has injectivity on a neighborhood of the relevant
supports: the retained physical compact is strictly inside a regular
buffer, its continuous forward image lies in the open chart image,
and the inverse is genuinely one-to-one there. No completed source
atom or exterior free-extension fiber is being admitted to that set.

## 2. The continuous forward map and common clock are paid

At deterministic positive time the original spatial law is atomless
by PTC. Original paths are stochastically continuous at deterministic
times since their jump compensator has an absolutely continuous
time marginal. Bounded-readout CDFs are therefore jointly continuous
in time and position. For each fixed eta the same argument applies
to the age-weighted law: its pathwise supremum is integrable, it has
no fixed-time source jump, and its position marginal is absolutely
continuous with respect to the original marginal.

BCM gives source variation at most 2 dt and unit phase mass. Together
with the even full-row generator bounds for bounded C2 velocity
readouts, these give one common beta=C dt and hence one common
regular MC clock. The cumulative balance premises are supplied by
BCM's actual path product and local-flux construction, not inferred
from mass conservation alone.

The observed maps converge uniformly on retained compact sets to
these continuous CDF maps. MC's inverse limits then satisfy both
inverse identities on the regular image. Invariance of domain (or
the two scalar inversions) gives the local homeomorphism. Thus the
injective-pushback lemma is used only where its hypotheses hold.

The O(eta) CDF comparison gives O(eta) forward-map comparison. The
common inverse-Lipschitz bound gives O(eta) inverse comparison.
Compact entropy potentials are also O(eta)-close: compare their
physical CDFs at G_eta(y), then use the chart-Lipschitz ordinary
potential and S_0(G_eta(y))-y=O(eta). This does not require a
physical-space Lipschitz CDF or a forward Lipschitz chart.

## 3. The full-tail physical current convergence is valid

Linearity is retained in the original marked row. The RHF positive
vertical flux on a fixed threshold strip is linear and bounded by
C_L times phase mass. Its small-cohort contribution is O(eta).
The time component is likewise O(eta).

For the horizontal component, BCM's weighted local-velocity estimate
supplies one q>1 with a uniform localized q-moment for mu_eta. Since
the positive cohort eta q_eta is dominated by mu_eta and has total
space-time mass eta times the interval length, Holder gives

    integral eta |v| dq_eta dt <= C eta^(1-1/q).

The ordinary eta-times-flux is O(eta). This proves the claimed local
current total-variation convergence after threshold integration and
the common smooth physical cutoff. It retains all stable tails and
does not add a global first velocity moment at sigma<=1.

Complete boundaries are uniformly finite, but their difference need
not converge in variation: A-D_eta is retained. This is exactly the
normal-current compactness hypothesis, not a hidden stronger boundary
convergence claim.

## 4. Lift identification, work, and separate source faces

Uniform current/boundary mass and common compact support supply
normal-current subsequential compactness. Uniformly Lipschitz inverse
maps converging uniformly can be passed through pushforwards by the
straight-homotopy estimate; both current and boundary mass are used.
The physical pushback limit equals the ordinary physical current.
Uniform forward-map convergence puts the limit support over the
ordinary continuous forward graph. Injective pushback therefore
identifies every subsequential limit with the ordinary owned lift.

Uniform convergence of compact entropy potentials and finite current
and boundary mass passes both terms of the distributional product
rule. Their uniform chart Lipschitz bounds also retain finite work
variation. For a fixed continuous original profile only the stated
distributional passage is claimed; there is no profile-family-uniform
modulus or a new uniform work bound for sharp profiles.

The two source signs have the same limit separately. For a continuous
chart/threshold test, integrating over the compact threshold strip
first makes the velocity-CDF readout continuous in the true phase
velocity. BCM's genuine POST right-continuity yields D_eta weakly to
A. The fixed beta-moment bound handles the resulting bounded test's
nonvanishing negative-velocity tail. Uniform chart and entropy
potential convergence then passes both source measures to the same
owned chart face. No pointwise representative on a Borel graph is
inserted.

## 5. Exact scope retained

MCT proves an actual own-chart transfer for the whole uncolored
original-threshold current. It does not pay a colored threshold
current, a fidelity-death completed fiber, or an EWR/RHF gauge
identity. The ordinary-ordinary pressure coefficient tends to one.
The broad arrival and its true death cancel together; neither may
be kept alone as a positive connector. All cutoff and threshold
faces remain in the work. These restrictions are material and are
stated accurately in the candidate.
