# Quantitative Brownian overlap for time-dependent monotone selectors

Date: 2026-11-05. Author: `/root`. Abbreviation: TMO.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This is a proper-class result. The selectors may depend measurably on
time but do not depend on the evolving physical position. It does not
prove the native NSE overlap gate or the unrestricted Holder target.

## 1. Relation to BMS and the new point

BMS, `native_overlap_brownian_autonomous_monotone_smoothing.md`, Git
blob `a46cc32bdc86c506a71cfe4744d9428e736b17a9`, proves equivalence to
Lebesgue measure for the integral of an autonomous strictly increasing
scalar function of Brownian motion. Its Sections 3--4 supplied the
Gaussian-coordinate decomposition used below. Its Section 7 uses
stable order at least one to exclude flat proximal intervals.

For overlap it suffices that Lebesgue measure is absolutely continuous
with respect to the endpoint law; the endpoint law may also have a
singular component. Below, flat intervals are permitted. A Gaussian
second-moment calculation also allows arbitrary deterministic time
dependence and supplies a uniform overlap estimate on a bounded target
interval. No stable-curvature criterion is needed for this proper class.

## 2. A random derivative measure with a uniform L2 bound

Fix `T>0` and `0<a<T`. Let B be standard scalar Brownian motion and put

    h_t=min(t/a,1),  Z=B_a,  R_t=B_t-h_t Z.                 (TMO1)

The Gaussian variable Z has variance a and is independent of the entire
residual path R. For `t>0` write `U_t=R_t/h_t`. Direct covariance
calculation gives, for `0<s<t`,

    Var(U_t-U_s)=a^2(1/s-1/t),                  t<=a,
                 a^2/s-a+(t-a),                s<a<t,
                 t-s,                          a<=s.

In all three cases,

    Var(U_t-U_s)>=t-s.                                  (TMO2)

The equality cases at a agree. For instance the first bound follows
from `a^2/(st)>=1`; in the middle case
`a^2/s-a=a(a-s)/s>=a-s`.

Let `g:[0,T] x R -> R` be Borel measurable, with `g(t,.)`
nondecreasing and right-continuous for almost every t. First suppose
`|g|<=G` everywhere. Let `mu_t=d_c g(t,c)` be its positive Stieltjes
measure, of mass at most `2G`. It is a measurable measure kernel:
its values on half-open intervals are Borel differences of g.
Fix deterministic x and c, and define

    A_R(z)=x+int_0^T g(t,c+R_t+h_t z)dt.                    (TMO3)

This is a finite nondecreasing function. Its Stieltjes derivative is
the finite positive random measure

    m_R(E)=int_0^T int 1_E((y-c-R_t)/h_t) mu_t(dy)dt.      (TMO4)

There is no extra factor `h_t` or `1/h_t` in this pushforward formula.
For example, Lebesgue `mu_t=dy` would push forward to `h_t dz`, as
required by the derivative of a linear g. Formula TMO4 follows first
on `(u,v]` by Tonelli and the Stieltjes increment formula.

With Fourier convention `mhat(xi)=int exp(i xi z)m(dz)`, independence
of the deterministic kernels `mu_s,mu_t` from R and Gaussianity imply

    E |mhat_R(xi)|^2
       <=4G^2 int_0^T int_0^T
                   exp[-xi^2 |t-s|/2] dsdt.              (TMO5)

To justify the bound, expand the square of TMO4. The deterministic
phase is `xi[(y-c)/h_t-(y'-c)/h_s]`, of modulus one. The remaining
Gaussian characteristic function is
`exp[-xi^2 Var(U_t-U_s)/2]`, and TMO2 applies. All finite-frequency
interchanges are justified by the bound `m_R(R)<=2GT`.

Integrating TMO5 over xi and using

    int_0^T int_0^T |t-s|^(-1/2) dsdt=(8/3)T^(3/2)

gives, by Tonelli and Plancherel for finite measures,

    m_R=D_R(z)dz almost surely,
    D_R>=0,   E ||D_R||_2^2<=C_* G^2 T^(3/2),             (TMO6)

where one may take `C_*=16`. A finite measure whose Fourier
transform is square integrable has the indicated L2 density; this
follows also by Gaussian convolution and weak L2 compactness.
Consequently A_R is locally absolutely continuous and `A_R'=D_R`
almost everywhere. This is pathwise absolute continuity obtained
from a second moment, rather than absolute continuity of the expected
derivative measure alone.

The same local assertion holds when g is uniformly bounded only on
compact center intervals: clamp its center argument to `[-N,N]`,
apply TMO6, and localize to `sup|R|<=M` and `|z|<=L`. For
`N>|c|+M+L`, the original and clamped functions agree on that z interval.
Countably many integer M,L establish local absolute continuity.

## 3. Qualitative domination, including flat intervals

Suppose g is uniformly bounded on every compact center interval and
for almost every t in `(0,T)` satisfies

    g(t,z)->+infinity as z->+infinity,
    g(t,z)->-infinity as z->-infinity.                    (TMO7)

For almost every R, TMO3 is locally absolutely continuous, continuous,
and nondecreasing. Since `h_t>0` for every `t>0`, monotone convergence
after subtracting the integrable value at z=0 shows

    A_R(z)->+infinity / -infinity at the two ends.

It therefore maps R onto R, even though it need not be injective.
If a Borel set E has positive Lebesgue measure, its inverse image
under A_R has positive measure. Otherwise the local absolute
continuity of A_R, on a countable collection of bounded intervals,
would imply `|A_R(A_R^(-1)(E))|=|E|=0`.

The independent Gaussian Z has a strictly positive density everywhere.
Thus every positive-Lebesgue-measure E has positive conditional
probability under `A_R(Z)`, and hence positive unconditional
probability. Equivalently,

    Lebesgue measure << Law(x+int_0^T g(t,c+B_t)dt).       (TMO8)

The law's absolutely continuous density is therefore positive almost
everywhere; the law may additionally have atoms or other singular
mass. Two such laws have a nonzero common absolutely continuous
component. This conclusion does not require strict increase.

## 4. A uniform bounded-target overlap estimate

The following explicit conditions suffice for a family of selectors.
Fix `X>=0`, `C_in>=0`, `J>0`, and `T>0`. Put

    V=2(X+J)/T,    M=8 sqrt(T).

Suppose there is `C_0>0` such that, for almost every t,

    g(t,c)>=V for c>=C_0,
    g(t,c)<=-V for c<=-C_0.                              (TMO9)

These inequalities need only hold on the center range used below.
Put

    Z_*=C_0+C_in+M,    R_*=C_in+M+Z_*.

Assume `|g(t,c)|<=G` on `|c|<=R_*`, where G is a common finite
bound. Enlarge G if needed so G>0. Choose

    a=min(T/4, T V/(4G)).                               (TMO10)

For any deterministic `|x|<=X`, `|c|<=C_in`, use this a in TMO1.
Clamp g outside `[-R_*,R_*]` and denote the corresponding map again
by A_R. On `sup|R|<=M`, it agrees with the original map for
`|z|<=Z_*`. Its endpoint bounds are

    A_R(Z_*)>=-X+(T-a)V-aG>=J,
    A_R(-Z_*)<= X-(T-a)V+aG<=-J.                         (TMO11)

Indeed the tail `[a,T]` has `h=1` and the appropriate center lies
beyond `+/-C_0`; the prefix contribution has absolute value at most
aG. TMO10 gives `(T-a)V-aG>=TV/2=X+J`.

Since `sup|R|<=2 sup|B|`, Doob's inequality gives

    P(sup|R|>M)<=16T/M^2=1/4.

Let

    L_2=8 C_* G^2 T^(3/2),
    E_g={sup|R|<=M, ||D_R||_2^2<=L_2}.

TMO6 and Markov's inequality imply `P(E_g)>=5/8`, in particular
`P(E_g)>=p_good:=1/2`. The derivative D_R and this event may depend
on the selector; their bounds do not.

Set

    K_*=4 L_2/J,
    m_*=min_(|z|<=Z_*) (2 pi a)^(-1/2)exp[-z^2/(2a)]>0.

For every R in E_g, the part of the image of `[-Z_*,Z_*]` where
`D_R>K_*` has Lebesgue measure at most

    int_(D_R>K_*) D_R dz<=||D_R||_2^2/K_*<=J/4.           (TMO12)

Images of the null set of nondifferentiability and of the set where
`D_R=0` have zero measure; use local absolute continuity and the
one-dimensional area formula. By the same formula, the pushforward
of the Gaussian mass on `[-Z_*,Z_*]` has density at least
`m_*/K_*` at almost every point of `[-J,J]` outside a bad set
`B_g(R)` of measure at most `J/4`. Plateaus may add atoms and do not
weaken this lower bound. One may take measurable versions of the
density and the bad set, or formulate this statement through the
area formula for the good pushforward submeasure.

For two selectors g_0,g_1 with the SAME displayed constants, let p_i
be the densities of the absolutely continuous parts of their actual
endpoint laws. The preceding conditional lower bounds imply

    p_i(y)>=(m_*/K_*)[p_good-b_i(y)] for a.e. y in [-J,J],
    b_i(y)=E[1_(E_gi)1_(y in B_gi(R))],
    int_(-J)^J b_i(y)dy<=J/4.

Negative right sides cause no difficulty. Using
`min(p_good-b_0,p_good-b_1)>=p_good-b_0-b_1` and integrating gives

    int_R min(p_0(y),p_1(y))dy
        >=(m_*/K_*)[2J p_good-J/2]
        =m_* J/(2K_*)>0.                                (TMO13)

This overlap bound depends only on the displayed family data, not on any modulus
of continuity or strict increase of g.

## 5. Uniform L1 receiver seeds supply these family data

Let `psi_t:R->[0,infinity]` be jointly Borel, lower semicontinuous in
velocity, and suppose

    int_(-R)^R psi_t(v)dv<=K

for almost every t, with `R>=max(1,2V+1)` and fixed `b>0`. Let g(t,c)
be a right-continuous monotone selection of minimizers of

    psi_t(v)+b(v-c)^2.                                   (TMO14)

The minimum exists because the objective is lower semicontinuous,
coercive, and finite somewhere. The usual two minimizing comparisons
prove monotonicity of its graph in c. A measurable extreme selection
may be used; different selections differ only at countably many
centers for each t, which Brownian center marginals do not charge in
ordinary time occupation.

There is a competitor `w_0 in [-1,1]` with `psi_t(w_0)<=K` (with an
arbitrarily small enlargement of K if an endpoint value is needed).
Minimality and nonnegativity give

    |g(t,c)|<=2|c|+1+sqrt(K/b).                           (TMO15)

There are also competitors
`w_+ in [2V,2V+1]` and `w_- in [-2V-1,-2V]` of height at most K.
Choose, for example,

    C_0=2V+2+(K+1)/(b V).                                (TMO16)

For `c>=C_0` and a hypothetical minimizer `v<=V`, its cost is at
least `b(c-V)^2`, whereas the competitor w_+ costs at most
`K+b(c-2V)^2`. Their difference is
`b(2cV-3V^2)-K>0`, a contradiction. The negative side is identical.
Thus TMO9 holds, and TMO15 supplies the finite bound G on the exact
range R_* before a is chosen. TMO13 applies.

This section requires a uniform L1 receiver seed at almost every
time for the spatially independent profiles. CML supplies a seed at
selected actual good fibers, not this entire time-dependent premise
for arbitrary evolving native profiles. No such substitution is made.

## 6. The remaining native interface

NSE has `X'=g(t,X,C)`. Even though `g(t,x,.)` is monotone for every
fixed (t,x), conditioning on a Gaussian center coordinate makes the
physical path X depend on that coordinate. Its Stieltjes kernels are
then neither the deterministic `mu_t` of TMO5 nor fixed independently
of the residual path. The Gaussian factor in TMO5 cannot be removed
from their expectation. This is the precise missing hypothesis.

An adapted random selector cannot be admitted by the same argument.
For illustration, replacing a deterministic threshold by `R_t`
can make `g_t(R_t+h_t z)=sign(z)` for every t>0, giving an atomic
conditional endpoint. This illustration is not an NSE realization
or a source-compatible profile construction.

TMO therefore proves a quantitative time-dependent proper-class
overlap statement for every stable order, and isolates the physical
position feedback that a full native argument still has to control.
