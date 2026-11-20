# A logarithmic reciprocal-potential bound and the exact source derivative

Date: 19 November 2026 UTC. Author: `/root`.
Status: auxiliary theorem with reconstructed proof; independent audit requested.
This does not prove physical-time coercivity or the target Hölder estimate.

## 1. Purpose and fixed parameters

The all-order Bessel representation in
`challenge_all_order_bessel_matrix_potential.md`, blob
`8a6002d80add612cf5c4febb6b79dec46162d6fd`, has original mass `mu` and
observed mass `g=Psi_m *_v mu`. A physical signed source therefore enters
the pair as `(S, Psi_m*S)`, not as two unrelated sources. Taking separate
supremum bounds on the two perspective derivatives loses this relation.

Here `d>=1`, `0<b<1`, `m>0` are fixed. The probability Bessel kernel is

    Psi_m(w) = integral_0^infinity G_q(w) gamma_(b,m)(q)dq,
    gamma_(b,m)(q)=m^b q^(b-1)exp(-mq)/Gamma(b),

where `G_q` is the centered Gaussian with covariance `q I_d`.
Set `a=2b`; in the stable application `a=2-sigma`.
All constants below may depend on `d,b` and, when not scaled out, `m`.
No regularity, moment, or density premise is imposed on the original prior.

The main estimate is a logarithmic bound for

    Psi_m * [f/(Psi_m*f)]

when `f` has a positive Gaussian smoothing scale. It yields an integrable
source bound for the critically weighted power perspective for EVERY
`0<sigma<2`. It removes a source-integrability restriction that results
from estimating the two components of a common original source separately.
It does not remove the distinct carrier/coercivity obstruction.

## 2. A reciprocal-kernel lemma

First set `m=1` by the change of variables `u=sqrt(m) v`.
Write `K=Psi_1`, `M(epsilon)=integral_(|w|<=epsilon) K(w)dw`.
Let `f` be any strictly positive integrable function on `R^d`, and put

    g=K*f,       r=f/g.

Suppose, for some `0<epsilon<=1/8` and a fixed `C0`, that

    0<=r<=C0/M(epsilon).                                  (K1)

Then

    sup_z (K*r)(z) <= C_(d,b,C0)[1+log(1/epsilon)].         (K2)

The same conclusion holds for nonnegative `f` after assigning `r=0`
where `f=0`, provided `g>0` and (K1) hold. The integral of `f` need not
have a positive lower bound; the quotient is invariant under rescaling it.

### Kernel facts used in the proof

The mixture formula shows that `K` is radial, nonincreasing in radius,
strictly positive away from zero, and continuous there. For `0<R<=1`,

    K(R) is comparable to
       R^(a-d),                 if a<d;
       1+log(1/R),              if a=d;
       1,                       if a>d.                     (K3)

For `R>=1`, it is bounded by `C exp(-cR)` times a fixed polynomial,
and thus by `C' exp(-c'R)` after decreasing `c'>0`.
These facts follow directly by splitting the mixture integral at
`q=R^2` and `q=1`: in the small-q part use `u=R^2/q`, while in the
large-radius part use `q+R^2/(2q)>=cR` and retain a fraction of the
exponential to make the remaining integral finite. In particular,

    sup_(0<R<=1) K(R)/K(6R) < infinity.                    (K4)

The values at radius zero are never used pointwise.

### Proof of (K2)

Fix `z`. On `B_epsilon(z)`, (K1) gives

    integral_(|z-w|<=epsilon) K(z-w)r(w)dw <= C0.           (K5)

Consider an annulus `A_R={R<|w-z|<=2R}`, with `epsilon<=R<=1`.
For `w in A_R` and `u in B_(4R)(z)`, one has `|w-u|<=6R`; hence

    g(w)>=K(6R) integral_(B_(4R)(z)) f(u)du.

The numerator integral over the annulus is a subset of this ball.
Using (K4),

    integral_(A_R) K(z-w) f(w)/g(w)dw
       <= [K(R)/K(6R)]
           integral_(A_R)f / integral_(B_(4R)(z))f
       <= C.                                                (K6)

If the denominator is zero, that annulus contributes zero instead.
Dyadic annuli from epsilon to a radius between one and two number at
most `C[1+log(1/epsilon)]`. This proves the required near-field bound.

For the remaining tail, tile space by cubes of side `1/(4 sqrt(d))`.
For every such cube Q and every `w in Q`,

    g(w)>=K(1) integral_Q f,
    integral_Q f/g <= 1/K(1).                               (K7)

Use only the portions of cubes where `|w-z|>1`; cubes intersecting the
unit sphere contribute a bounded amount since `K<=K(1)` on that portion.
The other cubes contribute at most

    [sup_Q K(z-w)]/K(1).

The sum over the cubes outside the unit ball is uniformly finite by
the exponential tail, with a constant independent of the translation z.
Combining (K5)--(K7) proves (K2). This argument includes the borderline
`a=d` logarithmic kernel and the bounded kernel `a>d`; neither is
replaced by the singular power formula from the case `a<d`.

## 3. Gaussian smoothing supplies the sharp small-ball comparison

Let `f=G_(epsilon^2)*nu` for an arbitrary finite nonzero nonnegative
measure nu on `R^d`. Positive Gaussian covariance ordering gives,
pointwise and for every `q>0`,

    G_(epsilon^2+q)(u)
       >=(1+q/epsilon^2)^(-d/2)G_(epsilon^2)(u).

Consequently

    K*f >= R(epsilon) f,
    R(epsilon)=integral gamma_(b,1)(q)
                         (1+q/epsilon^2)^(-d/2)dq.           (K8)

For a centered `d`-dimensional unit Gaussian N,

    P(|sqrt(q)N|<=epsilon)
       <= C_d min{1,(epsilon^2/q)^(d/2)}
       <= C'_d (1+q/epsilon^2)^(-d/2).

Integrating this inequality in the same mixture yields

    M(epsilon)<=C'_d R(epsilon).                            (K9)

Thus `r<=C'_d/M(epsilon)`; (K1) holds uniformly over all priors nu.
Equations (K2), (K8), and (K9) give

    ||Psi_1*(f/(Psi_1*f))||_infinity
        <=C_(d,b)[1+log(1/epsilon)].                         (K10)

There is also the coarser comparison, sufficient for power prefactors,

    ||f/(Psi_1*f)||_infinity <= C_(d,b) epsilon^(-2b).        (K11)

Indeed restrict (K8) to `0<q<=epsilon^2`; the determinant factor is
at least `2^(-d/2)`, and the gamma mass is bounded below by
`c_b epsilon^(2b)` for epsilon<=1. The stronger small-ball estimate
(K9), not (K11) alone, is used in (K5) when `2b>=d`.

For general m, replace epsilon by `sqrt(m) epsilon` throughout
(K10)--(K11). The quotient and its kernel average are invariant under
the corresponding spatial rescaling.

## 4. Application to the kinetic Gaussian flow

Let mu be any finite nonzero nonnegative measure on `R_x^d x R_v^d`.
For `p>=1`, let S_h be Gaussian convolution with covariance

    Q_p(h) = [ 2 h^(p+2) I   -h^(p+1) I ]
             [ -h^(p+1) I     h^p I     ].                   (K12)

Define

    f_h=S_h mu,       g_h=Psi_m *_v f_h,       r_h=f_h/g_h.

At each fixed x, `f_h(x,.)` is a velocity Gaussian convolution with
covariance `(h^p/2) I`. To see this, disintegrate each Gaussian component
in the convolution relative to its x-coordinate: the Schur complement
of the x-block in Q_p is

    h^p I - h^(2p+2)/(2h^(p+2)) I = (h^p/2) I.

All component weights are nonnegative; the conditional means, which
may depend on the original phase point and x, form a finite positive
mixing measure. Its mass is finite because the Gaussian x-marginal is
bounded and mu has finite mass. No moment condition is involved.

Apply Section 3 at each x, with `epsilon=h^(p/2)/sqrt(2)`, followed
by the m-rescaling. Uniformly in x and the original prior,

    ||r_h||_infinity <= C_(d,b) (m h^p)^(-b),                (K13)
    ||Psi_m *_v r_h||_infinity
       <= C_(d,b)[1+log(1/(m h^p))],                         (K14)

for `m h^p` sufficiently small, with a harmless change of the constant
on any fixed compact range of positive `m h^p`. The right side of
(K14) can equivalently use `1+|log(m h^p)|` on `0<m h^p<=1`.

This is compatible with a purely singular original phase measure.
It bounds a relative quotient observed through a Bessel convolution,
not an unregularised density or its entropy.

## 5. The common-source variational derivative

Fix `q>1` and put `k=pb`. At a fixed auxiliary h define

    F_h(mu)=h^(k(q-1)) integral f_h^q g_h^(1-q).

For smooth finite signed perturbations of mu through nonnegative
measures, the exact first variation is

    DF_h(mu)[S] = integral U_h(z) S(dz),

    U_h=S_h^* { h^(k(q-1))
                  [q r_h^(q-1)
                    -(q-1) Psi_m *_v(r_h^q)] }.              (K15)

Both convolutions are self-adjoint here; the star is retained to make
the direction of the source action explicit. Formula (K15) follows
by differentiating the perspective in its two arguments and then
moving the smoothing operators back onto the test. A physical source
for original mu changes its Bessel observation by exactly Psi_m*S.
This is why the two terms must be kept in one original-measure test.

From (K13), the positive part of the bracket is uniformly bounded:

    h^(k(q-1)) r_h^(q-1) <= C_(d,b,q) m^(-b(q-1)).          (K16)

For the second term retain one unsupremised ratio:

    h^(k(q-1)) Psi_m*(r_h^q)
       <=h^(k(q-1)) ||r_h||_infinity^(q-1) Psi_m*r_h
       <=C_(d,b,q) m^(-b(q-1))
                         [1+|log(m h^p)|].                  (K17)

Since S_h^* is a probability convolution, (K15)--(K17) imply

    ||U_h||_infinity
       <=C_(d,b,p,q,m)[1+|log h|],       0<h<=H,              (K18)

for fixed H in the small-scale range. Therefore ANY finite signed
source S has the bound

    |DF_h(mu)[S]|
        <=C[1+|log h|] ||S||_TV,                             (K19)
    integral_0^H |DF_h(mu)[S]|dh
        <=C H[2+|log H|] ||S||_TV.                           (K20)

The same statement applies to a finite signed spacetime source by
integrating the uniform pointwise test bound against its total variation.
True exit measures and the finite signed Bessel remainder may be kept
in this source; no second velocity moment is required for (K19).
The source must enter the pair through the same original S as in (K15).

One can justify the first variation using bounded positive approximants,
then pass to arbitrary positive priors: the quotient bounds above are
uniform, and all tests in (K15) are uniformly bounded by (K18).
Equivalently, interpolate two finite positive priors, apply (K18) along
the open interpolation segment, and integrate. This gives the useful
stability statement

    |F_h(mu)-F_h(nu)|
      <=C[1+|log h|] ||mu-nu||_TV                            (K21)

for all finite nonnegative priors, with the zero prior handled by
continuity and positive homogeneity. Boundary differentiability at
the zero prior need not be asserted.

## 6. Stable scaling and the remaining obligation

For the natural fractional kinetic covariance, `p=2/sigma` and
`b=1-sigma/2`, so `k=pb=2/sigma-1`. The critical prefactor is

    h^((2/sigma-1)(q-1)).

The crude separate-component source bound would contain `h^(-k)` and
would require `sigma>1` for integrability in h. The exact common-source
bound (K19) is logarithmic for every `0<sigma<2`, so that particular
restriction is unnecessary.

This is a source estimate, not the physical entropy inequality. The
physical equation still has finite-matrix flux `A_h g_h` on its right
while the differentiated mass is f_h. Relative Fisher estimates under
the f_h carrier cannot be changed into g_h estimates without payment.
At the critical weight, the derivative of the weight, the perspective
dissipation, and the finite boundary face must also remain together.
The next executable task is to derive a coercive physical/auxiliary
identity using (K15), now with its source charge explicitly paid by
(K19), and to test it against the delta-prior carrier obstruction.
