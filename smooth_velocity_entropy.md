# A bounded physical collision budget after fixed velocity smoothing

Version SVE1, 2026-10-24. **Self-checked auxiliary derivation; independent
review pending.** This simplifies the conditional Gaussian entropy rectangle
for arbitrary radial kernels. It does not bound the mixed transport flux and
does not resolve the target.

## SVE1 — A convolution with uniformly bounded logarithmic derivatives

Work in d=1, now with any `0<sigma<2`. The Bessel probability density of
order four is explicit:
\[
 j_4(v)=\frac14(1+|v|)e^{-|v|},\qquad
 \widehat j_4(\eta)=(1+\eta^2)^{-2}.
\]
It is C2, strictly positive, and
\[
 |j_4'|\le j_4,\qquad |j_4''|\le j_4.               \tag{SVE1.1}
\]
Indeed `j_4'(v)=-v exp(-|v|)/4` and
`j_4''(v)=(|v|-1)exp(-|v|)/4`; the latter has the same limit from both
sides at zero. For any positive finite phase-space measure mu and any
probability convolution S, the smooth density `p=S J_4 mu` therefore obeys
\[
 |p_v|\le p,\quad |p_{vv}|\le p,\quad
 |\partial_v\log(1+p)|\le1,\quad
 |\partial_{vv}\log(1+p)|\le2.                    \tag{SVE1.2}
\]
These bounds are uniform in mu and in the spatial concentration of mu.
Also `integral |p_v|^2/(1+p)<=mu mass`. No lower bound for p is needed.

## SVE2 — The original full radial collision term is bounded

Let S_h be the centered Gaussian in GP1.2, with
\[
 \Phi_h=c(h\eta^2/2-h^2\eta\xi/3+h^3\xi^2/12),
 \qquad \|S_h\|_{1\to\infty}\le C_c h^{-2},
\]
and let `p_h=S_h J_4 mu`, with mu mass at most one. For an arbitrary
measurable even coefficient `lambda<=k(z,w)<=Lambda`, define
\[
 C_h=\langle\log(1+p_h),S_hJ_4L_k^*\mu\rangle.
\]
Since both convolutions are self-adjoint, this equals
`integral L_k Q_h(z) mu(dz)`, where
`Q_h=S_hJ_4 log(1+p_h)`. Probability convolution and SVE1.2 give
\[
 \|\partial_vQ_h\|_\infty\le1,
 \quad\|\partial_{vv}Q_h\|_\infty\le2,
 \quad0\le Q_h\le\log(1+C_c h^{-2}).               \tag{SVE2.1}
\]
The symmetric second-difference representation, split at `|w|=1`, yields
\[
 |C_h|\le C_{\sigma,\Lambda,c}(1+|\log h|),
 \qquad\int_0^1|C_h|dh\le C_{\sigma,\Lambda,c}.    \tag{SVE2.2}
\]
For small increments use `|delta_w^2 Q_h|<=2w^2` and
`integral_0^1 r^(1-sigma)dr<infinity`; for large increments use the
supremum bound and `integral_1^infinity r^(-1-sigma)dr<infinity`.
If sigma>1, the Lipschitz bound instead gives a bound independent of h even
before auxiliary integration. Crucially, the coefficient is kept inside the
original collision operator: no factorization or posterior coefficient
derivative is used. The same estimates justify the dual pairing for singular
mu by Fubini and the symmetric second differences.

## SVE3 — An all-order conditional entropy rectangle

Let mu_t be an actual killed constant-small-jump finite-perturbation law,
extended by zero after its horizon, with initial mass at most one and
\[
 T\mu=L_k^*\mu+\mathcal S.
\]
The finite signed source includes the complete exit and horizon stopping
measure, with the initial trace treated separately, as in repaired PP3.
Put `p_h=S_hJ_4 mu`, `R_v=(1-partial_vv)^(-1)`, and use the Gaussian
operators `M_h,B_h` of GP1.3. The exact commutators give
\[
 Tp_h=S_hJ_4L_k^*\mu+(M_h-c\partial_{vv})p_h
      -4\partial_x\partial_vR_vp_h+S_hJ_4\mathcal S.
                                                               \tag{SVE3.1}
\]
For `Psi(p)=(1+p)log(1+p)` and `H(p)=integral Psi(p)`, the constant part of
Psi' contributes zero to the collision and diffusion terms. Hence
\[
 \frac d{dt}H(p_h)+E_{M_h}(p_h)
 =C_h+c\int\frac{|(p_h)_v|^2}{1+p_h}
   +4\int\partial_vR_vp_h\,\partial_x\log(1+p_h)
   +\text{source contribution}.                   \tag{SVE3.2}
\]
At each positive h these are justified by smoothing and the characteristic
L1-BV chain rule used in PP5. The source budget is at most
`C_c(1+|log h|)||S||TV`, including time atoms and singular time parts.
SVE1.2 bounds the positive vertical-diffusion error by c times the mass;
SVE2.2 bounds the entire physical collision contribution after integration
in h. No positive-potential rewrite or restriction sigma>1 is needed here.

Finally `B_h<=M_h` and `partial_h H(p_h)=-E_(B_h)(p_h)`. Integrate the
physical equation and then h from epsilon to one, retain the nonnegative
terminal entropy, and use the logarithmic smoothing bound for the initial
entropy and `H(p_1)<=C_c`. This gives
\[
 \boxed{\quad
 \int_0^T H(p_\varepsilon(t))dt
 \le C_{\sigma,\Lambda,c}(1+T+\|\mathcal S\|_{TV})
 +4\int_0^T\int_\varepsilon^1\int
     \partial_vR_vp_h\,\partial_x\log(1+p_h)\,dh\,dt .
 \quad}                                                   \tag{SVE3.3}
\]
This is uniform in microscopic cutoff, full radial complexity, and initial
point. Its constants are finite for each fixed sigma, and no limit sigma→2
is asserted. The remaining mixed flux has exactly the Bessel form; its
coefficient is four rather than a small near-local parameter. Bounding this
signed rectangle, or absorbing a strict fraction of its left side, would
give projected occupation by the fixed-velocity-smoothing argument in PP2.
It has not been bounded here.

This result records a simpler full-radial conditional interface. It cannot
replace the load-bearing mixed-flux estimate, and bounded collision entropy
production alone does not control spatial concentration under transport.
