# Root audit of unconfined centered discrimination

Date: 2026-11-15 UTC. Auditor: /root.

CANDIDATE_VERSION: NCD version 1,
`../notes/lag_centered_discrimination_for_the_unconfined_critical_kernel.md`,
Git blob `e4e6ca1c76dbb39b1dc7b9ac3211eaeaa1db77e0`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The root read the entire candidate and
reconstructed the shift estimates, pair expansion, age and source
derivatives, full characteristic signs, and two-atom asymptotic. The root
previously audited the required KCO convolution theorem separately. This
is a written review of the displayed mathematical argument, not formal
verification or external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: NCD1--19 for finite parents with the stated
logarithmic moment; the native current uses the explicitly stated ordinary
source support, original full row, and fixed positive reference floor.
The source has no universal favorable sign. No estimate for J_D or target
regularity conclusion is certified.

VERDICT: NO_GAP_FOUND at this auxiliary scope.

## 1. Integrability is proved before cancellation

For |h|<=ell, integrating the derivative comparison gives the asserted
L1 shift bound O(|h|/ell). Squaring before integrating against the
comparable kernel denominator gives O(|h|^2/ell^2). For |h|>ell, the
two-center ball contributes O(1+log(|h|/ell)), while the outer derivative
tail is integrable. Since |h|/ell>=1 in that range, the additive constant
is absorbed in the displayed logarithm. The expanding translated-ball
boundary is O(|h|/R), so the absolutely integrable shift difference has
integral zero.

The pair identities have the correct factor 1/(2m). Cauchy--Schwarz
therefore bounds delta^2/p by the stated pairwise triangular
discrimination, and its integration is finite under the logarithmic
moment. The cancellation int delta=0 is an L1 identity. It does not
subtract either infinite colored mass.

## 2. Reference age and source variations

The KCO probability convolution acts on both delta and p. Its pointwise
perspective inequality is valid even though p has infinite mass: the
nonnegative right integrand delta^2/p is integrable and Tonelli applies.
Differentiating in a uses the bounded test

    Xi_c(I,u)=(I-c)^2-(I-u)^2.

The stable face has mass one per parent, giving exactly
a D_a'=B_a-mc(1-c). Hence age contraction proves B_a<=mc(1-c) for
the SAME critical-kernel posterior. This is not an appeal to optimality
for a changed stable-face posterior. The pair estimate tends to zero as
a tends to infinity by dominated convergence, giving the complete
nonnegative age-budget identity.

For source variation, the derivative with respect to the parent mean
contributes -2c' int delta and is zero legitimately. NCD13 is a valid
two-case bound: if P>=1/2 divide by P; if P<1/2 use E|r-1|>=1-P.
It provides an integrable full-output dominator for the source test,
including a uniform dominator over mu+h beta, 0<=h<=1. Thus changing
the global center has not hidden a boundary term at infinity.

Adding a source with conditional color mean c averages Xi to
-(u-c)^2, so the exhibited negative source direction is exact. Adding
the current prior instead has positive derivative by homogeneity. The
two nearby opposite-color atoms have D=T/8, and the small-shift estimate
gives their vanishing source discrimination while both color masses
remain fixed. Common product receivers can only decrease that energy.
The original positive Brier source floor therefore cannot be imported.

## 3. Ordinary native moment and complete current

For 0<p<min(1,sigma), the finite-rate large-jump p moment is finite and
the small compensated martingale has bounded quadratic variation in
expectation. Its maximal p moment follows from the L2 maximal bound.
The original Student initial receiver has the required p moment. On a
bounded time interval, X=X_s+int V then has a p moment from a compact
spatial start. This supplies only the explicitly used ordinary
logarithmic moment; it does not claim an uncontrolled weighted moment.

The potential Phi_I is finite by the source estimate and grows at most
logarithmically in its center. The first two derivatives of K at a fixed
positive age are in L1, so Phi's corresponding derivatives are bounded.
Pairing small original marks and using the Student ground yields the
stated integrable bound. Large marks retain the full incoming term:
g(v+w) and g(v+w)log(2+|v+w|) are bounded, leaving only the original
logarithmic X moment. No derivative of the measurable original q is
needed.

Along t=T-tau, reverse physical transport cancels the explicit derivative
of S=X+tau V+epsilon Z. The center derivative again vanishes by the
ordinary L1 identity. Since eta'/eta=(sigma+1)/tau, the remaining age
contribution is -(sigma+1)(V_c-B_eta)/tau. This confirms NCD17, with
the literal source sign -S_D and the full centered physical test J_D.
Neither term is RKR's nonnegative squared-loss current. The zero-mass
initial face is paid by the stated finite-source moment bound at the
positive coarse lag.

## 4. Fine asymptotic and limits of the result

For two equal opposite-color atoms, D=T/8. On each of two fixed disjoint
balls, the triangular-discrimination integrand differs from its local
kernel by a uniformly integrable bounded contribution. Each local kernel
has integral log(1/a)+O(1), using the stable small-time tail and large-time
density bounds. Outside both balls the derivative-tail estimate is
uniform. Thus D=(1/4)log(1/a)+O(1), and the kinetic spatial scaling gives
the coefficient (sigma+1)/4 exactly.

This is an exact spatial-bit calibration with a large centered fine
value, not a native PDE counterexample. The author correctly treats
current control, source sign, and an appropriate replacement for the
old fine contradiction as separate unresolved obligations.

ISSUES: No correction requested to NCD v1. Subsequent compensated-band
constructions, numerical source tests, or claims for a modified parent
law are not covered by this audit.
