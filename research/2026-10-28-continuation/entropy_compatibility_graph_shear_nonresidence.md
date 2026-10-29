# A graph shear removes every velocity atom from a strictly convex Airy countertest

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact geometric strengthening of EWS; independent audit requested.
It supplies every-threshold nonresidence, but NOT every-threshold inverse-gap
bounds or actual finite positive hinge sources.

## EGS1. Convex graph shear and exact transformed moments

Let U be strictly convex, C1, locally W2,p with p>1 on a planar domain,
with rank D2U<=1 almost everywhere. Work on a compactly contained patch
where U and grad U are bounded. After a generic initial rotation, write

    A=D2U=[[rho b^2,-rho b],[-rho b,rho]],
    rho>=0,    rho(1+b^2)=trace A locally integrable,

with rho>0 at almost every nonzero-Hessian point. The generic-rotation
justification is EWS3; no actual law is assumed.

For sufficiently small epsilon define the change of physical coordinates

    t'=t,       y'=y+epsilon U(t,y),
    U'(t',y')=U(t,y),       D=1+epsilon U_y>0.

On the chosen patch the coordinate map F_epsilon is C1 and locally
bi-Lipschitz; after shrinking, use a convex ball in its image. The ordinary
Sobolev chain rule gives

    grad U'(F_epsilon z)=grad U(z)/D,
    D2U'(F_epsilon z)=D^{-1} DF_epsilon(z)^{-T}
                                      A(z) DF_epsilon(z)^{-1}.   (EGS1.1)

Thus U' remains locally W2,p, its Hessian is positive semidefinite of rank
at most one, and it is convex on the new convex ball. The projective map
p -> p/(1+epsilon p_y) is injective where its denominator is positive.
Strict convexity makes grad U injective, so grad U' is injective too;
consequently U' is strictly convex. If grad U is alpha-Holder, so is grad U'.

The null direction (1,b) transforms to

    DF_epsilon(1,b)=(1,b'),
    b'=(1+epsilon U_y)b+epsilon U_t=b+epsilon f,
    f=U_t+b U_y.                                           (EGS1.2)

Since the second column of DF_epsilon^{-1} is (0,D^{-1}),

    rho'(F_epsilon z)=rho(z)/D^3,
    rho'(z') dz'=rho(z) D^{-2} dz.                          (EGS1.3)

These identities retain the two pressureless moment compatibilities because
the transformed matrix is again the Hessian of one scalar potential. They
are geometric identities and do not retain a specified martingale generator.

## EGS2. Strict convexity removes point atoms of the slope/intercept measure

On a fixed larger compact patch let

    m=(b,f)_#(rho dz).

This is a finite measure on R2. It has no point atoms. Indeed, for fixed
(b0,f0), its preimage is contained in

    {z : (1,b0).grad U(z)=f0}.

On each line parallel to (1,b0), the restriction of U is differentiable
and strictly convex. Its derivative is strictly increasing, so the displayed
level set meets each such line at most once. Fubini implies that this level
set has planar Lebesgue measure zero. The absolutely continuous measure
rho dz gives it zero mass. This argument works for every (b0,f0), without
selecting a point-dependent null exceptional set in the conclusion about m.

A finite nonatomic planar measure charges at most countably many straight
lines. Distinct lines meet in one point of zero m-mass, so their positive-mass
pieces are pairwise disjoint modulo m; a finite measure admits at most
countably many such pieces. Therefore there are at most countably many
projection directions for which a one-dimensional projection of m has an
atom: an atomic projected value is precisely a positive-mass fiber line.

For all epsilon outside this countable exceptional set, the projection
(b,f) -> b+epsilon f is nonatomic. By (EGS1.3), multiplication of the original
measure by the bounded strictly positive D^{-2} changes none of its null
sets. Hence, for this one epsilon and EVERY real c simultaneously,

    integral 1_{b'=c} rho' dz'=0.                           (EGS2.1)

Local restriction to a smaller convex patch preserves the conclusion.
This proves simultaneous nonresidence at all velocity thresholds.

## EGS3. Compatibility with the EWS weak-Sard countertest

Start with the Liu--Maly potential used in EWS, with p=3/2 and Holder gradient
exponent alpha=3/4. Apply EGS1--2 on a larger compact patch and choose a
smaller convex ball in the image. All properties needed in EWS2 remain:
strict convexity, C1,alpha regularity, W2,p, and a rank-one ordinary Hessian.
In particular its positive Monge--Ampere measure on a compact sub-ball has
the same r^{2alpha} upper growth bound, so it has finite 1-energy.

Perform EWS3's final generic rotation to arrange both a nonzero L2 spatial
projection of that Monge--Ampere measure and the one-threshold inverse-gap
bound for q=1/2. This final rotation preserves (EGS2.1). To check this, note
that any fixed Hessian direction corresponds to one fixed velocity b'.
Equation (EGS2.1), together with trace A'=rho'(1+(b')^2), says the Hessian
trace measure gives zero mass to every fixed direction. Orthogonal rotation
preserves that property, and the new rho is bounded by the rotated trace.
The exceptional vertical direction therefore also carries no trace mass.

The rest of EWS4--5 is unchanged. Thus its full Airy weak-Sard failure can
be arranged simultaneously with EVERY-threshold nonresidence, as well as
one-threshold W^{1,5/2} dual regularity. This strengthens the geometric
countertest but does not refute the actual PTC inverse-gap estimates.

## EGS4. Exact missing quantitative obligation

Nonatomicity supplies no negative-power bound. For example, put mass
proportional to n^{-2} uniformly on each interval
`[exp(-n^2),2 exp(-n^2)]`. This is a finite nonatomic measure, but its
q-potential at c=0 is infinite for EVERY q>0. The shear argument provides
no uniform Frostman or energy estimate for m=(b,f)_#(rho dz), and therefore
no uniform bound on the q-potentials of its projections.

To upgrade EGS to the actual every-threshold premise one must prove a
quantitative concentration estimate for this slope/intercept measure,
or modify the construction to ensure such an estimate. Strict convexity
alone paid only zero mass of individual fibers. Positive finite actual
hinge sources and a stable martingale realization are also still missing.
Neither EGS nor EWS resolves the exact unrestricted target.
