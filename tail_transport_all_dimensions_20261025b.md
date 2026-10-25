# Directional tail transport and convex collision transfer in every dimension

Date: 2026-10-25. Authors: `/root` (common-direction extension) and
`/root/rank_spread` (derivation and proof).
Status: complete auxiliary candidate, author checked; separate review requested.
Dependencies: scalar TTC and CTT, with key calculations repeated below.
This is an all-dimensional collision theorem, not a solution of the kinetic
transport bound or the original Holder problem.

## TAD1. Exact polar disintegration and measurable scalar maps

Fix d>=1, 0<sigma<2, and a measurable increment-even kernel K_v(w) between
lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma). Frozen time, position,
and predictable external parameters are permitted. Let dtheta be ordinary
surface measure on S^(d-1), with counting measure on S^0. Set

    k_(v,theta)(r)=|r|^(d-1)K_v(r theta), r!=0.

This scalar kernel is even and lies between lambda |r|^(-1-sigma) and
Lambda |r|^(-1-sigma). Polar coordinates give exactly

    L phi(v)=(1/2) integral_S integral_R
       [phi(v+r theta)-phi(v)]k_(v,theta)(r)dr dtheta. (TAD1.1)

For principal values one can first use even centered second differences.
The factor 1/2 removes positive/negative radial double counting. For d=1,
S^0 has two points and this factor restores the scalar normalization.

Define the odd increasing directional tail map by

    integral_(T_(v,theta)(r))^infinity k_(v,theta)(z)dz
                                     =r^(-sigma)/sigma, r>0.

The scalar TTC proof gives

    lambda^(1/sigma)r<=T_(v,theta)(r)<=Lambda^(1/sigma)r,
    l<=T_(v,theta)'<=L almost everywhere,
    l=lambda^((1+sigma)/sigma)/Lambda,
    L=Lambda^((1+sigma)/sigma)/lambda.             (TAD1.2)

The maps are jointly measurable: directional tails are measurable parameter
integrals and are continuous strictly decreasing functions of the radial
variable, so their inverses are measurable. No angular derivative or
continuity is required; every derivative in TAD1.2 holds at frozen theta.

With c_sigma=sqrt(pi)/(2^(sigma/2)Gamma((1+sigma)/2)), the scalar identity

    c_sigma integral_0^infinity Normal(0,q)(dr)
                        q^(-1-sigma/2)dq=|r|^(-1-sigma)dr

therefore represents the original directional jump by
T_(v,theta)(sqrt(q)G), where G is standard normal. Integrating theta with
measure dtheta/2 gives exactly the original d-dimensional marginal.

## TAD2. Common direction and the radial heat estimate

For N blocks V_i in R^d, at fixed theta,q update all blocks by

    V_i -> V_i+T_(i,theta)(sqrt(q)G_i) theta,

using independent G_i. The frozen maps can depend on the full pre-jump
configuration; their radial derivative bounds remain l,L. The coupled
intensity is (c_sigma/2)dtheta q^(-1-sigma/2)dq. Restriction to q>=a>0
gives a genuine finite-rate construction, with rate
|S^(d-1)|c_sigma a^(-sigma/2)/sigma. Its marginals are soft directional
cutoffs. Actual full-activity approximants are handled separately by the
linear small-clock baseline.

Let P remove the block average, U=PV, and

    R_epsilon=(epsilon^2+sum_i |U_i|^2)^(1/2).

At frozen theta,q interpolate each scalar mark by

    M_i(s)=E[T_(i,theta)(sqrt(q)B_i(1))|B_i(s)],
    dM_i=a_i dB_i,  l sqrt(q)<=a_i<=L sqrt(q).

The centered increment P(M_1 theta,...,M_N theta) has covariance C_s with

    tr C_s=(1-1/N)sum_i a_i^2>=l^2q(N-1),
    U^T C_s U=sum_i a_i^2|U_i dot theta|^2
                                      <=L^2q|U|^2. (TAD2.1)

At fixed theta this covariance has rank at most N-1, not Nd. Full Nd
ellipticity is neither claimed nor needed. All perpendicular components
of U are retained inside R_epsilon.

For beta>0, Ito consequently gives

    drift R_epsilon^(-beta)
       <=-(beta/2)q[l^2(N-1)-(beta+2)L^2]
                                      R_epsilon^(-beta-2). (TAD2.2)

Choose N with l^2(N-1)>=2(beta+2)L^2. Every theta,q averaged increment
then has the favorable sign. The second-moment estimate
E R_epsilon(V+M(s)theta)^2<=R_epsilon(V)^2+NL^2qs and Jensen give

    E R_epsilon(V+J_(theta,q))^(-beta)-R_epsilon(V)^(-beta)
       <=-(beta/2)[l^2(N-1)-(beta+2)L^2]q
                  [R_epsilon(V)^2+NL^2q]^(-(beta+2)/2). (TAD2.3)

Integrating q over [R_epsilon^2/N,2R_epsilon^2/N] and all theta yields

    L_joint^a R_epsilon^(-beta)
       <=-c_(beta,d)N^(sigma/2)R_epsilon^(-beta-sigma),
       provided epsilon^2>=Na.                     (TAD2.4)

The positive constant is the scalar TTC constant times |S^(d-1)|/2.
It is independent of angular regularity, a, epsilon and configuration.
At a=0 the pointwise full-generator inequality holds for every epsilon>0;
actual-law use still requires an actual construction. The condition on N
is linear in beta, without an exponentially bad dimensional Jacobian
estimate. This follows solely from the frozen-direction covariance bounds.

## TAD3. Convex transfer to the original collision derivative

For a finite positive velocity measure f on R^d, m=int f, pi=f/m, put

    Phi_(beta,epsilon)(f)=m E_(pi^N)R_epsilon^(-beta),

and define Phi(0)=0. It is convex and degree-one homogeneous for every beta.
The positive Gaussian perspective representation follows from

    exp(-t sum_i|V_i-Vbar|^2)
       =(Nt/pi)^(d/2) integral_(b in Rd)
                               product_i exp(-t|V_i-b|^2)db.

Let P_(theta,q) be the linear mass-preserving one-coordinate Markov update
using the directional map T_(v,theta) at its source velocity. Convexity gives

    D Phi(f)[P_(theta,q)f-f]
                         <=Phi(P_(theta,q)f)-Phi(f). (TAD3.1)

The right side is precisely the common-theta/common-q N-copy update,
averaged against iid input samples pi^N. Integrate with intensity
(c_sigma/2)dtheta q^(-1-sigma/2)dq. The left side becomes

    D Phi(f)[L^*f]
       =m E_(pi^N)sum_i L_i R_epsilon(V)^(-beta),   (TAD3.2)

where L_i changes ONLY coordinate i with the ORIGINAL full d-dimensional
kernel at that coordinate. Hence

    D Phi_(beta,epsilon)(f)[L^*f]
       <=-c_(beta,d)N^(sigma/2)
                               Phi_(beta+sigma,epsilon)(f). (TAD3.3)

The right-hand functional uses the same N. At fixed epsilon the derivative
test is bounded C2 in velocity. Small-q averaged increments are O(qm),
large-q increments are bounded, and surface measure is finite. These bounds
justify the interchanges without differentiating any angular or source-state
coefficient. A source-conditioned kernel arising from spatial convolution
is frozen at the current law and obeys the same even stable bounds; no
derivative of that coefficient with respect to f is part of this argument.

TAD3.3 is a product-averaged entropy inequality. It is not a pointwise
independent-coordinate inequality at every configuration. The original
axis-collapse obstruction and nonproduct rank-selection limitations remain.

## TAD4. Consequences and exact limits

For an existing actual probability velocity law, bounded-test product
differentiation as in the CTT audit and Jensen imply

    E_(f_t^N)[sum_i |V_i-Vbar|^2]^(-beta/2)
                                   <=C_(beta,d,N)t^(-beta/sigma), t>0,

with N chosen above. A kinetic law's velocity marginal can use its
source-conditioned velocity kernel. No existence theorem for an arbitrary
raw measurable martingale problem is inferred from this estimate.

Positive regularization-scale integration gives the arbitrary-beta BCS
bounded convex collision entropy in every dimension. Its pressure-to-density
interpolation remains one-dimensional unless a separate higher-dimensional
argument is supplied. Likewise the scalar two-clock entropy calculation
does not become uniformly elliptic in d-dimensional operational velocity:
each frozen-theta noise interval has rank-one velocity diffusion.

The full target remains unresolved. The new result is a full-kernel,
all-dimensional collision inequality after iid posterior averaging, with no
radial or angular regularity and no small-contrast assumption.
