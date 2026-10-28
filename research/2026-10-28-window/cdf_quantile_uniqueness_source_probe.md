# Quantile-flow uniqueness does not yet pay the actual rank trace

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: precise auxiliary reformulation and primary-source scope check;
no new density-free renormalization theorem is asserted.

## CQU1. The canonical quantile curve has finite transport energy

For the square-integrable kinetic law, the actual coupling of X_s and X_t
gives

    W_2(mu_s,mu_t)<=int_s^t (E|V_u|^2)^(1/2)du.

In one dimension the increasing quantile coupling is optimal for squared
distance, so the quantile map t->Q_t belongs to AC2 with values in
L2((0,1)). Its energy is controlled by the actual velocity energy. When
the spatial laws are nonatomic, its velocity is the conditional mean
u(t,x)=E[V_t|X_t=x], evaluated at Q_t(m), for almost every (t,m).
One can verify the latter by differentiating smooth spatial tests along
the L2-AC quantiles and comparing with the actual continuity equation;
the difference of the two finite spatial currents has zero derivative
and hence vanishes.

Under an exact spatial tag, each tagged continuity equation has this same
mean velocity on its own mass. Thus a uniqueness theorem for the scalar
continuity equation in the class of measures dominated by the actual
mass would be relevant. It would identify the tagged evolution with
fixed subsets of canonical ranks.

This does not yet identify the ACTUAL rank path F(t,X_t) with a constant
rank or an AC path. Actual V may differ from u conditionally on X.
Even for the canonical tagged superpositions, uniqueness of a rough
scalar ODE or its relative continuity equation cannot be assumed from
the L2 transport energy. Unbounded compression is exactly where the
ordinary Sobolev chain-rule argument in CBL needed its product estimate.

## CQU2. The closest inspected one-dimensional theorem has stronger hypotheses

Primary manuscript inspected: N. A. Gusev, *On the one-dimensional
continuity equation with a nearly incompressible vector field*,
arXiv:1610.08848v1, later CPAA 18 (2019), 559--568,
DOI https://doi.org/10.3934/cpaa.2019028 . The full author manuscript was
read in its ResearchGate-hosted text:
https://www.researchgate.net/publication/309484159_On_the_one-dimensional_continuity_equation_with_a_nearly_incompressible_vector_field .
The publisher page was also checked; its full text was access-restricted.
Direct arXiv PDF/HTML reads failed, so no inaccessible version is claimed
to have been inspected.

The manuscript's Definition 1.1 assumes bounded velocity and a density
bounded above and away from zero. Its Theorem 2.4 permits a positive
locally bounded density and proves uniqueness for locally integrable
solutions. Theorem 2.5 instead permits a positive locally integrable
density but requires the transported solution itself to be locally
bounded. The proof explicitly pays the product of that solution with
the mollified Hamiltonian transport defect.

Our tagged solution is rho_i=chi_i rho, which can be as unbounded as
rho. Thus the locally integrable-density variant does not automatically
apply. The actual conditional mean velocity also need not be bounded,
and full support alone does not imply positivity of a Lebesgue density.
These are missing hypotheses, not technicalities supplied by the theorem.

The source therefore supports the already established bounded/dual-
integrability regimes, but it does not close the general actual CDF
trace. No external theorem from this search is used to infer that trace.
