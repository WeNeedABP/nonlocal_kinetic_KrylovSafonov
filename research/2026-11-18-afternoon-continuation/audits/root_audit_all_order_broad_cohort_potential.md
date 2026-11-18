# Independent review of the all-order broad-cohort potential estimate

**BCP30 audit, 18 November 2026.**

- **CANDIDATE_VERSION:** `notes/scalar_all_order_broad_cohort_potential.md`, Git blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent written reconstruction by `/root`, after reading the complete candidate authored by `/root/repository_identity`. The proof was read before the compute workspace disconnected; this audit is preserved through the functioning GitHub connector. No formal verification is claimed.
- **SCOPE_CHECKED_AND_NOT_CHECKED:** the universal integrable barrier, conditional forecast inequality, genuine first-mark preparation, two spatial scales and Riesz estimate were reconstructed. Existence of a law with the declared predictable characteristics is a premise. This is not an audit of the complete original sharp-profile blowup or an unrestricted Hölder theorem.
- **VERDICT:** **NO_GAP_FOUND** for BCP30's auxiliary theorem, with constants at a fixed structural tuple.

## 1. The universal barrier and its sign

Write `P(z)=(1+|z|^2)^(-beta/2)` with `d<beta<d+sigma`. Its integral is finite, which is essential later. At zero every nonzero paired increment is negative; the lower row bound gives a strict negative generator bound on a fixed annulus. Uniform boundedness of the Hessian handles small marks, and bounded convergence handles marks bounded away from zero, so this remains a uniform strict negative bound in a sufficiently small ball even when the row depends arbitrarily on the sender.

For large `R=|z|`, the marks smaller than `R/2` contribute at most `C R^(-beta-sigma)` to the positive part by the paired Hessian estimate. On the annulus between `R/2` and `2R`, change to the receiving variable: the positive integral is at most `C R^(-d-sigma) integral P`. Beyond `2R`, both receivers have size comparable to the mark, and their positive contribution is again at most `C R^(-beta-sigma)`. Ignoring negative contributions is legitimate for the desired upper bound. Division by `P(z)` remains bounded because `beta<d+sigma`. Thus `L_k P<=C P` uniformly over all admissible frozen rows.

The radial derivative ratio is exactly
\[
 -z\cdot\nabla P/P=\beta |z|^2/(1+|z|^2).
\]
It is bounded below outside the small ball. Choose `A` large enough to dominate the preceding upper generator bound there, and then choose `kappa>0` small enough both for that domination and for `A kappa P/sigma` to be absorbed by the strict negative generator inside the ball. One may also impose `kappa<d`. This proves the displayed global barrier inequality with the claimed order and contrast dependence. No uniformity at either order endpoint is implied.

## 2. Conditional forecast calculation

For deterministic terminal time `t`, the forecast `F_s=X_s+(t-s)V_s-y` has no continuous transport term, and a true mark is `(t-s)w`. Its transformed stable rate has the positive factor `(t-s)^sigma` and an even multiplier with the original bounds.

For `R_s^sigma=rho^sigma+A integral_s^t(t-l)^sigma dl`,
\[
 R_s'=-\frac A\sigma(t-s)^\sigma R_s^{1-\sigma}.
\]
Differentiating `R_s^(-kappa) P(F_s/R_s)` therefore gives the *positive* coefficient `A/sigma` in front of `kappa P+z dot grad P`, exactly as written in the candidate. This sign is the fragile point of the construction. The jump generator contributes the other term in the same common positive factor. The total drift is nonpositive.

For each positive terminal radius, the test and the derivatives needed for the compensated formula are bounded on the fixed time interval. The resulting nonnegative supermartingale admits conditional optional sampling at the genuine first receipt. Its terminal value dominates `P(1)rho^(-kappa)` on the target ball. This establishes formula (5), including the retained initial-forecast factor. There is no singular-potential limit in this argument.

## 3. Genuine broad preparation

The selected subintensity has total rate `b lambda U^(-sigma)`. On the compact prehistory gate its density is dominated by the true postvelocity density, after choosing `b` small. A full quiet original path cannot have had an earlier selected landing of size at least `U`, so the predictable eligibility mass is at least three quarters. Retention by `p_*/p_i(r)` gives exactly the stated first mass `m_U`, a uniform normalized time, and a fresh postvelocity density `g` independent of that time and its prehistory. Future evolution remains the original conditional evolution. Rejection ends this particular selection, as required for the first-record formula.

The terminal time is separated from every birth time by a fixed fraction of `h`. Conditional on time and prehistory, the initial forecast is a translate of `(t-r)U W`, so its density is bounded by `C(hU)^(-d)`. The conditional bound from section 2 holds pointwise before this receiving-velocity average, even though each future law can depend on its received velocity. Integrability of `P` now gives the factor `C min(1,(R/(hU))^d)`. This use of the *initial* smooth density is valid; it assumes no density for the later actual position.

## 4. Scales and the potential

Set `epsilon_U=h^(1/sigma)/U` and use the physical terminal radius `rho=h U r`. Over the buffered birth times,
\[
 R/(hU)\asymp (r^\sigma+\epsilon_U^\sigma)^{1/\sigma},
\]
with constants depending on the fixed tuple. Combining this with the preceding average gives the candidate's formula (12), and comparison with `max(r,epsilon_U)` gives both cases of (10). In particular the fine coefficient is `epsilon_U^(d-kappa)`, not its reciprocal.

For `0<gamma<kappa<d`, layer cake on `(0,epsilon_U)` gives
\[
 C\gamma\,\epsilon_U^{d-\gamma}/(\kappa-\gamma),
\]
while the interval from `epsilon_U` to one costs at most `C gamma/(d-gamma)`. The tail costs at most the total mass, which is one. This proves the uniformly bounded potential at every deterministic buffered terminal time and then the self-energy bound. Positive removal, including the whole-future quiet gate, preserves each bound without renormalization. The conditional maximal inequality used for weak closeness is an estimate on the original future law; the proof never applies its compensator under a future-conditioned replacement.

## 5. Consequences that are justified

In dimension one, some positive energy exponent is now available at every fixed order and contrast. This is above the projection threshold `d-1=0`. In higher dimensions the construction does not show that `kappa>d-1`. Coarse `r^d` control above `epsilon_U` is not absolute continuity at smaller scales, and the true cohort mass remains proportional to `U^(-sigma)`. Accordingly this estimate does not itself improve the original stopping-cost comparison or prove a common physical-time overlap.

**Next obligation:** apply the actual two-scale bound to a genuine clock or crossing measure, retaining both the fine-scale exponent and the original retained mass. Any density, total-variation or unrestricted Hölder conclusion requires a further argument.
