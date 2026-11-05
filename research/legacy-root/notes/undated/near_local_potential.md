# Near-local positive-potential probe for unrestricted radial kernels

**Status: new auxiliary calculations, self-checked; no Holder theorem or projected occupation estimate.** Started during the 2026-10-24 continuation. The exact target remains unresolved. This note tests the possible small factor `beta=2-sigma` in PC2 without assuming regularity or separability of the radial coefficient. It uses d=1 and `1<sigma<2`.

Dependencies read on resumption: SUMMARY and the exact checkpoint, with procedure hash unchanged at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`; `positive_collision_probe.md` and its scoped independent audit. No new external theorem is invoked below.

## NP1 — The Riesz commutator's small prefactor is not automatically perturbative

PC2 gives, for `g=I_beta mu`, the transformed equation

\[
 Tg=-|D_v|^\sigma(ag)+\beta\,\partial_x\partial_v^{-1}g,
 \qquad \beta=2-\sigma,
\]

with the inverse derivative interpreted through the original commutator. The symbol of the last operator is `beta xi/eta` away from eta=0. Merely calling beta small supplies no norm estimate.

For the diagnostic prior `mu=m(t,x) delta_u(dv)`, one has

\[
 g(t,x,v)=\kappa_\beta |v-u|^{\beta-1}m(t,x).
\]

Use the symmetric primitive in velocity. Direct integration gives

\[
 \partial_v^{-1}g
 =\frac{\kappa_\beta}{\beta}
       \operatorname{sgn}(v-u)|v-u|^\beta m,
 \qquad
 \beta\partial_v^{-1}g=(v-u)g.
 \tag{NP1.1}
\]

Thus the commutator exactly cancels the apparent transport by `v-u` on this Riesz image for every beta>0. This prior is not asserted to solve the diffusion equation, and its diffusion energy can be singular. The conclusion is only that an arbitrary-prior estimate cannot be justified by counting the prefactor beta; the accompanying inverse derivative can cost its reciprocal. A genuine absorption inequality remains to be proved or refuted in the relevant entropy class.

## NP2 — A compact positive potential with finite mass

Split the full velocity generator at increment size one. Let

\[
 A_<\phi(v)=\frac12\int_{|w|<1}\delta_w^2\phi(v)
              |w|^{-1-\sigma}\,dw,
\]

and define the nonnegative even triangular potential kernel

\[
 J_\sigma(y)=
 \begin{cases}
 \displaystyle\int_{|y|}^{1}(r-|y|)r^{-1-\sigma}\,dr,
        &0<|y|<1,\\
 0,&|y|\geq1.
 \end{cases}
\]

At zero use the locally integrable singular value. Explicitly, for `0<|y|<1`,

\[
 J_\sigma(y)=
 \frac{|y|^{1-\sigma}}{\sigma(\sigma-1)}
 -\frac1{\sigma-1}+\frac{|y|}{\sigma}.
 \tag{NP2.1}
\]

Set `j_beta=beta J_sigma` and let J denote convolution by j_beta in velocity alone. Fubini on the positive triangular integral gives

\[
 \int j_\beta=1,\qquad
 \int |y|j_\beta(y)dy=\frac{\beta}{3(1+\beta)},\qquad
 \int y^2j_\beta(y)dy=\frac{\beta}{6(2+\beta)}.
 \tag{NP2.2}
\]

In particular J is a probability convolution, unlike the global Riesz potential. Distributionally,

\[
 \partial_v^2J_\sigma=A_<\delta_0,
 \qquad \partial_v^2J=\beta A_<.
 \tag{NP2.3}
\]

This follows by testing against a compact smooth phi and using its triangular second-difference identity. Equivalently, the multiplier of J is `beta psi_<(eta)/eta^2`, with its continuous value one at zero, where `-psi_<` is the symbol of A_<.

## NP3 — Exact transformed full-radial equation and a small weighted flux

Let `mu_t` be an existing weak kinetic probability law for an arbitrary even coefficient `lambda<=k(t,x,v,w)<=Lambda`. This is an a-priori calculation, not an existence assertion. For its small-jump adjoint collision define the positive potential N_< by PC1's triangular formula restricted to `|w|<1`. With `g=J mu`, the full two-sided kernel bounds imply

\[
 N_<=\frac1\beta a g,
 \qquad \lambda\leq a\leq\Lambda,
 \tag{NP3.1}
\]

as measures, for a measurable Radon–Nikodym coefficient a. The original arbitrary radial dependence has been compressed into this one scalar field. Let `G=L_>^*mu` be the large-jump adjoint term, where `|w|>=1`. It is a finite signed measure, and at each physical time

\[
 \|G\|_{\rm TV}\leq4\Lambda/\sigma.
 \tag{NP3.2}
\]

Define the signed velocity convolution

\[
 F(t,x,v)=\int (v-u)j_\beta(v-u)\mu_t(dx,du).
\]

Then the exact transformed equation is

\[
 Tg=A_<(ag)+\partial_xF+JG.
 \tag{NP3.3}
\]

Indeed `T(J mu)=J(T mu)+partial_x F`; also `J partial_v^2(a g/beta)=A_<(ag)` by NP2.3. These identities may be tested distributionally, with bounded velocity support of j_beta. They do not require the original law to have a first velocity moment: the commutator uses only `v-u`, whose magnitude is at most one on the convolution support. Compact x and v cutoffs justify testing as in the scalar entropy proof.

The signed flux is absolutely continuous relative to g. Conditional Cauchy–Schwarz gives

\[
 \int\frac{|F|^2}{g}\,dx\,dv
 \leq\int y^2j_\beta(y)dy
 =\frac{\beta}{6(2+\beta)}.
 \tag{NP3.4}
\]

The quotient has its usual measure-theoretic meaning when the spatial projection is singular: disintegrate relative to that projection, apply the inequality on each velocity fiber, then integrate. At zero density take the quotient to be zero. For **any** probability convolution S on phase space, conditional Cauchy–Schwarz once more yields

\[
 \int\frac{|SF|^2}{Sg}\leq\frac{\beta}{6(2+\beta)}.
 \tag{NP3.5}
\]

These are actual smallness statements, uniform over all radial coefficients, priors and physical times. Pointwise `|F|<=C beta g` is not asserted and is false for an atomic prior: there the ratio equals v-u.

## NP4 — The exact unclosed estimate

After smoothing g and F, the additional physical entropy term from NP3.3 is

\[
 -\int F_h\,\partial_x\log(1+g_h).
 \tag{NP4.1}
\]

NP3.5 controls the weighted L2 size of F_h by a constant times beta. It does not by itself control the x derivative in NP4.1. The stable auxiliary dissipation has order sigma<2; an ordinary spatial Fisher-information bound is not supplied. Paying for this derivative through a smoothing-dependent inverse power can be nonintegrable at auxiliary time zero, so such a payment cannot be silently included in the entropy rectangle.

The current concrete obligation is a bound for NP4.1 using the **specific posterior flux** F, the scalar coefficient dissipation, and the positive auxiliary diffusion, with an integrable remainder or a small relative coefficient when beta is small. Neither a valid absorption estimate nor a counterexample to every such estimate has been established here. NP2–NP3 are a stronger positive-potential reformulation than the infinite-mass Riesz version, but they do not yet imply projected occupation, a near-local partial theorem, or the full target.

## NP5 — Generic small spatial-flux perturbations do not preserve projected occupation

The posterior structure in NP3 cannot be discarded while retaining only smallness of the spatial flux. Let V be an additive symmetric stable process started from zero. For any epsilon>0 choose a smooth function b_epsilon such that

\[
 b_\varepsilon(v)=0\quad(|v|\leq\varepsilon),\qquad
 b_\varepsilon(v)=v\quad(|v|\geq2\varepsilon),\qquad
 |b_\varepsilon(v)-v|\leq2\varepsilon.
\]

Set `X_t=int_0^t b_epsilon(V_r)dr`, starting from X=0. Before the velocity exit time `tau_epsilon=inf{t:|V_t|>epsilon}`, the position is identically zero. Stable scaling and the usual large-jump/small-jump confinement estimate give a positive constant c, independent of epsilon, for which

\[
 \mathbb E\min(\tau_\varepsilon,c\varepsilon^\sigma)
 \geq c'\varepsilon^\sigma>0.
\]

For example, choose c small so that the probability of exit before `c epsilon^sigma` is at most one half. Therefore the projected spacetime occupation has positive mass on the Lebesgue-null line `{x=0}`. This holds for an arbitrarily small uniform transport perturbation `b_epsilon(v)-v` and the exact stable velocity diffusion. The perturbing flux F=(v-b_epsilon)mu even satisfies `int |F|^2/mu<=4epsilon^2` in the measure sense.

This process has the wrong transport and is **not** a target counterexample. It shows that a generic theorem absorbing an arbitrary small spatial flux, even one bounded pointwise relative to the density, would be false. Any use of NP3 must retain its convolution-posterior constraint or another consequence of the original exact transport.

## NP6 — Failure of uniform local-barrier approximation as sigma tends to two

The local source packets in LB2–LB3 also give a quantitative test of the near-local limit. Keep their smooth cutoff chi, `r_j=4^-j`, `k_j=8^j`, projected sources `0<=h_N<=2`, and nonnegative bounded local source solutions `U_N<=2`. At the source-free point `(t,x,v)=(0,0,0)`, they satisfy

\[
 U_{N,vv}=-N c_\chi,
 \qquad TU_N=N c_\chi,
 \qquad
 L_{2-\beta}U_N
 =-a_{2-\beta}d_{\chi,2-\beta}
       \sum_{j=1}^N4^{-j\beta/2}.
\]

Here `a_sigma=int(1-cos w)|w|^(-1-sigma)dw`. Splitting at one and using the Taylor remainder of cosine shows

\[
 \beta a_{2-\beta}\longrightarrow1
 \quad\hbox{as }\beta\downarrow0,
\]

while `d_(chi,2-beta)->c_chi>0`. The geometrically summed factor is at most `C/beta` for `0<beta<=1/2`. Hence the normalized nonlocal generator, which converges to the unit Laplacian on each fixed smooth test, obeys

\[
 [-T-\beta L_{2-\beta}]U_N(0,0,0)
 \leq-Nc_\chi+C_\chi/\beta.
 \tag{NP6.1}
\]

Choose `N=ceil(beta^(-2))`. The right side tends to minus infinity despite uniform bounds on the projected source and local potential. Thus local source potentials do not approximate stable supersolution barriers uniformly over bounded projected forcing, even as sigma approaches two with the correct generator normalization. The convergence on a fixed smooth test cannot be made uniform over these source solutions without an additional derivative or scale estimate. This rules out that perturbative transfer step, not near-local Holder regularity itself.
