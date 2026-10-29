# A positive superharmonic function forces a singular clock to explode after an origin hit

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** proved auxiliary cutoff lemma, independent review requested.
It needs neither a Markov extension nor an excursion decomposition.
The existence of its positive superharmonic function is a separate
input. The exact Holder target remains unresolved.

## OCE1. Precise hypotheses and conclusion

Put p=1+sigma and

    R(x,v)=(x^2+|v|^(2p))^(1/(2p)).

For 0<sigma<2 consider an actual one-dimensional kinetic law with
X'=V, no continuous velocity martingale part, zero symmetric velocity
drift, and predictable increment-even jump density between
lambda |w|^(-1-sigma) and Lambda |w|^(-1-sigma). The alternative local
case sigma=2 has continuous V with bracket density 2a_t in [2lambda,2Lambda].
In both cases X is continuous and V is cadlag (continuous locally).

Let 0<eta<min(1,sigma), and suppose F>=0 is continuous, homogeneous
of degree eta under (x,v)->(r^p x,rv), positive away from the origin,
and comparable to R^eta. Away from the origin assume vertical C2
regularity, local spatial Lipschitz regularity with at most a spatial
derivative interface at x=0, and the bounds

    |F_x|<=C R^(eta-p),
    |F_v|<=C R^(eta-1),
    |F_vv|<=C R^(eta-2).                            (OCE1.1)

The vertical derivatives are jointly continuous away from the origin.
One-sided spatial derivatives are bounded on every phase annulus.
Assume the actual generator satisfies

    A_t F(Z_(t-))<=0                                (OCE1.2)

at almost every occupied state with 0<R<1 and x!=0. This may follow
from a pointwise inequality for one fixed state coefficient, or for
all the predictable rows used by the law. The full nonlocal operator,
including all receiving velocities, is meant in (OCE1.2).

If Z_0=(0,0), then almost surely, for every t>0 within the available
horizon,

    integral_0^t R(Z_s)^(-(sigma-eta)) ds=infinity.   (OCE1.3)

The integrand is defined as infinity at the origin. The same assertion
holds immediately after any actual stopping-time hit of the origin,
on the remaining time interval. No conditioning on a future event
or assertion about its conditioned compensator is used.

The precise conclusion is instantaneous explosion of this additive
clock, not positive occupation time of the origin. In the applications
the origin itself can have zero Lebesgue occupation time.

## OCE2. Inner and outer cutoffs

Choose a smooth nonnegative radial outer cutoff zeta, equal to one
for R<=1 and zero for R>=2, and put G=zeta F. Then G is bounded,
nonnegative and equals F in the unit phase ball. At a state with R<1,
the transport term is unchanged. In the jump case G<=F globally and
G equals F at the departure state, so every receiving difference for
G is no larger than that for F. Therefore

    A_t G<=A_t F<=0,          0<R<1, x!=0.           (OCE2.1)

In the local case the same equality holds locally without a tail term.

Take a smooth chi with chi=0 on [0,1], chi=1 on [2,infinity), and
0<=chi<=1. For epsilon<1/8 define

    G_epsilon=chi(R/epsilon)G.

It is zero in a neighborhood of the origin, has compact phase
support, is nonnegative, and converges uniformly to G, with error
at most C epsilon^eta. We claim the uniform bound

    |A_t G_epsilon(x,v)|
        <=C[1+R(x,v)^(eta-sigma)],        0<R<1,     (OCE2.2)

and pointwise convergence to A_t G at every off-origin departure
where the spatial derivative is defined. Constants in this section
depend only on the displayed regularity, ellipticity and order.

## OCE3. Full jump-tail proof of the cutoff bound

First, the bounds on F give |A_t F|<=C R^(eta-sigma) away from the
origin. Split marks at R/2. On the smaller marks, the intervening
kinetic radii are comparable to R, and the second difference is at
most C R^(eta-2)|w|^2. On larger marks use
F(x,v+w)<=C(R+|w|)^eta. Both integrals have size at most
C R^(eta-sigma), because eta<sigma. The transport term has that
same order. The fixed outer cutoff adds at most a bounded term
inside R<1.

For R<=4epsilon, scaling and the cutoff derivative bounds give
|A_t G_epsilon|<=C epsilon^(eta-sigma). More explicitly, on
epsilon<=R<=4epsilon its first two vertical derivatives have sizes
C epsilon^(eta-1) and C epsilon^(eta-2), and its transport derivative
has size C epsilon^(eta-sigma). Split jumps at a fixed multiple of
epsilon and use the same two estimates as above. On R<epsilon the
function vanishes locally. To reach its support requires a mark of
order epsilon when R is sufficiently smaller than epsilon; the
remaining region is already covered by the derivative estimate.
The receiving tail is bounded by
C integral_epsilon^infinity r^(eta-1-sigma)dr.
Since eta-sigma<0, these estimates imply (OCE2.2) throughout
0<R<=4epsilon.

For R>=4epsilon write E_epsilon=G_epsilon-G. Its support is contained
in R<=2epsilon, and |E_epsilon|<=C epsilon^eta. If
|x|>(2epsilon)^p, the entire vertical row of E_epsilon vanishes.
Otherwise, at an off-support departure of radius R>=4epsilon,
the receiving velocities in its support satisfy |v'|<=2epsilon,
whereas |v| is bounded below by a fixed multiple of R. Thus

    |L_t E_epsilon(x,v)|
          <=C epsilon^(eta+1) R^(-1-sigma)
          <=C R^(eta-sigma).                        (OCE3.1)

There is no departure compensation or spatial transport contribution
there because E_epsilon vanishes in a neighborhood of the departure.
In fact this far-import term is nonpositive, but its absolute bound
is useful for dominated convergence. The estimate covers every mark;
no tail truncation has been introduced into the actual process.

The same split proves convergence L_t G_epsilon -> L_t G at each
fixed off-origin departure. The only difference is the small supported
import (OCE3.1), which tends to zero. Uniform convergence of the local
derivatives handles the remaining departures. For the local case,
the usual product rule and the bounds (OCE1.1) give (OCE2.2) directly;
the inner-cutoff derivative errors are supported in a phase annulus.

## OCE4. Legitimate stopped Ito identity

For each fixed epsilon, the function G_epsilon has bounded vertical
derivatives and is globally Lipschitz in x, with the permitted interface
at x=0. It belongs to the actual test-function domain by spatial and
vertical mollification. To check the sole interface: X is absolutely
continuous with derivative V, and its derivative is zero almost
everywhere on {X=0}. Thus {X=0,V!=0} has zero time occupation. Near
the phase origin G_epsilon is identically zero. Consequently the
spatial derivative discontinuity is immaterial to the drift integral.
For fixed epsilon, bounded second differences provide the integrable
stable majorant needed when mollifying the collision operator.

Define

    C_t=integral_0^t R(Z_s)^(-(sigma-eta))ds,
    tau_N=inf{t:C_t>=N},
    tau_out=inf{t:R(Z_t)>=1}.

These are actual adapted stopping times. An additive integral is
continuous wherever finite; at an instantaneous explosion tau_N can
equal zero. In all cases

    integral_0^(t wedge tau_N) R(Z_s)^(-(sigma-eta))ds<=N.

The endpoint value at a stopping time does not affect this time integral.
Let tau=tau_N wedge tau_out and keep t within a bounded available
horizon. The original stopped martingale identity gives

    E G_epsilon(Z_(t wedge tau))
       =G_epsilon(0,0)
           +E integral_0^(t wedge tau) A_s G_epsilon(Z_(s-))ds.
                                                               (OCE4.1)

All quantities are integrable for fixed epsilon. On the stopped
interval, (OCE2.2) supplies the common integrable bound C(t+N).
The set of origin times has zero Lebesgue measure on any interval
where this clock is finite; when the stopping time is zero the
integral is empty. The spatial interface away from the origin has
zero occupation by the preceding pathwise observation. Dominated
convergence, (OCE2.1), and uniform convergence of the functions
therefore imply

    0<=E G(Z_(t wedge tau))
                 =E integral_0^(t wedge tau) A_s G(Z_(s-))ds<=0.
                                                               (OCE4.2)

This is the whole singular-boundary argument. In particular an
unproved Ito formula for F at the origin has not been assumed;
the finite-clock hypothesis is exactly what would justify it.

## OCE5. Nondegenerate velocity excludes a zero interval

Equation (OCE4.2), applied at a countable dense set of times and then
using path right continuity, forces Z_s=(0,0) for every s<tau. Inside
the unit phase ball, G=F is strictly positive except at the origin.

The original actual law cannot remain at the origin on a positive
interval. In the local case this contradicts the strictly positive
velocity bracket. In the nonlocal case, the intensity of jumps in
epsilon<|w|<1 is at least

    lambda integral_(epsilon<|w|<1)|w|^(-1-sigma)dw,

which tends to infinity. The ordinary counting-compensator survival
bound makes the probability of no velocity jump on any fixed positive
interval zero. A positive random zero interval would contain one of
a countable family of fixed positive intervals, and is therefore
also impossible. This uses the unchanged original law.

Hence tau=0 almost surely. Right continuity from Z_0=(0,0) gives
tau_out>0 almost surely, so tau_N=0 for every positive integer N.
Monotonicity of the additive clock proves (OCE1.3). Repeating this
stopped calculation after an actual stopping base time proves the
claimed after-hit version by optional sampling. No strong Markov
selection or excursion measure enters the proof.

## OCE6. Spatial self-density and Gaussian clocks

Suppose, on a deterministic observation interval, the actual spatial
marginals dominate

    c f(x)dx,
    f(x)=zeta_0(x)|x|^(-m/p),
    sigma-eta<=m<p,                                (OCE6.1)

where zeta_0 is nonnegative, smooth, compactly supported and equal
to one near zero. The coefficient c>0 is uniform on that interval.
Near the phase origin,

    f(X)>=R(X,V)^(-m)>=R(X,V)^(-(sigma-eta))

after restricting to a smaller fixed unit phase ball. Therefore, on
every path hitting the origin before the interval ends, its integral
of f(X_t) over every subsequent positive time interval is infinite.

If the spatial occupation has a density rho, (OCE6.1) implies that
its self-density clock is infinite on that event. The inequality
rho>=c f holds dt dx-almost everywhere and hence dt times law-almost
everywhere when the occupation is absolutely continuous, as required
for this density-clock statement.

Even without absolute continuity of the entire occupation, its
Gaussian collision clocks obey

    (law(X_t)*phi_epsilon)(x)>=c(f*phi_epsilon)(x).

The right side tends to c f(x) at every x!=0 and to infinity at
x=0. Fatou along each actual path gives

    liminf_(epsilon->0) integral
             (law(X_t)*phi_epsilon)(X_t)dt=infinity

on the same hit event. Thus OCE can refute PCC3's clock premise even
when a singular part of the spatial occupation has not been excluded.

For the local ASN profile, kappa=gamma-2 and F=h from LHH. The
spatial lower density has m=gamma-1=kappa+1, so (OCE6.1) is paid
precisely when gamma>=5/2. For a near-two nonlocal superharmonic
function of degree eta, the exact required inequality is

    eta>=sigma-gamma+1.

That is the derivative-cutoff threshold, not an asserted excursion
scaling law. Constructing such a nonlocal F and realizing the needed
spatial lower density under its actual coefficient remain separate
inputs to any nonlocal application.
