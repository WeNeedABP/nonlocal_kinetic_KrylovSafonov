# Review of posterior balance commutators and projected-data scope

CANDIDATE_VERSION: posterior_balance_commutator_20261025c.md,
Git blob dc10405c78135ed773c848673473fb3ff434972f.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: /root read the complete source and
reconstructed the arguments separately from its author /root/radial_physical_entropy.
Shared project context and earlier ARI discussion were visible. This is
additional LLM mathematical scrutiny, not fresh-context independence or
formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: PBC1–7, including all finite-N quantifiers,
the Gaussian-observation family, real probability priors and exact fixed
spatial marginal. No actual physical-time evolution theorem or Holder
counterexample is part of this candidate.
VERDICT: NO_GAP_FOUND in the stated auxiliary theorem.

## Exact posterior identity

With posterior weight g(z-u)rho(u)/p(z), changing u to u+w gives
p(z+w)/p(z)=E R_w and the translated numerator equals
p(z)E[b_w(U+w)R_w]. Subtracting E b_w(U) splits this into E Db plus
Cov(b_w(U+w),R_w)/E R_w. All covariance expectations are finite because
b is bounded and E R_w=p(z+w)/p(z) is finite and positive. The finite
shell restriction makes the w integration ordinary. Evenness converts
the original transpose minus-w convention to plus-w. The Gaussian score
identity uses the inverse of the full covariance, so its mixed x/v
component is correctly retained.

## Balanced kernel and nonzero second mode

The signed shell q has zero integral against cos(r)-1, while the ratio
(1-cos(2r))/(1-cos r)=2(1+cos r) strictly decreases on [1,2].
The positive inner and negative outer weighted masses therefore give
Q(2)<0. This is a strict analytic argument. Disjoint shells keep the
coefficient within one fixed ellipticity interval, regardless of N.
The original transpose defect is exactly zero by the mode-one identity.

## Gaussian observation algebra

For a standard Gaussian source U and observation U+Z with covariance
Sigma_h, posterior mean is M_h z and covariance is I-M_h, with
M_h=(I+Sigma_h)^(-1). This gives PBC5.2 exactly. At h=u n^(-sigma),
the velocity posterior covariance multiplied by n^2 tends to
u^(2/sigma); the mean phase error n(l_h(z)-v) tends to zero uniformly
on compact z sets. The mixed covariance is of smaller order, so it
does not invalidate that limit.

For the factor 1+eta cos y, the cosine numerator is
a cos y+(eta/2)(1+a^4 cos 2y). Expanding its positive denominator gives
the displayed nonzero mode-two coefficient. Since u lies in [1/2,1],
a is bounded strictly between zero and one, and the first-order
coefficient has a positive absolute lower bound after dividing by eta.
The O(eta^2) error is uniform; choosing eta once proves PBC4.4.

## The two scale limits and the induction

At the new scale the old polynomial has finitely many frequencies.
Each remains slow compared with n; formula PBC5.2 gives the exact
amplitude limits for k, k±n and k±2n. On compact sets the fixed old
density is positive, and the new denominator is bounded below by
1-eta times that positive envelope. Hence the posterior limit and its
shifted version are uniform there. Old shell contributions have fixed
finite rates and vanish after division by n^sigma.

The Jacobian dh=n^(-sigma)du exactly cancels the new shell rate.
Averaging the remaining periodic factor against rho_old uses elementary
Fourier approximation and the Riemann–Lebesgue lemma. Restriction to
compact sets followed by increasing those sets recovers full mass
one, so the lower bound is independent of the old finite list.

On every earlier positive h interval, the Gaussian posterior covariance
is bounded below in the velocity direction. Frequencies n+k and 2n+k
are suppressed exponentially, while the only surviving term in the
new cosine numerator is eta/2 times the old numerator. Its quotient
therefore tends to the constant eta/2, which the new shell difference
annihilates. The polynomial shell-rate factor n^sigma cannot defeat
Gaussian exponential decay. Old posterior quotients converge uniformly
after their common Gaussian envelope is removed. Finite old positive
polynomial minima justify all denominators. This proves preservation
of all finitely many earlier interval integrals.

At each stage only finitely many frequency, interval, loss and moment
conditions are imposed. The established limits meet all of them.
Their summable error budget leaves a linear lower bound cN. The
Gaussian-envelope normalization and second-moment convergence ensure
one fixed spatial Gaussian marginal and the stated moment bound ≤2.
No infinite product probability, infinite kernel or limit interchange
is needed. Every finite-N scale integral is finite simply from bounded
posterior coefficients and the finite total variable-shell rate.

## Signed versus unsigned conclusion

The signed pairing changes variables exactly to
int a_w(z)[p(z-w)-p(z)]dz. In the microscopic model the signed shell
operator is self-adjoint and annihilates both the constant and mode
one of p_theta. Thus its signed pairing is exactly zero, although its
absolute pairing is bounded below. The theorem correctly rules out
an unsigned scale budget from projected spatial entropy and a second
moment; it does not rule out the signed physical-time mechanism still
being sought.

ISSUES: None requiring correction in this scope. The snapshot/actual-law
distinction and Gaussian/stable-smoother distinction are material and
must be preserved in summaries.
MOST_FRAGILE_STEP_RECONSTRUCTED: new-frequency contribution and preservation
of every old interval, including the eta/2 constant quotient and the
n^sigma rate versus exponential suppression.
SOURCE_AND_HYPOTHESIS_CHECKS: The shell is explicitly defined in the
candidate, so no opaque use of ARI is needed. All imported probabilistic
identities are elementary Gaussian conditioning or finite-measure
change of variables, reconstructed above.

