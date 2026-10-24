# An actual-time posterior-variance budget for the Bessel label

Version LBI1, 2026-10-24. **Written auxiliary derivation; self-check only.**
This note concerns the full radial kernel class in one dimension and
`1<sigma<2`. It does not bound the unweighted mixed flux in GP4. The actual
physical-time statement below is for **un-killed global cutoff laws**, not
for stopped laws with an arbitrary signed source. The source distinction is
essential and is discussed at the end.

Dependencies read in full at setup: GP1–GP4 in
`gaussian_potential_entropy.md`, BPC5–BPC6 in
`bessel_posterior_comparison.md`, BFA2 in `bessel_flux_analysis.md`, and
MI1–MI3 in `moment_interaction.md`. The project target remains unresolved.

## LBI1 — Label variables and the exact collision identity

Let `mu_t` be the un-killed law, from a bounded deterministic initial state,
of one of the globally defined finite-perturbation processes: its kernel is
lambda for `|w|<=delta`, is even, and belongs to `[lambda,Lambda]` relative
to `nu(dw)=|w|^(-1-sigma)dw`. The full process exists by the usual additive
stable plus finite-proposal construction. In particular its first phase
moments are finite on bounded time intervals when sigma>1.

Independently add a static random label eta with density j_m, the Bessel
probability density with multiplier `(1+zeta^2)^(-m/2)`, where m>0. Also add
an independent centered phase-space Gaussian of density S_h from GP1.2.
For a single physical time, let Z denote the resulting observation of the
original phase point plus `(0,eta)` plus that Gaussian. Define
\[
 p_h(z)=S_hJ_m\mu(z),\quad
 q_h(z)=p_h(z)E[\eta\mid Z=z],\quad
 r_h(z)=p_h(z)E[\eta^2\mid Z=z],
\]
\[
 U_h=q_h/p_h,\qquad
 V_h=r_h/p_h-U_h^2,\qquad
 R_h=\int p_hU_h^2\le E\eta^2=m.                 \tag{LBI1.1}
\]
The symbol V_h in this note is a conditional variance, not velocity. The
Stein identity for the Bessel kernel gives
\[
 q_h=-m\partial_vR_vp_h,
 \qquad R_v=(1-\partial_{vv})^{-1}.                \tag{LBI1.2}
\]
Thus the GP4 mixed entropy integrand equals
\[
 I_h=m\int\partial_vR_vp_h\,\partial_x\log(1+p_h)
     =\int (\partial_xU_h)[p_h-\log(1+p_h)].       \tag{LBI1.3}
\]

At a fixed jump w write the observed posterior quantities
\[
 a_w(z)=E[k(Z_{\rm original},w)\mid Z=z],\qquad
 c_w(z)=\operatorname{Cov}(\eta,k(Z_{\rm original},w)\mid Z=z).
\]
Whenever the relevant integrals are finite, their contribution to the
physical derivative of R_h is
\[
 C_h=\int p_h(z)\int
  \{2c_w(z)\delta_wU_h(z)-a_w(z)|\delta_wU_h(z)|^2\}\nu(dw)dz,
 \qquad \delta_wU(z)=U(z+(0,w))-U(z).             \tag{LBI1.4}
\]
This follows by differentiating `q^2/p` and using the two smoothed forward
collision equations. The combined expression is unambiguously defined
through the following Bayes-risk difference, even if its negative part is
infinite. If `ell_eta(z)=(eta-U_h(z))^2`, then
\[
 C_h=E\int k(Z_{\rm original},w)
       [\ell_\eta(Z)-\ell_\eta(Z+(0,w))]\nu(dw).   \tag{LBI1.5}
\]
The expectation includes the original phase point, the independent Bessel
label and the independent S_h noise. The coefficient is evaluated at the
original point; it is not replaced by an observed-state coefficient.
The small-jump integral uses the symmetric interpretation. The physical
inequality below is proved using bounded label truncations first; it does
not assume an absolutely integrable full-label collision derivative.

The covariance in (LBI1.4) has the additional exact structure
\[
 p_hc_w=-m\{\partial_vR_v(a_wp_h)
                   -a_w\partial_vR_vp_h\}.       \tag{LBI1.6}
\]
Indeed the independent eta label can be integrated against its Bessel
kernel before or after multiplying the original measure by k_w.
No regularity of k in either variable is used in these identities.

## LBI2 — A positive collision bound that is integrable in h

For every fixed m,c>0 there is a finite constant C such that, for every
prior probability mu and every even k in `[lambda,Lambda]`,
\[
 C_h\le C_{m,c,\sigma}\Lambda h^{-\sigma/2},
 \qquad0<h\le1.                                   \tag{LBI2.1}
\]
Only an upper bound is asserted. Consequently its positive part has an
auxiliary-time budget uniform in the prior, microscopic cutoff and radial
complexity:
\[
 \int_\varepsilon^1(C_h)_+dh
 \le {C_{m,c,\sigma}\Lambda\over1-\sigma/2}.
                                                               \tag{LBI2.2}
\]
This is a Gaussian observation estimate for the posterior mean label; it is
not the false diagonal coefficient-variance bound for arbitrary jump-indexed
labels discussed elsewhere in the repository.

Here are details of the bound. The covariance of S_h is
\[
 \Sigma_h=c\begin{pmatrix}h^3/6&-h^2/3\\-h^2/3&h\end{pmatrix},
 \qquad(\Sigma_h^{-1})_{vv}=\kappa_h={3\over ch}.
\]
Its vertical score has variance kappa_h, and
\[
 E\left|{\partial_{vv}S_h(G)\over S_h(G)}\right|^2
       =2\kappa_h^2.                              \tag{LBI2.3}
\]
For a vertical shift a, the Gaussian likelihood ratio has second moment
`exp(kappa_h a^2)`. Data processing gives the same upper bound for the
likelihood ratio of the shifted observed density relative to p_h. By
conditional Jensen, `integral p_h|U_h|^8<=E|eta|^8`. Hence Cauchy–Schwarz
gives
\[
 E|U_h(Z+(0,a))|^4
 \le e^{\kappa_ha^2/2}(E|\eta|^8)^{1/2}.          \tag{LBI2.4}
\]
The Bessel moments are finite; specifically
`E eta^4=3m(m+2)` and
`E eta^8=105m(m+2)(m+4)(m+6)`.

If `|w|<=sqrt(h)`, use evenness in w in (LBI1.5), and transfer the symmetric
second difference from the squared loss to the Gaussian kernel. Taylor's
integral formula, (LBI2.3), (LBI2.4), and
`|eta-U|^4<=8(|eta|^4+|U|^4)` show
\[
 \left|E\,k(Z_{\rm original},w)
           \delta_w^2\ell_\eta(Z)\right|
 \le C_{m,c}\Lambda {|w|^2\over h}.                \tag{LBI2.5}
\]
To spell out the transfer, the Taylor integrand is an expectation of
`[partial_vv S_h(G)/S_h(G)] ell_eta(Z+(0,theta w))`, with
`-1<=theta<=1`. Its absolute value is bounded by the product of the L2
score bound and the L2 loss bound just established. The factor k is bounded
by Lambda and is independent of the Gaussian variable being differentiated.
No derivative of U or k is taken in this argument.

For `|w|>sqrt(h)`, retain only the positive term in (LBI1.5):
\[
 E\,k[\ell_\eta(Z)-\ell_\eta(Z+(0,w))]
 \le\Lambda E\ell_\eta(Z)
 =\Lambda(m-R_h)\le\Lambda m.                    \tag{LBI2.6}
\]
Integrating (LBI2.5) against the stable density over the small jumps and
(LBI2.6) over the large jumps gives (LBI2.1). The factors
`1/(2-sigma)` and `1/sigma` are part of its constant. Then
`integral_0^1 h^(-sigma/2)dh<infinity` proves (LBI2.2).
No uniform estimate as sigma tends to two or m tends to zero is asserted.

## LBI3 — The resulting actual-time weighted compression inequality

Let `M_h,B_h` be GP1.3. The label moment equations have the exact form
\[
 Tp_h=\mathcal C_0+(M_h-c\partial_{vv})p_h+\partial_xq_h,
\]
\[
 Tq_h=\mathcal C_1+(M_h-c\partial_{vv})q_h+\partial_xr_h,
                                                               \tag{LBI3.1}
\]
where C_0,C_1 are the actual smoothed collision moments from LBI1. The
eta fluxes occur because the observed velocity differs from the true
transport velocity by the static label. Gaussian transport commutators are
the same for both equations.

For a bounded label truncation `eta_L=max(-L,min(L,eta))`, put
`q_(h,L)=p_h E[eta_L|Z]`, `U_(h,L)=q_(h,L)/p_h`,
`r_(h,L)=p_h E[eta eta_L|Z]`, and
`V_(h,L)=Cov(eta,eta_L|Z)`. The p equation in (LBI3.1) is unchanged,
while the q_(h,L) equation has the eta flux r_(h,L). Its collision term has
the same formula LBI1.5 with the squared loss
`(eta_L-U_(h,L))^2`. Every estimate in LBI2 holds uniformly in L, because
the fourth and eighth moments of eta_L do not exceed those of eta.

For these bounded labels the Pearson identity is legitimate and gives
\[
 {dR_{h,L}\over dt}
  +2\int p_h V_{h,L}\,\partial_xU_{h,L}
  +2\int p_h(\nabla U_{h,L})^TD_{M_h}\nabla U_{h,L}
 =C_{h,L}+2c\int p_h|\partial_vU_{h,L}|^2.        \tag{LBI3.2}
\]
Here `R_(h,L)=integral p_h U_(h,L)^2<=m`. The derivative of q^2/p is
bounded on the cone `|q|<=Lp`, so the fixed-h characteristic L1 chain rule
applies. In the full-label limit the coefficient of the signed compression
is the conditional variance V_h. It is not the constant m and cannot be
replaced by m on the basis of the total label variance alone.

At every fixed physical time the two truncated label moment measures evolve under
the same auxiliary Gaussian B_h flow. Since its vertical Schur complement
is c/18,
\[
 -\partial_hR_{h,L}=2\int p_h(\nabla U_{h,L})^TD_{B_h}\nabla U_{h,L},
 \qquad
 2c\int_\varepsilon^1\!\int p_h|\partial_vU_{h,L}|^2dh
 \le18(R_{\varepsilon,L}-R_{1,L})\le18m.          \tag{LBI3.3}
\]
Integrate (LBI3.2) in physical time and h, discard its nonnegative M_h term,
use `0<=R_(h,L)<=m`, and apply LBI2 and LBI3.3. Now let L tend to infinity,
keeping epsilon>0 fixed. This passes the signed compression integral,
not just nonnegative terms. To justify it, set `d_L=eta-eta_L` and let
`s_x` be the Gaussian x-score. The posterior derivative identity is
`partial_x E[d_L|Z]=Cov(d_L,s_x|Z)`. Conditional Cauchy–Schwarz followed
by ordinary Cauchy–Schwarz gives
\[
 \int p_h|\partial_xE[d_L\mid Z]|^2
 \le C(E|d_L|^4)^{1/2}
             (E|s_x|^4)^{1/2}\longrightarrow0.
\]
The score fourth moment is structural for h>=epsilon. Similarly
`Cov(eta,eta_L|Z)->Var(eta|Z)` in L2(p_h), using
`E|d_L|^4->0` and `E|eta|^4<infinity`. The other factors are uniformly
bounded in L2(p_h) by the same calculation. These estimates are uniform in
the prior and in physical time. They prove convergence of the product in
L1 over the fixed rectangle. Therefore, for every finite T,
\[
 \boxed{\quad
 2\int_0^T\int_\varepsilon^1\int
       p_h V_h\,\partial_xU_h\,dh\,dt
 \le m+18mT+C_{m,c,\sigma}\Lambda T.
 \quad}                                                   \tag{LBI3.4}
\]
All constants are independent of the microscopic cutoff, the initial point
and the full radial coefficient complexity. Fixed positive h gives smooth
phase densities and Gaussian-label moments. For bounded labels the weak
characteristic chain rule and the preceding collision estimate justify
the displayed identity; the full-label result is the proved inequality
obtained by the indicated limit. Spatial cutoffs can first be inserted and
then removed using the finite first phase moments and the independent
finite moments of eta. No second moment of the actual stable velocity is
needed, and no separate convergence of the possibly infinite negative
full-label collision contribution is asserted.

## LBI4 — Exact remaining interfaces

The desired flux is (LBI1.3), whose weight is `p_h-log(1+p_h)`, whereas the
controlled quantity in (LBI3.4) has weight `p_h V_h`. Even a positive lower
bound for V_h alone would not compare these signed integrals, since
`partial_x U_h` changes sign. A matching entropy identity or additional
control of the variable variance weight is still necessary. This note
does not provide it.

There is also no stopped-law or arbitrary-source extension of (LBI3.4)
claimed here. The derivative of `q^2/p` against a negative exit source
contains `U^2-2eta U`, whose positive part is not bounded by eta^2. Exit
overshoots need not have a second moment. The bounded-derivative entropy
source argument in PP5 therefore cannot simply be reused. Bounded capped
eta labels would give a finite source cost, but would no longer have the
exact Bessel flux identity (LBI1.2); that mismatch must be handled separately.

The new result is an actual physical-time signed posterior-variance budget
for the full radial class, with a collision estimate integrable in the
auxiliary Gaussian scale. It is neither a projected-occupation theorem nor
a resolution of the unrestricted Hölder question.
