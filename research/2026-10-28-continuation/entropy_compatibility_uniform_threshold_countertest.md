# Full Airy weak-Sard failure with a uniform inverse-gap bound at every threshold

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: complete geometric candidate; independent audit requested.
It strengthens EWS/EGS to a uniform every-threshold inverse-gap estimate.
It still supplies NO actual finite positive hinge-source identity or stable
martingale law. The original unrestricted target remains open.

## EUT1. Statement

There exists a strictly convex C1,3/4 planar potential U, locally W2,3/2,
with rank D2U<=1 almost everywhere, such that on a fixed interior physical
patch, writing its Hessian in Airy form

    D2U=[[rho b^2,-rho b],[-rho b,rho]],

one has, for q=1/72,

    sup_{c in R} integral rho |b-c|^{-q} dt dy < infinity.   (EUT1.1)

Its dual MDI field F=partial_eta (U+y^2/2)^* nevertheless fails weak Sard
in exactly EWS's strong form: a positive-area critical set has a nonzero
pushforward with an L2 spatial density, including the positive-length
level-component refinement. Thus convex Airy compatibility plus a uniform
all-threshold estimate of the IHL exponent type does not alone give weak
Sard. The finite positive physical hinge source remains an additional,
unpaid actual-law premise.

## EUT2. A quantitative choice inside the Liu--Maly construction

Primary source, directly checked at Lemma 1 (3.2), Section 4.2--4.3,
property (4.5), Section 7, and Theorem 2 in Section 8:
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf

Use their planar construction with Sobolev exponent p=3/2. Its smooth
strictly convex stages f_j start from f_0=|z|^2/2. At stage j let
Lambda_j=min lambda_min(D2f_{j-1}). The freely shrinkable parameter delta_j
in (4.6)--(4.7) may additionally satisfy delta_j<=Lambda_j/8. The local
perturbation bound (3.2), its error epsilon_0<=delta_j, and the approximation
of D2f_{j-1} by the cell-center matrix A_Q give, for every unit e,

    D2f_j[e,e]>= A_Q[e,e]/2-2delta_j >=Lambda_j/4.

Therefore

    D2f_j>=4^{-j} Id.                                      (EUT2.1)

This simply strengthens an upper smallness restriction; no averaging,
rank-decay, or W2,p estimate is changed. Also choose the freely shrinkable
C1 errors epsilon_j<=2^{-j-4}, together with the extra smallness choices
in their Section 8 for a C1,3/4 limit. The nested cell boundaries in (4.5)
have diameter at most epsilon_j, and grad f_j is frozen on those boundaries
at all subsequent stages.

Let U be the limit and |x-y|=r<=1. Choose j=ceil(log_2(1/r)), taking at least
j=1. The cell containing x and the cell containing y have diameter at most
r/16. The segment from x to y exits the first cell at xbar and enters the
second at ybar, with |ybar-xbar|>=r/2. Along that segment, convexity of U
places its endpoint directional derivatives outside the frozen interior
ones. The latter are those of f_j. Hence (EUT2.1) yields

    (grad U(y)-grad U(x)).(y-x)
       >=4^{-j} r |ybar-xbar| >= c r^4.                    (EUT2.2)

The same estimate with a smaller constant covers the compact domain's
remaining distances. This is a derived power monotonicity bound; it is
NOT inferred from forward Holder regularity. Shrinking delta_j and epsilon_j
as above is compatible with every condition used in the cited induction.

## EUT3. Positive energy of the slope/intercept measure

Rotate first so rho>0 at almost every nonzero-Hessian point, as in EWS3.
On a compact rectangle K0 inside a larger open rectangle let
lambda_0=trace D2U, which belongs to L^{3/2}.
Add a sufficiently large affine term M t to U so that U_t>=1 on a larger
patch; this changes neither Hessian, velocity b, nor (EUT2.2). Put

    f=U_t+b U_y,       m=(b,f)_#(lambda_0 dz).

We claim the UNIFORM ball estimate

    m(B((b0,f0),r))<=C r^{1/9},       0<r<=1.              (EUT3.1)

For a preimage point in this ball,

    |(1,b0).grad U-f0| <=(1+||U_y||_infinity) r.

Let e=(1,b0)/sqrt(1+b0^2). The corresponding band for partial_e U has
width at most C r/sqrt(1+b0^2). Along each line parallel to e, (EUT2.2)
gives `partial_e U(z+he)-partial_e U(z)>=c h^3` for h>0.
The band's intersection with that line is therefore an interval of length
at most C r^{1/3}, uniformly in its center and b0. Fubini bounds its planar
area by C r^{1/3}. Holder with lambda_0 in L^{3/2} gives (EUT3.1).
It follows by layer cake that I_delta(m)<infinity for every delta<1/9;
fix delta=1/12. This holds even if the slope/intercept support is unbounded:
the contribution from pair distances >=1 is bounded by m(R2)^2.

## EUT4. A generic one-parameter shear gives UNIFORM projection concentration

For epsilon in a fixed bounded interval define pi_epsilon(b,f)=b+epsilon f
and nu_epsilon=pi_epsilon# m. For any distinct z,z' in R2,

    Leb{epsilon: |pi_epsilon(z-z')|<r}
       <= C min(1,r/|z-z'|)
       <= C r^delta |z-z'|^{-delta}.                      (EUT4.1)

For the first inequality, if a cancellation occurs and |z-z'| is larger
than a fixed multiple of r, the f-component of z-z' must be a fixed
positive proportion of its norm; the interval of admissible epsilon then
has length at most 2r/|f-f'|. The remaining case is immediate.
Integrating (EUT4.1) against m times m gives

    integral Q_epsilon(r) d epsilon <= C r^delta I_delta(m),
    Q_epsilon(r)=double_integral 1_{|u-v|<r}
                                      dnu_epsilon(u)dnu_epsilon(v).

Every interval of radius r has squared mass at most Q_epsilon(3r).
For dyadic r_n=2^{-n}, Markov and Borel--Cantelli show that, for almost
every epsilon and every fixed beta<delta/2,

    sup_c nu_epsilon([c-r,c+r])<=C_epsilon r^beta,
                                                 0<r<=1. (EUT4.2)

Indeed the exceptional probability at scale r_n is at most
C r_n^{delta-2beta}, which is summable; dyadic interpolation and finite
mass handle all scales. Choose beta=1/36 and q=1/72. Layer cake then gives

    sup_c integral |u-c|^{-q} dnu_epsilon(u)<infinity.      (EUT4.3)

This is a uniform ALL-c conclusion, not merely a Fubini assertion for
almost every threshold.

## EUT5. The same shear pays the Monge--Ampere spatial projection

Use the graph shear from EGS:

    F_epsilon(t,y)=(t,y+epsilon U(t,y)),
    U_epsilon(F_epsilon z)=U(z),       D=1+epsilon U_y.

Restrict epsilon to a sufficiently small interval, so D stays bounded above
and away from zero. EGS proves preservation of strict convexity on a common
interior convex image patch, C1,3/4, W2,3/2, and rank-one ordinary Hessian,
and gives

    b_epsilon(F_epsilon z)=b+epsilon f,
    rho_epsilon(F_epsilon z)=rho/D^3,
    rho_epsilon dz'=rho D^{-2} dz <=C lambda_0 dz.         (EUT5.1)

Consequently (EUT4.3) implies (EUT1.1) for U_epsilon.

We must also retain EWS's L2 spatial projection, without a further rotation
that might introduce a projective slope pole. Choose a compact physical
ball K with positive Monge--Ampere mass mu=MA_U|K. Its C1,3/4 gradient gives
`mu(B_r)<=C r^{3/2}`, hence I_1(mu)<infinity as in EWS2. Since U_t>=1,
the map R(t,y)=(y,U(t,y)) is bi-Lipschitz on the compact rectangle: y is
retained, and strict monotonicity with a lower derivative bound in t gives
its Lipschitz inverse. Explicitly, comparison first at fixed y and then at
fixed t gives |Delta t|<=|Delta U|+||U_y||_infinity |Delta y|. Thus R#mu also has finite 1-energy. The elementary
Fourier/polar projection argument gives an L2 density for

    (y+epsilon U(t,y))_#mu

for almost every epsilon in the SAME small parameter interval.

The exact Monge--Ampere change under this graph shear is

    MA_{U_epsilon}|F_epsilon(K)
       = F_epsilon#(D^{-3} mu).                            (EUT5.2)

Indeed grad U_epsilon(F_epsilon z)=P_epsilon(grad U(z)), where
P_epsilon(p)=p/(1+epsilon p_y), and det DP_epsilon=(1+epsilon p_y)^{-3}.
The smooth change of variables for this injective projective map, together
with injectivity of grad U, proves (EUT5.2) for every Borel subset of K.
Its spatial projection is dominated by a fixed multiple of the preceding
L2 projected measure, and so is itself nonzero and L2.

Both good-parameter sets have full measure. Choose one epsilon in their
intersection. Take K sufficiently small initially and the allowed epsilon
interval sufficiently small so its image stays in one common interior
convex patch Omega_prime of the transformed domain, with
F_epsilon^{-1}(Omega_prime) contained in K0 for every admitted epsilon.
The measure m in EUT3 is taken over that larger K0, so its potential bound
dominates the whole transformed patch appearing in EUT1.1. Further compact restriction, if
needed for a dual chart, preserves the positive L2 projection after choosing
a positive-mass piece.

## EUT6. Conclusion and remaining actual-law boundary

Run EWS4--5 for this transformed potential and its nonzero compact
Monge--Ampere piece. MAR and MDI transport that piece to a positive-area
critical set Z of the dual F, with F#(1_Z)=the nonzero L2 spatial projection.
The positive-length-level argument is unchanged. EUT1.1 pays IHL-type
superquadratic inverse regularity at every fixed threshold, with one bound
uniform in the threshold on the fixed physical patch.

The example still does not assert that any physical hinge-current divergence
is a finite measure, is nonnegative, or equals the actual stable source.
Equation (EUT1.1) is a spacetime inverse-gap estimate; it does not supply
PTC's separate terminal-time nonconcentration bound on every time slice.
It has no martingale path representation. The new result therefore parks
uniform all-threshold inverse-gap estimates as a stand-alone weak-Sard
closure mechanism; the actual finite positive source is a genuinely
additional hypothesis which this construction has not reproduced.
