# Stronger phase weak bounds from the uniform ray-density estimate

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary sharpening, author checked; independent review requested.

The previously audited GUI estimates remain valid. Their use of the
two-dimensional BV-to-L2 inequality was unnecessarily weak: GPR/FGR
already give a uniform L-infinity bound for each receiving-velocity ray.
This note records the stronger consequence without changing the frozen
GUI proof or its clock limitations.

## GSB1. Pressure phase density is uniformly bounded

For p=2 in GPR, or an admissible p=1+beta in FGR, the actual p-pressure
ray measure satisfies

    M_(u,p)(B)<=C|B|   for every Borel B subset R,

with the SAME C for every u in the fixed receiving support. Let E be any
Borel subset of phase (y,u). Integrating its sections E_u gives

    zeta_p(E)
       =(q/D^p) integral H(u)M_(u,p)(E_u)du
       <=C||H||_infinity |E|.                      (GSB1.1)

Thus zeta_p has a uniformly L-infinity joint phase density. This section
argument does not require choosing compatible pointwise representatives
of the individual ray densities. The same statement holds for a capped
submeasure and for the quadratic full finite-reset extension in FGC.

## GSB2. Ordinary and pressure-one record exponents

Apply GUI's exact same-path Cox comparison, but use GSB1.1 instead of its
weaker L2 estimate. For the ordinary receiving-H phase record P,

    P(E)<=C[delta+delta^(-p)|E|],    0<delta<=1.

The near-diagonal estimate still comes from integrating receiving u first;
it does not use a source or conditional velocity density. Optimization
gives

    P(E)<=C |E|^(1/(p+1)),
    density(P) uniformly in weak L^((p+1)/p).        (GSB2.1)

Hence quadratic pressure gives weak L^(3/2), and fractional pressure gives
a strictly larger exponent. Every lower strong exponent is uniformly
bounded on the fixed phase support. The cap passes by submeasure domination.

For the pressure-one component M of SGC, the near-diagonal mass is O(delta^2)
and the far factor is delta^(-(p-1)). Thus

    M(E)<=C |E|^(2/(p+1)),
    density(M) uniformly in weak L^((p+1)/(p-1)).     (GSB2.2)

For example the quadratic choice gives weak L^3 for M.

## GSB3. Flux and clock-tensor exponents

For SGC's sign-flux Q, choose max(0,sigma-1)<gamma<1 as in GUI3.
The same split now reads

    Q(E)<=C[delta^(1-gamma)+delta^(-(p+gamma))|E|],

so

    Q(E)<=C |E|^((1-gamma)/(p+1)),
    density(Q) uniformly in weak L^((p+1)/(p+gamma)). (GSB3.1)

Its bounded-clock multiples and the compensated current inherit the
corresponding positive weak exponent. The signed clock component C is
dominated by the ordinary-record estimate GSB2.1.

GCT's DIFFERENT convex-primitive flux A_beta is bounded above and below.
Its Q measure is jointly comparable to the ordinary receiving record.
Therefore every entry of GCT's clock-moment tensor has uniformly bounded
weak L^((p+1)/p) phase norm, in addition to the finite-divergence and
determinant estimates proved there. Since GCT uses p<2, this exponent is
strictly larger than 3/2.

## GSB4. Scope

These exponents apply after forgetting the physical record clock. They do
not imply a density bound in (s,y,u), a temporal modulus for f, a common
clock submeasure, or a density estimate for future actual process states.
Any compensated-compactness or observability application still needs its
own product/limit hypotheses; no such theorem is asserted from the weak
exponents alone.
