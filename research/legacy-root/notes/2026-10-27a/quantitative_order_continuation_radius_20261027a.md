# A structural quantitative continuation radius, and its exponent cost

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: written proof candidate; separate reconstruction requested.
This strengthens existential order openness but does not close the
possible lower endpoint of the good-order interval.

Inputs: the weighted pair selection of NLB/FVO; JSR's explicit uniform
one-sided mollification residual; the finite-remainder classical equation
and barrier comparison in TVA. The elementary parameter bound used below
is recorded in QOC2. No new regularity of the target kernels is assumed.

## QOC1. Quantitative statement

Fix d, lambda, Lambda and a compact order interval `[a,b]` inside `(0,2)`.
Use the normalized operator with factor `(2-sigma)/2`. Fix

    0<alpha<beta<min(1,a).

Suppose the classical kinetic C^beta estimate at sigma_0 in `[a,b]`
holds with constant C_0>=2 on fixed nested cylinders and the full
receiving-velocity strip. Then there are K>=e and Q>=1, depending only
on d,lambda,Lambda,a,b,alpha and the fixed cylinder margins, such that

    |sigma-sigma_0| <= (K C_0)^(-Q/(beta-alpha))          (QOC1.1)

implies the classical kinetic C^alpha estimate at sigma, with constant
at most

    (K C_0)^(Q/(beta-alpha)).                           (QOC1.2)

The estimates are asserted only for sigma in `[a,b]`. The constants do
not depend on individual derivatives or an unknown modulus of a solution.
One can use the explicit overestimate of Q described in QOC4. K is
obtained from the displayed elementary estimates and the fixed geometry.

## QOC2. Fixed smooth functions and changing order

For a bounded smooth g with bounded second velocity derivatives, uniformly
over sigma,sigma_0 in `[a,b]`,

    ||M_sigma^+- g-M_sigma_0^+- g||_infinity
      <=K |sigma-sigma_0| (||g||_infinity+||D_v^2g||_infinity).
                                                            (QOC2.1)

This follows by differentiating the normalized radial weight in sigma:
the derivative contains `1+|log r|`. At small radius use
`|delta_j g|<=||D_v^2g|| |j|^2`, and at large radius use
`|delta_j g|<=4||g||`. The radial integrals are bounded by constants
depending on `a^(-1),a^(-2),(2-b)^(-1),(2-b)^(-2)`. The extremal
scalar maps are uniformly Lipschitz. This bound alone is not structural
for TVA, because its smooth barriers may have arbitrarily large jets.
QOC3 controls those jets using the modulus supplied by weighted selection.

## QOC3. A quantitative barrier package on a finite cylinder

Let R>=2. Suppose U is defined on a slightly enlarged time/spatial strip
at scale R, is zero outside `|v|<=8R`, and obeys

    ||U||_infinity<=K R^alpha,
    [U]_(C^kappa_Euclidean)<=K R^2,
    kappa=alpha/(1+b),                                  (QOC3.1)

on that strip with the full velocity space. Suppose it is a viscosity
sandwich at order sigma with source bound H_R on the desired phase
cylinder. The time cylinder has a fixed positive future margin m_0;
constants below may depend on m_0. Its past and spatial margins are
fixed fractions of the scale R. For every 0<tau<1 there are global
smooth ordered barriers a_tau,b_tau that are tau-close to U on the
desired cylinder, up to fixed constants, and satisfy there

    T a_tau-M_sigma^+a_tau<=H_R+K tau,
    T b_tau-M_sigma^-b_tau>=-H_R-K tau.                 (QOC3.2)

They have whole-velocity bound at most K R^alpha+K tau and satisfy

    ||a_tau||+||b_tau||+
    ||D_v^2a_tau||+||D_v^2b_tau||
                         <=K (R/tau)^P,              (QOC3.3)

where P depends only on alpha,b and fixed geometry; the constants may
also depend on the other structural parameters.

Here are quantitative details, so (QOC3.3) is not an unproved smooth
approximation assertion. On the working strip `|t|<=K R^b`, a left
shift zeta moves a point by at most `K R^b |zeta|` in Euclidean distance.
The boundedness competitor for the group inf convolution restricts
minimizing shifts to `K (R^alpha epsilon)^(1/2)`. Thus (QOC3.1) makes
its approximation error at most

    K R^(2+b*kappa+alpha*kappa/2) epsilon^(kappa/2).

Choose

    epsilon=c tau^(2/kappa) R^(-4/kappa-2b-2),          (QOC3.4)

decreasing the structural c so the minimizing shifts also stay inside
the allowed time/spatial margin. The fixed m_0 is included in this c.
The envelope's global Lipschitz and upper semiconcavity constants are
both bounded by

    B=K tau^(-2/kappa) R^p,
    p=4/kappa+4b+4.                                   (QOC3.5)

This uses the quotient-cost derivatives from SNR5/JSR4, which depend on
bounded t and the shift, not on absolute velocity.

Put theta=1-b/2>0. JSR's residual for a Euclidean mollifier of radius
delta is bounded by `K B delta^theta`, uniformly for sigma in `[a,b]`.
Choose

    delta=(tau/(K B))^(1/theta).

The mollification value error is also at most tau. Its absolute second
velocity derivative is bounded by

    K R^alpha delta^(-2)
      <=K R^(1+2p/theta) tau^(-2(1+2/kappa)/theta).
                                                            (QOC3.6)

The reflected upper construction gives the other barrier with the same
bounds. Shift the two by fixed multiples of tau to order them.

To make the barriers global in x while retaining bounded transport
derivatives, use TVA's product spatial/velocity patch. The velocity
patch radius can be chosen

    R_cut=K max(R,(R^alpha/tau)^(1/a)).

Its tail error is at most K tau. The added second-velocity-derivative
terms are bounded by `K(R^alpha+||D_v g||_infinity)` for the prepatch
barrier g, hence by `K R^alpha(1+delta^(-1))`; this is dominated by
(QOC3.6). All required value
approximations hold uniformly on the receiving-velocity strip because
U has the global modulus (QOC3.1). The resulting barriers are constant
outside a compact phase set. Their possibly large transport and higher
derivative bounds affect only the existence construction, not the local
source bound.

For example, (QOC3.3) holds with

    P=2+2p/theta+2(1+2/kappa)/theta.                    (QOC3.7)

Now (QOC2.1) makes these same barriers satisfy the order-sigma_0
inequalities with source bound

    H_R+K tau+K |sigma-sigma_0|(R/tau)^P.              (QOC3.8)

Run TVA3--TVA6 at sigma_0 between THESE barriers. The finite nonlinear
jump cutoff and smooth sign approximation are selected after their
jets are fixed. They introduce at most another K tau in the displayed
source. Its one classical equation produces W with the same structural
bound K R^alpha+K tau and K tau value error on the desired cylinder,
with exact kernel bounds lambda,Lambda at sigma_0. It is sufficient
here to retain the small tau source; an affine-time barrier correction
could remove it, but is not needed for this estimate.

## QOC4. Apply the package to a bad weighted pair

Normalize an order-sigma solution by `||f||+||h||<=1`. Let M be its
finite weighted C^alpha seminorm, using FVO's distance d_sigma and its
boundary weight that omits the top time. Choose a half-maximizing pair,
with distance r, minimum boundary weight d_0 and amplitude A. Then

    A>=(M/2)(r/d_0)^alpha,
    r/d_0<=(4/M)^(1/alpha).

After the exact sigma kinetic dilation and division by A, its function
u is defined on a backward ball of radius

    R_* =c d_0/r >=c(M/4)^(1/alpha),

has a structural C^alpha(d_sigma) modulus there, growth
`|u(z)|<=K d_sigma(0,z)^alpha`, and source at most 2/M. Its selected
pair is a distance one apart and has difference one.

Move both normalized points backward by one fixed small time m_0.
On their bounded velocity set the normalized modulus bounds the value
change by K m_0^kappa. Choose m_0 depending only on alpha and the
structural geometry so their difference remains at least 3/4. Both
points are now strictly before the cap by m_0. The approximation is
performed with future margin m_0/4. This avoids demanding an uncontrolled
future margin at the original later selected point.

Use an order-sigma_0 cylinder of radius R with cap at -m_0/4, containing
these two points in its core. If

    |sigma-sigma_0| log R<=c,                           (QOC4.1)

all slightly enlarged cylinders and their receiving velocities up to
8R lie in a d_sigma ball of radius K R. Thus R_*>=K R makes the
weighted bounds available throughout them.

Multiply u by a smooth velocity cutoff equal to one for |v|<=6R and
zero for |v|>=8R. Call it U. The changed collision integral on |v|<=3R
is bounded by

    K R^(alpha-sigma)+K A^(-1)R_*^(-sigma)
                       <=K R^(alpha-sigma).           (QOC4.2)

The first term uses the weighted growth between R and R_*; the last
uses `A^(-1)R_*^(-sigma)<=K M^(-1)R_*^(alpha-sigma)` and alpha<a.
The original whole-velocity bound is used beyond R_*, so no exterior
tail is discarded. Therefore U is a bounded continuous sandwich with

    H_R<=2/M+K R^(alpha-sigma).

It has (QOC3.1): on the radius-KR box the central kinetic distance is
bounded by `K R^(1/(1+a)) |z-z'|^(1/(1+b))` for Euclidean distances
at most one; the cutoff preserves a polynomial modulus. Larger
distances use its K R^alpha bound.

Apply QOC3 and the known classical beta estimate at sigma_0 to W.
After dilation by R, the oscillation at the two fixed points is at most

    K C_0 R^(alpha-beta)
      +K C_0 R^b/M
      +K C_0 R^b tau
      +K C_0 R^b |sigma-sigma_0| (R/tau)^P.            (QOC4.3)

The factor R^(sigma_0-sigma) in the first term is bounded by (QOC4.1).
The approximation changes the pair difference by at most K tau.

Choose, in order,

    R=(K C_0)^(1/(beta-alpha)),
    tau=c C_0^(-1) R^(-b-1),
    M>=K C_0 R^b.                                    (QOC4.4)

Take K large and c small. The first three terms, and the value
approximation error, are then each less than 1/16. The M condition also
ensures R_*>=K R since b>alpha. The last term is small if

    |sigma-sigma_0|
       <=c C_0^(-P-1) R^(-b-P(b+2)).                 (QOC4.5)

For example, increase K and choose

    Q=ceil((b+3)(P+1)+3).

Then (QOC1.1) implies both (QOC4.1) and (QOC4.5). The resulting pair
difference is less than 1/2, contradicting its lower bound 3/4.
Hence `M<K C_0 R^b`. The boundary weight has a structural positive
lower bound on the fixed interior core, so this yields QOC1.2 after
another harmless enlargement of K,Q.

The argument is a direct finite-scale contradiction, not a compactness
argument with an unspecified rate. Individual classical derivatives
are used only to make the starting weighted seminorm finite.

## QOC5. Why slow continuation alone still need not cross an endpoint

These explicit radii have a real limitation. If one uses QOC1 literally
at successive orders and spends exponent losses

    eta_j=beta_j-beta_(j+1)>0,

then, with the harmless normalizations K C_j>=e and Q>=1, each permitted
order step furnished by this rule is at most

    delta_j<=exp(-1/eta_j)<=eta_j/e.

Consequently a sequence retaining a positive limiting exponent has
total GUARANTEED travel bounded by

    sum delta_j<= (beta_0-lim beta_j)/e.

Taking still smaller order steps does not improve this bound. This is
a limitation of the conservative sufficient radii proved here, not an
upper bound on the true regularity neighborhood and not a PDE
counterexample. In particular it does not exclude a different theorem
that continues a fixed exponent without this debit.

More concretely, these quantitative rules are logically compatible
with an arbitrary positive bad endpoint sigma_*. Write
`g=sigma-sigma_*` in a small interval `0<g<min(1/4,a)` and assign the
abstract regularity data

    beta(sigma)=g,
    C(sigma)=exp(g^(-2)).

For every alpha=beta-eta, the guaranteed radius satisfies
`delta<=eta/e<g/e`. At a neighboring lower order the assigned exponent
is `g-delta>=alpha`, and its assigned constant is at most
`exp((1-1/e)^(-2)g^(-2))`. The QOC upper allowance has logarithm at
least `1/(eta g^2)>=g^(-3)`, which is larger for g<1/4. Thus every local
continuation guarantee is met while the assigned exponent vanishes
and constant diverges at sigma_*>0. This is a numerical model of the
logical endpoint obstruction, not a construction of solutions.

The new theorem therefore supplies a structural radius that does not
depend on unknown jets. To resolve the exact target it still needs a
mechanism preventing degeneration of exponents/constants, improving the
strict exponent-loss rule, or proving a one-sided growth estimate at
the potential endpoint.
