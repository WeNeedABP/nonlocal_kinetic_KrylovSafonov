# Uniform-threshold full-Airy countertests for every exponent below one quarter

Date: 2026-10-28. Author: /root/final_eut_audit.
Status: quantitative strengthening of the audited EUT geometric construction;
root review requested. No actual positive finite hinge source is constructed.

## EUQ1. Statement and quantifiers

For every prescribed q with 0<q<1/4 there is a strictly convex C1,3/4
planar potential U, locally W2,p for some p in(1,2), with ordinary Hessian
of rank at most one almost everywhere, such that on one fixed interior
physical patch

    sup_(c in R) integral rho |b-c|^(-q) dt dy < infinity,
    D2U = rho [[b^2,-b],[-b,1]].

Its MDI dual F still fails weak Sard: a positive-area critical set has a
nonzero pushforward with L2 density, and its points belong to positive-
length connected level components. The potential and finite constant may
depend on q. No assertion at q=1/4, and no one potential working for all
q<1/4 simultaneously, is needed or claimed here.

This is a construction in convex Airy geometry, not an actual stable law.
It does not supply time-slice inverse estimates or finite positive hinge
production. The whole-graph source route and original kinetic target
remain open.

## EUQ2. A faster permitted mesh gives an almost quadratic monotonicity bound

Use the same Liu--Maly construction as EUT, with fixed p in(1,2), and
keep the stage condition delta_j<=Lambda_j/8. EUT's verified calculation
then gives

    D2f_j >= 4^(-j) Id.

Replace only the freely shrinkable C1-error upper bound by

    epsilon_j <= 2^(-j^2-10),       j>=1.

These errors also determine upper bounds for the nested frozen mesh
cells. They may still be reduced to meet the primary construction's
Section8 bounds for a C1,3/4 limit. All requirements are upper smallness
bounds; there is no lower bound on epsilon_j or restriction preventing
finer mesh refinement. The stage lower Hessian bound depends on j,
not on the number or size of cells at that stage.

For 0<r<=1 set L=log2(1/r) and

    j=max(1,ceil(sqrt(L))).

Then j^2>=L, so every relevant cell has diameter at most r/1024.
The frozen exit/entry argument from EUT2 gives, with r=|x-y|,

    (grad U(y)-grad U(x)).(y-x) >= (1/2) 4^(-j) r^2.

For every fixed eta>0,

    j <= sqrt(L)+1,
    4^(-j) >= 2^(-2) 2^(-2 sqrt(L))
             >= 2^(-2-1/eta) 2^(-eta L).

The last inequality follows from
eta L-2 sqrt(L) >= -1/eta, completing the square in sqrt(L).
Consequently

    (grad U(y)-grad U(x)).(y-x) >= c_eta r^(2+eta).
                                                        (EUQ2.1)

This bound holds for every eta>0 for the same chosen U, with constants
depending on eta. A fixed compact-patch enlargement handles distances
above1 when needed. It does not imply a uniformly positive ordinary
Hessian or a biLipschitz gradient. In particular it is compatible with
the ordinary Hessian's rank deficiency.

## EUQ3. Optimized slope/intercept energy

Rotate generically and add Mt exactly as in EUT, so rho>0 trace-almost
everywhere and U_t>=1 on a larger compact rectangle K0. Put

    lambda_0=trace D2U in L^p(K0),
    f=U_t+b U_y,
    m=(b,f)_#(lambda_0 dz|K0).

Along every unit direction e, (EUQ2.1) implies

    partial_e U(z+h e)-partial_e U(z) >= c_eta h^(1+eta)

when the segment lies in K0. A ball of radius r centered at(b0,f0) in
slope/intercept space pulls back into a band of width Cr for
(1,b0).grad U. Normalizing that direction only reduces the width.
Every directional section of this band has length at most
C_eta r^(1/(1+eta)). The orthogonal projection length of K0 is bounded
uniformly in direction. Hence the band area has this same upper bound.
Holder with lambda_0 in L^p yields

    m(B(z,r)) <= C r^a,
    a=(1-1/p)/(1+eta),             0<r<=1,
                                                        (EUQ3.1)

uniformly in z. Thus I_delta(m)<infinity for every delta<a.

Choose p<2 sufficiently close to2 and eta>0 sufficiently small that

    2q < (1-1/p)/(1+eta) = a.

This is possible exactly because q<1/4. Fix numbers

    2q < 2beta < delta < a.

The EUT4 pair-projection estimate, followed by the same dyadic
Borel--Cantelli argument, gives for almost every sufficiently small
shear parameter epsilon

    sup_c (pi_epsilon# m)([c-r,c+r]) <= C_epsilon r^beta.

Since q<beta, layer cake proves the required uniform q-potential.
The measure m can have unbounded support; its finite mass handles
pair distances or potential distances at least1, just as in EUT.

## EUQ4. The weak-Sard countertest survives unchanged

The construction still gives C1,3/4 and W2,p strict convexity with
rank-one ordinary Hessian. Its compact nonzero Monge--Ampere piece
mu has finite1-energy because the gradient's exponent is3/4. Adding
Mt makes R(t,y)=(y,U(t,y)) biLipschitz. Hence for almost every epsilon
in the same small interval, (y+epsilon U)_#mu has nonzero L2 density.
Intersect this full-measure set with the good set in EUQ3.

The graph shear F_epsilon(t,y)=(t,y+epsilon U) has D=1+epsilon U_y
bounded above and away from zero, and preserves convexity, C1,3/4,
W2,p and rank deficiency on a common smaller convex patch. Its exact
identities are

    b_epsilon(F_epsilon z)=b+epsilon f,
    rho_epsilon dz'=rho D^(-2)dz <= C lambda_0 dz,
    MA_Uepsilon|F_epsilon(K)=F_epsilon#(D^(-3)mu).

Thus the all-threshold q-potential and nonzero L2 spatial curvature
projection hold simultaneously. The existing EWS/MDI area formulas
and positive-length-level argument give the asserted weak-Sard failure.
The larger rectangle K0 is chosen before the shear interval, and the
final patch has preimage inside K0 for every admitted epsilon, so the
potential estimate applies to the whole final patch.

## EUQ5. What this strengthens and what remains unpaid

The fixed q=1/72 in EUT was a convenient choice, not a geometric upper
limit. Faster mesh refinement improves that countertest to each q<1/4
without altering its Airy compatibility or critical-pushforward failure.
For a source argument requiring an inverse moment q>sigma-1, this
particular geometric obstruction can therefore be made compatible with
that numerical inequality whenever 1<sigma<5/4. This is only a comparison
of exponents; it does not supply the other actual-law hypotheses.

Neither finite positive hinge-current divergence, a stable martingale
representation, nor any deterministic-time nonconcentration estimate is
obtained. Establishing a source-sensitive finite tangential lift remains
a separate obligation. No unrestricted Holder conclusion, counterexample,
or necessity of the displayed exponent ceiling is claimed.
