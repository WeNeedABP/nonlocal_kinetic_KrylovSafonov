# Independent audit of actual temporal-resolvent Fourier averaging

Date: 2026-11-01. Reviewer: `/root/lower_activity`.
CANDIDATE_VERSION: root_temporal_resolvent_fourier_averaging.md,
Git blob f8ff3ef9ad218c8ff2d7fa97e1bc8eaef03d4bf8.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written-source reconstruction,
including the independent FRT trace/collision calculations and exact
inherited PTC source. This is mathematical review, not formal verification.
VERDICT: NO_GAP_FOUND in RTA1--7 under their stated actual-law hypotheses.

SCOPE_CHECKED: all-dimensional L2-time spatial Fourier decay, arbitrary
temporal dual functions, correlations of X,V and the actual row, no
initial-moment requirement, the bounded Cesaro decoder exclusion, and
the literal persistent digit-budget corollary. No spatial density or
arbitrary Borel carrier exclusion is certified.

1. The exact trace threshold is q>(1-beta)/2. The Bessel TT* kernel
has near-diagonal singularity |z|^(2q-1); uniform beta concentration
makes its Schur integral finite. A regularized-kernel TT* argument
licenses the trace, uniformly over translates. PTC supplies precisely
the unconditional scalar velocity projection concentration used here,
not an unproved concentration after conditioning on position.

2. The Fourier formula for A has the stated negative half-line support.
Integrating its square over BOTH time and velocity Fourier variable
makes the translated b norm exactly ||b||_2. This proves RTA8 with no
supremum norm or derivative of b. The global time estimates for A,A',A''
are each bounded by D,DL,DL^2; the proof never substitutes an unjustified
pointwise ratio of their norms for arbitrary b.

3. RTA10 correctly preserves position/velocity correlation. The random
x-dependent factors are replaced only by their uniform derivative
bounds, while the trace applies to translated n.V_t. Taylor's integral
formula and Minkowski justify the second-difference estimate in L2
of the ACTUAL joint marginal. Taking time-L2 before the radial w
integral gives the same common bound D min(1,L^2|w|^2). Both radial
ends are integrable exactly for 0<sigma<2.

4. The physical transport derivative has the correct signs:
T Phi=e^(ik n.x)[F b-mu F A+(T F)A]. Testing the actual compensated
identity and taking absolute values gives RTA14. The choice
mu=k^(sigma/(1+sigma)) makes both the mu A term and the collision
term cost k^(-gamma/(1+sigma)); the fixed amplitude term is smaller.
L2 temporal duality is therefore legitimate and yields the stronger
L2-time conclusion in the frozen source.

5. The global bounded amplitudes do not require a hidden first moment.
For fixed smooth b, integration by parts in its defining integral
bounds z A(t,z), hence also partial_t A. All relevant velocity
amplitudes are bounded, and the combined T Phi is integrable as
written. Localized Ito can be stopped on compact phase balls; because
the actual paths are cadlag/conservative and Phi is bounded and
compact in time, its stopped endpoint contribution tends to zero.
The compensated collision and transport terms have the already
established integrable bounds. In particular eta(t)exp(-iv) is valid.

6. Temporal phases of modulus one have bounded L2 norm on a compact
strip. Smooth tests are dense in L1 of the finite Radon occupation,
and all oscillatory factors are bounded by one, so the stated weak-*
extension retains arbitrary measurable temporal phases and arbitrary
unit spatial directions. The pointwise Cesaro consequence follows
by dominated convergence on its convergence set, using L1 tests
supported on that set. It is not an inference from weak convergence
alone without boundedness.

7. For the moment identity in RTA6, choose a smooth cutoff eta on a
substrip where eta c has nonzero L2 norm. RTA3 gives
|epsilon_j| ||eta c||_2<=C k_j^(-delta). Geometric growth of k_j then
makes the square-amplitude sum finite. This excludes the displayed
Riesz mechanism and makes no assertion about general measurable
carrier decoders or about unbounded normalized Cesaro estimators.

MOST_FRAGILE_STEP_RECONSTRUCTED: the collision bound under correlated
position and velocity, and the use of global time-L2 resolvent norms
for unrestricted temporal dual functions. Both are explicit and valid.

Supporting independent calculation:
lower_activity_frostman_resolvent_trace.md. That note initially states
a bounded-b pointwise version and an L1-time consequence; RTA's exact
Fubini calculation supplies the stronger L2-time result checked here.
