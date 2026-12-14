# Audit of the many-small-capped-marks observer

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.

Exact source: `../notes/challenge_many_small_capped_marks_and_copy_tail.md`,
Git blob **cfc014b1dbc46dcd9eca8f52b1e0215c47f1b243** (MSC37, revised).

Verdict: **NO_GAP_FOUND in the one-time covariance concentration, uniform
moments, literal bad-covariance copy debit, quadratic cap refinement,
and explicitly conditional transfer scope**.

I read the complete MSC source, LCP37, the scaled-cap setup, and the
relevant CFC formulas. I authored PJB37; the sharper cap factor and
Poisson concentration argument here were independently reconstructed.
The first MSC version used the scalar block trace bound for the full
matrix trace. The revised source correctly distinguishes 2A from 2dA,
preserves the former bytes, and changes no displayed theorem.

## 1. Scaling and concentration

The substitutions a=pb and then absolute future age=tau r give the
normalized intensity and cap in M2. The stable scaling of da cancels
the calendar factor exactly. Thus the one-time covariance law is
independent of tau; this does not assert a simultaneous pathwise band.

Integrating the capped first moment gives
`B^(1-beta)/Gamma(2-beta)`. The three scalar block entries of its r
integral are beta times `1/(1+2beta),1/(1+beta),1`, respectively,
with the common Gamma factor in M3. Its determinant is strictly
positive. The mean therefore remains epsilon M_beta as A decreases.

The second capped moment equals
`2B^(2-beta)/[(2-beta)Gamma(1-beta)]`, including the full tail above
the cap. Multiplying by the normalized intensity gives variance
O(epsilon A) for each scalar entry. Each matrix jump has operator
norm at most 2A. The stated exponential remainder bound with parameter
of order 1/A gives deviation exponent of order epsilon/A. Controlling
the three block entries controls the two matrix inequalities defining
E_A, proving M4. No normal approximation is used.

## 2. Positive and inverse moments

The revised full trace jump bound is 2dA. The Poisson exponential
formula and A<=epsilon give a uniform moment-generating bound at
scale epsilon, and hence all positive moments in section 3.

For the two retained time windows, each contribution to a quadratic
form is bounded below by its scalar mass times the minimum of
`|rx+v|^2` on that window. The sum of the two minima has a strictly
positive minimum on the unit sphere: a nonzero affine vector function
of r cannot vanish at a point in each of two disjoint windows. This
proves M5 even when the retained mass inside a window is concentrated
at arbitrary mark times.

The uncapped retained marks yield the two Laplace ranges in M6.
For z<=1/A their first moments are uniformly of order epsilon; for
z>=1/A retaining b<=a_beta/z yields the stable z^beta lower exponent.
After q=epsilon z, the exponent is bounded below by
`c min(q,q^beta)` uniformly for A<=epsilon. Positive Laplace
integration therefore proves every inverse moment in M7. Combining
that moment at order 2m with M4 by Cauchy proves M8, with a smaller
exponential constant as explicitly stated.

## 3. The entire actual copy on the bad event

The scaled inverse clock M9 follows from L_t=(tau I,I)^T and the
normalization of Gamma_p. LCP with theta=1 bounds the whole optimized
Fisher path, not a frozen Euler positive part. Its variance integration
gives M10 for the complete capped copy; the covariance convention
change a=2s only changes a fixed normalization constant.

Multiplying M8 by the literal intensity gives

    c_* epsilon^(-beta)
       =epsilon A^(beta-1)epsilon^(-beta)
       =(epsilon/A)^(1-beta),

so M11 has the correct factor and is independent of p. The changed
receiving decision and all cap-tail marks have already been counted.
The observer is not conditioned on E_A, and the physical row is not
reselected separately on its good and bad realizations.

## 4. The sharper quadratic factor and conditional conclusion

The global bound `H_beta(x)<=C x^(1-beta)` proves the PJB quotient
bound with the factor A_cap^(beta-1) for every A_cap>0. For t<=1,
minimization of `(rho_p+t)t^(beta-1)` gives rho_p^beta. For t>=1,
`e^t(1-e^(-t))t^(beta-1)` has a positive lower bound. Thus the
sharpened M12 is valid; the earlier minimum with 1 was unnecessary.

On the good band the normalized cap is at most C A/epsilon. Since
beta-1 is negative, this gives the correct lower bound for the allowed
copy intensity. Its ratio to the actual intensity is controlled by
epsilon^beta, so small fixed epsilon pays the quadratic comparison
uniformly as A decreases. The same limit retains the coarse covariance.

Finally, if the two nonlinear allocation premises in section 6 hold,
the joint floor is nonnegative off the good event, the bad copy is M11,
and the absolute leading clock averages using M7. This gives exactly
the p^(1-beta) and eta_A terms of M14. The source explicitly does not
prove either nonlinear premise. The native coarse/fine parameter order
is conditional on constants remaining uniform in those comparisons.
No complete current or regularity conclusion is inferred by this audit.
