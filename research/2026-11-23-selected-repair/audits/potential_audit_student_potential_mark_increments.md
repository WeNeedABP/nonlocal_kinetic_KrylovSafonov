# Independent audit of the explicit potential's natural mark increments

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.
Reviewed source: `../notes/repair_student_potential_mark_increment_bounds.md`,
PMI37, frozen Git blob `68cb258ad218967e85a6f72472db5ad08a960540`.
Verdict: **NO_GAP_FOUND in the stated finite-cutoff regularity, moments,
and actual affine-cap physical product estimate.** No complete corrected
entropy/copy comparison is certified.

The complete candidate was read. I authored GSC37 and the explicit
universal-potential reconstruction USP37, so this is an independent
check of the new derivative and product estimates, not an independent
origin verification of their potential formula. The full TPD26 source
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, PGC35, RTO35 and CFC35
had been read in their exact versions. The finite-cutoff formula M5
matches USP37 U1--U7 at blob `066544f4eded3babe505acc900ebde741d4d5edb`.

## 1. Covariance moments and literal mark geometry

The scalar regression and Schur-complement identities in M1--M2 are
correct. The inverse block g has every positive moment from the full
inverse covariance bound. Its reciprocal is
`S_0-S_1^2/S_2<=S_0`, so all negative g moments follow from positive
covariance moments. Also `S_2>=lambda_min(Sigma)` and S_1 is bounded
by a covariance norm, which pays c=S_1/S_2 by Holder. No independent
covariances at different calendar times are assumed.

The free-coordinate projection obeys exactly
`Pi_u L_t w=[1+A_u(u-t)]w`. Thus M10--M17 differentiate and evaluate
the true receiving displacement, not a source-frozen potential.

The integrated projection clock is
`[b^(1+sigma)-1]/[A(1+sigma)]` when A>0. Its lower bound by
`s b^sigma/(1+sigma)` is equivalent to `b^sigma>=1`. The A=0 case
is immediate. Consequently M7 removes the possibly large random
regression slope in the late-u derivative estimate with the stated
uniform constant.

## 2. Explicit Student derivatives and the near/late split

Differentiating the displayed Student factor in M4 gives M8: its
normalized first derivative is uniformly bounded, while the radial
scale is `(s+rho^sigma)^(1/sigma)`. The prefactor has the advertised
amplitude. The dyadic sum M9 follows by splitting at
`2^j=kappa ell^(1/sigma)`; the strict eta absorbs the possible equal-
exponent logarithm.

For M10, taking the derivative scale at most rho^(-1) and its
amplitude at most one gives the convergent sum
`C b kappa sum_j 2^(-(r+1)j)`. For M11, instead take the derivative
scale at most ell^(-1/sigma), retain the dyadic amplitude M9, and
apply M7. Both estimates are valid simultaneously.

On the early half of the future interval, `h_u>=h/2` and
`(u-t)/h_u<=1`, giving M12 and an interval of length at most h/2.
All its random factors have every finite moment. On the late half,
`u-t>=h/2` removes the differentiated projection factor through M7;
the remaining amplitude gives precisely
`h^(-eta/sigma) h_u^(-1+eta/sigma)` times a fixed g power. Its
integral is finite independently of the terminal cutoff. Minkowski
uses marginal/joint moment bounds only, not temporal independence.
This proves M14. The same argument without the derivative proves
the actual source/output supremum estimate M15.

These are finite-cutoff derivative estimates with uniform constants.
The candidate properly avoids declaring a classical derivative at
the zero-age limit; a limit is invoked only where it is defined.

## 3. All marks and the correlated weighted clock

The full mark bound M16 is the minimum of the global mean-value
bound and twice the actual uniform value bound. Dividing its first
coefficient by `kappa_t=h^(-1/sigma)sqrt(g_t)` gives exactly M17,
separately on `kappa_t|w|<=1` and its complement. Thus every large
receiving mark is retained, without requiring a first jump moment.

All products of the random quantities in M18 are paid by Holder
using M2, M14 and M15. In particular when a negative power of g
occurs, the Schur-complement bound in M2 pays it. Correlation of the
current covariance with the future potential causes no gap. The
fixed exponential has bounded derivative in P because P>=0, giving
`|Delta exp(-gamma P)|<=gamma|Delta P|` and the same type of moment
bound.

## 4. The actual affine-cap cross estimate

The affine field xi has the original PGC source, material, paired
curvature and squared-jump budgets at order 1/H. In the exact product

    Delta(KP)=K' Delta P+P Delta K,

the first Gaussian integrates to one at its true receiving output;
the second uses the Gaussian L1 translation bound. M17 therefore
gives the output-integrated increment bound
`C(K_N+L_N)min(kappa|w|,1)`.

For a uniformly bounded output multiplier, Cauchy--Schwarz over the
actual physical occupation, observer and complete stable mark space
puts `Gamma_q xi` in the first factor and
`E[(K_N+L_N)^2 kappa^sigma]` in the second. The full radial integral
of `min(kappa^2|w|^2,1)` is finite for every `0<sigma<2`. Integrating
M18 to the declared age floor gives exactly the logarithm in M19.
The actual row, fields and physical occupation are independent of
the realized observer, as required by RTO; no posterior-weighted
action is silently substituted for the PGC ledger. The source term
uses only the uniform potential moment and the paid actual absolute
source of xi.

Thus M19 is a genuine order `sqrt(log(T/epsilon)/H)` physical cross
estimate under the stated bounded native source budget. Its small
factor specifically comes from xi. It cannot be applied to
`Gamma_q(K,w)` with an arbitrary order-one entropy loss and no xi
factor. The candidate states that restriction explicitly, and leaves
the covariance-copy, Euler and complete-functional identities open.
No repair to the candidate is requested.
