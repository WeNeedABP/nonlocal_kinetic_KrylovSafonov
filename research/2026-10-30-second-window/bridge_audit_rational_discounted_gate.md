# Independent audit: physical rational logarithmic gate on the clock-labeled space

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_rational_discounted_log_gate.md`, frozen Git blob
`6fefb9c7a7ffa56877e9e6583cae62a15ab2f27f`.
Status: **NO GAP FOUND in RDG1--24, including the clock-labeled repair.**
The resulting physical current bound remains an explicit open gate.

## RDGA1. Rational collision and transport identities

The rational density is normalized, centered, and has covariance R^2 I.
Its relative Hessian is bounded. Taylor's second-difference formula and
polynomial moderation give RDG4. At q<=q_max, a bounded Gaussian tilt
with variance Q comparable to q satisfies

    E[|w|^2 Omega_R(w)]<=C_R q:

rescale w by sqrt(Q), extract Q, and bound the remaining Gaussian
polynomial moments using q_max. Evenness symmetrizes the physical
endpoint kernel. Integrating q against the truncated clock intensity
therefore proves the two-sided density bound |c_f|<=C_R f_R. This is
componentwise before old/recent history mixing and uses no untruncated
stable tail moment. Each collision term has mass zero.

It follows that the absolute logarithmic collision production is
bounded by C_R[(1+log(1/h))mass(n)+mass(m)/e]. The negative logarithm
uses r log_-(r)<=1/e, while the positive logarithm uses r<=1/h.

Convolution of physical velocity gives J_f=v f-Z_f, with
Z_f=(z p_R)*g_f. The common v terms cancel in relative entropy, giving
the exact signed transport current in RDG9. The identity
z p_R=-R^2 grad C_R proves its alternative Cauchy representation;
those two observation densities remain distinct.

Conditional Jensen for the actual rational noise gives
integral |Z_n|^2/n<=dR^2 mass(n) and
integral r|Z_m|^2/m<=dR^2 mass(m)/h. This proves RDG11. The spatial
Gaussian relative Fisher is bounded at fixed e by the same conditional
Jensen argument. Consequently the signed transport pairing is absolutely
integrable for fixed h,e,R. No variance is assigned to the Cauchy kernel.

## RDGA2. Physical source/death cancellation and exact-base limit

The physical recent weight satisfies discount death plus the accepted
receiver source, while the whole weight has a positive receiver source.
Their entropy unit-mass terms cancel before estimation. Integrating the
entropy identity gives exactly RDG12, with terminal entropy lower bound
-mass(mu_T)/e and the stated exponentially small terminal-margin deficit.
The sign of the whole source is favorable.

Every accepted A increment has bounded |w|. Rational moderation gives
p_R(v-V-w)<=Omega_R(w)p_R(v-V). Apply this pointwise in the actual
accepted endpoint and use b<=W_pre/2 and the fixed A rate. Since the
whole weight is at least one, this proves

    S_R<=C_R 1_E m_R

at exact base observation. It uses the existing source, with unchanged
position, and no conditional endpoint independence. Holder over the
finite old spacetime measure and the actual recent escape bound yield
the O(h^theta) positive source logarithm.

For fixed h, base convolution is a common observation of one finite
old measure. Its recent and source ratios are conditional expectations
of bounded ratios. Approximation by bounded continuous functions gives
convergence of those ratios under vanishing Gaussian noise; bounded
continuity of r log r and log_+ on the fixed capped range gives both
entropy and source-log convergence. This is the required ordered base
limit, with no boundary regularity assumption on E. Taking liminf of
the signed transport term gives RDG15.

The inherited narrow recent-source limit is unchanged by convolution
with fixed p_R. If the exact-base entropies were bounded, the relative
recent densities would be uniformly integrable against the one old
measure. Weak L1 convergence would then permit the bounded indicator
1_E as a test. Escape gives zero limiting mass there, while the source
has mass L>0 on E, a contradiction. Thus D_(h,0) and hP_h^(R,*) diverge.

## RDGA3. Non-A entropy jumps on the labeled physical space

After revealing the complete N_0 clock as a static observed label,
physical non-A times are known. The physical weights 2-W_s and Z_h(s)
are predictable and unchanged at each of those events. Their actual
endpoint law remains the SDK law by the previously audited partial-
clock Palm result. Fill just that jump with the actual bridge, using
fixed gamma_e p_R throughout. Both the Doob extra current and future
anti-heat term are zero.

RAC's bounded-score matrix-divergence estimate therefore gives an
actual endpoint entropy change

    |Delta H_j^omega|<=C_R q_j N_j^omega.

The conditional accepted-birth rate is still at most a_max, so
N_j^omega=E[Z_h(s_j-)|N_0=omega]<=a_max, also at these known times.
The old/recent masses do not change during the bridge; raw and
canonical entropy changes agree. Expected absolute summability follows
from E sum q_j<infinity under the fixed upper cutoff.

The weak state reconstruction is also legitimate. Even endpoint means
are zero, endpoint second moments are O(q), and a smooth velocity test
has O(q) conditional mean increment. The sum of its small-q drift and
square-martingale errors therefore tends to zero. This identifies the
actual conditional evolution as physical transport and finite A terms
plus the non-A atomic updates. It does not insert a further continuous
entropy production on the clock range. Absolute entropy summability
then pays the nonlinear passage at fixed positive observation width.

## RDGA4. Conditional A sources and the extended entropy balance

The partial-clock enlargement preserves the A Poisson compensator and
actual endpoint law. Consequently its predictable collision, receiver,
and discount equations retain exactly the physical forms. Their
constants and conditional masses are uniformly bounded. The rational
source domination is pointwise on the extended clock/state space.

Apply Holder only AFTER integrating clock, time, and phase together.
The averaged escape is the original N_h(E)<=Ch+o(h), so the extended
positive source logarithm is O(h^theta). No separate small escape is
assumed for each clock. Source/death mass cancellation and the terminal
margin are linear identities and pass through clock averaging.

The entropy balance has its dt transport, finite A collision/source/
death, and the exact non-A entropy jump sum. The latter contributes
only O(h) after the discount identity is multiplied by h. This proves
RDG21. At fixed h the base limit is taken on ONE finite extended old
measure, retaining the clock label. The bounded ratios and source
absolute continuity justify the same observation approximation and
liminf passage, giving RDG22.

## RDGA5. Correct Jensen direction and the matched open gate

The homogeneous perspective n log(n/m) is convex. Forgetting the clock
is a common observation, so

    D_ext(h,0)>=D_unconditional(h,0).

This is the correct direction, and both negative parts are integrably
bounded. Unconditional entropy divergence therefore implies extended
entropy divergence, and RDG22 gives

    h P_ext(h,*) -> infinity.

P_ext is formed nonlinearly conditional on the SAME N_0 and only then
averaged. It is not identified with the current of averaged densities.
This exactly matches RAC's labeled physical diagonal and removes the
previous need for an unsupported nonlinear current-mixing equality.

A uniform upper bound P_ext(h,*)<=C_R/h would exclude the scenario.
RAC currently bounds a fixed-terminal strip, not that diagonal. The
spatially uniform finite-strip conversion, with changing terminal
weights and future covariance retained, remains open. No original-
target resolution follows yet.

## RDGA7. Final scope-only clarification

The final source differs from the audited mathematical proof
`f02441428cbc1de39d3a687dd3671375e36557ff` only in its opening scope
statement: sections 1--5 construct the unconditional physical gate,
while section 6 retains the complete non-A clock as a static label.
This distinction is correct and agrees with the reconstruction above.
The labeled gate and RAC's labeled strip use the same conditioning;
no equality between a nonlinear conditional current and the current
of unconditional mixtures is asserted or needed. The independent
finite-strip-to-diagonal estimate remains open.
