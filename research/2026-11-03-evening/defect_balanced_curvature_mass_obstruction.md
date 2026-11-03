# Balanced reference-curvature mass can stay large with vanishing original energy

Date: 2026-11-03. Author: `/root/defect`.
Status: exact auxiliary construction, using the frozen AWO polynomial;
independent audit requested.

This tests a proposed upper bound for the paired signed PGC defect:
choose a deterministic additive reference using the sign of its
paired averaged curvature, and charge the smaller positive/negative
curvature mass. The construction below shows that this mass cannot
be paid from the original bracket alone, even after optimizing over
ALL common deterministic additive references. The actual paired
defect is zero. The normalized balanced two-anchor hypotheses are
not satisfied and are not refuted.

## BCMO1. Exact statement

Work in dimension one and fix `0<sigma<2`, a physical isotropic
stable coefficient `kappa>0`, `T=1`, and `0<beta<1`. Let
`U_N` be AWO's actual classical backward profile with terminal
`f_N=epsilon_N F_N`, `epsilon_N=N^(-1/2)`, for odd `N`.
In its construction choose `K_1` divisible by four and use
`r_*=kappa(1/4)^(1+sigma)/(1+sigma)` in the stable-filter bounds.
These choices preserve every AWO estimate.

Run two ACTUAL additive-`kappa` laws with `V_0=0` and initial
spatial densities, supported on the fixed real interval `[0,2pi]`,

\[
 p_1(x)={1+\beta\cos x\over2\pi},\qquad
 p_0(x)={1-\beta\cos x\over2\pi}.                    \tag{BCMO1}
\]

Both original profile martingales are bounded by `epsilon_N`, so

\[
 \sum_{i=0}^1 E_{P_i}[M^{(i)}]_1
 =\sum_i E_{P_i}\int_0^1\Gamma_\kappa U_N(t,Z_t)dt
                  \le2\varepsilon_N^2\longrightarrow0.\tag{BCMO2}
\]

Now choose ANY common deterministic time/mark-dependent even
additive reference multiplier `a(t,w)` in one fixed positive stable
interval. The entire reference is the same for both incoming laws;
it does not depend on the incoming position. Let its real-space
phase densities be `q_i^a(t,x,v)` and put `W^a=q_1^a-q_0^a`.
For each `t,w`, define

\[
 B^a(t,z,w)=\tfrac12W^a(t,z)\delta_w^2U_N(t,z),
\quad P^a(t,w)=\int(B^a)_+dz,
\quad N^a(t,w)=\int(B^a)_-dz.                         \tag{BCMO3}
\]

Then, for EVERY such reference and every `t>0,w!=0`,

\[
                  P^a(t,w)-N^a(t,w)=0.               \tag{BCMO4}
\]

Nevertheless there is a fixed `c>0`, depending only on the fixed
parameters and reference upper bound, such that

\[
 \boxed{\quad
 \inf_a\int_{3/4}^1\!\int
          \min\{P^a(t,w),N^a(t,w)\}\,\nu(dw)dt\ge c,
 \qquad \nu(dw)=|w|^{-1-\sigma}dw.
 \quad}                                             \tag{BCMO5}
\]

The original signed PGC defects for the terminal payoff `f_N` are
both zero, against every common deterministic additive reference.
Thus BCMO5 identifies a loss from discarding coefficient/curvature
cancellation, not a nonzero unavoidable signed defect.

## BCMO2. The exact low-frequency reference difference

Let `p_t^a(y,v)` be the density of the additive reference noise
`(Y_t,V_t)`, with initial phase zero. Lower stable ellipticity
supplies the ordinary smooth positive-age joint density. One direct
proof splits off a fixed isotropic stable baseline; its characteristic
function is bounded by
`exp(-c_t(|xi|^sigma+|eta|^sigma))`, and convolution with the
independent remaining additive component preserves a smooth density.
No original-law density is used.

Periodize only for evaluating periodic tests:

\[
 \overline W^a(t,x,v)=\sum_{m\in\mathbb Z}
                         W^a(t,x+2\pi m,v).
\]

The convolution with BCMO1 gives exactly

\[
 \overline W^a(t,x,v)
    ={\beta\over\pi}\operatorname{Re}
       \{e^{ix}\psi_t^a(v)\},
 \qquad \psi_t^a(v)=\int_{\mathbb R}e^{-iy}p_t^a(y,v)dy.
                                                               \tag{BCMO6}
\]

The two reference laws on the REAL phase space are unchanged.
Their periodization has only spatial frequencies `plus/minus 1`.
Also `int |psi_t^a(v)|dv<=1` and

\[
 \int|\psi_t^a(v)|dv
 \ge\left|E_a e^{-iY_t}\right|
 =\exp\!\left[-\int_0^t\!\int
       (1-\cos((t-r)w))a(r,w)\nu(dw)dr\right]
 \ge e^{-C_\sigma\Lambda},\quad 0\le t\le1.          \tag{BCMO7}
\]

This bound is uniform over the entire admitted deterministic
reference class. It uses the reference upper bound, not any
velocity moment.

## BCMO3. Exact cancellation and a uniform positive absolute weight

AWO's `F_N` is `2pi/K_1`-periodic. The same is true in `x` of
`U_N(t,x,v)` and every velocity second increment. Consequently
their spatial Fourier frequencies lie in `K_1 Z`, which does not
contain `plus/minus 1`. Integrating against BCMO6 proves

\[
 \int_{\mathbb R^2}W^a(t,z)\delta_w^2U_N(t,z)dz=0.
\]

This is BCMO4. No pointwise sign for the integrand is claimed.

For any nonnegative `2pi/K_1`-periodic `g`, and any real `theta`,

\[
 \int_0^{2\pi}|\cos(x+\theta)|g(x)dx
                   \ge\tfrac12\int_0^{2\pi}g(x)dx.  \tag{BCMO8}
\]

To prove this, average the cosine absolute value over the `K_1`
translations preserving `g`. Group these translations in quartets
separated by `pi/2`; their average is
`(|cos y|+|sin y|)/2>=1/2`. This is why `K_1` was chosen divisible
by four.

Taking `g=|delta_w^2U_N(t,.,v)|` in BCMO8, using BCMO6--7, and
then using the triangle inequality for periodization, yields

\[
\begin{split}
 \int_{\mathbb R^2}|W^a\delta_w^2U_N|dz
 &\ge\int_{[0,2\pi]\times\mathbb R}
                    |\overline W^a\delta_w^2U_N|dz\\
 &\ge c\varepsilon_N
     \|\delta_{hw}^2P^x_{\kappa h^{1+\sigma}/(1+\sigma)}F_N\|_1,
       \qquad h=1-t.                                \tag{BCMO9}
\end{split}
\]

The normalized spatial `L1` norm is independent of `v`, because
`U_N` depends on `x,v` through `x+hv`. The constant in BCMO9 is
uniform in `a,N,t,w` on the displayed physical interval.

## BCMO4. Finish with the exact multiscale variation lower bound

By BCMO4 and the half-second-increment convention in BCMO3,

\[
          \min(P^a,N^a)
                  =\tfrac14\int|W^a\delta_w^2U_N|dz.
\]

Minkowski's integral inequality and the exact stable generator give

\[
 \int\|\delta_{hw}^2P_rF_N\|_1\nu(dw)
      \ge {2\over c_\sigma}h^\sigma
                           \|\mathcal L_xP_rF_N\|_1.
\]

Thus BCMO9, followed by `r=kappa h^(1+sigma)/(1+sigma)`, gives

\[
 \int_{3/4}^1\!\int\min(P^a,N^a)d\nu dt
   \ge c\varepsilon_N\int_0^{r_*}
                            \|\partial_rP_rF_N\|_1dr
   \ge c'\varepsilon_N\sqrt N=c'>0.                 \tag{BCMO10}
\]

The last estimate is the explicit majority/Fourier calculation
AWO14. All constants in this argument are independent of the chosen
common deterministic additive reference, proving BCMO5.

Finally both actual and reference initial spatial densities have
only frequencies `0,plus/minus 1` after periodization. Their additive
evolution preserves this spatial-frequency support. Since the
terminal payoff has only frequencies in `K_1 Z`, its expectation
under each law is the common mean `epsilon_N/2`. Each scalar PGC
defect is therefore zero.

## BCMO5. Scope and the remaining signed information

This construction has two genuine compact initial phase laws,
one common original state row, actual classical profiles, a common
physical terminal time, and full physical receiving tails. It keeps
the correct original-law energy and uses reference density only
inside the explicitly reference-defined curvature mass.

The two laws are not initialized at opposite normalized anchors of
`U_N`; the same one-color label zero fits both. Nor does it supply
the full original sharp-profile modulus/fidelity package. Thus an
estimate that truly uses those additional premises remains open.

What fails is the inference that small original bracket alone pays
the positive/negative reference-curvature cancellation mass, or that
optimizing a common deterministic additive reference always makes
that particular mass small. Here all paired averaged curvatures are
zero and the true paired defects vanish, while the proposed
nonnegative mass is uniformly positive. A useful sharper bound must
retain more of the coefficient-curvature correlation or another
signed cancellation.

Dependency: AWO,
`defect_absolute_work_lacunary_obstruction.md`, frozen Git blob
`baaced7a7a138a1d2413f221644d36e0b1ea0881`, especially AWO6--14.
No new external theorem is used.
