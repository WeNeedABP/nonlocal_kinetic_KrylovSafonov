# WNC36 — Nonaffine original-row cost for the tail height weight

21 November 2026. Author: `/root/height_particles`.
**Auxiliary theorem; independent audit requested.**

The exact WTA36 conjugate has a useful nonaffine lower bound. A
global log-observation remainder of order r>sigma produces a cost
of order c^(sigma/r), with an explicit sublinear height factor. The
proof retains every original even row. No passive kinetic observer
clock or native contradiction is claimed.

## 1. Statement and parameters

Use WTA36 at its frozen version
`particle_weibull_tail_height_affine_coercivity.md`, blob
`b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`.
In particular the contrast-dependent q satisfies

    sigma/2<q<min(sigma,1),   p=1/q,
    u=1+epsilon H,
    g(H)=T_p(u)/T_p(1),
    f_H(a)=kappa(u)E[psi(u^p+a+E)-psi(u^p+E)],
    psi(y)=(y_+^q-1)_+,      E~Exp(1).                    (N1)

Fix

    max(1,sigma)<r<=2.                                    (N2)

Let a(0)=0 be a log-observation multiplier with

    a(w)>=zeta.w-c|w|^r,      c>=0,                       (N3)

and enough local regularity for its paired principal value (or use
the corresponding liminf of truncated paired integrals). For every
measurable increment-even original row lambda<=k(w)<=Lambda,

    PV integral_R^d f_H(a(w)) k(w)|w|^(-d-sigma)dw
      >=c_0 |zeta|^sigma u^(p(1-sigma))
        -C c^(sigma/r)u^(p(1-sigma/r)).                  (N4)

Here c_0>0 and C are structural once r is fixed. If the left side
has positive infinite mass, its lower bound has the extended-value
meaning. In the smooth Student/Gaussian examples below the whole
paired integral is finite. No positive receiver-height moment is
used in this pointwise bound.

## 2. A homogeneous power lemma

For y>0, zeta in R^d, and c>=0 define the paired original-row
integral

    I_k(y,zeta,c)=(1/2) integral_R^d
      [(y+zeta.w-c|w|^r)_+^q
       +(y-zeta.w-c|w|^r)_+^q-2y^q]
          k(w)|w|^(-d-sigma)dw.                         (N5)

Then

    I_k(y,zeta,c)
      >=c_1 |zeta|^sigma y^(q-sigma)
         -C_1 c^(sigma/r)y^(q-sigma/r).                 (N6)

To prove this, apply the even Pucci lower integrand
lambda (paired increment)_+ - Lambda (paired increment)_-.
For zeta nonzero and c>=0, scale w=(y/|zeta|)z and rotate zeta to
the first coordinate. The dimensionless paired numerator is

    J_gamma(z)=(1+z_1-gamma|z|^r)_+^q
              +(1-z_1-gamma|z|^r)_+^q-2,
    gamma=c y^(r-1)/|zeta|^r.                            (N7)

At gamma=0 its Pucci integral is strictly positive by WTA36.
For 0<=gamma<=1 it has one common integrable dominating bound:
near zero it is bounded in absolute value by C(|z|^r+|z|^2),
and away from zero its negative part is at most 2 while its
positive part is at most C(1+|z|)^q. The conditions r>sigma,
2>sigma, and q<sigma justify these three integrals. The Pucci
integrand is Lipschitz as a function of its scalar numerator.
Dominated convergence therefore supplies a structural gamma_0>0
such that, for 0<=gamma<=gamma_0,

    I_k(y,zeta,c)>=c_1 |zeta|^sigma y^(q-sigma).          (N8)

For gamma>gamma_0, c is positive. Scale instead
w=(y/c)^(1/r)z. The normalized score

    a_vec=zeta c^(-1/r)y^(1/r-1)

has norm at most gamma_0^(-1/r). On this bounded score range the
same small-mark estimate and the bound of 2 on the negative far
part give a uniform lower Pucci bound -C. Consequently

    I_k(y,zeta,c)>=-C c^(sigma/r)y^(q-sigma/r).           (N9)

In this regime the proposed positive term in N6 is itself at
most a structural multiple of the right-hand magnitude in N9.
Increasing C_1 proves N6. Cases c=0 and zeta=0 follow directly
from the respective affine calculation and the second scaling.
This proof does not differentiate the measurable original row.

## 3. Passage from the power to the exact receiving conjugate

For every y>=1,

    psi(y+a)-psi(y)>=(y+a)_+^q-y^q,                     (N10)

because psi(v)=v_+^q-min(v_+^q,1) and the last term has its
minimum at y. The function f_H is increasing, so N3 and N10
give, after even pairing and averaging y=u^p+E,

    L_k f_H(a)>=kappa(u)E I_k(u^p+E,zeta,c).            (N11)

This passage can first be made on any fixed annulus. The negative
power pair has an integrable lower envelope, uniformly for y>=1
after the scalings above. Near zero the fixed-y expansion is
O_y(|w|^r+|w|^2); its coefficients have finite exponential
moments in y. Any extra threshold-floor contribution is
nonnegative. Thus Fatou for that contribution, and dominated
convergence for the signed power contribution, justify the full
lower inequality. Equivalently, WTA's threshold estimate applies
to the affine part, and the polynomial perturbation is handled
by N5--N9. No cancellation of an undefined pair of infinities
is needed.

For the positive term, WTA36 gives

    kappa(u)E(u^p+E)^(q-sigma)>=c u^(p(1-sigma)).        (N12)

For the negative term put a=q-sigma/r<1. If a<=0, monotonicity
gives E(u^p+E)^a<=(u^p)^a. If 0<a<1, concavity gives
E(u^p+E)^a<=(u^p+1)^a<=C(u^p)^a. Together with
kappa(u)<=C u^(p-1), both cases give

    kappa(u)E(u^p+E)^(q-sigma/r)
        <=C u^(p(1-sigma/r)).                          (N13)

Equations N6 and N11--N13 prove N4. In particular, the favorable
parameter range p>r/sigma is legal: it makes q-sigma/r negative,
which is the monotonicity case, not an invalid use of Jensen.

## 4. Convolution preserves the same lower log remainder

Let J be a positive C^1 probability density on R^n satisfying

    log J(z+a)-log J(z)
       >=grad log J(z).a-C_J|a|^r                       (N14)

globally. Let 0<=beta<=1 be measurable and not zero almost
everywhere, and define the positive frozen first-variation test

    B(z)=integral beta(Y)J(Y-z)dY.

Assume the displayed differentiation is justified, as it is for
the explicit kernels below. Apply Jensen to the conditional
probability beta(Y)J(Y-z)dY/B(z). Then

    log[B(z+a)/B(z)]
       >=grad log B(z).a-C_J|a|^r.                     (N15)

The sign change from Y-z is included in grad log B. Thus taking
physical increments through any fixed linear map M:R^d->R^n
gives N3 with

    zeta=M^T grad log B(z),
    c=C_J ||M||^r.                                     (N16)

No lower bound on B is required. This is relevant for the exact
frozen Brier Euler tests, not just for a point observation kernel.

For the true original joint receiving height H', the individual
jump remainder satisfies exactly

    g(H')B(z+Mw)-g(H)B(z)-g'(H)B(z)(H'-H)
      >=g(H)B(z) f_H(log[B(z+Mw)/B(z)]).                (N17)

This uses the actual receiver and the original height linear term.
It is not a Doob transform or an independently chosen receiving
height. The original full row can therefore be used in N4.
An application to a time-dependent Brier functional must still
derive its signed material/copy derivative and all source terms.

## 5. Explicit observer costs

### 5.1 High-order Student observation

Let n be the observation dimension and m>n, and let

    J_m(z)=c_(m,n)(1+|z|^2)^(-m/2).

The Hessian of (m/2)log(1+|z|^2) has operator norm at most m.
Thus N14 holds with r=2 and C_J=m/2. For any other fixed
1<r<2, its bounded gradient and bounded Hessian also imply

    |grad log J_m(z+a)-grad log J_m(z)|
       <=C_r m |a|^(r-1),

and therefore N14 with C_J<=C_r m. At an isotropic physical
width e (||M||=e^(-1)), N4 reads

    L_k f_H(log B ratio)
      >=c_0 |zeta|^sigma u^(p(1-sigma))
        -C m^(sigma/r)e^(-sigma)u^(p(1-sigma/r)).       (N18)

In particular r=2 yields the sublinear order m^(sigma/2).
The order parameter m is not hidden inside a structural constant
in N18; C may depend on r and the WTA choice, but not on m.
The normalization c_(m,n) cancels from every log ratio.

The raw isotropic dilation derivative obeys

    e partial_e log[e^(-n)J_m(z/e)]
       =-n+m |z/e|^2/(1+|z/e|^2),

so its absolute size is at most n+m. The kinetic transport and
time-dependent phase covariance require their actual separate
calculation. The polynomial observation tail also remains; N18
alone gives no superpolynomial native fine face.

### 5.2 Stretched-exponential observation

For 1<r<=2, take J(z)=c exp[-(1+|z|^2)^(r/2)]. Its gradient
is globally Holder of order r-1, with structural seminorm. This
follows by combining the Hessian bound C<z>^(r-2) on balls of
radius at most <z>/2 with the growth bound
|grad <z>^r|<=C<z>^(r-1) on the complementary region.
Hence N14 holds with a structural C_J and the same exponent r.
At width e the negative cost in N4 is

    C e^(-sigma)u^(p(1-sigma/r)).                       (N19)

Since sigma p>max(1,sigma), there exists an r with

    max(1,sigma)<r<min(2,sigma p).

Then p>r/sigma, so the native weighted height tail has exponent
p larger than the formal log-risk exponent r/sigma suggested
by N19. This is a parameter comparison, not a closing clock.
The raw dilation score grows as |z/e|^r; the positive affine
score grows as |z/e|^(sigma(r-1)). For r<2 and sigma<2,
sigma(r-1)<r. Therefore a pointwise cancellation of that raw
dilation score does not follow from N4. A genuine signed Brier
or copy-kernel identity is still necessary.

## 6. Integrated height cost and the remaining clock

For a common coefficient c, write eta=1-sigma/r in (0,1).
Let D be the actual g-weighted Brier overlap on original base
mass m_0. WTA's relation u^p<=C[1+log(1/g)] and its Euler/Jensen
argument give

    sum_i integral g(H)B_i u^(p eta)
       <=C D[1+log(m_0/D)]^eta.                        (N20)

Thus the negative part paid by N4 contributes at most
C c^(sigma/r)D[1+log(m_0/D)]^eta. Its positive score term has
not been discarded from the actual formula, but a useful lower
comparison of that term with the signed observer clock remains
to be proved.

Even if c^(sigma/r) were exactly C/h on a decreasing-age
characteristic, N20 by itself would yield the potential growth

    L(h) of order [log(1/h)]^(r/sigma),
    L=1+log(m_0/D),

only AFTER every other clock, source, sign, and edge is paid.
A raw dilation term or a polynomial noise tail can invalidate
the intended comparison. The next executable task is the full
signed derivative for one declared light-tail kinetic observer,
using the unchanged physical row and original receiving heights.

## Provenance and review scope

The exact conjugate, its original-row affine positivity, and its
actual-height reserve are WTA36 at the hash above. The new step
is the homogeneous perturbation lemma N6 and its explicit full
receiving consequence N4. `/root` suggested the r<2 observer
comparison and the high-order Student order question; those
suggestions motivated Sections 5--6. `/root/contact_current`
independently checked the affine mechanism before this extension.
This provenance is not an independent audit of these bytes.

