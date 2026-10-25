# Review of local entropy classification and future-flight collision geometry

Date: 2026-10-25. Reviewer: `/root/signed_transport`.

CANDIDATE_VERSION:
- `local_entropy_transport_classification_20261025b.md`, Git blob
  `28c6c7b5124d5ef1bbaf53d2de61bde8a4cd4b12`.
- `future_free_flight_entropy_20261025b.md`, Git blob
  `689c4ce2c5d1002fc5fbf1e6200224bcb1081745`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A separate LLM worker authored both notes
after a task from this reviewer. The reviewer read both complete frozen
proofs and reconstructed the key calculations. This was not a fresh-context
review, external expert review, formal proof or full-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: LTC1--4 and FFE1--3 in their stated smooth,
instantaneous auxiliary scopes. No unrestricted PDE theorem, actual-law
positive-age controllability assertion, or signed time-integrated AT bound
is checked or inferred.

VERDICT: NO_GAP_FOUND.

## LTC: transport classification and genuine stable-kernel production

1. Spatial reflection reverses the entropy production while preserving the
   admissible positive periodic profiles. Therefore an all-data one-sided
   sign implies exact vanishing. The exterior derivative of the one-form
   sum_i v_i eta_i dz_i has coefficient (v_j-v_i)eta_ij. Small smooth loops
   recover every mixed Hessian entry for distinct speeds. The positive
   orthant (or a product of intervals) has no topological obstruction to
   integrating the resulting separable gradient.
2. Differentiating degree-one Euler homogeneity and using zero mixed entries
   gives z_i eta_ii=0. This forces a linear entropy. Nonlinear corrections
   built from finitely many moments are covered only as part of the combined
   local functional; the note does not incorrectly claim they leave every
   Hessian entry unchanged. Affine moment corrections do leave it unchanged.
3. Repeating a fixed small smooth loop n times multiplies its nonzero one-form
   circulation by n and leaves all zeroth-order spatial integrals invariant.
   This proves arbitrary signs and frequencies without an estimate of any
   spatial derivative. It is an instantaneous all-profile obstruction.
4. For LTC4 the source coefficient a_n(v) multiplying L_0 is increment even
   but need not have pair symmetry. Its true adjoint is L_0(a_n f), precisely
   the expression used. All tails are present. The oscillatory symbol limit
   follows directly from the centered integral and the integrable majorant
   min(z^2,1)|z|^(-1-sigma); sigma in (0,2) is exactly sufficient.
5. The large production term is
   -A_sigma epsilon phi''(c)(a_0 epsilon+c delta)n^sigma.
   The term epsilon delta g_n^2 paired with the linear Taylor term is
   O(epsilon^2 delta n^sigma), and the Taylor remainder contributes
   O(epsilon^2(|delta|+|epsilon|)n^sigma). Fixed terms are O(1) after moving
   the symmetric L_0 onto phi'(F)-phi'(0), which is compactly supported C^2.
   Fixing delta>0 and then choosing sufficiently small epsilon of either
   sign gives both signs. This is not a perturbation in ellipticity contrast
   tending to infinity. The normalization error is superpolynomially small
   and preserves the leading sign.

The hypotheses phi in C^3([0,infinity)), phi(0)=0 and phi''(c)!=0 are
material. In particular this does not directly cover a logarithmic scalar
entropy singular at zero without an additional approximation argument, and
the note makes no such claim.

## FFE: reconstructing the oblique jump and the vanishing example

Write B(f)=double integral psi((v-u)/r(m))f_v f_u and E=B/m. Differentiating
with respect to added mass at velocity v gives exactly

    delta E/delta f_v=2U(v)-J+m r'(m)partial_r J.

Under virtual free flight y=x+s v, an actual present velocity jump w moves
the future test along (y,v)->(y+s w,v+w). This reconstructs FFE2.2--2.4,
including the adaptive-radius sign. It is not a fixed-y velocity difference.
The note correctly keeps the small-jump principal-value regularity obligation.

For f(x,v)=g(x)h(v), with supp g in [-epsilon,epsilon] and h positive
everywhere, each future posterior is supported in the interval
[(y-epsilon)/s,(y+epsilon)/s]. A source point has y=x+s v with
|x|<=epsilon; therefore both the posterior pair differences and each
source-to-posterior difference are at most 2epsilon/s. The strict plateau
condition makes U=J=1 and partial_r J=0. After any jump the value y-sv=x
is unchanged, so the identical reasoning holds at the destination, for
every w. The first variation is thus constant on every actual jump and
its collision production is exactly zero, including at arbitrarily small
jump lengths. The computation needs no assumption about the kernel beyond
existence of the displayed zero integral.

For the adaptive radius, changing variables x=y-sv proves m_s(y)<=||h||_infty/s.
The note's uniform lower bound for r(m_s) and its common condition on a
positive virtual-time interval follow. No negative collision source survives
solely from this future posterior coherence. No estimate for the remaining
early virtual-time layer is asserted.

## Consequence and continuation

These notes rule out exact local sign repairs and a naive transfer of APC
coercivity through future flight. They preserve signed temporal cancellation,
nonlocal compensation and actual early-time collision geometry as open
possibilities. Their negative conclusions must not be propagated to the
original estimate or to AT_theta.
