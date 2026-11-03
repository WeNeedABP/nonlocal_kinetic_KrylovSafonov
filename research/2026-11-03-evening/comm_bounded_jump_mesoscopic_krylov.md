# Uniform Gaussian-copy Krylov control above the bounded-jump scale

Date: 2026-11-03. Author: `/root/communication`.
Status: independent reconstruction of the existing CGL/EGR estimate,
with an explicit spatial-marginal companion. BMK1--4 are NOT new research
progress; the earlier exact sources were recovered during the independent
audit. Abbreviation: BMK. This is an estimate for a genuine independent Gaussian
observation of the actual law. It is not an unsmoothed density theorem or
a transfer of the original profile's label fidelity to that observation.

The useful distinction from SMR/SMT is that the physical jump cutoff is
FIXED while the Gaussian observation age varies. Its second-moment matrix
is therefore one fixed latent matrix at each physical time. No
scale-dependent coefficient numerator is telescoped.

## BMK1. Actual bounded-jump hypotheses and conclusion

Let `V` be a pure-jump square-integrable martingale and
`X_t=X_0+integral_0^t V_s ds`. Suppose its predictable jump compensator is
`n_t(dw)dt`, with

\[
\begin{gathered}
 n_t(dw)=n_t(-dw),\qquad n_t\{|w|>R\}=0,\qquad 0<R\le1,\\
 A_t={1\over2}\int ww^T n_t(dw),\qquad
 \lambda_0 I\le A_t\le\Lambda_0 I,\qquad
 \int|w|^4n_t(dw)\le C_4 R^2.                    \tag{BMK1}
\end{gathered}
\]

The row may depend on the whole original history. The initial law can be
any probability law for which the displayed process is supplied; compact
initial supports suffice for the application. Put

\[
 Z_t=(X_t-tV_t,V_t),\quad L_t=(-tI,I)^T,\quad
 \Sigma_{s,t}=\int_s^tL_rL_r^Tdr,
 \quad\mu_s=\mathcal L(Z_s).                         \tag{BMK2}
\]

Here `g_Sigma` is the centered Gaussian density of covariance `2 Sigma`.
There are structural constants `C_0,C` and

\[
 1<p<1+{1\over2d},\qquad a_*={\lambda_0\over2},
\]

such that for every `T>epsilon>=C_0 R^2`,

\[
 \boxed{\quad
 \int_0^{T-\epsilon}
 \|\mu_s*g_{a_*\Sigma_{s,s+\epsilon}}\|_{L^p}^{p}ds
       \le C T^{1-2d(p-1)}.
 \quad}                                               \tag{BMK3}
\]

The constants depend only on `d,lambda_0,Lambda_0,C_4`.
In particular the Gaussian-copied spacetime occupation has a uniform
`L^p` density at every copy age above a fixed multiple of `R^2`. Its
velocity and position scales, in the corresponding free-flight frame,
are of orders `sqrt(epsilon)` and `epsilon^(3/2)`.

## BMK2. One fixed matrix and a fourth-order Gaussian error

Define the matrix measure

\[
 q_s(B)=E[A_s1_{\{Z_s\in B\}}].                       \tag{BMK4}
\]

It is absolutely continuous with respect to `mu_s`, and its conditional
matrix lies between the same ellipticity bounds. For a smooth test `phi`,
evenness and Taylor's formula give

\[
\begin{split}
 {1\over2}\int[\phi(z+L_sw)+\phi(z-L_sw)-2\phi(z)]n_s(dw)
 &=A_s:(L_s^T\nabla)^2\phi(z)+\mathcal E_s\phi(z),\\
 |\mathcal E_s\phi(z)|
 &\le C\int|w|^4\sup_{|\theta|\le1}
       |D_{L_s\widehat w}^4\phi(z+\theta L_sw)|n_s(dw).
                                                               \tag{BMK5}
\end{split}
\]

The fourth-order bound uses the literal symmetric increment. In
particular no first-order or third-order drift has been introduced.

For `h=t-s`, the exact Gaussian leverage identity is

\[
 L_s^T\Sigma_{s,t}^{-1}L_s={4\over h}I.                \tag{BMK6}
\]

Fix `a` in the interval `[a_0,a_1]=[lambda_0/4,lambda_0/2]`. Gaussian
derivative bounds, BMK6, and completing the square imply, for `h>=R^2`
and `|w|<=R`,

\[
 |D_{L_sw}^4 g_{a\Sigma_{s,t}}(z+\theta L_sw)|
       \le C|w|^4 h^{-2}g_{4a\Sigma_{s,t}}(z),
       \qquad |\theta|\le1.                           \tag{BMK7}
\]

Indeed the normalized shift has squared length at most
`C |w|^2/h<=C`, the fourth derivative contributes
`C |w|^4/h^2`, and a fixed enlargement of the Gaussian covariance pays
both its polynomial factor and the bounded normalized shift.

Set

\[
 p_{s,t}^a=\mu_s*g_{a\Sigma_{s,t}},\quad
 q_{s,t}^a=q_s*g_{a\Sigma_{s,t}},\quad
 \bar A_{s,t}^a=q_{s,t}^a/p_{s,t}^a.                  \tag{BMK8}
\]

Convolving the actual generator identity and differentiating the
Gaussian's lower time endpoint gives the exact equation

\[
 \partial_s p_{s,t}^a
  =(L_s^T\nabla)^2:
       [ (\bar A_{s,t}^a-aI)p_{s,t}^a]+e_{s,t}^a,
 \qquad
 |e_{s,t}^a|\le C R^2 h^{-2}p_{s,t}^{4a}.             \tag{BMK9}
\]

The error is a signed function of zero total mass. Its bound follows
from BMK7 and the predictable fourth-moment bound before expectation.
The conditional matrix remains uniformly elliptic. This is an identity
for the observed actual forward law, not a declaration that the original
bounded-jump process is a diffusion.

## BMK3. Gaussian matrix entropy with the new remainder retained

Write `H_{s,t}^a=int (p_{s,t}^a)^p`. For fixed physical s, define the
matrix perspective

\[
 \mathcal V_s^p(S)
   =\sum_{i,j}\int{ |q_s^{ij}*g_S|^2
                         \over(\mu_s*g_S)^{2-p}}.
                                                               \tag{BMK10}
\]

Three elementary Gaussian entropy facts used below are recorded to make
the precise numerator and constants' role explicit:

1. `V_s^p(S)` decreases when a positive semidefinite covariance is added.
   This follows from the convexity of `(r,z) -> z^2/r^(2-p)` for
   `1<p<2` and Jensen's inequality for the additional convolution.
2. `0<=V_s^p(S)<=d Lambda_0^2 int (mu_s*g_S)^p`.
3. Differentiation in the amplitude a and completion of the square give

\[
 -\partial_a\mathcal V_s^p(a\Sigma_{s,t})
  \ge {2(2-p)\over p}\sum_{i,j}
      \int(p_{s,t}^a)^p
       (\nabla\bar A_{s,t}^{a,ij})^T
          \Sigma_{s,t}\nabla\bar A_{s,t}^{a,ij}.       \tag{BMK11}
\]

For example, writing f for the observed density and b for that entry
of the conditional matrix, differentiating one summand produces the
negative of

\[
 \int f^p\{2|\nabla b|_\Sigma^2
       +4(p-1)b\langle\nabla b,\nabla\log f\rangle_\Sigma
       +p(p-1)b^2|\nabla\log f|_\Sigma^2\}.
\]

Completing its square leaves `2(2-p)/p` times the first quadratic term.

The local matrix term in BMK9, integration by parts, and Young's inequality
give

\[
 \partial_s H_{s,t}^a
  \le {d p(p-1)\over4(\lambda_0-a)}
      \sum_{i,j}\int(p_{s,t}^a)^p
          |(L_s^T\nabla)_j\bar A_{s,t}^{a,ij}|^2
       +p\int(p_{s,t}^a)^{p-1}e_{s,t}^a.              \tag{BMK12}
\]

The new error term is bounded by

\[
 \left|p\int(p_{s,t}^a)^{p-1}e_{s,t}^a\right|
       \le C R^2 h^{-2}H_{s,t}^a.                    \tag{BMK13}
\]

Here Holder's inequality is applied to `p^a` and `p^(4a)`; the latter
is an additional Gaussian convolution of the former and has no larger
`L^p` norm. No relative bound of a broad Gaussian by a narrower one is
asserted.

Combining BMK6, BMK11 and BMK12, and integrating in a, gives

\[
\begin{split}
 \partial_s\int_{a_0}^{a_1}H_{s,t}^a da
 &\le {C(p-1)\over h}
       [\mathcal V_s^p(a_0\Sigma_{s,t})
                 -\mathcal V_s^p(a_1\Sigma_{s,t})]\\
 &\quad+{C R^2\over h^2}\int_{a_0}^{a_1}H_{s,t}^a da.
                                                               \tag{BMK14}
\end{split}
\]

All constants in this display remain bounded as p decreases to one.
Spatial localization and positive Gaussian regularization justify the
identities; the Gaussian `L^infinity`, derivative `L^1` and mass bounds
give integrability at every positive gap h.

## BMK4. The two absorptions

Let

\[
 F_\epsilon=\int_0^{T-\epsilon}\int_{a_0}^{a_1}
                         H_{s,s+\epsilon}^a\,da\,ds.
\]

Integrate BMK14 first over `0<=s<=t-epsilon` and then over
`epsilon<=t<=T`. Its left side is the fine edge `F_epsilon` minus the
incoming Gaussian edge. The latter is bounded by

\[
 C\int_0^Tt^{-2d(p-1)}dt
       ={C T^{1-2d(p-1)}\over1-2d(p-1)}.             \tag{BMK15}
\]

This uses only `||mu_0*g_(a Sigma_0,t)||_infinity<=C t^(-2d)` and
its unit mass.

For the matrix term, the exact covariance comparison

\[
 a_0\Sigma_{s,s+h}\le a_1\Sigma_{s,s+h}
                    \le a_0\Sigma_{s,s+8h}
\]

and monotonicity in BMK10 imply the logarithmic telescope

\[
 \int_\epsilon^{T-s}
  {\mathcal V_s^p(a_0\Sigma_{s,s+h})
          -\mathcal V_s^p(a_1\Sigma_{s,s+h})\over h}dh
       \le (\log8)\mathcal V_s^p(a_0\Sigma_{s,s+\epsilon}).
                                                               \tag{BMK16}
\]

The right side is at most a structural multiple of
`integral_(a_0)^(a_1) H_(s,s+epsilon)^a da`, using the Gaussian density
comparison `g_(a_0 Sigma)<=2^d g_(a Sigma)` on this amplitude interval.
Thus the entire matrix contribution is bounded by
`C(p-1) F_epsilon`.

For the remainder, `Sigma_(s,s+h)-Sigma_(s,s+epsilon)` is positive
semidefinite when `h>=epsilon`. Consequently
`H_(s,s+h)^a<=H_(s,s+epsilon)^a`, and

\[
 R^2\int_0^{T-\epsilon}\int_\epsilon^{T-s}
       h^{-2}\int_{a_0}^{a_1}H_{s,s+h}^a da\,dh\,ds
        \le {R^2\over\epsilon}F_\epsilon.            \tag{BMK17}
\]

Choose p once so that `2d(p-1)<1` and the matrix coefficient is at
most `1/4`. Then choose `C_0` so that `epsilon>=C_0 R^2` makes the
remainder coefficient at most `1/4`, also ensuring `h>=R^2` in BMK7.
Both terms are absorbed into the left edge. This bounds `F_epsilon`
by twice BMK15. Since `H^a` decreases with a, its value at
`a_*=a_1` is bounded by its amplitude average. BMK3 follows.

## BMK5. A spatial copied-occupation consequence

Suppose additionally that `E|V_0|^2<=K`. In physical output coordinates,
the same full Gaussian copy is

\[
 (\widetilde X_s,\widetilde V_s)
   =(X_s+\epsilon V_s,V_s)+(G_x,G_v),\qquad
 \operatorname{Cov}(G_x,G_v)
  =2a_*\begin{pmatrix}\epsilon^3I/3&\epsilon^2I/2\\
                         \epsilon^2I/2&\epsilon I\end{pmatrix}.
                                                               \tag{BMK19}
\]

Its full density f_s has the same `L^p` norm as the density in BMK3.
Moreover `integral_0^(T-epsilon) E(1+|Vtilde_s|^2)ds` is bounded by
`C T(1+K+T)`, uniformly in R and epsilon<=T. Let g_s be its spatial
marginal and put

\[
 r={2p+d(p-1)\over2+d(p-1)}>1.
\]

Then, for fixed T and K,

\[
             \int_0^{T-\epsilon}\|g_s\|_{L^r}^rds
                    \le C_{T,K}.                    \tag{BMK20}
\]

Here g_s is exactly the density of
`X_s+epsilon V_s+N_(2a_*epsilon^3/3)`, with an independent centered
Gaussian spatial noise of the displayed covariance.
To verify the marginal estimate, set
`H(s,x)=integral f_s(x,v)^p dv` and
`M(s,x)=integral(1+|v|^2)f_s(x,v)dv`. Splitting the v integral at a
radius and optimizing gives

\[
 g_s(x)\le C H(s,x)^{2/[2p+d(p-1)]}
                   M(s,x)^{d(p-1)/[2p+d(p-1)]}.
\]

One can first use `integral |v|^2 f` in this optimization; replacing it
by M only enlarges the right side. Raising to r makes the two exponents
sum to one, so Holder's inequality in `(s,x)` uses exactly BMK3 and the
uniform second moment. This is a spatial observation estimate on the
original physical time interval, with its outgoing shear retained.

## BMK6. Suppressed stable rows and the exact remaining interface

For the parent's fixed-cutoff construction, suppress physical marks
larger than R and rescale time by `T_R=R^(sigma-2)` and position by
`1/T_R`. The rescaled jump row is

\[
 n_t(dw)=T_R k_t(w)|w|^{-d-\sigma}1_{|w|\le R}dw.
\]

It satisfies BMK1 with constants independent of R:
its second moment is bounded above and below at order one and its
fourth moment is at most `C R^2`. Therefore BMK3 applies at, for example,
`epsilon=R^b` for every fixed `0<b<2` and small enough R.

For a Borel set E in copied spacetime, Holder's inequality also yields

\[
 \int_0^{T-\epsilon}
  (\mu_s*g_{a_*\Sigma_{s,s+\epsilon}})(E_s)ds
       \le C T^{[1-2d(p-1)]/p}|E|^{1-1/p}.           \tag{BMK18}
\]

This estimate makes no claim about the color error after the Gaussian
copy. In particular, arbitrarily small original-law color/source budgets
do not automatically pass through this independent observation.
The missing new-law trace must still be proved using the full continuous
small-mark lower bound, common profile, and actual transport.

The scale restriction is essential for the stated general hypotheses.
For example, a symmetric compound Poisson velocity walk with jumps
`+/- R` has a uniformly nondegenerate second-moment rate and satisfies
BMK1, yet its velocity occupation is supported on a lattice. Thus one
cannot send epsilon to zero at a FIXED R in BMK3 or infer an unblurred
density from covariance and a maximum jump bound alone. This example
does not have the truncated full stable lower kernel used in BMK5.

## Provenance

The repository already establishes BMK1--4 in
`../2026-11-03-window/alternative_coarse_gaussian_density_lindeberg.md`,
Git blob `30ccb3719267ffb6905b01a80228fee0fa2039a1` (CGL), and
`../2026-11-03-window/root_even_jump_gaussian_information_remainder.md`
(EGR). The prior root CGL audit, blob
`0a824cb8feb217b6d39348caa47fd05a347fcc7a`, explicitly includes the
moment-only bounded-jump hypotheses used here. This source reconciliation
was identified by `/root/defect`; it supersedes any preliminary message
describing the copied-density estimate as new. BMK5 records the direct
spatial marginal interpolation separately.

The finite-matrix Gaussian perspective and its logarithmic covariance
telescope are the local method in Hao--Zhang, *Harnack estimates for
nondivergence kinetic equations*, arXiv:2609.15534v1, Section 2.1,
equations (2.13)--(2.24), checked against the primary source
`https://arxiv.org/html/2609.15534v1`. BMK9, BMK13, BMK17 and the
positive-gap conclusion retain the bounded-jump Taylor error explicitly.
The earlier repository SMR has a related fourth-order observed error;
SMT correctly blocks a telescope when the physical small-mark matrix
changes with observation age. That change is absent here.

No unrestricted Holder resolution is claimed.
