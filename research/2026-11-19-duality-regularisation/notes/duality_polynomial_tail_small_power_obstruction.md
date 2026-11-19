# A fixed-contrast polynomial-tail obstruction to unrestricted small-power collision negativity

Date: 2026-11-19. Authors: `/root` (construction and entropy-limit route)
and `/root/adjoint_duality` (tail estimates, generator passage, and proof).

Status: proved method obstruction; independent audit requested. This
does not refute the target Hölder theorem, the thin-fiber collision
theorem, or a complete physical/auxiliary identity with additional
coefficient or transport terms.

The result rules out a particular unrestricted conclusion: choosing
`q>1` sufficiently close to one does NOT make the exact original-row
collision contribution of the normalized original/Bessel power
perspective nonpositive for every prior and every row at a fixed
ellipticity contrast. One fixed scalar-speed row and one polynomial-
tail prior give a positive contribution for all sufficiently small
`q-1`.

## 1. Fixed parameters and the exact phase prior

Fix `d=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, `R>0`, and a positive
auxiliary time h. Any fixed `p>=1` may be used. Set

    epsilon=h^(p/2)/sqrt(2),
    rho_R(v)=R/[pi(R^2+v^2)],
    mu=delta_(X=0) tensor rho_R(v)dv,
    J=Psi_m *_v,
    f_v=G_(epsilon^2)*rho_R,
    g_v=J f_v,
    r=f_v/g_v.                                           (O1)

The full-phase Gaussian is the same `Q_p(h)` used in the preceding
notes. In coordinates `y=v+x/(2h)`, its two observed densities factor
as

    f_h(x,v)=G_(2h^(p+2))(x) f_v(y),
    g_h(x,v)=G_(2h^(p+2))(x) g_v(y).                     (O2)

Thus their ratio is exactly `r(y)`. The original prior is finite and
has a smooth strictly positive velocity density. It has no finite
first velocity moment; none is used below. Its singular x factor is
allowed in the all-prior auxiliary question being tested.

Let `a=q-1>0`, and keep the sharp weight from the point-prior note,

    M_epsilon=integral_(|w|<=epsilon)Psi_m(w)dw,
    W_a=M_epsilon^a,
    F_a(mu)=W_a integral f_h^(1+a) g_h^(-a).             (O3)

All parameters in (O1), including h and the row constructed below,
are fixed before `a` tends to zero.

## 2. Polynomial tails and regularity of the ratio

If N is either the Gaussian noise of variance `epsilon^2` or its sum
with the Bessel noise, then N is centered, symmetric, and has an
exponential moment. For the Bessel noise this follows directly from
the Gamma--Gaussian representation:

    E exp(tW)=(1-t^2/(2m))^(-b),          |t|<sqrt(2m).

The sum has all moments. Taylor expansion of the Cauchy density,
splitting into `|N|<=|v|/2` and its exponentially small complement,
gives for `j=0,1,2`

    D^j E rho_R(v-N)
      =rho_R^(j)(v)+(E N^2/2)rho_R^(j+2)(v)
                                         +O(|v|^(-6-j)).  (O4)

Indeed on the first event the fourth-order remainder is bounded by
`C|N|^4|v|^(-6-j)`; the odd terms vanish after restoring the symmetric
full expectation. On the complementary event every omitted term is
exponentially small, using boundedness of the Cauchy derivatives
and the exponential moment of N.

The two noise variances are `epsilon^2` and `epsilon^2+b/m`. Therefore

    g_v(v)-f_v(v)=(b/(2m))rho_R''(v)+O(|v|^(-6)),
    r(v)=1-(3b/m)v^(-2)+O(|v|^(-4)),                    (O5)

with the differentiated versions through order two. In particular
`r-1`, `r'`, and `r''` are integrable, and r is bounded above and
bounded away from zero. The latter follows from positivity and
continuity on compact sets together with its limit one at infinity.
The function `log r` has the same boundedness and integrability
properties through order two.

The ratio is not identically one. For example, if `f_v=J f_v`, its
Fourier transform would vanish at every nonzero frequency where the
Bessel multiplier is strictly below one. This contradicts continuity
of the transform and its value one at frequency zero.

## 3. The original entropy variation has both signs

Define

    psi(v)=1+log r(v)-Jr(v)
          =log r(v)-J(r-1)(v),
    V(v)=G_(epsilon^2)*psi(v).                          (O6)

Both functions are integrable, bounded, continuous, and tend to zero
at infinity; V is smooth with bounded derivatives of every fixed
order. Convolution preserves the integral, so

    integral V
      =integral [log r-(r-1)] <0.                       (O7)

The strict inequality uses `log z<=z-1`, with equality only at one,
and the nonconstant ratio. Every integral is finite by Section 2.

On the other hand, the exact common-source Euler identity gives

    integral rho_R(v)V(v)dv
       =integral f_v[1+log r-Jr]
       =D(f_v||g_v)>0.                                 (O8)

In the second equality, `integral f_v Jr=integral g_v r=1`.
The relative entropy is finite because the logarithmic ratio is
bounded, and strictly positive because the two probability densities
are different.

Consequently V takes both negative and positive values. Since V tends
to zero, it attains a negative global minimum and a positive global
maximum.

## 4. One fixed admissible original row

Let the unit symmetric stable generator on velocity be

    L0 phi(v)=(1/2) integral delta_w^2 phi(v)
                                       |w|^(-1-sigma)dw.

For bounded smooth V with bounded second derivative, this integral
is finite and continuous. At its negative global minimum it is
strictly positive; at its positive global maximum it is strictly
negative. Strictness follows because V is nonconstant and the stable
kernel is positive on every open mark interval.

Because `rho_R` is positive everywhere,

    A=integral rho_R (L0 V)_+ >0,
    B=integral rho_R (L0 V)_- >0,                       (O9)

and both numbers are finite. Set, for example,

    lambda=1,       Lambda=1+2B/A,
    kappa(v)=Lambda if L0 V(v)>0,
             1 otherwise.                            (O10)

This is one fixed finite contrast. The original kernel

    K(x,v,v+w)=kappa(v)|w|^(-1-sigma)                   (O11)

is measurable, increment-even, and obeys the prescribed lower and
upper stable bounds. No source-receiver symmetry is asserted or used.
The exact entropy-limit collision action is

    integral rho_R(v) kappa(v)L0 V(v)dv
       =Lambda A-B=A+B>0.                              (O12)

If a smooth row is desired, replace the step selector in (O10) by
a smooth bounded approximation to the indicator of `{L0 V>0}`.
The function `L0 V` is smooth, by differentiating its absolutely
convergent paired representation. Dominated convergence preserves
strict positivity for one sufficiently accurate approximation, while
the same finite ellipticity interval is retained.

## 5. Exact small-power expansion through the stable generator

The test on the original measure for (O3), evaluated on its source
fiber `X=0`, is exactly

    U_a(v)=W_a G_(epsilon^2)*
           [(1+a)r^a-a J(r^(1+a))](v).                 (O13)

The conditional Gaussian width in this formula is epsilon, not the
larger marginal velocity width: the diagonal coordinate in (O2)
has that variance under the original full-phase Gaussian observation.

Since r is positive, bounded above and below, and has bounded first
two derivatives, Taylor expansion in the Banach algebra `C_b^2` gives

    U_a/W_a = 1+a V+O_(C_b^2)(a^2).                    (O14)

All constants here depend only on the fixed parameters and prior;
they are uniform for small positive a. Explicitly,
`r^a=1+a log r+O_(C_b^2)(a^2)` and
`r^(1+a)=r+O_(C_b^2)(a)`. The probability convolutions preserve these
bounds. Constant terms have zero stable generator.

The stable generator is bounded from `C_b^2` into bounded continuous
functions, with

    ||L0 phi||_infinity
       <=C_sigma (||phi||_infinity+||phi''||_infinity).

Therefore (O14) implies the uniform convergence

    L0 U_a/(a W_a) -> L0 V.                             (O15)

For the single row (O10) or its one fixed smooth approximation, the
ACTUAL original collision contribution satisfies

    Collision_a:=integral rho_R(v) kappa(v)L0 U_a(v)dv,
    Collision_a/(a W_a) -> Lambda A-B>0.                (O16)

Thus `Collision_a>0` for every sufficiently small positive `a=q-1`.
The row is not reselected as q changes, and no tail has been omitted.
The lower and upper ellipticity constants are one fixed pair.

## 6. What this obstruction does and does not show

For a Gaussian-thin point or confined-fiber prior, the earlier negative
gain was of order `a^(sigma/2)epsilon^(-sigma)`. The present Cauchy
prior has `r(v)->1` at infinity, so the normalized first-variation test
has a nonzero constant tail. Its first nonconstant term is the bounded
entropy variation V. The original row can weight the positive part
of its stable generator more heavily than the negative part, even
with a scalar speed depending only on the source velocity.

This proves that an all-prior small-q monotonicity or negative-collision
claim cannot follow from ellipticity and evenness alone for this
functional. It is consistent with the thin-fiber theorem, whose
support premise fails here, and with contamination results whose
allowed outside mass depends strongly on q.

The construction says nothing against a complete estimate retaining
the actual transport current, the auxiliary derivative and boundary,
or a coefficient-dependent correction. Nor is this a classical
counterexample to the repository's Hölder target. The next proof must
use one of those additional structures rather than asserting that
the unrestricted collision part becomes favorable merely by taking
q close to one.
