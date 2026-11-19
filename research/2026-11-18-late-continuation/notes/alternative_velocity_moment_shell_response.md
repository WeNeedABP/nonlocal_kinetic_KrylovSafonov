# Smooth velocity moments retain the small-shell response gain

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **VMR31**, version 1.
Status: written auxiliary operator theorem and actual-law consequence;
independent audit requested. The unrestricted target remains open.

TSR/ELR already show that one arbitrary bounded actual shell cannot
create a nonvanishing spatial-occupation response by adding more temporal
or spatial frequencies. This note extends that estimate to **smooth
compact velocity moments**. The extension controls actual conditional
means and covariances in occupation, without assuming a modulus for their
plane fields. It therefore complements CPO31's genuine short-time-layer
failure of a uniform pointwise plane modulus.

## 1. Exact sources and statement

The following complete sources were read:

- TSR, `research/2026-10-28-window/counterexample_probe_temporal_shell_entropy_response.md`,
  blob `8a3b85abace47cb09e57420bfe4725c7c62e374e`;
- its independent audit,
  `research/2026-10-28-window/reset_trace_temporal_shell_recursion_audit.md`,
  blob `c3862d490e0894d77f3fb6459e6fffa4ac2b8fbe`;
- ELR, `research/2026-10-29-window/trace_euclidean_lacunary_actual_response.md`,
  blob `c7cb2d56595cebb6512c6ebaa792b043c3a2597b`;
- EAD, `research/2026-10-28-window/entropy_approximation_square_dini.md`,
  blob `c768eb6483a15983af4500de266b21f73296f129`.

The actual-law application imports EAD's finite-shell phase entropy
theorem at the same scope as TSR/ELR. Its upstream copy-score and entropy
rectangle sources are not newly re-audited here. Sections 2--4 below
prove the new response estimates directly.

Work in scalar real phase space. Let `P_s^*` be the additive kinetic
forward semigroup with velocity characteristic exponent `a|eta|^sigma`,
where `a>0` and `0<sigma<2`. Let

\[
D_wH(x,v)=\tfrac12[H(x,v+w)+H(x,v-w)-2H(x,v)],
\qquad \Pi_\psi F(x)=\int\psi(v)F(x,v)\,dv,
\]

where `psi` is a fixed smooth compactly supported function. For sources
extended by zero in physical time define the finite-horizon causal operator

\[
\mathcal R_{w,\psi}^H F(t,x)
 =\int_0^H\Pi_\psi P_s^*D_wF(t-s,\cdot)(x)\,ds.
\tag{VMR1}
\]

For `M>=2` and `M^(-1)<|w|<2M^(-1)`,

\[
\|\mathcal R_{w,\psi}^H F\|_{L^1_{t,x}}
 \le C\|\psi\|_\infty |w|^\sigma\|F\|_{L^1_{t,x,v}},
\tag{VMR2}
\]
\[
\|\mathcal R_{w,\psi}^H F\|_{L^2_{t,x}}
 \le C_{H,\psi}M^{-\sigma}e_\sigma(M)\|F\|_{L^2_{t,x,v}},
\quad
e_\sigma(M)=
\begin{cases}
M^{-1/2},&\sigma\le3/2,\\
M^{\sigma-2},&\sigma\ge3/2.
\end{cases}
\tag{VMR3}
\]

The compact smooth final velocity weight permits an ordinary unweighted
`L^2` source norm in this scalar statement, including the low Euclidean
spatial frequencies. No differentiability of an actual coefficient is used.

## 2. The full kinetic stable kernel has the needed mark-direction L1 bound

Let `p_s` be the joint density of the additive noise
`(integral_0^s L_u du,L_s)`. At time one, subordinate a Brownian velocity
by an independent positive `sigma/2`-stable subordinator `S`. Conditional
on the whole subordinator path, this phase vector is Gaussian with
covariance, up to a fixed normalization,

\[
\Sigma=\int_0^1
 \begin{pmatrix}(1-u)^2&1-u\\1-u&1\end{pmatrix}dS_u.
\tag{VMR4}
\]

Let `Q_1=S_(1/4)-S_0` and `Q_2=S_1-S_(3/4)` be its increments on
`[0,1/4]` and `[3/4,1]`. The two direction intervals `[3/4,1]` and `[0,1/4]` are
separated. A compact two-vector calculation gives

\[
\lambda_{\min}(\Sigma)\ge c\min(Q_1,Q_2).
\tag{VMR5}
\]

Indeed for any `(alpha,beta)`, the sum of the minima of
`|alpha r+beta|^2` over those two intervals is at least
`c(alpha^2+beta^2)`. Integrate each interval against its positive
subordinator mass and use the smaller mass.

Every negative moment of either positive stable increment is finite:
for `p>0`, its Laplace transform gives

\[
E Q_i^{-p}
 =\frac1{\Gamma(p)}\int_0^\infty
       z^{p-1}e^{-c_i z^{\sigma/2}}\,dz<\infty.
\tag{VMR6}
\]

The `L^1` norm of a Gaussian directional second derivative is bounded
by a constant times the corresponding inverse covariance quadratic
form. Equations (VMR5)--(VMR6), followed by mixture, show that every
second derivative of `p_1` has finite `L^1` norm.

Kinetic scaling is
`(x,v)=(s^(1+1/sigma)X,s^(1/sigma)V)`. The physical source mark
`(sw,w)` becomes `s^(-1/sigma)(w,w)` in these normalized coordinates.
Taylor's formula and the trivial difference bound consequently give

\[
\|D_{(sw,w)}p_s\|_1
 \le C\min(1,|w|^2s^{-2/\sigma}).
\tag{VMR7}
\]

The exact free commutation is
`P_s^*D_wF=D_(sw,w)P_s^*F`. Projection against `psi` has `L^1` norm
at most `||psi||_infinity`. Integrate (VMR7) in the lag; since
`sigma<2`, its integral is `C|w|^sigma`. This proves (VMR2).
The proof keeps the complete joint kinetic noise rather than replacing
the final velocity by an independent observation.

## 3. The shifted velocity-frequency calculation

Take Fourier transforms in physical time and space, with frequencies
`(omega,xi)`, and also in velocity when displayed. Ignoring only fixed
Fourier-normalization constants, the output is

\[
\begin{aligned}
\widehat{\mathcal R_{w,\psi}^HF}(\omega,\xi)
 =\int_{\mathbb R}\!\widehat\psi(-\eta)
   \int_0^H &[\cos(w(\eta+s\xi))-1]e^{-i\omega s}\\
 &\times e^{-a\int_0^s|\eta+r\xi|^\sigma dr}
   \widehat F(\omega,\xi,\eta+s\xi)\,ds\,d\eta.
\end{aligned}
\tag{VMR8}
\]

For `N=|xi|>=1`, reflect the velocity-frequency coordinate if needed
and set `u=eta+sN`. Uniformly in the starting frequency `eta`,

\[
\int_\eta^u |r|^\sigma dr\ge c_\sigma|u-\eta|^{1+\sigma}
\qquad(u\ge\eta).
\tag{VMR9}
\]

Also

\[
|1-\cos(uw)|
 \le C\min((|u-\eta|/M)^2,1)+C\eta^2M^{-2}.
\tag{VMR10}
\]

Let `h=N^(1/(1+sigma))`. The `L^2` norm in `u` of the resulting
positive scalar kernel is bounded by

\[
\frac C N h^{1/2}
 \left[\min((h/M)^2,1)+\eta^2M^{-2}\right].
\tag{VMR11}
\]

The first term is exactly the TSR optimization: after multiplication
by `M^sigma`, its supremum over `h>=1` is `C e_sigma(M)`.
The second term, after the same multiplication, is at most
`C eta^2 M^(sigma-2)`, because `N^(-1)h^(1/2)=h^(-sigma-1/2)<=1`.
It is therefore also bounded by `C eta^2 e_sigma(M)`.

Cauchy--Schwarz in `u` uses the full one-dimensional velocity Fourier
`L^2` norm of `F`. The factor `e^(-i omega s)` has modulus one.
Integrating `eta` costs only
`integral (1+eta^2)|psihat(eta)|deta<infinity`. This proves (VMR3)
on `|xi|>=1`.

For `|xi|<=1`, use the finite lag bound directly in (VMR8):

\[
|1-\cos(w(\eta+s\xi))|
 \le C |w|^2(|\eta|+H)^2.
\]

For each `s`, translation of the velocity frequency preserves its
`L^2` norm. Cauchy--Schwarz in `eta`, followed by integration over
`0<=s<=H`, gives the multiplier bound `C_(H,psi)|w|^2`.
Since `M^(sigma-2)<=e_sigma(M)`, this is the missing low-frequency
part of (VMR3). Time/space Plancherel completes the proof.

The calculation is first for smooth integrable sources. Approximation
extends the `L^2` operator; its agreement with the `L^1` definition on
the intersection follows from the two bounds. No arbitrary pointwise
restriction of a higher-dimensional `L^2` Fourier transform is used.

## 4. Positive entropy pays arbitrary actual increment dependence

Let `f>=0` have total phase mass one at almost every time in `[0,H]`,
and let

\[
\mathcal E(f)=\int_0^H\!\int f\log_+f<\infty.
\]

For a bounded Borel increment-even multiplier `B(t,x,v,w)` supported
on `E_M={M^(-1)<|w|<2M^(-1)}`, the exact adjoint source is

\[
\int_{E_M}D_w[B(\cdot,w)f]\,\nu(dw).
\tag{VMR12}
\]

Split `f` at the level `L>1`, independently of the mark. The low
part has ordinary `L^2` norm at most `sqrt(LH)`; the high part has
`L^1` mass at most `E(f)/log L`. The shell rate is `C M^sigma`,
whereas `integral_E_M |w|^sigma nu(dw)` is a structural constant.
For every fixed finite-volume spacetime target `K`, (VMR2)--(VMR3)
therefore imply

\[
\left\|\int_{E_M}\mathcal R_{w,\psi}^H(B_wf)\,\nu(dw)
       \right\|_{L^1(K)}
 \le C_{H,K,\psi}\|B\|_\infty
       \left[e_\sigma(M)\sqrt L+rac{\mathcal E(f)}{\log L}\right].
\tag{VMR13}
\]

Choose `L=e_sigma(M)^(-1)`. For sufficiently large `M`,

\[
\boxed{\quad
\|\text{actual weighted-moment response}\|_{L^1(K)}
 \le C_{H,K,\psi}\|B\|_\infty
       \left[\sqrt{e_\sigma(M)}+rac{\mathcal E(f)}{\log M}\right].
\quad}
\tag{VMR14}
\]

This is a bound for the whole signed actual source `B_w f`, not a
comparison with a future no-proposal law or with a coefficient-frozen
source. The source multiplier may have arbitrary temporal, spatial,
velocity and increment complexity.

## 5. One actual shell: conditional moments converge without a plane modulus

Fix a common initial probability with a finite positive phase moment.
Consider the original laws for

\[
q_M(t,x,v,w)=a_0+B_M(t,x,v,w)1_{E_M}(w),
\quad \lambda\le q_M\le\Lambda,\quad |B_M|\le B_*.
\tag{VMR15}
\]

The finite-proposal construction supplies the actual laws. EAD, with
constant factor `a_0` and one remainder shell, gives actual phase
occupation densities `f_M` with

\[
\mathcal E(f_M)\le C_H,
\tag{VMR16}
\]

uniformly over `M` and every admissible `B_M`. Let `f_*` be the
additive reference occupation density from the same initial law.
The measure-level Duhamel identity is exact before invoking EAD.
It and (VMR14) give, for every fixed `psi in C_c^infinity`,

\[
\|\Pi_\psi f_M-\Pi_\psi f_*\|_{L^1(K)}
 \le C_{H,K,\psi}
       [\sqrt{e_\sigma(M)}+1/\log M]=:\delta_M(\psi)
 \longrightarrow0.
\tag{VMR17}
\]

Fix a nonnegative smooth cutoff `chi`, positive on an interval and
supported in `[-B,B]`. Set

\[
A_M=\Pi_\chi f_M,\quad B_M^{\rm mom}=\Pi_{v\chi}f_M,
\quad C_M=\Pi_{v^2\chi}f_M,
\]
\[
m_M=B_M^{\rm mom}/A_M,
\qquad \Sigma_M=C_M/A_M-m_M^2,
\tag{VMR18}
\]

with harmless zero conventions when `A_M=0`. These are the actual
conditional mean and variance of the predictable weighted occupation
`chi(V_-)dt`; no new physical law is assigned to that weight.
Use stars for the corresponding additive moments. Since all weighted
velocities lie in `[-B,B]`, pointwise algebra gives

\[
A_M|m_M-m_*|
 \le |B_M^{\rm mom}-B_*^{\rm mom}|+B|A_M-A_*|,
\tag{VMR19}
\]
\[
A_M|\Sigma_M-\Sigma_*|
 \le |C_M-C_*|+2B|B_M^{\rm mom}-B_*^{\rm mom}|
                    +3B^2|A_M-A_*|.
\tag{VMR20}
\]

Thus both differences tend to zero in the **actual projected occupation
weight**, with the explicit bound from (VMR17).

On any compact interior spacetime rectangle, the additive kernel is
strictly positive and continuous. Hence `Sigma_*` has a positive
minimum `s_K`. Equations (VMR17) and (VMR20) prove the covariance tail
estimate

\[
\boxed{\quad
\int_K A_M\,1_{\{\Sigma_M\le s_K/2\}}\,dt\,dx
 \le C_K[\sqrt{e_\sigma(M)}+1/\log M]\longrightarrow0.
\quad}
\tag{VMR21}
\]

This is a source-sensitive way to pay conditional covariance on the
defined one-shell family. It does not assume regularity of the actual
conditional mean field, whose uniform pointwise modulus fails in CPO31.

## 6. Consequence for repeated focal layers and exact remaining scope

A natural CPO shell has period `tau=M^(-sigma)` and each fixed
macroscopic-velocity prefocal interval has width `O(1/n)`, with
`n=M^(1+sigma)`. Its repeated layers therefore occupy at most
`C_H/M` physical time. If full-width physical shells are separated by
`M_(j+1)>=4M_j`, the union of these explicit layers over every scale
above `M_min` has time measure at most `C_H/M_min`, independently of
their offsets or number. Their coefficients remain within the original
bounds because the mark annuli are disjoint.

More generally, (VMR17)--(VMR21) allow **arbitrary** time dependence and
frequency multiplicity inside one actual shell. They exclude repeating
CPO's nonzero, macroscopic receiving-moment signature over a nonvanishing
amount of occupation within that architecture. Merely increasing the
number of foci or changing their clocks cannot avoid the response bound.

This conclusion is stronger than counting a prescribed set of apertures,
but remains a proper-class statement. For `N` arbitrary active shells,
the same proof only gives EAD's `C(1+N)` entropy and the bound

\[
C_K\sum_{j\le N}
 [\sqrt{e_\sigma(M_j)}+(1+N)/\log M_j].
\tag{VMR22}
\]

It is not uniform for a dense infinite cascade. Nor may one replace the
global entropy in a new shell by a shell-local constant: all old actual
sources change when the law changes. ELR's sufficiently separated
old-source payment can be extended to a fixed finite list of these
smooth moments using (VMR2)--(VMR3), but no unrestricted fixed-gap or
dense-scale conclusion is claimed here.

The unresolved route is therefore genuinely coupled infinite-scale
inheritance with a paid actual entropy or moment-response budget, or a
different native jump-to-occupation argument. A generic deterministic
plane-modulus assertion and a repeated single-shell focus do not supply
that missing argument.
