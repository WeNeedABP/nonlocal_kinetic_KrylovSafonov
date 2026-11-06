# Independent reconstruction of the weighted occupation estimate

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Complete source reviewed: `weighted_spatial_occupation_translation_20261026.md`,
frozen `0e57db429d73a893c02151adaee5501828eb7fd6`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** The reviewer
authored the earlier RTO/WOC/FKC inputs and did not originate or write
the weighted Lp improvement. The complete WRT1--6 source was read and
its changed estimates reconstructed. The parent review was read only
after that reconstruction; this report does not count that review as
an additional independent proof.

## WRT1--2: hypotheses and unrestricted spatial moments

For the actual stopped predictable kernel, counting jumps above R/4
costs C T R^(-sigma). The compensated smaller increments have bracket
at most C T R^(2-sigma); symmetry removes their compensating drift.
Thus Doob's maximal inequality gives the claimed R^(-sigma) tail,
including an arbitrarily large retained stopping jump. Independence
of increments is not used. Integrating the tail yields every moment
q<sigma of the stopped velocity supremum. The pathwise inequality
sup|X-X0|<=T sup|V| then gives the spatial moment without any Jensen
step for a concave power.

The exponent restrictions have compatible, distinct purposes:
p>sigma for the small-jump p integral, p<=2 for the quadratic-variation
comparison, and p<1+sigma for the reciprocal spatial Holder weight.
The explicit p=1+sigma/2 and a=3/2 have a(p-1)=3sigma/4<sigma.

## WRT3: the weighted strip current

The two bounds ||H_epsilon||infinity<=C/epsilon and
Lip(H_epsilon)<=C/epsilon^2 give Gamma_p(H_epsilon)
<=C epsilon^(-p-sigma). For the pure-jump strip martingale, BDG and
(sum b_j^2)^(p/2)<=sum|b_j|^p yield the maximal p estimate. Bounded
H_epsilon and its bounded compensator drift justify localization;
the estimate subsequently gives the required finite p moment.

For rho(z)=(1+|z-X0|)^(-a), integrating the reciprocal Holder weight
over the strip [X_r,X_r+Delta] gives at most
C Delta(1+|X_r-X0|)^(a(p-1)). WRT2 controls this moment, so weighted
Holder in space and concave Jensen in probability give exactly
C Delta^(1/p) epsilon^(-1-sigma/p). The latter Jensen application has
the correct direction and is distinct from the avoided velocity-time
Jensen error.

The random spatial strip field can be constructed locally in L2 using
the original RTO stochastic Fubini argument. Its weighted p estimate
gives the global L1 current, so no deterministic spatial support is
silently reintroduced.

## WRT4--6: optimization, finite variation, and scope

The translation product identity has unchanged bounded endpoint and
drift terms. Balancing the slab error with the weighted current gives
epsilon=Delta^(1/(p*kappa+p+sigma)) and the claimed exponent. The
remaining drift has a strictly better exponent by
(p-1)(kappa+1)/(p*kappa+p+sigma). Negative increments are covered by
the reversed strip; a countable test class and rational upper times
justify the TV supremum.

For sigma<1, the actual increment-even path has finite variation and
zero continuous finite-variation drift under the stated convention.
The expected variation of H_epsilon(V) is bounded by its jump
compensator, C T epsilon^(-1-sigma), even though V itself can have an
infinite expected total variation from its large jumps. The spatial
BV argument is pathwise on the random compact range. It therefore
does not need a deterministic range or a first moment of large jumps.
Balancing the two remaining terms gives kappa/(kappa+1+sigma).

Replacing the earlier FKC exponent is valid because its clock proof
uses precisely this cumulative random spatial TV estimate. Its own-
filtration, autonomous reference, same initial velocity, and finite
physical interval qualifications remain necessary. No joint clock-
space TV, arbitrary moving selector, or target Holder conclusion is
asserted. No repair requested.
