# Density-power normalized pair coercivity: an exact open interface

Date: 2026-10-25. Author: `/root/uniform_switching`. Status: author-checked
identities and bounds; the interaction closure in NDP4 is unproved.
This note does not assert spatial Lq regularity or the target estimate.

## NDP1. Actual-law spatial smoothing preserves the velocity class

Work in d=1 with 0<sigma<2. For the calculations below assume an existing
actual law with integrable first velocity moment and no physical spatial
boundary. Full stable laws with sigma>1 and integrable initial velocity meet
this moment condition. For every sigma one may instead remove velocity
jumps larger than one and retain their bounded killing rate. The local
ellipticity at all |w|<1 remains sufficient below. Arbitrary additional
physical-boundary killing is not included in this reference-law assertion.

Let rho_delta(x)=c_a delta^(-1)(1+x^2/delta^2)^(-a), a>1/2, normalized to
integral one. Spatially convolve the phase law, writing its resulting
velocity measure at x as f_delta(x,dv), or f(x,dv) for brevity, and set

    m(x)=int f(x,dv),  j(x)=int v f(x,dv),  b(x)=j(x)/m(x).

The velocity measure is C1 in x and satisfies
|partial_x f|<=C_a delta^(-1)f as a measure. The spatially smoothed law still
has an increment-even forward jump kernel with the same ellipticity bounds:
at each source velocity, average its original kernel against the positive
spatial posterior. The Radon--Nikodym construction is valid also for
measure-valued velocity laws. It preserves evenness because the same source
posterior is used for w and -w. A bounded original killing rate remains
bounded under this averaging. Thus no commutation of an arbitrary spatial
coefficient through a Fourier multiplier is used.

The identities below can first be proved for smooth densities. They extend
to velocity measures by differentiating the bounded smooth two-copy test
psi(v-w), using the weak forward equation. Spatial differentiation is
controlled in total variation by the displayed convolution bound. First
velocity moments justify the transport terms and spatial cutoff removal.

## NDP2. Endpoint normalization and collision coercivity

Choose an even smooth bump psi with 0<=psi<=1, psi=1 on [-1,1], and support
in (-2,2). For q in (1,2), define

    B(x)=int int psi((v-w)/r)f(x,dv)f(x,dw),
    J(x)=B(x)/m(x)^2,
    I_(delta,r,q)=r^sigma int m(x)^(q-2) B(x)dx.

For a subprobability law,

    0<=I_(delta,r,q)<=r^sigma int m^q dx
                       <=C r^sigma delta^(1-q).     (NDP2.1)

Consequently at delta=L r^(1+sigma), dyadic endpoint bounds are summable
whenever

    1<q<1+sigma/(1+sigma).                           (NDP2.2)

This is a genuine improvement in normalization over a bounded linear
pair potential: it permits p=0 in the density source, because its endpoint
is weighted by the actual law's local mass.

There are structural c,C>0 and an even cutoff chi, zero on |a|<=1/2 and
one on |a|>=1, such that the collision contribution satisfies

    (dI/dt)_collision
       <=-c int m^q dx
           +C int m^q E_(pi_x tensor pi_x)[chi((V-W)/r)]dx,
                                                               (NDP2.3)

where pi_x=f(x,dv)/m(x). Indeed collisions preserve m at each x, so they
differentiate only B. The actual two-copy generator of psi((V-W)/r) is
at most r^(-sigma)[-c+C chi((V-W)/r)]. At |V-W|<=r the test is at its
maximum and all centered increments are nonpositive; a fixed receiving
annulus gives the strict lower-ellipticity contribution. Elsewhere the C2
upper bound gives C r^(-sigma). For a kernel truncated at jump size one,
take 0<r<r_* so that the fixed annulus lies below one. The resulting
constants are uniform in r.

If a bounded killing rate k<=K is present, its contribution is bounded
above by (2-q)K I. This follows because killing decreases B, while the
negative exponent m^(q-2) contributes at most (2-q)K times the integrand.
Thus it costs at most C K r^sigma int m^q, absorbable in NDP2.3 for small
r. This does not include unbounded boundary-loss measures.

## NDP3. Exact transport cancellation at q=1

In this subsection derivatives refer only to transport. Then
m_t=-j_x and

    B_t=-2 int int psi((v-w)/r) v (partial_x f)(dv) f(dw).

An integration by parts, with b=j/m, gives the exact identity

    r^(-sigma)(dI/dt)_transport
      =(3-q) int m^(q-2) B b_x dx
        -2 int m^(q-2) int int
             psi((v-w)/r)(v-b) (partial_x f)(dv)f(dw) dx.  (NDP3.1)

To check the coefficient, separate v=b+(v-b), use
B_x=2 int int psi (partial_x f)f, and integrate the b B_x term. All
b m_x terms cancel; the remaining b_x coefficient is 3-q.

Set zeta=1-psi and B_zeta=m^2-B. Since

    int(v-b)(partial_x f)(dv)=j_x-bm_x=m b_x,

the same identity becomes

    r^(-sigma)(dI/dt)_transport
       =-(q-1) int m^q b_x dx
         -(3-q) int m^(q-2) B_zeta b_x dx
         +2 int m^(q-2) int int
              zeta((v-w)/r)(v-b)(partial_x f)(dv)f(dw) dx. (NDP3.2)

Thus q=1, psi identically one has exactly zero transport, as required by
total mass conservation. For a compact velocity-coherence bump, the q=1
defect is entirely in the complementary velocity pairs. The mass-compression
term has the small coefficient q-1; this is an exact identity, not a
conditional-moment closure.

For reference, spatial smoothing yields

    |b_x|<=C delta^(-1) E_(pi tensor pi)|V-W|.

The complementary part of NDP3.2 can be bounded by

    C delta^(-1) int m^q
          E[|V-W| 1_(|V-W|>r/2)]dx.                 (NDP3.3)

For example, introduce an independent U~pi and use
|v-b|<=E_U|v-U|. In the triple expectation containing zeta(v-w), split
|v-U| at r/2. The small part is bounded by (r/2)P(|v-w|>r), which is
itself bounded by a constant times the displayed far first moment; the
large part is bounded directly by that moment. The factor
E zeta times E|V-W| is handled the same way. The first term in NDP3.2
is bounded by

    C(q-1) delta^(-1) int m^q
       [r+E(|V-W|1_(|V-W|>r/2))]dx.                 (NDP3.4)

Multiplying by r^sigma and setting delta=L r^(1+sigma) makes the pure
near-pair contribution C(q-1)/L times int m^q. The far first-moment term
retains a factor C/(Lr).

## NDP4. The precise missing interaction estimate

NDP2.1--NDP3.2 exhibit a possible density-power route: combine the collision
coercivity with a one-dimensional interaction functional that pays its far
posterior fraction and the **signed** q=1 transport defect in NDP3.2,
uniformly at delta=L r^(1+sigma). The endpoint scaling leaves a nonempty
range q>1, so an actual closure would give more than positive Riesz energy.

The crude bound NDP3.3 is not such a closure. An all-state estimate asserting
that its far first-moment integral is O(r) is false even for a smooth regular
law with a nontrivial velocity distribution: that moment has a positive
limit as r decreases. On broad regular posteriors the signed terms in
NDP3.2 have cancellations that NDP3.3 discards. A successful interaction
argument must retain them or separately charge the broad-posterior region.
The existing unnormalized pair moment bounds only give scale-dependent
density thresholds after multiplying by m^(q-2); they do not close this
fixed-density-power estimate.

No sign for the q=1 defect, no uniform Lq bound, and no implication for
arbitrary projected receiving sets is claimed here. The exact identities
are intended as a testable interface for a mass-coordinate or weighted Bony
interaction argument, rather than as an assumed theorem about a conditional
velocity mean.
