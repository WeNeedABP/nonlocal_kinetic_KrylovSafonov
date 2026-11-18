# Compact velocity observations remove the transverse Fourier-slice obstruction

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **AVM31**, version 1.
Status: new all-dimensional extension of VMR31; independent audit
requested. This is a proper coefficient-family result, not a resolution
of the unrestricted target.

VMR31 v1, blob `2bf7abb926820e40dbe04412ee5fe4e3ce945a88`, proves a
scalar smooth velocity-moment response estimate and its actual one-shell
consequences. Its direct operator proof is independently audited in
`../audits/communication_audit_velocity_moment_shell_operator.md`,
blob `784d6e62d7a968627c433a5882af18207c1db956`.
The transverse Fourier variables can in fact be integrated using the
smooth velocity test. This gives the same gain in every fixed dimension.
The result does not use a trace of a general higher-dimensional `L^2`
Fourier function on a line.

## 1. All-dimensional operator statement

Let `d>=1`, `0<sigma<2`, and let `P_s^*` be the additive kinetic
forward semigroup with isotropic velocity symbol `a|eta|^sigma`,
`a>0`. For `psi in C_c^infinity(R^d)` and the full velocity centered
difference `D_w`, define

\[
\mathcal R_{w,\psi}^HF(t,x)
 =\int_0^H\!\int_{\mathbb R^d}\psi(v)
                  P_s^*D_wF(t-s,x,v)\,dv\,ds.
\tag{AVM1}
\]

For `M>=2`, `M^(-1)<|w|<2M^(-1)`, and sources extended by zero in
physical time,

\[
\|\mathcal R_{w,\psi}^HF\|_{L^1_{t,x}}
 \le C\|\psi\|_\infty |w|^\sigma\|F\|_{L^1_{t,x,v}},
\tag{AVM2}
\]
\[
\|\mathcal R_{w,\psi}^HF\|_{L^2_{t,x}}
 \le C_{H,\psi,d}M^{-\sigma}e_\sigma(M)
                           \|F\|_{L^2_{t,x,v}},
\quad e_\sigma(M)=M^{-\min(1/2,2-\sigma)}.
\tag{AVM3}
\]

All norms of the source on the right are ordinary unweighted norms.
The constants are uniform over the direction of the physical mark
and the spatial Fourier direction. Schwartz velocity tests work as well.

## 2. The L1 proof keeps the whole joint noise in every dimension

Subordinate a `d`-dimensional Brownian velocity by a single positive
`sigma/2`-stable clock. Conditional on the clock, its integrated
position and final velocity are Gaussian with covariance

\[
\int_0^1
 \begin{pmatrix}(1-u)^2I_d&(1-u)I_d\\
                 (1-u)I_d&I_d\end{pmatrix}dS_u.
\tag{AVM4}
\]

The masses of the clock on `[0,1/4]` and `[3/4,1]` bound the smallest
eigenvalue below by a fixed multiple of their minimum, exactly as in
VMR. This follows componentwise from the two separated direction
intervals; equivalently minimize the sum of their two quadratic
minima over the unit sphere in `R^(2d)`. All negative moments of
either positive stable clock mass are finite by its Laplace transform.
Gaussian directional second-derivative bounds followed by mixture
therefore give a finite `L^1` norm for every second derivative of
the full joint kernel at time one.

Kinetic scaling transforms the source mark `(sw,w)` into
`s^(-1/sigma)(w,w)`. Hence

\[
\|D_{(sw,w)}p_s\|_1
 \le C\min(1,|w|^2s^{-2/\sigma}).
\]

The exact free commutation `P_s^*D_w=D_(sw,w)P_s^*`, projection
against bounded `psi`, and integration in `s` prove AVM2. The integral
is `C|w|^sigma` because `sigma<2`.

## 3. Integrate the transverse slices instead of evaluating one

With time/space frequencies `(omega,xi)` and velocity frequency `eta`,
the exact formula is

\[
\begin{aligned}
\widehat{\mathcal R F}(\omega,\xi)
 =\int_{\mathbb R^d}\widehat\psi(-\eta)\int_0^H
 &[\cos(w\cdot(\eta+s\xi))-1]e^{-i\omega s}\\
 &\times e^{-a\int_0^s|\eta+r\xi|^\sigma dr}
       \widehat F(\omega,\xi,\eta+s\xi)\,ds\,d\eta.
\end{aligned}
\tag{AVM5}
\]

For `N=|xi|>=1`, write `e=xi/N`, decompose `eta=b e+zeta` with
`zeta in e^perp`, and put `u=b+sN`. Since the full Euclidean norm
dominates the parallel component,

\[
\int_0^s|\eta+r\xi|^\sigma dr
 \ge N^{-1}\int_b^u|v|^\sigma dv
 \ge c_\sigma N^{-1}|u-b|^{1+\sigma}.
\tag{AVM6}
\]

The mark multiplier obeys

\[
|1-\cos(w\cdot(u e+\zeta))|
 \le C\min((|u-b|/M)^2,1)+C|\eta|^2M^{-2}.
\tag{AVM7}
\]

The one-dimensional `u` kernel in AVM5, including `ds=du/N`, thus
has `L^2(du)` norm at most

\[
C M^{-\sigma}e_\sigma(M)(1+b^2+|\zeta|^2).
\tag{AVM8}
\]

For completeness, set `h=N^(1/(1+sigma))`. Its sharper bound is
`C N^(-1)h^(1/2)[min((h/M)^2,1)+|eta|^2M^(-2)]`.
The first term after multiplication by `M^sigma` is maximized at
`h=M` when `sigma<=3/2` and at `h=1` when `sigma>=3/2`.
The second is bounded by `C|eta|^2 M^(sigma-2)`. Both are AVM8.

Cauchy--Schwarz in `u` now bounds the inner source by

\[
F_e(\zeta)=
 \left(\int_{\mathbb R}
       |\widehat F(\omega,\xi,u e+\zeta)|^2du\right)^{1/2}.
\]

Integrating the remaining parallel starting frequency costs

\[
A_e(\zeta)=\int_{\mathbb R}
 (1+b^2+|\zeta|^2)|\widehat\psi(-b e-\zeta)|\,db.
\tag{AVM9}
\]

This is an `L^2(e^perp)` function, uniformly over unit vectors `e`.
Indeed the radial Schwartz estimate for `psihat` makes
`A_e(zeta)<=C_L(1+|zeta|)^(3-L)` for arbitrarily large fixed `L`.
Use Cauchy--Schwarz in `zeta` to conclude

\[
|\widehat{\mathcal RF}(\omega,\xi)|
 \le C_\psi M^{-\sigma}e_\sigma(M)
              \|\widehat F(\omega,\xi,\cdot)\|_{L^2_\eta}.
\tag{AVM10}
\]

Every transverse slice has been integrated, not evaluated on a set
of zero `d`-dimensional Fourier measure. For `d=1` the perpendicular
space is zero-dimensional and this reduces to VMR's calculation.

For `|xi|<=1`, use directly
`|1-cos(w dot (eta+s xi))|<=C|w|^2(|eta|+H)^2`.
At each `s`, full `d`-dimensional Cauchy--Schwarz against `psihat`
and translation of `eta+s xi` give the bound `C_(H,psi)|w|^2`.
Since `M^(sigma-2)<=e_sigma(M)`, this is the missing low spatial
frequency estimate. Plancherel in `(t,x)` proves AVM3. Smooth source
approximation and AVM2 identify both operator extensions on their
common domain.

## 4. Exact actual-law moment and matrix covariance consequences

EAD's actual entropy theorem is dimension independent in its stated
scope. For the actual laws with a Borel increment-even `B_M` and

\[
q_M=a_0+B_M(t,z,w)1_{\{M^{-1}<|w|<2M^{-1}\}},
\qquad \lambda\le q_M\le\Lambda,\quad |B_M|\le B_* ,
\tag{AVM11}
\]

and a common initial law with a finite positive phase moment, its
constant factor plus one shell yields `E(f_M)<=C_H`. These are the
genuine finite-proposal laws. The exact measure Duhamel identity uses
the source `D_w(B_M f_M)`; it does not change the source law. Splitting
that density at `L=e_sigma(M)^(-1)` in AVM2--3 gives

\[
\|\Pi_\psi f_M-\Pi_\psi f_*\|_{L^1(K)}
 \le C_{H,K,\psi,d}\left[\sqrt{e_\sigma(M)}+\frac1{\log M}\right]
 \longrightarrow0,
\tag{AVM12}
\]

where `f_*` is the additive occupation from the same entrance.
The annular rate is `C_d M^sigma` and
`integral_annulus |w|^sigma nu(dw)=C_d`, so no new radial exponent
appears with dimension. The whole-block bounds BTR4--8 extend with
the same proof and constants depending additionally on `d` and `psi`.

Let `chi>=0` be smooth, supported in `|v|<=B`, and positive on an
open ball. Define the actual compactly weighted moments

\[
A=\Pi_\chi f,\qquad b=\Pi_{v\chi}f,\qquad
C=\Pi_{vv^T\chi}f,\qquad m=b/A,\qquad \Sigma=C/A-mm^T.
\tag{AVM13}
\]

For stars denoting the additive counterparts, the same pointwise
algebra now in Euclidean vector norm and matrix operator norm gives

\[
A|m-m_*|\le|b-b_*|+B|A-A_*|,
\]
\[
A\|\Sigma-\Sigma_*\|_{\rm op}
 \le\|C-C_*\|_{\rm op}+2B|b-b_*|+3B^2|A-A_*|.
\tag{AVM14}
\]

Apply AVM12 to the finite list `chi`, `v_i chi`, `v_i v_j chi`.
The additive conditional covariance is positive definite at every
positive time: its smooth positive velocity density, weighted by
`chi`, is positive on an open ball and cannot lie in an affine plane.
Continuity gives a positive lower eigenvalue `s_K` on each compact
interior spacetime rectangle `K`. Thus

\[
\boxed{\quad
\int_K A_M\,1_{\{\lambda_{\min}(\Sigma_M)\le s_K/2\}}
 \le C_K\left[\sqrt{e_\sigma(M)}+\frac1{\log M}\right]
 \longrightarrow0.
\quad}
\tag{AVM15}
\]

The weighted occupation is the original predictable gate `chi(V_-)dt`.
It is not assigned a new physical generator. No regularity or even
convergence of the associated eigenplane fields is assumed.

## 5. Removing the compact velocity test for spatial occupation

Choose a smooth cutoff `chi_R(v)=chi(v/R)`, equal to one on `|v|<=R`
and zero beyond `2R`, with `R>=1`. The proof above gives a sufficient
growth bound `C_(H,chi_R,d)<=C_H R^(d/2)` for AVM3. In AVM9 the high
frequency constant actually grows at most `R^((d-1)/2)`; the low
frequency full `L^2` norm supplies the stated larger bound. The AVM2
constant is uniform in `R`.

The original stable upper bound and common entrance moment give a
uniform finite velocity moment of some `0<beta<min(1,sigma)` over
the fixed strip. Therefore both actual and additive discarded velocity
tails cost at most `C_H R^(-beta)`. The previous entropy split yields

\[
\left\|\int(f_M-f_*)\,dv\right\|_{L^1(K)}
 \le C_{H,K}\left[
 R^{d/2}\sqrt{e_\sigma(M)}+\frac1{\log M}+R^{-\beta}\right].
\tag{AVM16}
\]

For example `R=e_sigma(M)^(-1/(4d))` gives powers
`e_sigma(M)^(3/8)` and `e_sigma(M)^(beta/(4d))`, both tending to zero.
Thus the same arbitrary one shrinking shell has vanishing full
spatial-occupation response in every dimension, with physical time
retained. This is a direct actual-law conclusion, not a projection
trace inferred from a velocity Fourier slice.

The full class still permits unbounded information in infinitely many
resolved increment shells. BTR identifies the remaining actual
entropy-tail obligation. AVM does not remove that obligation.
