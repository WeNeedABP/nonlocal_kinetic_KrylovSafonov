# Uniform logarithmic coupling cost does not give uniform Dini tails

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact analytic countertest. This is not a kinetic-law or
ancient-field counterexample.

## LMC1. A compact family with uniformly bounded full log cost

For integers n>=1 define two finite measures on R by

    mu_0,n=delta_(-2)+(1/n)delta_0,
    mu_1,n=delta_2+(1/n)delta_(exp(-n)).

The only pair of opposite-color support points at distance less
than one is (0,exp(-n)). Its logarithmic cost is n, and its maximum
couplable mass is 1/n. Therefore the supremum over ALL partial
couplings is exactly

    K_n=sup_pi int log^+(1/|x-y|)d pi=1.             (LMC1.1)

The total masses are bounded by four, and the family is supported
in [-2,2]. Both priors converge weakly to their respective bulk
atoms at -2 and 2. Thus noncompactness, mass growth, or replacing
all-coupling cost by product cost plays no role.

## LMC2. A positive risk integral survives at arbitrarily small scales

Let q_e be the centered Gaussian density of standard deviation e,
and let R_n(e) be the unnormalized posterior variance in LPD1.
For the two microscopic atoms alone, each of mass 1/n, the risk is

    (1/n)int q_e(z)q_e(z-exp(-n))
                  /(q_e(z)+q_e(z-exp(-n)))dz.

There is a numerical c>0 such that this is at least c/n whenever
e>=exp(-n): after scaling z by e, the separation belongs to [0,1],
and the two Gaussian densities have a uniform positive overlap on
a fixed interval. The map (a,b) -> ab/(a+b) is increasing in each
nonnegative argument. Adding the two bulk atoms therefore cannot
decrease the risk, so

    R_n(e)>=c/n,     exp(-n)<=e<=1.                  (LMC2.1)

Fix any 0<e_0<1. For n>log(1/e_0),

    int_0^(e_0) R_n(e)de/e
       >=(c/n)[n+log(e_0)].                         (LMC2.2)

Consequently

    lim_(e_0 downarrow0) sup_n int_0^(e_0) R_n(e)de/e >=c. (LMC2.3)

Normalizing the combined color mass to one only changes c by a
bounded factor. The limiting bulk prior has a finite Gaussian
Dini integral and a vanishing Dini tail. The nonzero quantity in
(LMC2.3) is therefore lost under weak convergence of the priors.

## LMC3. Exact implication for the proposed application

LPD proves a uniform bound on the FULL Dini integral from a uniform
all-partial-coupling log bound. For a single fixed limiting prior,
its finite Dini integral has a vanishing tail by absolute
continuity of integration. What does not follow is a uniform
vanishing tail over approximating priors.

This distinction matters if a passive-current estimate is first
proved at a positive copy cutoff and then a prelimit family is
sent to zero field exponent. The order of limits must either keep
one limiting prior fixed before removing the copy cutoff, or pay
the possible microscopic current defect separately. Uniform log
cost, compact support, and weak convergence alone do not pay it.

The example has no claimed compatibility with the repository's
actual stable kinetic dynamics or complete ancient two-anchor
field. Those extra structures may still rule out this mechanism.
