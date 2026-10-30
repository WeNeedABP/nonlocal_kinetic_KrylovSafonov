# The critical-grid countermodel fails the exact kinetic Gaussian-observation bound

Date: 2026-10-30. Author: /root.
Status: complete quantitative comparison; independent audit requested.

CGS defeats every sparse-power and Osgood graph-cover deduction from
normal currents alone. It does NOT satisfy NGB's actual-noise observation
bound. This note identifies a concrete measurable estimator witnessing
that failure. Thus one cannot use CGS as a counterexample to a closure
that also uses the exact scale of NGB.

## CGB1. Frozen inputs and statement

Use the complete CGS free law from
scalar_critical_grid_sparse_cover_obstruction.md,
fbfc025e5497cd76c383c6cd87bbebb146c95fe3. Its scales satisfy

    R_n=R_(n-1) M_n^(-2),
    Delta_n=(M_n+1)R_n,
    P_(n-1)^2=R_(n-1)^(-1),
    M_n>=R_(n-1)^(-n^2).

At every level, lambda=nu tensor nu gives equal mass to its P_n^2
phase-square cylinders. Fix a slope t in [1,6/5] satisfying CGS4.1
for every positive reciprocal integer arithmetic exponent. This is a
full-measure deterministic set of slopes. Put X=A+tV and let G be an
independent standard one-dimensional Gaussian.

For every 0<gamma<1 and every zeta>0, there are Borel real functions
c_n such that, at epsilon_n=R_n and r_n=R_n,

    P(|V-c_n(X+epsilon_n G)|<=r_n)
                  / (r_n/epsilon_n^gamma)^zeta ->infinity.   (CGB1.1)

Hence no constant C can make NGB's observation-slab bound hold for this
free law, for any such pair of positive exponents. In particular it
fails at the actual kinetic gamma=1/(1+sigma) and every positive zeta.
The estimator may depend on n and t, as NGB's universal Borel-field
quantifier permits. No source or stable noise is added to CGS here.

## CGB2. Count candidate phase squares at the observation scale R_n

Fix a small arithmetic exponent e>0, and put kappa=e/(1+e). For all
positive integers q the selected slope satisfies

    dist(qt,Z)>=c_(t,e) q^(-1-e).

Consider one level-(n-1) phase parent. Its level-n child lower-left
corners have projected coordinates

    z_parent+Delta_n(i+t j),      0<=i,j<M_n.

Fix a real y and count child corners within 4R_n of y. For each fixed
velocity index j there is at most one such spatial index i once
M_n is sufficiently large, because 8R_n<Delta_n.

If two distinct candidate children have velocity indices j and j',
then q=|j-j'| is nonzero and

    dist(qt,Z)<=8R_n/Delta_n=8/(M_n+1).

The Diophantine lower bound therefore implies

    q>=c'_(t,e) M_n^(1/(1+e)).

Thus the distinct admissible j's in [0,M_n) have pairwise separation
at least that quantity. Their number is at most C_(t,e) M_n^kappa.
Across all P_(n-1)^2 parents, the number of candidate level-n phase
squares is consequently at most

    L_n=C_(t,e) R_(n-1)^(-1) M_n^kappa.              (CGB2.1)

This is an upper bound uniform in y. Coincident projections from
different parents are harmless because they are counted separately.

## CGB3. A measurable estimator with success probability at least 1/L_n

Let C range over the finite collection of level-n phase squares. Write
v_C for its lower velocity endpoint and z_C for the projection of its
lower-left corner. For every (a,v) in C,

    |v-v_C|<=R_n,
    0<=a+tv-z_C<=(1+t)R_n<=2.2R_n.

Use only observations with |G|<=1. Their contribution from C has the
Borel density

    f_C(y)=integral_C [1/R_n] phi((y-a-tv)/R_n)
                    1_(|y-a-tv|<=R_n) lambda(da,dv),

where phi is the standard Gaussian density. Whenever f_C(y)>0, the
center obeys |y-z_C|<=3.2R_n<4R_n. Thus at most L_n terms f_C(y) are
nonzero at any y, by CGB2. All terms are finite and Borel; no density
for the original unblurred spatial law is assumed.

Choose a square C(y) maximizing f_C(y), with a fixed finite tie rule,
and define c_n(y)=v_(C(y)). Where all terms vanish choose any constant.
This is a Borel estimator. If the true phase lies in C(y), its velocity
is within R_n of c_n(y). Therefore

    P(|V-c_n(X+R_n G)|<=R_n)
       >=integral max_C f_C(y)dy
       >=L_n^(-1) integral sum_C f_C(y)dy
       =L_n^(-1) P(|G|<=1)
       >=c_(t,e) R_(n-1) M_n^(-kappa).             (CGB3.1)

The Gaussian truncation only selects a subevent of the actual
observation experiment. Its fixed probability is independent of n,
and the full untruncated observation may do better. No claim that the
estimator identifies the initial phase perfectly is made.

## CGB4. Compare with every positive kinetic-scale slab exponent

Fix gamma in (0,1) and zeta>0 and put eta=(1-gamma)zeta>0. The proposed
NGB-type upper bound at r_n=epsilon_n=R_n would be C R_n^eta. Choose
one reciprocal-integer arithmetic exponent e so small that kappa<2eta.
Dividing (CGB3.1) by R_n^eta gives the lower bound

    c R_(n-1)^(1-eta) M_n^(2eta-kappa)
       >=c R_(n-1)^(1-eta-n^2(2eta-kappa)) ->infinity. (CGB4.1)

Here R_(n-1)->0 and the exponent tends to minus infinity. This proves
(CGB1.1). Constants depending on the fixed generic t and e do not
affect the conclusion. The full-measure slope set was chosen before
gamma,zeta; its countable family of Diophantine inequalities permits
the needed choice for every positive pair.

## CGB5. Exact implication for the remaining research problem

NGB1, scalar_noisy_position_arbitrary_hyperplane_bound.md,
4c9f15064d9f5327c4c54b5ef6d42d48163d9508, proves the precise upper
bound C(r/epsilon^(1/(1+sigma)))^zeta for every actual stable law and
every Borel observed normal/center, with some structural zeta>0.
Its lower stable input is the actual conditional projection theorem,
and its upper input is the short-time displacement moment.

A generic estimate C epsilon^(-a) r^b with different exponents does
not replace that exact bound. The calculation above shows that even
CGS's very rough graph can be predicted too accurately at selected
observation scales to satisfy NGB. Hence its geometric no-cover theorem
cannot by itself rule out a proof combining NGB with the sharp-family
source/current or logarithmic-prior information.

Conversely, this comparison does not remove NGB's explicit epsilon loss
in projected density estimates. No unsmoothed density, graph exclusion,
label communication or unrestricted Holder estimate is concluded here.
It only identifies an actual-law estimate genuinely absent from the
strongest current free normal-current countermodel.
