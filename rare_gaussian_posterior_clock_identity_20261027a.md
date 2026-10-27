# An exact full-clock identity for a rare Gaussian posterior

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. All statements here are frozen-prior Gaussian-clock statements.
No controlled-source kinetic solution or actual occupation counterexample
is constructed.

Read inputs: PIP (`positive_current_insertion_power_obstruction_20261027a.md`),
FNP (`finite_prior_nonadditive_clock_profile_20261027a.md`), APB, and
CFS/FSH. The scalar identities below are new and proved directly. They
retain the WHOLE positive current-size/copied-horizon quadrant.

## RGI1. Definitions and the full logarithmic-signal integrals

Fix 0<sigma<2 and put a=sigma/2 in (0,1). Let L_sigma be the symmetric
stable generator on the real line with Fourier symbol -|xi|^sigma,
and Gamma_sigma f=L_sigma(f^2)-2f L_sigma f. Other fixed positive
normalizations only change the positive constants below.

For 0<p<=1/2 let L=log((1-p)/p), and write R(x)=(1+exp(-x))^(-1).
For a signal distance d>0 set

\[
 r_{p,d}(s)=R(ds-L-d^2/2),\qquad
 w_{p,d}(s)=(1-p)\varphi(s)+p\varphi(s-d),                  \tag{RGI1.1}
\]

where varphi is the standard normal density. This is exactly the rare
state posterior for the Gaussian mixture with locations 0,d and weights
1-p,p. In particular w r=p varphi(s-d).

Define

\[
 A(p,d)=\int\varphi(s)L_\sigma r_{p,d}(s)\,ds,
 \qquad
 D(p,d)=\int w_{p,d}(s)\Gamma_\sigma r_{p,d}(s)\,ds,         \tag{RGI1.2}
\]

and integrate every positive signal scale:

\[
 \mathcal A(p)=\int_0^\infty A(p,d){dd\over d},\qquad
 \mathcal D(p)=\int_0^\infty D(p,d){dd\over d}.              \tag{RGI1.3}
\]

The notation dd/d means the measure d^{-1} times the differential of d.
Both integrals are finite. They have the exact representations below.

Let U have the Beta(a,1-a) distribution on (0,1), and, conditional on U,
let Y have the exponential distribution of rate U. Thus

\[
 \mathbb P(Y>y)=\frac1{\Gamma(a)\Gamma(1-a)}
       \int_0^1 e^{-uy}u^{a-1}(1-u)^{-a}\,du,
                      \qquad y\ge0.                        \tag{RGI1.4}
\]

Put C_a=2^{a-1}Gamma(a), x=-L, r_+=R(x+Y), r_-=R(x-Y).
Then

\[
 \boxed{\quad\mathcal A(p)=C_a\mathbb E[r_+-p].\quad}       \tag{RGI1.5}
\]

The complete additive posterior energy is

\[
 \boxed{\quad
 \mathcal D(p)=C_a\mathbb E\left[
       (1-p)(r_+^2-p^2)
          +p\{(1-r_-)^2-(1-p)^2\}\right].
 \quad}                                                     \tag{RGI1.6}
\]

Consequently

\[
             0\le\mathcal D(p)\le2\mathcal A(p),
                                      \qquad 0<p\le1/2,    \tag{RGI1.7}
\]

and, uniformly for L>=1,

\[
          c_a L^{-a}\le\mathcal A(p)\le C'_a L^{-a}.       \tag{RGI1.8}
\]

In particular the small rare-state probability is converted into an
inverse power of its LOGARITHM after the full clock integration.

## RGI2. The fractional Brownian-potential identity

For f=R or R^2, and in fact for bounded smooth sigmoid functions with
rapidly decreasing derivatives, define

\[
 \mathcal H_-f(x)=\frac12\int_0^\infty
       \tau^{a-1}\mathbb E[L_\sigma f(x+B_\tau-\tau/2)]d\tau,
\]
\[
 \mathcal H_+f(x)=\frac12\int_0^\infty
       \tau^{a-1}\mathbb E[L_\sigma f(x+B_\tau+\tau/2)]d\tau,
                                                               \tag{RGI2.1}
\]

where B is standard Brownian motion. Then

\[
 \mathcal H_-f(x)=C_a\mathbb E[f(x+Y)-f(x)],\qquad
 \mathcal H_+f(x)=C_a\mathbb E[f(x-Y)-f(x)].                 \tag{RGI2.2}
\]

### Fourier proof, with the bounded-tail limit justified

First take a smooth compactly supported f. On exp(i xi x), the symbol
of (1/2)(partial_x^2-partial_x) is -(xi^2+i xi)/2. Integrating the
Brownian semigroup in (RGI2.1) gives the multiplier

\[
 -2^{a-1}\Gamma(a)
           \frac{|\xi|^{2a}}{(\xi^2+i\xi)^a}
       =-C_a\left(\frac{\xi}{\xi+i}\right)^a.              \tag{RGI2.3}
\]

Use the principal power; the two expressions agree for positive and
negative xi. The Fourier/Tonelli calculation is justified even before
using the imaginary drift: the absolute tau integral cancels the factor
|xi|^(2a), leaving a constant times the integrable Fourier transform of f.

Let Qf(x)=integral_0^infinity exp(-y)f(x+y)dy. Its multiplier is
(1-i xi)^(-1), so I-Q has multiplier xi/(xi+i). The binomial expansion
for 0<a<1 gives

\[
 -(I-Q)^a=\sum_{n\ge1}w_n(Q^n-I),\qquad
 w_n=(-1)^{n+1}{a\choose n}>0,\quad\sum_{n\ge1}w_n=1.       \tag{RGI2.4}
\]

Thus (RGI2.3) is C_a times the generator of a compound-Poisson jump
whose size is the sum of n independent rate-one exponentials with
probability w_n. Its Laplace transform is

\[
                  \mathbb E e^{-sY}=1-\left({s\over1+s}\right)^a.
                                                               \tag{RGI2.5}
\]

This is also the transform of the Beta-rate mixture in (RGI1.4).
Indeed direct substitution u=z/(1+z) in the Beta integral gives

\[
 \mathbb E\frac1{s+U}=s^{a-1}(1+s)^{-a},\qquad
 \mathbb E\frac U{s+U}=1-\left({s\over1+s}\right)^a.
\]

This proves the first identity for compact f, and reflection proves
the second.

For f=R or R^2, multiply by smooth cutoffs equal to one on [-M,M]
and zero off [-2M,2M], obtaining f_M. Uniformly in M>=1,

\[
 |f_M|\le C,\qquad
 |D^k f_M(y)|\le C_k(1+|y|)^{-k}\quad(k=1,2),\qquad
 |L_\sigma f_M(y)|\le C(1+|y|)^{-\sigma}.                 \tag{RGI2.6}
\]

The last bound follows by splitting increments at (1+|y|)/2:
use the second derivative on the smaller increments and boundedness
on the remaining stable tail. It is uniform at the distant cutoff.
The same estimates hold for the uncut f. For each fixed x and large
tau, Gaussian concentration around x plus or minus tau/2 gives

\[
 \mathbb E(1+|x+B_\tau\pm\tau/2|)^{-\sigma}
                     \le C_x(1+\tau)^{-\sigma}+C_x e^{-c\tau}.
\]

Multiplying by tau^(a-1) is integrable at infinity because sigma=2a.
The bounded C^2 estimate handles tau near zero. Hence dominated
convergence proves (RGI2.2) for R,R^2. The right-hand expectations
converge directly by bounded convergence. No unspecified constant of
integration at spatial infinity has been introduced.

## RGI3. Derive the exact posterior formulas

Set tau=d^2. Under the common state, the logit
ds-L-d^2/2 has law x+B_tau-tau/2; under the rare state it has law
x+B_tau+tau/2. Stable scaling supplies the factor d^sigma. Therefore

\[
                      \mathcal A(p)=\mathcal H_-R(x),       \tag{RGI3.1}
\]

which proves (RGI1.5). This calculation can also be justified by the
absolutely integrable bounds used in RGI2. For completeness A(p,d)>=0:
variance broadening of a centered Gaussian increases the expectation
of the sigmoid R(d(s-c)) whenever c=L/d+d/2>0. Pair the positive and
negative parts of its second derivative at c; the centered Gaussian
density is larger at c-y than at c+y for y>0. Stable Gaussian
subordination then gives the stated sign.

Using Gamma=L(r^2)-2rLr and the exact Bayes identity wr=p varphi(s-d),

\[
 \mathcal D(p)=(1-p)\mathcal H_-R^2(x)
                  +p\mathcal H_+R^2(x)-2p\mathcal H_+R(x). \tag{RGI3.2}
\]

Substitute (RGI2.2) and rearrange constants to obtain (RGI1.6).
This identity in particular proves finiteness of the nonnegative
energy integral. Every separately integrated semigroup term in
(RGI3.2) is absolutely integrable by RGI2.6.

For x<=0 and y>=0, the logistic function satisfies

\[
        R(x+y)-R(x)\ge R(x)-R(x-y)\ge0.                   \tag{RGI3.3}
\]

For example, writing z=exp(x)<=1, the first difference minus the
second is

\[
 {2z(1-z)(\cosh y-1)
     \over(1+z)(1+2z\cosh y+z^2)}\ge0.
\]

Each square increment in (RGI1.6) is bounded by twice its unsquared
increment. Equation (RGI3.3) then proves Dcal<=2 Acal.

Finally (RGI1.4), split at u=1/2, shows
c_a(1+y)^(-a)<=P(Y>y)<=C_a(1+y)^(-a). For L>=1, the event Y>=2L
gives R(-L+Y)-p bounded below by a fixed positive constant. Conversely
R(-L+Y)<=1_{Y>=L/2}+exp(-L/2). This proves (RGI1.8).

## RGI4. Exact conversion back to the copied kinetic clock

For the exact constants in this section, normalize the PHYSICAL
current-size clock by

\[
       \nu(dq)={2^a a\over\Gamma(1-a)}q^{-1-a}dq.
\]

Because B_q has variance q, this is precisely the normalization
integral nu(dq)(Gaussian_q-I)=L_sigma with symbol -|xi|^sigma.
The copied subordinator below may have any fixed positive normalization.
If a different fixed physical current-clock normalization is retained,
multiply G_a in (RGI4.2) by its ratio to the displayed coefficient;
all exact subsequent identities then hold with that G_a.

Take the scalar copied covariance

\[
 C_h=\begin{pmatrix}M_{2,h}&-M_{1,h}\\-M_{1,h}&M_{0,h}\end{pmatrix},
 \qquad M_{j,h}=\int_0^h s^j\,dS_s,
 \qquad\Sigma=2b C_h,
\]

with stable subordinator index a and b in a fixed positive compact
interval. Consider spatial locations (0,0),(z,0), z>0. Their standard
sufficient-statistic distance and the effect of a unit vertical jump are

\[
 d_h=z\sqrt{{M_{0,h}\over2b\det C_h}},\qquad
 \ell_h={M_{1,h}\over\sqrt{2bM_{0,h}\det C_h}}.             \tag{RGI4.1}
\]

The marginal stable scaling gives
d_h=z h^(-gamma)d_1 and ell_h=h^(-1/sigma)ell_1, where
gamma=1+1/sigma and d_1 here includes only the covariance factor.
After integrating the original scalar Gaussian current-size clock,
a multiplier c on its Gaussian mark contributes c^sigma ell_h^sigma
times L_sigma in this sufficient statistic. Thus dh ell_h^sigma
=ell_1^sigma dh/h, and substituting d_h turns the full horizon integral
into gamma^(-1) integral dd/d.

The resulting geometric multiplier, after averaging the copy and b,
is

\[
 G_a={1\over\gamma}\int {db\over b}
                      \mathbb E\ell_{1,b}^{\sigma}\in(0,\infty).
                                                               \tag{RGI4.2}
\]

Finiteness follows from ell_1^2<=C_b lambda_min(C_1)^(-1), whose negative
moments follow from two separated stable-clock intervals as in APB.
Positivity holds because M_1>0 and C_1 is positive definite almost surely.
Only the ONE-h marginal scaling is used, not a simultaneous rescaling
of the whole clock path. The initial spatial gap z cancels exactly.

## RGI5. A positive FULL signed latent current at a rare level

Let a hidden sign H=+/-1 be fair and independent of a rare bit B with
P(B=1)=p. The two phase locations are (0,0) when B=0 and (z,0) when B=1.
The color is

\[
                        F=a_0+\epsilon H+\delta B,         \tag{RGI5.1}
\]

with parameters keeping it in [0,1]. At the common location use the
constant scalar map c_+ times the Gaussian mark if H=+1 and c_- times
it if H=-1, where 0<c_-<c_+. At the rare location use c_0 for BOTH signs,
chosen by

\[
                   c_0^\sigma={c_+^\sigma+c_-^\sigma\over2}.
                                                               \tag{RGI5.2}
\]

The PRE-posterior color is a_0+delta r. Expand the exact passive first
variation, integrate EVERY q and h, and use (RGI4.2). The result is

\[
 \boxed{\quad
 J_p=G_a\left[(1-p)\epsilon\delta
       (c_+^\sigma-c_-^\sigma)\mathcal A(p)
                   -\delta^2c_0^\sigma\mathcal D(p)\right].
 \quad}                                                     \tag{RGI5.3}
\]

To check the cancellation, the two common branches contribute
(1-p)[epsilon delta(c_+^sigma-c_-^sigma) A
-delta^2(c_+^sigma+c_-^sigma) B/2], where B is the common-state
stable derivative of r^2. The rare branches contribute the remaining
part of the additive posterior-energy identity. Choice (RGI5.2)
cancels the extra B coefficient EXACTLY. The full negative square
and the additive baseline are retained in Dcal.

If p<=1/2 and

\[
 0<\delta\le{\epsilon(c_+^\sigma-c_-^\sigma)\over8c_0^\sigma},
                                                               \tag{RGI5.4}
\]

then RGI1.7 gives J_p>=c epsilon delta(c_+^sigma-c_-^sigma) Acal(p).
For L>=1 this is at least a positive structural constant times L^(-a).
Every fixed-p full integral is absolutely convergent by FNP, which
explicitly permits this finite latent experiment. No positive or
negative q/h region was discarded to obtain (RGI5.3).

The two signs at a coincident location intentionally make this an
AUXILIARY latent calculation. A genuine kernel must be single-valued
at each physical state. A separated spatial-digit hierarchy can realize
the latent limits with distinct states and canonical tail maps, using
the same FNP scale-gap domination as CFS. That continuation is a
separate finite-hierarchy construction, not an actual kinetic trajectory.
