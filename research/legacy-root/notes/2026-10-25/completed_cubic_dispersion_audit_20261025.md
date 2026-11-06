# Whole-source audit of completed cubic dispersion

Reviewer: `/root/fresh_projected_mechanism`, 2026-10-25.

Frozen source reviewed in full:
`completed_cubic_dispersion_20261025.md`, blob
`5e30f3a131e1413eeda92c316a3123d5cbcaed55`.

Verdict: **NO_GAP_FOUND** for CCD1--3 in the exact completed bounded-jump
reference-law scope stated in that source. This is an independent
reconstruction of the complete written theorem, not a formal verification
or a conclusion about the original Holder target.

## Provenance and dependency scope

I authored the CCR completion dependency and have exchanged mathematical
messages with the CCD author. This is therefore a separate whole-source
review with disclosed shared context, not a fresh-context independent
derivation. I read the entire initial candidate and the entire changed
CCD2 proof, verified the final source hash above, and reconstructed each
identity. The current CCR dependency is
`completed_current_rigidity_interface_20261025.md`, blob
`4dbd7e759845b0249ad6e667d6fd61aacbfc5373`; CCD uses CCR1 only.

## Reconstruction

1. The omitted-large-jump/free-flight completion is a square-integrable
   martingale in velocity. Its retained quadratic jump rate is at most
   C Lambda R_*^(2-sigma). The two independent copies have no common
   nonzero velocity jumps and their difference has the sum of the two
   live retained even kernels. Dead histories contribute zero. No lower
   ellipticity of the whole mixture is needed.

2. For h(a)=a|a|, h'=2|a| is globally 2-Lipschitz. Writing a centered
   second difference as the integral of differences of h' gives the
   pointwise upper bound 2w^2. Integrating against the even retained
   pair compensator gives |L_pair h|<=C Lambda R_*^(2-sigma), uniformly
   in a and in the live/dead histories. This uses the same-base even
   increment identity, with no comparison of coefficients at different
   velocity bases.

3. For H=Theta_delta(D)h(A), dD=A dt and Theta_delta'=2phi_delta produce
   exactly the nonnegative transport term 2phi_delta(D)|A|^3. The jump
   part acts only on h. Even mollification of h preserves its oddness,
   the sign of A h(A), and the uniform second-difference bound. Local
   spatial/velocity stopping therefore justifies the displayed localized
   Dynkin identity and passage to h.

4. The endpoint primitive has magnitude at most |A|^2, so every stopped
   endpoint is bounded in expectation by the stopped martingale
   second-moment identity. The collision term is bounded uniformly in
   the stopping level. Fatou on the nonnegative transport integrand
   proves the final upper bound. No passage of endpoint expectations
   as equalities, fourth moment, or endpoint uniform-integrability claim
   is required for this argument. This also validates the stated
   square-integrable initial-velocity scope.

5. Additional pair stopping only restricts the nonnegative integral and
   retains the stopped endpoint bound, including any bounded stopping
   overshoot. Restricting to histories on which both copies remain live
   gives the surviving product-law bound without normalizing survival.

6. Expanding m_a^2 times the posterior two-copy expectation and applying
   Tonelli gives the product G_a(x-y)G_a(x-z). Its x integral is
   G_(2a)(y-z), proving CCD3 exactly. The third velocity power occurs
   only in the time-integrated transport term; the primitive needs only
   second endpoint moments.

## Precision repair made before freeze

The initial candidate described endpoint uniform integrability using fourth
moments while also allowing square-integrable initial velocities. I noted
that only an upper bound was needed. The author replaced that passage by
the exact localized identity, a uniform stopped second-moment estimate,
and Fatou, and updated the CCR dependency hash. The final frozen source
contains that direct argument. No other mathematical repair was needed.

## Limits of this verdict

The cubic trace is uniformly bounded, not proved to vanish on singular
concentration. Its endpoint-moment scope does not include an untruncated
full stable velocity law with infinite second moment. The result does not
establish the critical power-one rank trace, the current product rule,
projected uniform integrability, or the target Holder theorem.
