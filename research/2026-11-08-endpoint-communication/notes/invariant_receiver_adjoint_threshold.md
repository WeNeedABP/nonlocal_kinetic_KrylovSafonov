# A common invariant weight does not pay the bounded receiver-adjoint test

Date: 2026-11-08. Author: /root/scalar_endpoint.

Status: proved instantaneous functional obstruction and restricted positive criterion; independent audit requested. Labels: IAT1--IAT12. This is not a native source-bounded family, an endpoint-overlap theorem, or a counterexample to the exact Holder target.

## 1. Question and exact sources

FRT's signed fixed-receiver transport identity requires payment of
\[
 \mathcal C_\psi=\int\psi(v)\mathcal Lh(v)\,dv
\]
by the positive receiving mean of the SAME profile. Its detailed-balance case provides
\[
 |\mathcal C_\psi|\le C_\psi\int J(v)h(v)\,dv,
 \qquad J(v)=(1+|v|^2)^{-(d+\sigma)/2}.                 \tag{IAT1}
\]
A mere common bounded positive invariant weight is weaker than detailed balance. The following fixed example disproves IAT1 even when the invariant weight is identically one, the contact is a genuine minimum, and its full positive receiving curvature is uniformly bounded.

Exact sources read:

- research/2026-11-02-window/current_invariant_infinite_sector_example.md (IWE), Git blob f45bd91101f826f2b5f1c43dab8a1ee10c118616.
- notes/scalar_fixed_receiver_transport_adjoint_gate.md (FRT), Git blob 40714eae0359dc7268d42569591b2318b7910b70.

The new adjoint calculation below is reconstructed directly. IWE's invariant identity is also checked explicitly. No inherited evolution or Holder theorem is used.

## 2. One fixed invariant kernel and its exact adjoint remainder

Fix \(d\ge2\), \(1\le\sigma<2\), and \(0<\varepsilon<1/2\). For \(\theta\in S^{d-1}\), set
\[
 f(\theta)=1-\cos\theta_1,\quad
 g(\theta)=\theta_1\sin\theta_1,\quad
 a(\theta)=
 \frac{g(\theta)-\langle f,g\rangle f(\theta)/\|f\|_2^2}
 {\|g-\langle f,g\rangle f/\|f\|_2^2\|_\infty}.
\]
The denominator is positive because \(g/f=q\cot(q/2)\) is not constant on the interval of first coordinates seen by the sphere. Thus \(a\) is smooth, even, depends only on \(\theta_1\), and satisfies
\[
 |a|\le1,\qquad
 \int a(\theta)(1-\cos\theta_1)\,d\theta=0,\qquad
 C_a:=\int a(\theta)\theta_1\sin\theta_1\,d\theta>0.
                                                               \tag{IAT2}
\]
Take the single time- and space-independent row
\[
 K(v,v+w)=|w|^{-d-\sigma}
 \left[1+\varepsilon\,1_{\{|w|<1\}}
 a(w/|w|)\sin(v_1/|w|)\right].                    \tag{IAT3}
\]
It is increment-even and has the fixed bounds \(1-\varepsilon,1+\varepsilon\). At each radius \(r<1\), with \(z=v_1/r\),
\[
 \int a(\theta)\{\sin(z-\theta_1)-\sin z\}\,d\theta=0.
\]
Consequently every radial hard cutoff preserves Lebesgue measure and \(\mathcal L^*1=0\) distributionally. The SAME weight \(m=1\) works everywhere.

For \(\psi\in C_c^\infty(\mathbb R^d)\), write \(\mathcal L_0\) for the full stable operator with coefficient one. At cutoff \(\delta>0\), angular cancellation gives
\[
 \mathcal L_\delta^*\psi(v)
 =\mathcal L_{0,\delta}\psi(v)
 +\varepsilon\int_\delta^1 r^{-1-\sigma}
 \int a(\theta)[\psi(v-r\theta)-\psi(v)]
             \sin(v_1/r-\theta_1)\,d\theta\,dr.        \tag{IAT4}
\]
The large-mark part is unmodified. Expand
\[
 \psi(v-r\theta)-\psi(v)=-r\nabla\psi(v)\cdot\theta
                         +R_\psi(v,r,\theta),
 \qquad |R_\psi|\le\tfrac12r^2\|D^2\psi\|_\infty .
\]
Reflection in each coordinate other than the first, and evenness under full reflection, give
\[
 \int a(\theta)\theta\sin(z-\theta_1)\,d\theta
                      =-C_a e_1\cos z.
\]
Therefore the exact decomposition is
\[
 \mathcal L_\delta^*\psi(v)
 =\mathcal L_{0,\delta}\psi(v)
 +\varepsilon C_a\,\partial_1\psi(v)\,I_{\sigma,\delta}(v_1)
 +E_{\psi,\delta}(v),\qquad
 I_{\sigma,\delta}(y)=\int_\delta^1r^{-\sigma}\cos(y/r)\,dr,
                                                               \tag{IAT5}
\]
where
\[
 |E_{\psi,\delta}(v)|
 \le C_d\varepsilon\|D^2\psi\|_\infty/(2-\sigma).
\]
This sign is positive. IWE13 instead displays the SOURCE-minus-transpose first moment, whose sign is negative; it is not the sign of the adjoint Taylor term.

For \(y\ne0\), \(I_{\sigma,\delta}(y)\) converges as \(\delta\downarrow0\). If \(\sigma=1\),
\[
 I_1(y)=\log(1/|y|)+O(1)\quad (y\to0).
\]
If \(1<\sigma<2\),
\[
 I_\sigma(y)=c_\sigma|y|^{1-\sigma}+O(1),\qquad
 c_\sigma=\int_0^\infty u^{\sigma-2}\cos u\,du>0.       \tag{IAT6}
\]
For completeness, with \(\beta=2-\sigma\in(0,1)\), integration by parts gives
\[
 c_\sigma=\beta\int_0^\infty u^{-\beta-1}\sin u\,du.
\]
Pairing each positive sine half-period with its following negative half-period proves strict positivity because the weight decreases. The integral is integrable at zero and absolutely integrable at infinity.

The truncated \(I_{\sigma,\delta}\) are bounded on compact \(y\)-intervals by an integrable multiple of \(1+|y|^{1-\sigma}\) when \(\sigma>1\), or \(1+|\log|y||\) when \(\sigma=1\). This follows by the substitution \(u=|y|/r\) and a Dirichlet bound on the resulting oscillatory tail. Thus IAT5 converges in \(L^1_{\rm loc}\) to
\[
 \boxed{\ \mathcal L^*\psi
 =\mathcal L_0\psi
  +\varepsilon C_a\,\partial_1\psi\, I_\sigma(v_1)
  +E_\psi,\qquad \|E_\psi\|_\infty\le C_\psi.\ }        \tag{IAT7}
\]
The Taylor remainder converges absolutely in radius. This identity describes the distributional adjoint by a locally integrable function; it is not a pointwise assignment on \(v_1=0\). Outside a fixed ball containing the support of \(\psi\) and its unit neighborhood, the perturbation is absent and
\[
 |\mathcal L^*\psi(v)|\le C_\psi J(v).
\]
All full tails are therefore retained.

## 3. The same kernel and the same nonnegative test give both signs

Let \(p_\pm=(0,\pm3,0,\ldots,0)\). Choose nonnegative smooth cutoffs \(\chi_\pm\), supported in \(B_{1/4}(p_\pm)\) and equal to one on \(B_{1/8}(p_\pm)\). Set
\[
 \psi(v)=\chi_+(v)(1+v_1)+\chi_-(v)(1-v_1)\ge0.
\]
Thus \(\partial_1\psi=+1\) near \(p_+\), and \(-1\) near \(p_-\).

Fix \(0<\beta<\sigma\), let \(\phi(v)=(1+|v|^2)^{\beta/2}-1\), and take a nonnegative smooth unit-mass bump \(\rho\) supported in \(B_1(0)\). For any \(a_n\downarrow0\), put \(r_n=a_n/10\) and
\[
 v_n^\pm=(a_n,\pm3,0,\ldots,0),\qquad
 H_n^\pm(v)=\phi(v)+r_n^{-d}\rho((v-v_n^\pm)/r_n).     \tag{IAT8}
\]
For all large \(n\), the bump lies in the appropriate affine patch of \(\psi\). These are smooth, nonnegative, coercive profiles. For every fixed proximal coefficient \(b>0\), zero is their unique global proximal minimizer at center zero, with height zero.

Their full receiving curvature at that contact is
\[
 P_\infty(H_n^\pm;0)
 =\int[\delta_w^2H_n^\pm(0)]_+|w|^{-d-\sigma}\,dw
 =2\int H_n^\pm(w)|w|^{-d-\sigma}\,dw\le C,           \tag{IAT9}
\]
uniformly in \(n\). Indeed the bump has unit mass and stays a fixed positive distance from zero; the baseline is quadratic at zero and grows with exponent \(\beta<\sigma\) at infinity. Also
\[
 \int J H_n^\pm\le C,\qquad
 [\delta_w^2H_n^\pm(0)]_-=0.
\]
No tail truncation or source-row substitution is made.

Hard-cutoff duality followed by the locally integrable convergence in IAT7 and the explicit stable tails proves
\[
 \int\psi\,\mathcal L H_n^\pm
              =\int H_n^\pm\,\mathcal L^*\psi.
\]
For each \(n\) this is an identity between finite integrals. The baseline contribution is a fixed finite number. IAT6--8 yield, for \(1<\sigma<2\),
\[
 \int\psi\,\mathcal L H_n^\pm
 =\pm\varepsilon C_a c_\sigma a_n^{1-\sigma}
    \int\rho(z)(1+z_1/10)^{1-\sigma}\,dz+O(1);
\]
for \(\sigma=1\),
\[
 \int\psi\,\mathcal L H_n^\pm
                  =\pm\varepsilon C_a\log(1/a_n)+O(1). \tag{IAT10}
\]
Thus both signs diverge for ONE fixed invariant kernel and ONE fixed nonnegative smooth receiver test, despite the uniformly bounded data in IAT9.

This strengthens FRT's factorized-row calibration: a fixed invariant weight now already exists and equals one, yet invariance alone does not supply FRT's bounded \(L^1\)-receiver adjoint test. The profiles have growing local suprema and are not claimed to satisfy a common two-sided original source cap. They are not a fixed-future-strip classical solution family.

## 4. What this example does and does not exclude

The example does not conflict with a fractional bilinear form estimate. It invalidates a different, stronger assertion: that testing the collision against any fixed smooth receiver weight is bounded solely by its positive receiving \(L^1\) mass and active contact curvature. IAT7 makes the missing multiplication by an unbounded adjoint function explicit.

It also does not rule out weaker bounds that use the native finite supremum. In this particular example, if \(1<\sigma<2\), then \(\mathcal L^*\psi\in L^p_{\rm loc}\) for every \(1<p<1/(\sigma-1)\); if \(\sigma=1\), every finite \(p\) is allowed. If \(0\le h\le M\) on a fixed ball containing the singular support, Holder's inequality gives
\[
 \left|\int\psi\mathcal Lh\right|
 \le C F_J+C_p M^{1/p}F_J^{\,1-1/p},
 \qquad F_J=\int Jh.                                  \tag{IAT11}
\]
The stable far tail gives the first term. A native cap \(M\lesssim\alpha^{-1}\) would produce a sublinear \(\alpha^{-1/p}\) debit after a uniform actual-law \(F_J\) budget. No such \(L^p\) adjoint property is asserted for every invariant kernel, and no geometric fan-defect lower bound is deduced.

There is also a precise subcritical positive statement. Suppose \(0<\sigma<1\), \(K\) satisfies the global stable upper bound, and one fixed velocity weight satisfies
\[
 0<m_-\le m\le m_+,\qquad \mathcal L^*m=0
\]
distributionally. Detailed balance is unnecessary in this range. For a compact smooth \(\psi\),
\[
 \mathcal L^*(m\psi)(v)
 =\int m(v-w)[\psi(v-w)-\psi(v)]K(v-w,v)\,dw.           \tag{IAT12}
\]
The right side converges absolutely at small marks because its first difference is \(O(|w|)\), giving the radial integral \(\int_0^1r^{-\sigma}dr<\infty\). Its large-distance tail is bounded by \(CJ\). Therefore
\[
 |\mathcal L^*(m\psi)(v)|\le C_\psi J(v).
\]
To justify IAT12 without assuming truncated invariance, take finite cutoffs, subtract \(\psi\mathcal L_\delta^*m\), pass the absolutely convergent commutator to the limit, and use the stated distributional invariance only in the remaining term. Full-tail duality follows under FRT's growth and integrability hypotheses. This extends FRT's fixed-weight receiver estimate to every such invariant row when \(\sigma<1\). A weight depending on time or position would still require its separate transport debit.

The unrestricted target provides neither a common invariant weight nor these extra receiver estimates. The remaining all-kernel task is still to use the actual two-sided original source over spacetime, or another exact mechanism, to pay the off-contact receiver collision term and relate that payment to actual endpoint communication.
