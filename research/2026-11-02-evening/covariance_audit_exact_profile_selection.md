# Independent audit of exact-profile untagged extreme selection

Date: 2 November 2026. Reviewer: `/root/covariance_tests`.

CANDIDATE_VERSION: `physical_exact_profile_extreme_selection.md`,
Git blob `2fd20078ff6731c29ad0317dff66f41bcafe94cc`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by a
separate active worker. The reviewer read the entire candidate and the MRP
existence/compactness/profile package, and independently checked the positive
conditional pasting, extremality argument, cylinder extension and feedback
recovery. This is not formal verification or a whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: existence of the replacement and its actual-rule
conditional-future property, under the candidate's explicit nonempty original
U-martingale class and continuous subpower-growth assumptions. No preservation
of old subsequent marginals/coefficients, universal right-process family,
source-trace chain rule, positive communication or unrestricted Holder theorem
is asserted by this audit.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Compactness and the exact-profile constraint

The uniform stable bounds imply compact containment and Aldous increments for
phase paths, and compactness of the relaxed control measures with fixed Lebesgue
time marginal. Smooth controlled-generator tests are bounded and jointly
continuous in phase and weak-star action. Along a converging path/control pair,
phase discontinuities form a countable time set, which every limiting control
measure ignores. This pays the action-integral passage.

The separate U-martingale condition is crucial. It is closed because U is
continuous and |U| has growth exponent a with 4a<beta. The structural beta
moment of the phase supremum gives uniform integrability of all U values
needed in the martingale tests, including tests containing the initial label.
No unjustified membership of U in a smooth generator domain is used.

The marginal curves are uniformly weakly equicontinuous: compact smooth tests
have bounded generator expectation and hence Lipschitz curves; compact
containment extends this to a separating family of continuous tests. Thus
the occupied image is a compact convex metrizable set. The successive affine
maximizer-face construction really yields an extreme singleton, without an
unproved Choquet-support claim.

## The fragile step: random-stop positive pasting

At a bounded stopping time tau, disintegrate the ACTUAL joint future phase and
control segment by birth (tau,Z_tau). For 0<=H<=1 in the retained past,
K_H and K-K_H are positive subkernels of masses rho and 1-rho. Conditional
optional sampling, first on countably many future cylinders, makes their
normalized versions admissible continuations for BOTH the controlled smooth
martingale problem and the exact U martingale. Every continuation has the same
initial profile value U(tau,Z_tau); this is what permits its attachment to any
old prefix with that birth state even when its initial label differs.

The perturbations are genuinely positive:

    K+ = (1-epsilon rho)K+epsilon K_H,
    K- = (1-epsilon+epsilon rho)K+epsilon(K-K_H).

Their masses are one. Concatenating either to the original stopped prefix
preserves the fixed initial joint law and all test martingales. The original
jump causing tau stays in the prefix, so there is no artificial jump or omitted
exit at the gluing point. Future controls begin strictly afterward.

Pasting K itself changes correlations but preserves every untagged marginal
and action occupation: condition the original future on the same birth
metadata. Hence the two perturbed occupied points have midpoint equal to the
selected extreme point. They must coincide with it. Testing their difference
against deterministic future phase tests yields the conditional one-time
independence formula. Taking H times an arbitrary birth-state function is
necessary and correctly included; it prevents an unjustified cancellation
only after integrating over births.

A useful stress test is that an occupation set with a singleton image need
not by definition fix all path correlations. Here the positive pasting argument
still excludes a non-Markov correlation: a past test H that detects it would
produce a nonzero conditional future marginal perturbation. The proof uses
closure under such admissible pasting, not mere equality of unconditional
marginals.

## Full future phase paths and feedback

The deterministic-time conclusion is the Markov property relative to the
FULL retained filtration. For a future cylinder, condition the last coordinate
on its preceding deterministic time and recurse. Every intermediate conditional
law is dominated by the original marginal, so arbitrary versions off that
marginal are not used. For a random birth, partition according to the first
cylinder observation after birth and include birth metadata. Rational-time
cylinders plus the endpoint determine a cadlag future segment. This justifies
EPM6 without a universal right-process perfection claim.

For a continuous action test g, future occupation independence makes

    h^(-1)E[int_t^(t+h)G_s ds | F_t]

measurable with respect to (t,Z_t). The displayed L1 comparison with G_t is
valid because G_t is predictable and bounded, and translation is continuous
in L1(dt dP). State-time measurable functions form a closed L1 subspace, so
G_t has a state-time version. A countable determining family of g recovers
the relaxed control kernel, and its barycenter gives the actual Borel row.
This step comes AFTER conditional future independence; it does not assume
that a bare state conditional average automatically defines a Markov law.

## Sharp fidelity and finite-time reverse information

The unchanged initial joint law and exact U martingale retain the signed
label expectation. The uniform pointwise overshoot estimate, recomputed with
the selected law's structural moment bound, then yields the same O(alpha)
clipped-label error and quadratic energy. Old marginals are not used.

With full conditional future independence, E[I|future phase from t]=pi_t(Z_t).
The future sigma-fields decrease, so conditional orthogonality gives

    E pi_s^2-E pi_t^2=E|pi_s-pi_t|^2.

The state posterior itself is not a forward martingale. Its prediction risk
is at most that of the clipped U, so the finite-time loss is O(alpha).
No pointwise jump carré-du-champ formula for a Borel posterior is inferred.

SOURCE_AND_HYPOTHESIS_CHECKS: MRP supplies a NONEMPTY class with the exact
original continuous U, original even bounds, initial label retained and
uniform structural moments. EPM is a new selection argument in that class;
it does not apply the scalar whole-graph EOS theorem outside its scope.
All source histories and posterior experiments must be rebuilt on the new
law, as the candidate explicitly requires.

