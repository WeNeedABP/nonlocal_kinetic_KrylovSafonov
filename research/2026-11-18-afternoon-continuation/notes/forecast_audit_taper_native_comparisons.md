# Independent audit of NAC30 and NMC30

Date: 2026-11-18. Auditor: /root/forecast_energy.
Source NAC30 v1: 80d622fa635bf9a0ae336bf34f0a515d6bea29bb.
Source NMC30 v1: 1d891b6a702d19a8ee362958e56a98bf8cf05385.
Verdict: NO_GAP_FOUND in their expressly stated auxiliary conclusions. Neither source proves the unrestricted target or a favorable sign for the full receiving-reserve difference.

## 1. NAC30: exact comparison of two native currents

I checked the positive taper expansion and its decision variation rather than treating the different optimizers as interchangeable.

For a<=g, writing d=g-a and t=(a-H)_+, the sum of the positive derivative contributions of the binomial components is

\[
 q(d+t)^m t^{q-1}+m(d+t)^{m-1}t^q,
\]

and the sum of their negative contributions in absolute value is the second term. Hence the source's factor 1+2m/q is valid. For a>=g all fixed-threshold coefficients are nondecreasing. At a=g only the common power m+q survives, so integrating across that junction is legitimate. The pointwise bound on the sum of component changes therefore holds for every real receiving H, not only live heights.

The claimed absolute inverse-kernel bound also checks. On normalized marks of size at most one, the uniformly bounded logarithmic gradient and Hessian give an absolute paired O(|h|^2) remainder. For large marks, each inverse-power ratio minus one is at least minus one; the negative integral is bounded by the finite large-mark intensity. The positive integral is precisely the existing FQS full-mark estimate. All powers are fixed and the minimum is greater than one.

It follows that the base inverse-kernel difference is bounded by C/r times the total absolute base loss change. ETP's amplitude-gap inequality gives the asserted square-root risk bound. The added component is a positive power mixture whose total particle loss is the actual added loss, so its inverse-kernel absolute value is bounded by that loss times C/r.

The subtraction in NAC30 is performed between two equalities. Its integration-by-parts sign is correct: for w=(T-t)^(-gamma),

\[
 \int w\,dQ=[wQ]-\gamma\int (T-t)^{-\gamma-1}Q\,dt.
\]

The actual optimizers remain distinct on both sides. Under the source's original K-based augmentation, K_0=0 makes its coarse difference exactly zero. All quoted explicit errors are a positive power of alpha multiplied by exp(CA), with A=o(log(1/alpha)), and therefore vanish. The source retains all original opposite-color and box receivers. It does not yet add a new record-clock stop; that would require the corresponding true removal ledger.

The final caveat is necessary and correct: a small ordinary risk perturbation does not itself control a dK-weighted or receiving-reserve perturbation. NAC30 does not infer such a control.

## 2. NMC30: pointwise native clock comparison

The scalar derivative bound

\[
 u(s)\le u(s)+\int[u(s)-u(s-\zeta C)]\,\pi(d\zeta)
       \le u(s+\kappa Z_1),\qquad u(s)=s_+^{q-1},
\]

follows from convexity, C<=kappa, and the convex tangent bound at s. Integrating against the same nonnegative taper and observation weights preserves both inequalities. The constrained KKT signs then bracket the actual augmented minimizer within kappa Z_1 of the base minimizer. On a nonzero live population, the trimmed loss is strictly convex, so the relevant minimizer is unique. If the entire live population is zero, all currents vanish and one may use the same fixed decision convention for the two functionals.

I checked the full mixed derivative:

\[
 \partial_{a_i}(-\partial_H\ell_i)
 =(\partial_{a_i}\ell_i)
   \left[{m\over g-H}+{q-1\over a_i-H}\right].
\]

The actual record gate gives H<=kappa, while the decision trim gives a_i-H>=epsilon-kappa. The shift gate N kappa<=epsilon/4 makes the additional continuous C derivative at least (2/3)^(q-1) Z_1 times the own-decision derivative. Along an adverse decision displacement, that derivative increases by at most (4/3)^(q-1). Dividing these two factors gives exactly the displayed 2^(q-1) in theta_*.

The resulting clock absorption is pointwise in the sender, output, and actual dK measure. It is not an averaged ordinary-law estimate. The augmentation's other negative-H derivative and its continuous record derivative are indeed nonnegative and remain available.

The receiving expansion has a fixed threshold g for every allowed own decision. Its coefficients are nonnegative polynomials in a_i-g, with logarithmic derivative at most q/(a_i-g). This proves the source's reserve monotonicity for every actual receiver, including receivers outside the pre-stop gate. For a fixed old C, the shifted decisions still exceed g, so subtracting their positive coefficient polynomials gives the stated extra reserve coefficients. Their n=0 coefficient is zero.

At a real record jump, retaining old C in the fixed-clock Fenchel current leaves the extra receiving term

\[
 G'[\ell^{\rm aug}(H',C')-\ell^{\rm aug}(H',C)]\ge0.
\]

Its sign is correct because C'>=C. A true stop at this mark still has its actual receiving removal; the source explicitly retains that debit.

## 3. Precise limitation

The continuous extra clock derivative removes a factor C. The fixed-C extra reserve does not. Therefore a sender with C much smaller than kappa need not have enough added fixed-C reserve to dominate the possible kappa Z_1 decision shift. NMC30 explicitly identifies this remaining gap. The audit does not promote its clock theorem into a total native-current amplification theorem.

The stated combined-clock stop estimate is used only with its declared outer-power-one integrable horizon weight. With stronger age multipliers, one must rederive the signed common-stop difference or another honest receiver estimate; the separate polynomial stop-probability estimate cannot be reused silently.

## 4. Relation to LDS30

The later LDS30 source d6c8e59ac874c35dc1526406b0093507b1a6d673 supplies a linear ordinary-output loss comparison under an honest height fence and trim. If that source is independently validated, NAC's component argument improves its inverse-kernel difference to C Q/r, and under LDS's small relative gradient premise to C R_act/r. This is a consequence of the audited component algebra; it still does not estimate the full true receiving-reserve difference.
