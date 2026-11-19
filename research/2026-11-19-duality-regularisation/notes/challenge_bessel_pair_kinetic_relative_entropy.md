# A weighted kinetic relative-Fisher budget for the original/Bessel pair

Date: 2026-11-19. Author: /root/regularisation_challenge.
Status: auxiliary estimate with complete self-reconstructed proof;
independent audit requested. No target Hölder or occupation closure.

This responds to the original/observed mass mismatch in
challenge_all_order_bessel_matrix_potential.md (frozen source
8a6002d80add612cf5c4febb6b79dec46162d6fd).
The root suggested keeping the Bessel scale fixed and applying a
separate kinetic Gaussian flow. The estimate below quantifies that
idea without replacing either member of the pair.

## 1. Setting

Let mu be ANY finite nonnegative measure on R_x^d x R_v^d, of mass M.
No density or velocity moment is required. Fix m>0 and 0<b<1.
Let Psi_m be the probability Bessel convolution in velocity with multiplier

    (1+|eta|^2/(2m))^(-b),

and put g=Psi_m *_v mu. In the stable application b=1-sigma/2.
Introduce a separate Gaussian regularisation S_h, h>0, with covariance

              [ 2h^3 I   -h^2 I ]
    Q(h) =    [                  ].                            (R1)
              [ -h^2 I    h I   ]

Write mu_h=S_h mu and g_h=S_h g=Psi_m *_v mu_h.
For nonzero M both are smooth strictly positive densities.
Their masses equal M. The covariance and its derivative are positive
definite for h>0:

    Q'(h)=[6h^2 I,-2h I;-2h I,I],
    (Q(h)^(-1))_(vv)=2 I/h.                                    (R2)

Both densities solve the SAME auxiliary equation

    partial_h u=div_(x,v)(B(h)grad_(x,v)u),  B(h)=Q'(h)/2.       (R3)

There exist absolute positive constants c0,C0 such that

    c0(h^2|xi|^2+|eta|^2)
       <= (xi,eta)^T B(h)(xi,eta)
       <= C0(h^2|xi|^2+|eta|^2).                               (R4)

The negative cross covariance is intentional and is compatible with
positive Q and B. It is the sign used in the usual kinetic auxiliary
commutator construction.

## 2. Uniform one-sided comparison of the two smoothed densities

The Bessel observation is the Gaussian mixture

    Psi_m = integral_0^infinity G_q
              [m^b q^(b-1) exp(-mq)/Gamma(b)]dq.                (R5)

If 0<q<=h/2, positive covariance ordering and the determinant lemma give

    G_(Q(h)+q P_v)(z)
      >= [det Q(h)/det(Q(h)+q P_v)]^(1/2) G_(Q(h))(z)
      >= 2^(-d/2) G_(Q(h))(z),                                (R6)

where P_v is the projection onto the velocity coordinates.
The exponential ratio is at least one because the inverse of the
larger covariance is smaller in Loewner order. The determinant ratio
is exactly (1+2q/h)^(-d/2).

Integrate (R6) over 0<q<=h/2 and convolve the original nonnegative mu.
For 0<h<=1/m,

    g_h >= c_(d,b) (mh)^b mu_h,                                (R7)

    c_(d,b)=2^(-d/2-b) exp(-1/2)/Gamma(b+1)>0.

Indeed exp(-mq)>=exp(-1/2) on the restricted interval, and integrating
q^(b-1) supplies (h/2)^b/b. The comparison is pointwise on the whole
phase space. It retains arbitrary spatial concentration of mu.

Set r_h=mu_h/g_h. Consequently

    0<r_h<=K_(d,b)(mh)^(-b).                                  (R8)

This one-sided estimate must not be reversed: g_h/mu_h can be very
large in regions where the original velocity distribution is thin.

## 3. A logarithmic relative-entropy bound and its dissipation

Define relative entropy for equal-mass measures by

    D(h)=integral mu_h log(mu_h/g_h).

It is nonnegative (normalize both measures by M and use Jensen), and
(R8) gives the uniform bound

    0<=D(h)<=M[C_(d,b)+b log(1/(mh))],   0<h<=1/m.               (R9)

Since both densities solve (R3), the exact two-solution identity is

    -D'(h)=I(h):=
       integral mu_h |grad log r_h|^2_(B(h)).                   (R10)

One reconstruction is to apply the local chain rule to
F(u,v)=u log(u/v), whose Hessian on the two heat equations yields
u |grad log(u/v)|^2_B. The integral of the auxiliary divergence vanishes.
This is the relative entropy of the ORIGINAL smoothed density against
its Bessel observation; no change of actual physical law appears.

For arbitrary finite initial measures, apply the identity on h-intervals
bounded away from zero and use approximation. Gaussian convolution
gives finite Fisher information for each individual density. In addition,
(R8) bounds the cross score integral with carrier mu_h by a finite
constant times the corresponding g_h Fisher information.
Thus all terms in (R10) are integrable on compact positive h-intervals.
Truncating the logarithm and using mass cutoffs supplies the same
identity without any moment premise.

For EVERY theta>0 and 0<H<=1/m,

    integral_0^H h^theta I(h)dh
      <= M H^theta
          [C_(d,b)+b log(1/(mH))+b/theta].                     (R11)

To verify it, integrate -h^theta D'(h) from epsilon to H:

    integral_epsilon^H h^theta I(h)dh
       =epsilon^theta D(epsilon)-H^theta D(H)
                      +theta integral_epsilon^H h^(theta-1)D(h)dh.

The first term tends to zero by (R9), the negative terminal term can
be dropped, and the logarithmic integral is explicit. This proves
(R11). By (R4), it controls in particular

    integral_0^H h^theta integral mu_h
       [h^2|grad_x log r_h|^2+|grad_v log r_h|^2] dh.            (R12)

Thus the potential-mass discrepancy has a paid kinetic relative-score
budget at every STRICTLY positive auxiliary power.

## 4. Power perspectives and the exact exponent threshold

For q>1, let

    P_q(h)=integral mu_h^q g_h^(1-q)=integral g_h r_h^q.

Equation (R8) gives

    P_q(h)<=C_(d,b,q) M m^(-kappa)h^(-kappa),
    kappa=b(q-1).                                             (R13)

The common heat flow has the identity

    -P_q'(h)=q(q-1) integral
                      g_h r_h^(q-2)|grad r_h|^2_(B(h)).         (R14)

For every theta>kappa, integrate as above to obtain

    q(q-1) integral_0^H h^theta integral
                       g_h r_h^(q-2)|grad r_h|^2_(B(h)) dh
       <= C_(d,b,q) [theta/(theta-kappa)]
                       M m^(-kappa) H^(theta-kappa).           (R15)

The restriction theta>kappa is explicit. At the threshold theta=kappa,
the displayed upper envelope would give a logarithmic divergence;
this note does not claim endpoint summability. Taking q close to one
allows the paid power theta to be arbitrarily small.

## 5. The finite coefficient label under the separate heat flow

At the fixed Bessel scale, the matrix potential equation supplies a
bounded coefficient A with lambda0 I<=A<=Lambda0 I relative to g.
Both g_h=S_h g and B_h=S_h(A g) now ARE passive under the SAME h-flow.
Therefore A_h=B_h/g_h satisfies the exact componentwise identity

    -d/dh integral g_h |A_h|_F^2
           =2 integral g_h |grad A_h|^2_(B(h)),                 (R16)

and the right side integrated over any positive h interval is bounded
by d Lambda0^2 M. The ellipticity bounds on A_h are preserved.

Here fixed m is essential. This does not turn the different moving-m
numerator A_m into a passive label under Bessel scale evolution.
It also does not bound the inverse ratio g_h/mu_h.

## 6. What has and has not been paid

Equations (R11)-(R16) are a genuine estimate for the pair
(mu_h,g_h) with no regularity or density premise on the original
measure. The estimate is compatible with purely singular phase
occupation. It charges the relative-score error caused by changing
the mass variable, provided that error carries a strictly positive
auxiliary power.

It does not yet produce a physical-time entropy inequality controlling
the (t,x) projection. The original equation remains

    T mu_h = (Z_m/2) D_v^2:(A_h g_h)
                      +[T,S_h]mu+S_h S_m,

while the time derivative of an entropy of g_h involves T g_h.
Testing the first equation by log g_h is not the derivative of
integral g_h log g_h. Testing by the variational derivative of that
entropy reconvolves the coefficient flux.

A possible next functional is a weighted two-density entropy

    H(g_h)+epsilon(h) D(mu_h||g_h),

with epsilon(h) a positive power. Its auxiliary derivative is explicit
using (R10); the physical derivative must be computed completely.
Neither coercivity of that physical derivative nor the needed power
on all mixed terms is proved here. In particular an unweighted
relative-Fisher cost is not licensed by (R11).

The next test is to derive that physical derivative with the finite
source, kinetic Gaussian commutator, and Bessel mixed transport term
all retained, then compare every relative-score term with (R11) or
(R15). The narrow oblique-prior diagnostic remains a necessary
check on any asserted pointwise absorption.

