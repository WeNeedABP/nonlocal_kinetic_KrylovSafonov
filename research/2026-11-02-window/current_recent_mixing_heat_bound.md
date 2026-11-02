# The negative Fisher increment is paid by mixing the two recent cohorts

Date: 2026-11-02. Author: /root/signed_current.
Status: exact algebraic and common-channel inequalities; independent audit
requested. This sharpens the negative side of SMH without claiming a fine
physical-current bound.

## RHM1. Remove the old population from the negative bound

For smooth positive densities m,n,b and a fixed derivative direction,
write their logarithmic scores as u,v,w. The relative Fisher density is

    j(m,n)=n^2/(m+n) (v-u)^2.

Define the ordinary two-population mixing Fisher density

    k(n,b)=n b/(n+b) (v-w)^2.

Then pointwise

    j(m,n+b)-j(m,n)>=-k(n,b).                         (RHM1)

Here is an exact verification. Put

    D=n^2+2mn+mb+nb,
    a0=b D/[(m+n+b)(m+n)],
    u0=w+(mn/D)(v-w).

Expanding the two squares gives

 j(m,n+b)-j(m,n)
       =a0(u-u0)^2-[b n^2/D](v-w)^2.                 (RHM2)

Since D>=n(n+b), the negative coefficient is at most nb/(n+b).
The same calculation applies to vector scores or any positive quadratic
form by summing scalar directions. In particular the old mass M never
appears on the right of RHM1.

After integration, denote the right-hand mixing Fisher by K(n,b). If
n and b are common Gaussian convolutions with covariance Sigma, then

    K_e(n,b)=I_e(n)+I_e(b)-I_e(n+b)
                  <=(N+B) e^T Sigma^(-1)e.           (RHM3)

The ordinary Gaussian score bound proves the last inequality. The
small-subpopulation score lemma of SMH also gives the sharper symmetric
mass estimate, with a numerical constant C,

 K_e(n,b)<=C A min(N,B)
          [1+log((N+B)/min(N,B))], A=e^T Sigma^(-1)e. (RHM4)

For example, if B<=N, use nb/(n+b)<=b and <=n to apply the
small-subpopulation bound to the n score, and use the full b Fisher
bound for the b score. Interchange n,b for the other case. Zero masses
give zero mixing Fisher by continuity.

Thus the negative side of SMH7 can use N+B in place of M+N. More
particularly, mixing two recent pieces each of mass O(B) costs O(AB),
even if the old population has mass of order one.

If the separate relative Fisher integrals are infinite, RHM1 is read
as a lower bound on their pointwise density increment. Its negative
part is integrable under RHM3, so its integral is well-defined with
possible value +infinity. An ordinary difference of integrals is used
only when those integrals are finite. The actual finite-cap settings
have that qualification available.

## RHM2. The heat bound is an exact binary-information loss

For masses N,B>0 define the finite Jensen--Shannon information

 C(n,b)=int n log[n(N+B)/(N(n+b))]
                 +b log[b(N+B)/(B(n+b))].            (RHM5)

It is nonnegative and bounded by

    C(n,b)<=N log(1+B/N)+B log(1+N/B).                (RHM6)

Under a common Gaussian heat flow of actual added variance t in a
fixed direction,

    d_t C(n_t,b_t)=-(1/2)K_e(n_t,b_t).

Consequently the negative common-heat increment obeys

 L_T(m,n+b)-L_T(m,n)
                    >=-[C(n,b)-C(Tn,Tb)],            (RHM7)

where L_T(m,n)=H_psi(m,n)-H_psi(Tm,Tn). For Gaussian T this follows
by integrating RHM1. In fact RHM7 holds for EVERY common mass-preserving
positive Markov channel T, whenever the displayed relative entropies
are finite.

To verify the latter stronger statement, define the homogeneous density

 G(m,n,b)=H_psi(m,n+b)-H_psi(m,n)
                          +n log n+b log b-(n+b)log(n+b).

Its Hessian on an arbitrary tangent vector is exactly the quadratic
form j(m,n+b)-j(m,n)+k(n,b), with scores equal to the tangent entries
divided by their respective densities. RHM1 proves this Hessian is
positive semidefinite. Thus G is convex and homogeneous of degree one.
The ordinary common-channel Jensen inequality gives
int G(Tm,Tn,Tb)<=int G(m,n,b). The mass constants in C cancel under T,
giving RHM7. Finite-cap approximation handles zero densities in the
usual perspective convention.

This identifies the actual negative heat debt as lost information about
which of TWO RECENT cohorts supplied a sample. It is stronger bookkeeping
than bounding it by a relative score against the entire old population.

## RHM3. Splitting off a small recent exceptional piece

For n=n_1+n_2, pointwise Cauchy--Schwarz gives

    k(n_1+n_2,b)<=k(n_1,b)+k(n_2,b).                   (RHM8)

Indeed, write a_i=n_i(score(n_i)-score(b)). The left side is
b(a_1+a_2)^2/[(n_1+n_2)(n_1+n_2+b)]. The sum of the denominators
n_i(n_i+b) is at most the denominator displayed on the left, so the
weighted Cauchy inequality proves RHM8. Integrate afterwards.

If n_2 and b are common Gaussian convolutions of source pieces with
mass O(B), then their part of the negative debt is O(AB) by RHM3.
The n_1/b interaction remains. It is not legitimate to classify most
of a cohort as 'good' merely from a small endpoint perturbation unless
its actual interacting Fisher term is then controlled.

## RHM4. What survives the physical shear, and what does not

RHM1 and RHM7 hold at each actual observed pair; they preserve all
source labels and can be used before any averaging over the independent
Gaussian clock. The entropy/channel statement is invariant under a
common invertible physical change of coordinates. The Fisher statement
is covariant, with its derivative directions and quadratic form pushed
through the same coordinate change.

A change in observation covariance along the indefinite physical shear
is NOT, in general, a positive Markov channel. RHM7 does not assign
a sign to that derivative. If a time/shear balance is written for the
convex potential G, it contains the original Fisher-current increment
PLUS the actual shear current of C(n,b). The latter has a bounded
value, RHM6, but its current is not automatically bounded uniformly
as spatial observation vanishes.

Thus the sharper binary-information heat formula survives a common
physical shear as an exact covariant formula, not as an independent
upper bound for the fine physical Student current. Both time endpoints
and the binary-information current must remain in a closing rectangle.
The old denominator has been removed from the negative HEAT bound;
the fine physical current has not been paid.

## RHM5. The bounded current-velocity clock costs only the added mass

The inherited fixed rational velocity density p_R satisfies

    |partial_e p_R|<=c_R p_R

for every unit velocity direction e. Thus after that CURRENT-velocity
convolution, and after any further common independent additive
observation, both logarithmic velocity scores have absolute value at
most c_R. Positivity preserves this derivative domination through the
additional convolution. Consequently, for all such actual observed
pairs,

    K_e(n,b)<=4 c_R^2 integral nb/(n+b)<=4 c_R^2 B.  (RHM9)

The same estimate holds after an additional velocity Gaussian heat
step. Integrating its exact binary-information heat derivative yields

    C(n,b)-C(G_q^e n,G_q^e b)<=2 c_R^2 q B,         (RHM10)

where q is actual added variance. Together with RHM7 this is a signed
lower bound for the relative-entropy heat-loss increment, without a
logarithmic mass loss or a hypothesis on the old prior.

In particular, for the inherited extracted clock whose variance mark
has density bounded by C q^(-1-sigma/2) on 0<q<=q0<infinity,

 integral_0^q0 [L_(G_q^e)(m,n+b)-L_(G_q^e)(m,n)] nu(dq)
                         >=-C_(R,q0,sigma) B.       (RHM11)

The integral of q against this variance measure is finite because
sigma<2. A fixed multiplicative variance scale and integration over
the normalized direction measure only change the constant. This
corollary applies before averaging the independent future clock and
therefore after that average. It is valid for arbitrary priors; the
actual age/source structure is not needed for this particular term.

The finite upper variance cutoff is explicit. RHM10 alone does not
pay an unbounded variance tail. More importantly, e must be a current
velocity direction. A tilted direction (-l e,e) also differentiates
the spatial observation, and has no uniform score bound as that
observation vanishes. RHM11 pays the negative current-velocity heat
correction in a signed balance, not the tilted heat or physical
covariance-shear current.
