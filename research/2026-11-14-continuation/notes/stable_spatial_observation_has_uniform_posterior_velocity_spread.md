# A matching stable spatial observation gives uniform posterior velocity spread

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **SPV**, version 1.
Status: proved auxiliary candidate; exact-hash independent audit requested.
The conclusion is at a positive spatial observation scale. It is not an
unblurred projected Krylov estimate or a resolution of the target.

The previous NVP/NVR results used Gaussian observation noise and obtained
an averaged posterior concentration bound. Matching the spatial noise to
the stable jump tails permits a stronger, pointwise posterior bound.
There is no mixed carrier assumption, no conditional spatial density,
and no assumption that the physical row is independent of position.

## 1. Existing actual law and the observation

Use exactly the conservative actual-law hypotheses of NVP. On [0,T],
X'=V, V is cadlag and purely discontinuous, its continuous martingale
part is absent, and its symmetric-truncation drift is zero. The actual
predictable row, allowed to depend on the complete actual history, is

    q_r(w) nu(dw),     nu(dw)=|w|^(-d-sigma)dw,
    lambda<=q_r(w)<=Lambda,     q_r(w)=q_r(-w),
    0<sigma<2.                                             (SPV1)

Fix deterministic 0<h<=min(t,1), and put

    rho=h^(1/sigma),       ell=c h rho,       c>=c_0>0.

Let Z be independent of the entire actual path, with the unit
isotropic sigma-stable density k fixed in SVS. Consider either

    Y_x=X_t+ell Z,       or       Y_f=X_t+h V_t+ell Z.        (SPV2)

Write p(y)dy pi_y(dv) for the joint law of (Y,V_t). The density p is
strictly positive and smooth. No density of (X_t,V_t) is assumed.
For a velocity probability pi define

    Q_r(pi)=sup_(|e|=1,b in R) pi{|e.v-b|<r}.                (SPV3)

As in NVP, open slabs permit one fixed countable dense collection of
directions and centers, so all simultaneous posterior statements have
measurable versions.

The inherited conditional PTC estimate supplies a structural
0<beta<min(1,sigma) such that, for every shorter age a>0 and 0<r<=a^(1/sigma),

    sup_(e,b) P{|e.V_t-b|<r | F_(t-a)}
                         <=C (r/a^(1/sigma))^beta.          (SPV4)

The estimates below hold for an arbitrary initial probability law and
under arbitrary conditioning by a sigma-field contained in F_(t-h).
Constants depend only on the structural tuple and c_0; they do not
depend on an upper bound for c, on the initial distribution, or on y.

## 2. A full-row stable-kernel estimate

The full stable density has

    k(z) comparable to <z>^(-d-sigma),
    |D^j k(z)|<=C_j k(z),       j=1,2.                     (SPV5)

In particular k(z+e) and k(z) are comparable for |e|<=R, with constants
depending only on R. Also

    int_(|w|>1) k(z-w) nu(dw)<=C k(z).                     (SPV6)

For completeness, if |z| is bounded, SPV6 follows from boundedness of k
and finite outer jump rate. For large |z| split at |w|=|z|/2. In the
inner part k(z-w)<=Ck(z); in the outer part |w|^(-d-sigma)<=Ck(z),
and the integral of k(z-w) over w is one. This retains the full tail.

Let b(w) be any frozen even row with 0<=b<=Lambda, and define

    L_b phi(m)=(1/2) int b(w)
              [phi(m+w)+phi(m-w)-2phi(m)]nu(dw).

Then, uniformly in z,m and b,

    |L_b[k(z-.)](m)|<=C k(z-m).                            (SPV7)

More generally, if chi is any bounded C^2 function with bounded first
two derivatives, then

    |L_b[chi(.) k(z-.)](m)|<=C_chi k(z-m).                 (SPV8)

For |w|<=1 use the paired second derivative and SPV5, including the
bounded-shift comparison for k. Its radial integral is finite because
sigma<2. For |w|>1 use boundedness of chi and SPV6. This proof neither
differentiates b nor assumes receiver symmetry. These are the same
full-tail frozen-row estimates underlying VSC/PSW, applied to the
matching stable density.

## 3. The ballistic increment is a time-changed stable-row martingale

Fix a=u h with 0<u<=1 and s=t-a. For the focal observation define,
for s<=r<=t,

    M_r=ell^(-1)[X_r-X_s-(r-s)V_s
                              +(t+h-r)(V_r-V_s)].         (SPV9)

M_s=0. Its transport terms cancel exactly. A physical velocity mark w
changes M_r by c_r w, where c_r=(t+h-r)/ell. Thus its frozen row in
the M variable is

    c_r^sigma q_r(w/c_r)nu(dw),

with the zero row used if c_r=0. The change of truncation creates no
drift: the relevant annular integrals are odd and the original row is
increment even. The total deterministic stable clock obeys

    J_f=int_s^t c_r^sigma dr
       =[(h+a)^(sigma+1)-h^(sigma+1)]/[(sigma+1)ell^sigma]
       <=C_(c_0,sigma) u.                                (SPV10)

For position-only observation replace t+h-r by t-r in SPV9. Then

    M_t=ell^(-1)[X_t-X_s-a V_s],
    J_x=a^(sigma+1)/[(sigma+1)ell^sigma]
                                      <=C u^(sigma+1).    (SPV11)

No velocity moment is needed for these identities or for bounded-test
Dynkin formulas below. They can first be stopped on bounded phase
sets, with positive symmetric mark cutoffs, and then passed to the
actual conservative law. The full generator bounds SPV7--8 dominate
the time integrals by the finite clocks SPV10--11.

## 4. Pointwise control of the common bad event

For either increment in Section 3 put J=J_f or J_x. Conditional Dynkin
and SPV7 give, for every numerical z,

    exp(-CJ) k(z)
       <=E[k(z-M_t)|F_s]
       <=exp(CJ) k(z).                                   (SPV12)

Indeed the absolute derivative of the conditional expectation is at
most C c_r^sigma times that same expectation, initially k(z).
Gronwall applies pathwise to the conditional integral inequalities.

Choose one smooth 0<=chi<=1 with chi(0)=0 and chi(m)=1 for |m|>=1.
Its derivatives are fixed. Applying SPV8 and then SPV12 gives

    E[k(z-M_t)1_(|M_t|>=1)|F_s]
       <=E[chi(M_t)k(z-M_t)|F_s]
       <=C J exp(CJ) k(z).                               (SPV13)

The initial value of the middle expectation is zero. Its signed
generator is bounded above by C c_r^sigma k(z-M_r), which proves the
last inequality after integration. This is a bound for ONE event,
{|M_t|>=1}, independent of the observation noise and of every later
choice of a velocity slab.

The uniformity in z is essential. It follows from the matching full
polynomial tails in SPV6. A Gaussian observation does not satisfy that
full-row incoming-kernel estimate.

## 5. Uniform posterior slabs and optimization

For the focal observation write

    C_s=X_s+(a+h)V_s,       Y_f=C_s+ell(M_t+Z).

For position-only write C_s=X_s+a V_s. Fix an output y, direction e,
and center b, and let A={|e.V_t-b|<epsilon rho}. The conditional
unnormalized slab density is

    ell^(-d) E[1_A k((y-C_s)/ell-M_t)|F_s].

On |M_t|<1, bounded-shift comparison in SPV5 and PTC give at most

    C epsilon^beta u^(-beta/sigma)
                          ell^(-d)k((y-C_s)/ell),

provided epsilon u^(-1/sigma)<=1. The complement is paid by SPV13.
Consequently, with kappa=1 for focal observation and kappa=1+sigma
for position-only observation,

    slab density <=C[epsilon^beta u^(-beta/sigma)+u^kappa]
                          ell^(-d)k((y-C_s)/ell).         (SPV14)

By SPV12 the full conditional output density is bounded below by a
fixed positive multiple of the last kernel. Integrate the incoming
history. The same comparison remains true relative to the actual
unconditional density p(y). It remains true if an older sigma-field
contained in F_(t-h) is retained throughout.

All estimates are simultaneous in the slab center and direction.
For each fixed y, an output-dependent center b(y) is a numerical
parameter in PTC before the incoming history is integrated. The bad
event in SPV13 is the same for every choice. Thus no interchange of
a supremum with a fixed-center norm estimate is used.

Choose

    u=epsilon^[beta sigma/(beta+sigma kappa)].

This belongs to (0,1], and epsilon u^(-1/sigma)<=1. We obtain

    Q_(epsilon rho)(pi_y)<=C epsilon^(delta_kappa),
    delta_kappa=beta sigma kappa/(beta+sigma kappa),
    0<epsilon<=1.                                        (SPV15)

In particular,

    delta_f=beta sigma/(beta+sigma),
    delta_x=beta sigma(1+sigma)/[beta+sigma(1+sigma)].       (SPV16)

These are exactly NVR's optimized exponents, now as a pointwise
posterior bound for matching stable noise. The actual dependence of
q on x, v and the complete history has been retained.

## 6. Pair energy, bounded dispersion and power-weighted forms

For 0<alpha<delta_kappa, SPV15 and layer cake imply, pointwise in y,

    sup_(|e|=1) int int
      [min{1,|e.(v-v')|/rho}]^(-alpha) pi_y(dv)pi_y(dv')
                     <=1+C alpha/(delta_kappa-alpha).    (SPV17)

For each fixed v' the probability of a separation smaller than r rho
is at most Q_(r rho)(pi_y). Integrate v', then use the simultaneous
slab bound and layer cake. No extra posterior-dependent selection
is required.

The moment-free bounded dispersion therefore has a uniform lower bound:

    inf_(|e|=1,b) int min{1,|e.v-b|^2/rho^2}pi_y(dv)
                                                        >=c_*>0. (SPV18)

Indeed choose a fixed epsilon_*>0 with C epsilon_*^delta_kappa<=1/2.
At least half the posterior mass lies outside every corresponding
slab, so c_*=epsilon_*^2/2 works. If the conditional covariance matrix
Gamma_y is finite, then

    Gamma_y>=c_* rho^2 I,
    det Gamma_y>=c_*^d rho^(2d).                          (SPV19)

All positive inverse moments of the normalized smallest covariance
eigenvalue or determinant are consequently bounded. SPV18, which
needs no finite moment, is the unconditional formulation.

Since SPV15--19 are pointwise in the displayed output, they can be
integrated against ANY nonnegative output weight. In particular, for
every gamma>=1 for which H_gamma(p)=int p^gamma is finite,

    int p(y)^gamma Q_(epsilon rho)(pi_y)dy
                          <=C epsilon^delta_kappa H_gamma(p),

    int p(y)^gamma [the pair energy in SPV17]dy
                          <=C_(alpha) H_gamma(p).        (SPV20)

At positive stable blur and finite total mass, H_gamma is finite for
every finite gamma>=1. No small-power factor is lost, and no mixed
representation mu(dx,dv)=u(x,v)dx r(dv) is assumed.

If a terminal weight A satisfies fixed 0<m<=A<=M, its posterior is
bounded above by (M/m)pi_y. The same conclusions therefore hold with
structural constants depending on M/m. This includes every individual
original q_w tilt in BSD. Equivalently, for C_w=E[q_w|Y], the weights
p^gamma C_w^2 may replace p^gamma in SPV20, uniformly in w. This is
a bounded change of posterior, not a finite-dimensional replacement
of the entire mark family.

## 7. Exact scope and remaining interface

The theorem applies to the FULL actual law, or to a positive finite
mixture of actual laws whose initial/source selection is measurable
before t-h. All formulas are homogeneous in the total mass. One may
retain such source or incoming-history information or forget it.

It does not assert a relative bound for an arbitrary future-selected
subpopulation, an arbitrary stopped-survival submeasure, or a terminal
weight without a positive lower bound. Such selection can isolate a
small velocity slab. The older NVP observed-mass submeasure bound has
a different normalization and is not replaced by this assertion.
Any use on a native ground-weighted population must prove the required
selection/weight transfer separately.

The velocity spread scale is rho=h^(1/sigma), and the spatial blur
remains ell=c h^(1+1/sigma). The covariance lower bound degenerates at
that displayed rate as h tends to zero. Inserting it into a valid
positive current/compensated-integrability argument would still keep
the associated rho^(-2d(p-1)) scale cost. No removal of spatial blur,
arbitrary spatial-forcing Krylov estimate, BSD horizon telescope, or
native signed-prefix closure is asserted here.

The next concrete use is to test SPV17/SPV20 on BSD's harmonic-density
coefficient weights while averaging the SAME physical time and horizon.
Unlike a generic mixed-carrier premise, SPV is an actual-law statement
and is compatible with RLO's singular outgoing projections.

## Exact dependencies and provenance

- PTC, `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, and its audit
  `e186a2682c2534d91c2c9efce5d7206a1a6d5408`: conditional actual scalar
  terminal projection concentration.
- NVP, `3b5b5cd83952cfdfa440f28b11b1d4858d381dce`, and NVR,
  `562040d0c65f09d34b1183e525e33b332960231e`: exact actual-law scope,
  posterior conventions, shorter-history idea and optimized exponents.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`: the exact full
  stable density and its two-sided/derivative bounds.
- BSD v2, `77382dd366bbab325daa8a41653d4be9c10a3098`: the proposed
  coefficient-potential application, still an open integration step.

Root independently identified the linear rare-event tail prefactor in
the preliminary near-L1 cell-transport argument. That prompted the
stronger matching-kernel Dynkin estimate SPV13. Independent_route
separately reconstructed SPV7--16 before this version was saved.
