# Brownian overlap for time-dependent convex gradients in every dimension

Date: 2026-11-05. Author: `/root`. Abbreviation: BCO.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The result concerns selectors depending deterministically on time and
the Brownian center. It does not admit feedback through the evolving
physical position. The unrestricted mathematical target remains open.

## 1. Statement and a useful geometric hypothesis

Fix a dimension d, a time `T>0`, bounds `X,C_in>=0`, and `J>0`.
Let `F_t:R^d->R` be finite convex functions, jointly Borel in `(t,c)`,
and globally G-Lipschitz, uniformly in t. Write `g(t,c)=grad F_t(c)`
where the gradient exists, and choose any Borel subgradient elsewhere.
Brownian center marginals are absolutely continuous at positive times,
so this choice does not affect ordinary time integrals.

Put

    V=2(X+J)/T,   M=8 sqrt(d T),   Q=C_in+M.

Suppose one radius `Z_*>0` has the following outward property:

    p dot e>=V
    for every |e|=1, |q|<=Q, p in partial F_t(q+Z_* e),
    for almost every t.                                  (BCO1)

The exceptional time set is common to all e,q,p. Let B be standard
d-dimensional Brownian motion, with arbitrary deterministic
`|x|<=X`, `|c|<=C_in`, and set

    X_T=x+int_0^T g(t,c+B_t)dt.                            (BCO2)

For any TWO such fields with the same displayed data, their endpoint
laws have a common absolutely continuous component of mass at least
a strictly positive constant depending only on `d,T,X,C_in,J,G,Z_*`.
No strict convexity or pointwise derivative lower bound is assumed.

Section 6 verifies BCO1 and the needed local bounds from a uniform
L1 receiver bound for time-dependent quadratic-envelope profiles.
The global Lipschitz hypothesis can then be imposed by a convex
extension without changing the portion of either law used in the
overlap estimate.

## 2. Convex Hessian measures have a uniform codimension-one bound

If F is convex and G-Lipschitz, its distributional Hessian is a
positive-semidefinite matrix-valued Radon measure. Its trace
`mu=Delta F` obeys

    mu(B_r(y))<=C_d G r^(d-1),       y in R^d, r>0.        (BCO3)

Indeed test `div(grad F)` against a cutoff equal to one on B_r,
supported in B_(2r), and with gradient at most C/r. Its pairing is
bounded by `G int|grad cutoff|<=C_d G r^(d-1)`.
Every matrix entry is controlled in total variation by the trace.

Let P_u be the standard Brownian heat semigroup, with variance u.
The Gaussian bound and a dyadic annulus sum give

    ||P_u mu||_infinity<=C_d G u^(-1/2),       u>0.        (BCO4)

This bound depends on the codimension one of a bounded convex
gradient's Hessian measure, rather than the ambient dimension.
It remains true with `mu` replaced by `P_epsilon mu`, uniformly in
epsilon>0, since `P_u P_epsilon mu=P_(u+epsilon)mu`.

For `0<h<=1`, the convex function

    F_t^h(y)=F_t(c+h y)/h

has gradient `g(t,c+h y)`, still bounded by G. Consequently its
Hessian trace has the SAME bounds BCO3--4, uniformly in h.

## 3. The independent Gaussian coordinate and time inversion

Choose

    a=min(T/4, T V/(4G)),
    h_t=min(t/a,1),  Z=B_a,  R_t=B_t-h_t Z.                (BCO5)

Here G>0 follows from BCO1. The vector Z has law `N(0,a I)` and is
independent of the entire residual path R. For `t>0` put `U_t=R_t/h_t`.
On `(0,a]`, U has the law of a Brownian motion evaluated at the
DECREASING clock

    q(t)=a^2/t-a.                                        (BCO6)

This follows from
`Cov(U_s,U_t)=[a^2/max(s,t)-a]I=min(q(s),q(t))I`.
After a, U is an independent Brownian motion at time `t-a`.
No semimartingale assertion in the increasing physical-time direction
is needed for the prefix. In the chronological Brownian order
`a>t_1>...>t_p>0`, its successive clock gaps satisfy

    q(t_1)>=a-t_1,
    q(t_j)-q(t_(j-1))>=t_(j-1)-t_j.                      (BCO7)

Define the convex potential

    Psi_R(z)=x dot z+
       int_0^T [F_t(c+R_t+h_t z)-F_t(c+R_t)]/h_t dt.      (BCO8)

The integrand has absolute value at most `G|z|`, so the expression
is finite even near t=0. Its gradient, at almost every z, is

    A_R(z)=x+int_0^T g(t,c+R_t+h_t z)dt.                  (BCO9)

This identity follows by differentiation in distributions and
Fubini; each integrand has a bounded gradient. In particular,
conditional on R, the actual endpoint in BCO2 is `A_R(Z)`.
Changing A_R on a Lebesgue-null set does not change this law.

Let `mu_t` be the Hessian trace measure of `F_t^(h_t)`. The trace
measure `nu_R=Delta Psi_R` is

    nu_R(E)=int_0^T mu_t(E+U_t)dt.                        (BCO10)

The measures mu_t are deterministic measure kernels, satisfy BCO4
uniformly, and are independent of R. This last fact is essential.

## 4. Every finite Sobolev exponent, by ordered Brownian moments

For epsilon>0, set `v_(t,epsilon)=P_epsilon mu_t`. The smoothed trace is

    I_(R,epsilon)(z)=(P_epsilon nu_R)(z)
                    =int_0^T v_(t,epsilon)(z+U_t)dt.

For an integer p>=1, order the p physical times on the tail `[a,T]`.
The Brownian Markov property and BCO4, applied successively starting
with the last time, give

    E [int_a^T v_(t,epsilon)(z+U_t)dt]^p
      <=p!(C_d G)^p
        int_(a<t_1<...<t_p<T)
          (t_1-a)^(-1/2)
          product_(j=2)^p(t_j-t_(j-1))^(-1/2) dt_1...dt_p
      =p!(C_d G)^p Gamma(1/2)^p
           (T-a)^(p/2)/Gamma(p/2+1).                    (BCO11)

At each last-time conditioning step, the heat potential is bounded
uniformly in the incoming state. The functions v_t are allowed to
depend arbitrarily and deterministically on time.

On the prefix, order the times in DECREASING physical time and use
the increasing Brownian clock q of BCO6. Bound each of its heat-kernel
gaps from below by the physical gap in BCO7. The same simplex integral
gives BCO11 with `a^(p/2)` instead of `(T-a)^(p/2)`.
Combining both pieces with `(r+s)^p<=2^(p-1)(r^p+s^p)` yields

    E |I_(R,epsilon)(z)|^p
              <=C_(d,p) G^p T^(p/2),                    (BCO12)

uniformly in z, epsilon and the choice of a in `(0,T)`.

Integrating on any bounded ball and using weak Lp compactness, first
for an integer p>1, identifies nu_R as a density almost surely, with

    E int_(B_Z) [tr D A_R(z)]^p dz
           <=C_(d,p) G^p T^(p/2)|B_Z|.                  (BCO13)

For completeness the identification can be made in the product
space of residual paths and z: a weak subsequence of the nonnegative
smoothed densities is identified against bounded path-measurable
factors times smooth compact z tests by the distributional convergence
`P_epsilon nu_R -> nu_R`. Local expected trace mass is finite by the
same estimates (or BCO3), so these tests pass to the limit. The result
is a jointly measurable density of the random measure. Countably
many balls and integer exponents give the assertion simultaneously.

Since the Hessian is positive semidefinite and its entries are
dominated by the trace, `A_R in W^(1,p)_loc` almost surely for every
finite p. Taking p>d shows that Psi_R has a continuously differentiable
representative and A_R has a continuous representative. We use that
representative from now on. In particular it has the Lusin N property
and the area formula on bounded balls. One direct proof of N uses
Morrey's cube estimate and Holder's inequality on an open cover of
a null set; p>d makes the image-volume bound tend to zero.

The Gaussian smoothing in this section applies to the CENTER
coordinate of the deterministic map, not to the physical kinetic
law's velocity density. No phase-density assertion about arbitrary
stable laws is used.

## 5. Image coverage and a quantitative common component

Use `p=d+1`. The operator norm of the positive Hessian is at most
its trace. Thus, with a structural constant from BCO13,

    B_p=C_(d,p) G^p T^(p/2)|B_(Z_*)|,
    E N_R<=B_p,
    N_R=int_(B_(Z_*)) ||D A_R||_op^p dz.

Doob's inequality and `sup|R|<=2 sup|B|` give

    P(sup|R|>M)<=16dT/M^2=1/4.

Consequently

    E_F={sup|R|<=M, N_R<=L},  L=8B_p,
    P(E_F)>=5/8>=p_good:=1/2.                            (BCO14)

On this event and for every unit e, the outward derivative of Psi_R
at `Z_*e` is at least

    -X+(T-a)V-aG>=-X+TV/2=J.                            (BCO15)

Indeed the tail h=1 uses BCO1 with `q=c+R_t`; the prefix is bounded
below by `-aG`. Directional derivatives of the integral in BCO8 pass
under the time integral by the Lipschitz bound. Its continuously
differentiable representative has that same directional derivative.

For every `|y|<J`, minimize `Psi_R(z)-y dot z` on the closed ball
`B_(Z_*)`. No minimizer can lie on its boundary: by BCO15 its inward
directional derivative there is strictly negative. At an interior
minimizer `A_R(z)=y`. Therefore

    B_J subset A_R(B_(Z_*)) on E_F.                     (BCO16)

Let `v_J=|B_J|`, choose `K_*=8L/v_J`, and put

    m_*=(2 pi a)^(-d/2) exp[-Z_*^2/(2a)]>0.

The area formula bounds the image of the derivative-bad set by

    |A_R({z in B_(Z_*): ||D A_R||_op>K_*})|
       <=int_(||DA||>K_*) |det DA| dz
       <=K_*^(d-p) N_R<=L/K_*=v_J/8.                   (BCO17)

Images of the exceptional null set of differentiability and of the
set `det DA=0` have zero measure, by N and the area formula. Every
remaining target y in B_J has a good preimage in B_(Z_*), where
`0<det DA<=K_*^d`. The Gaussian density there is at least m_*.
The conditional pushforward thus has an absolutely continuous part
whose density is at least `m_*/K_*^d` off a bad image of volume at
most `v_J/8`. This follows directly from the area formula applied to
the good source submeasure; injectivity of A_R is unnecessary.

For two fields let p_i denote the densities of the absolutely
continuous parts of their endpoint laws. Averaging the preceding
conditional bounds and writing b_i(y) for the probability of the
corresponding bad image on E_F gives

    p_i(y)>=(m_*/K_*^d)[p_good-b_i(y)],
    int_(B_J)b_i(y)dy<=v_J/8.

Hence

    int min(p_0,p_1)dy
       >=(m_*/K_*^d)[p_good v_J-v_J/4]
       >=m_* v_J/(4K_*^d)>0.                            (BCO18)

All measurability statements can equivalently be made using the
good pushforward submeasure and its Radon--Nikodym derivative.
The two Gaussian decompositions and their good events need not be
coupled. They have the same quantitative constants.

## 6. Quadratic proximal maps: a uniform L1 seed is sufficient

Suppose `psi_t:R^d->[0,infinity]` is jointly Borel, lower
semicontinuous in v, and

    int_(B_R) psi_t(v)dv<=K

for almost every t. Fix `b>0`, and let g be a measurable selection
of minimizers of `psi_t(v)+b|v-c|^2`. Such minimizers exist and form
the subgradients, up to convex hull, of the finite convex function

    F_t(c)=sup_v {c dot v-|v|^2/2-psi_t(v)/(2b)}.          (BCO19)

Its subgradient is the convex hull of the active minimizers.
One can work directly with a given measurable native selection.
The value and extreme selections also have the usual measurable
normal-integrand construction; the compact velocity sublevels
remove any unbounded-section issue.

Use V and Q from Section 1. Set

    delta=min(1,V/4),  A=2V-delta,  D=V-delta>0,
    R>=max(1,2V+delta),
    K_0=(K+1)/|B_1|,  K_delta=(K+1)/|B_delta|.

At almost every t there is a competitor `w_0 in B_1` of height at
most K_0, and, for every e, a competitor `w_e in B_delta(2V e)` of
height at most K_delta. The added one merely avoids equality issues.

Choose

    Z_*=Q+2V+delta+2+
             [A^2+(Q+delta)^2+(K_delta+1)/b]/(2D).        (BCO20)

For `c=q+Z_*e`, `|q|<=Q`, a hypothetical minimizer with `v dot e<=V`
has cost at least `b(c dot e-V)^2`. Since `c dot e>2V+delta`, the
competitor w_e has cost at most

    K_delta+b(c dot e-A)^2+b(Q+delta)^2.

The difference is

    b[2D(c dot e)+V^2-A^2-(Q+delta)^2]-K_delta>0

by BCO20. This contradiction proves that every active minimizer,
and hence every subgradient of F_t there, has `p dot e>V`.
Thus BCO1 holds with a strict margin.

Minimality against w_0 also gives, for every active velocity,

    |v|<=2|c|+1+sqrt(K_0/b).                              (BCO21)

The same bound holds for all subgradients of F_t. On the ball of
radius `C_bar=Q+Z_*+2`, let `G=2C_bar+1+sqrt(K_0/b)`.
Replace F_t by its convex G-Lipschitz minorant

    F_t^ext(z)=inf_y {F_t(y)+G|z-y|}.                      (BCO22)

It is finite: the competitor w_0 supplies a supporting affine lower
bound of slope at most one, while G>1. It is convex and globally
G-Lipschitz. It agrees with F_t on B_(C_bar), because a subgradient
of F_t there has norm at most G and its supporting plane proves
the reverse inequality to `F_t^ext<=F_t`. Since this is agreement
on an open neighborhood of all points used in BCO1, their full
subdifferentials agree as well. Joint measurability follows by taking
the infimum over rational y of the finite continuous-in-y expression.

On `sup|R|<=M` and `|Z|<=Z_*`, all centers
`c+R_t+h_t Z` lie strictly inside B_(C_bar). The original and
extended selectors therefore give the same endpoint for the part
of Gaussian source mass used in Section 5. BCO18 is consequently
an overlap lower bound for the ORIGINAL proximal-selector laws,
not only for their extensions.

## 7. Exact scope for the research target

The uniform receiver bound in Section 6 is required at almost every
time for a spatially independent profile. The CML native result gives
a common receiving ball at selected actual good fibers; it does not
yet give this entire premise along evolving spatial profiles.

More fundamentally, the native law has `X'=g(t,X,C)`. After conditioning
on Z, its physical path X depends on Z and R. The Hessian trace kernel
in BCO10 is no longer a deterministic time kernel. The heat-potential
conditioning in BCO11 then cannot be used. Even a finite spatial
derivative or covariance identity must pay this dependence explicitly.

BCO isolates a genuine positive consequence of Brownian center
regularization: deterministic time-dependent proximal geometry has
uniform common endpoint mass in every dimension, including selectors
with flat regions and singular Hessian measures. The physical position
feedback and the full native source ledger remain the unresolved gate.
