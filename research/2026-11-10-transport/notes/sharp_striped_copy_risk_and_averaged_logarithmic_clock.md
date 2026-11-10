# Sharp logarithmic risk and the exact averaged clock of the fixed striped copy

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **BSA**.
Status: rigorous addendum to BSP in its frozen-prior scope; independent audit requested.

The exact source BSP is notes/bounded_density_striped_prior_and_genuine_ballistic_copy.md, blob 70667c890670371f7e117884ddaa0136e7e90630, independently audited at da499d186eda8796b3dbc90e7ee6ca7487f9dd22. All symbols below have BSP's definitions. In particular the spatial prior, the fair striped bit I, and the independent Gaussian V are fixed across every copy scale and alpha. The full tempered copy remains present.

This addendum proves a sharp risk asymptotic and an exact averaged logarithmic growth statement. It uses a Stieltjes measure formulation and asserts no unproved pointwise derivative asymptotic. Its copy growth is not the missing current of an actual kinetic/source law.

## 1. Sharp immutable Brier asymptotic

Recall ell_n=C_kappa n^{-kappa-1}, with kappa>1, and z=log(1/tau). The elementary tail asymptotic is
\[
 m_N:=\sum_{n\ge N}\ell_n
 ={C_\kappa\over\kappa}N^{-\kappa}(1+o(1)).
 \tag{BSA1}
\]
We strengthen BSP14 to
\[
 \boxed{\quad
 B^I(e^{-z})\sim {C_\kappa\over4\kappa}\,z^{-\kappa}
 \qquad(z\longrightarrow\infty).\quad}
 \tag{BSA2}
\]

For the lower bound take N_+=ceil(z+K log z), with fixed K>kappa+3. The exact cellwise affine transport in BSP15--17 gives
\[
 B^I(e^{-z})\ge {m_{N_+}\over4}-Cz^{-K}m_{N_+}.
 \tag{BSA3}
\]
Since N_+/z tends to one, BSA1 gives the required sharp lower limit.

For the upper bound put N_-=floor(z-K log z), which is positive for all sufficiently large z. The high blocks n>=N_- form the single interval [b_{N_-},1). Use the estimator
\[
 \varphi_z(o)=
 \begin{cases}
 i(o),&o<b_{N_-},\\
 1/2,&o\ge b_{N_-}.
 \end{cases}
 \tag{BSA4}
\]
For an input in the high-block tail, its squared error is exactly 1/4 unless the noise crosses the single threshold b_{N_-}. For an input in the head, its loss is bounded by the literal stripe-classifier loss plus the event of crossing that same threshold.

Because X is uniform on [0,1] and the complete noise N_tau is independent of X, the probability mass crossing any fixed threshold is bounded by E|N_tau| on each side, hence by C tau in total, by BSP11. This pays the complete long tails as well as small displacements.

For every head block n<N_-, BSP3 gives tau/delta_n<=C z^{-K}. The function r(1+log(1/r)) is increasing for 0<r<1. Therefore BSP19 bounds the entire head contribution by C z^{-K}(1+log z). There is no sum over boundary counts left unpaid. We obtain
\[
 B^I(e^{-z})
 \le {m_{N_-}\over4}+Cz^{-K}(1+\log z)+Ce^{-z}.
 \tag{BSA5}
\]
The last two terms are o(z^{-kappa}), and N_-/z tends to one. This proves BSA2.

## 2. Monotonicity, continuity, and the Stieltjes logarithm

Let K_tau be the complete observation-noise density from BSP. For 0<s<tau, its laws satisfy
\[
 K_\tau=K_s*
 \mathcal N(0,\tau^2-s^2)*
 \mathcal L\!\left(\int_s^\tau r\,dS_r\right).
 \tag{BSA6}
\]
Indeed the Gaussian factor tau V has variance tau^2, and the full stochastic integral defining W_tau has independent increments in its upper limit. BSA6 is an equality of marginal laws. It does not claim that the particular joint realization tau V with one fixed V has independent increments.

Consequently the observation at age tau can be realized by garbling the observation at age s through an independent channel. Conditional Jensen, or the law of total variance, gives
\[
 B^I(\tau)\ge B^I(s).
 \tag{BSA7}
\]
For every positive compact age interval, K_tau is continuous in L1. One direct proof uses BSA6, convergence in probability of the added increment to zero, and the uniform bound ||K_tau'||_1<=C/tau from BSP10. Translation by the added increment changes a density in L1 by at most min(2,|increment| ||K_tau'||_1), and dominated convergence applies from either side of a positive age. Brier is Lipschitz in the sum of colored L1 norms, so B^I is continuous.

It is therefore legitimate to use the continuous positive Stieltjes measure d log B^I on every positive age interval. The continuous bounded-variation chain rule gives
\[
 d\log B^I={1\over B^I}\,dB^I .
 \tag{BSA8}
\]
No C1 regularity or pointwise risk derivative is needed.

For every fixed c>1, BSA2 now implies the exact averaged growth
\[
 \boxed{\quad
 \int_{e^{-cz}}^{e^{-z}}d\log B^I
 =\log {B^I(e^{-z})\over B^I(e^{-cz})}
 =\kappa\log c+o(1).\quad}
 \tag{BSA9}
\]
The reciprocal-logarithmic reference clock has integral
\[
 \int_{e^{-cz}}^{e^{-z}}
 {d\tau\over\tau\log(1/\tau)}=\log c.
 \tag{BSA10}
\]
Thus the full genuine frozen ballistic-copy experiment has averaged coefficient kappa>1. It is not merely an abstract scalar risk curve.

For example, for any kappa_0<kappa, the pure measure inequality
\[
 dB^I\le {\kappa_0 B^I\over\tau\log(1/\tau)}\,d\tau
 \tag{BSA11}
\]
cannot hold at all sufficiently small positive ages. More generally, if its right side also contains A(tau)B^I d tau+de with A>=0 and de>=0, then integration gives
\[
 \int_{e^{-cz}}^{e^{-z}}{de\over B^I}
 \ge(\kappa-\kappa_0)\log c
   -\int_{e^{-cz}}^{e^{-z}}A\,d\tau+o(1).
 \tag{BSA12}
\]
This is an implication for the exact frozen-copy risk; it is not a statement about the unresolved actual physical covariance.

## 3. The same conclusion for native-range live risks

Keep the BSP live field F_alpha and live Brier functional B^F_alpha. The same independent-garbling argument applies: E F_alpha is constant, while E(E[F_alpha|O_tau])^2 decreases under garbling. Thus B^F_alpha is nondecreasing and continuous on positive ages, and is positive there.

By BSP22, |B^F_alpha-B^I|<=C alpha. Choose any fixed
\[
 0<r_0<r_1<\min\{1/\kappa,\,1/2\},\qquad
 Z_-=\alpha^{-r_0},\quad Z_+=\alpha^{-r_1}.
 \tag{BSA13}
\]
At both endpoints the immutable risk is much larger than alpha, because alpha Z_+^kappa tends to zero. Hence BSA2 and BSP22 give
\[
 \int_{e^{-Z_+}}^{e^{-Z_-}}d\log B^F_\alpha
 =\kappa\log(Z_+/Z_-)+o(1).
 \tag{BSA14}
\]
Both floors are inside the native logarithmic range z<=c*/alpha for sufficiently small alpha, and they are also within the r_1<1/2 range used by the direct Brier closing interface.

Suppose, only for comparison, that these frozen live risks obeyed
\[
 dB^F_\alpha\le
 \left[A_\alpha(\tau)+
 {\kappa_0\over\tau\log(1/\tau)}\right]
 B^F_\alpha\,d\tau+de_\alpha ,
 \tag{BSA15}
\]
with A_alpha>=0, de_alpha>=0, and
\(\int_{e^{-Z_+}}^{\tau_*}A_\alpha\,d\tau\le C\)
uniformly in alpha. Then
\[
 \int_{e^{-Z_+}}^{e^{-Z_-}}
 {de_\alpha\over B^F_\alpha}
 \ge(\kappa-\kappa_0)(r_1-r_0)\log(1/\alpha)-C+o(1).
 \tag{BSA16}
\]
In particular a coefficient kappa_0<=1 cannot be deduced from the static BSP package with a uniformly bounded extra clock and a negligible relative error. The necessary missing contribution has a quantitative integrated lower bound. This does not exclude an additional actual physical current which cancels the frozen-copy growth.

## 4. Exact interpretation

BSP retains a fixed bounded spatial density, one fixed label, a strictly positive smooth product velocity with all moments, normalized spatial Holder decoders, linear phase and spatial fidelity, uniform bounded densities for all normalized phase projections, the full genuine tempered ballistic copy, and the integrated fine budget. BSA shows that this entire static package permits supercritical averaged copy growth with coefficient any prescribed kappa>1.

The source still supplies no actual positive-age physical joint law, no reset-source history, and no original pointwise kinetic equation with a fixed future interval. In the research closing interface the physical age moves together with the copy scale; BSA freezes the latent prior. Its growth measure therefore cannot be substituted for that actual signed current. The correct next task remains to use actual transport/source/PDE compatibility to obtain the required cancellation or bound.

BSA2 and BSA9 are exact asymptotic and Stieltjes conclusions. No pointwise formula B'(tau)~kappa B/(tau log(1/tau)) is asserted.

Saved through the functioning GitHub connector. All supporting estimates are in BSP's exact audited source or derived explicitly above. No local computation or complete target resolution is claimed.
