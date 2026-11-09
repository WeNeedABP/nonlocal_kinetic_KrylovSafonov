# Power forward-action quotients: an entropy estimate and the exact signed radius gate

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: PQM. Status: auxiliary analytic inequality and explicit
normalization/variation tests; independent audit requested. The native
occupation and unrestricted target conclusions remain open.

The intended analytic use concerns an explicitly retained receiving or
coarsely observed population, or a spatial occupation argument with its
native hypotheses. It cannot be an unrestricted ordinary full-phase
\(L^s\) occupation theorem: the inherited RLO/AVS/KCR examples have
singular velocity and full-phase occupation even with independent smooth
initial position. All densities below are the specified Gaussian copied
ones; no uniform unsmoothing limit is asserted.

## 1. Absolute power cost at one fixed full forward action

Fix \(1<s<2\), a positive smooth density \(p\in L^1\cap L^s\), and
a feasible full forward action \(F=L_k^*p\) for an even row in
\([\lambda,\Lambda]\). Let \(\Pi=\varpi\nu\) be one positive even
probability mark measure, with \(\varpi>0\) almost everywhere. Define
\[
 H_s(p)=\int p^s,\qquad
 E_\Pi(p,F)=\min_{L_\kappa^*p=F}
                \int p(z)^s\int\kappa(z,w)^2\Pi(dw)dz.\tag{PQM1}
\]
The constraint is the FULL distributional forward action, including all
marks. The objective is ABSOLUTE, not relative to an additive reference.
The even structural box is retained. Weak-* compactness and strict
convexity give a unique minimizer, as in FQM, and
\[
                         \lambda^2H_s\le E_\Pi\le\Lambda^2H_s.
                                                               \tag{PQM2}
\]

The perspective \(\Phi_s(p,q)=q^2p^{s-2}\) is jointly convex for
\(1<s<2\). A common phase convolution maps a feasible flux to
\(p_g\kappa_g=(p\kappa)*g\), preserves the full forward action, and
contracts the objective. Thus the MINIMIZED value contracts as well.
For Gaussian copying with covariance \(2\theta A\), its de Bruijn
inequality uses the exact Hessian density
\[
 \mathcal G_A(p,\kappa;w)
 =\int\!\left\{2p^s|\nabla\kappa+(s-1)\kappa\nabla\log p|_A^2
 +(s-1)(2-s)p^s\kappa^2|\nabla\log p|_A^2\right\}dz.   \tag{PQM3}
\]
Writing \(p_\theta=S_\theta p\), \(F_\theta=S_\theta F\), and
\(\kappa_\theta\) for the minimizer, one has almost everywhere
\[
             -\partial_\theta E_\Pi(p_\theta,F_\theta)
                      \ge\int\mathcal G_A(p_\theta,\kappa_\theta;w)
                                                        \Pi(dw).\tag{PQM4}
\]
Equivalently the integrated Hessian is bounded by the endpoint loss.
The proof propagates a minimizing flux as a competitor, differentiates
that heat evolution, and uses weak-gradient lower semicontinuity; it
does not differentiate the minimizer. The existence/measurability
argument in FQM applies with the finite weight \(p^s\Pi\).

These facts concern an analytic representative of a KNOWN forward
action. No process with the minimizing row is needed to test that
action against an entropy. Replacing an actual source law by the
minimizer would require separate law/source arguments and is not done.

## 2. An exact physical collision-current estimate

Put \(f=p^{s/2}\), and let \(\nabla_v\) denote physical velocity
derivatives. Define
\[
 \mathcal D_R(f)=\int dz\int_{|w|\le R}
                           |f(z+(0,w))-f(z)|^2\nu(dw),
\]
\[
 B_\Pi(R)=\operatorname*{ess\,sup}_{0<|w|\le R}
                           \frac{|w|^2}{\varpi(w)}.    \tag{PQM5}
\]
The entropy collision current is the literal full-action pairing
\(C_s(p,F)=s\langle F,p^{s-1}\rangle\). For an admitted entropy test,
\[
 \begin{split}
 C_s(p,F)\le{}&-\frac{\lambda(s-1)}s\mathcal D_R(f)\\
 &+C_{s,\lambda,\Lambda}B_\Pi(R)
          \int\mathcal G_v(p,\kappa;w)\Pi(dw)\\
 &+(s-1)(\Lambda-\lambda)\nu(|w|>R)H_s(p),
 \end{split}                                                 \tag{PQM6}
\]
where \(\kappa\) can be the minimizer and \(\mathcal G_v\) is PQM3
with the velocity Euclidean metric. The constant in the middle term
can be chosen bounded for \(1<s\le3/2\), at fixed structural bounds.
No small \(s-1\) factor is claimed in front of that final middle term.
If \(B_\Pi(R)=\infty\), the statement is only vacuous.

Here is a proof preserving the negative entropy term. On each finite
mark annulus, translation and evenness give
\[
 C_{s,\le R}=-\frac s2\int\!\int_{|w|\le R}
             \Delta_w(p\kappa_w)\,\Delta_w(p^{s-1})\,d\nu\,dz.
                                                               \tag{PQM7}
\]
Write the endpoint densities as \(a,b\), and set
\(D=(a-b)(a^{s-1}-b^{s-1})\). If
\(\max(a,b)>2\Lambda\min(a,b)/\lambda\), the structural box gives
\(\Delta(p\kappa)\Delta(p^{s-1})\ge\lambda D/2\).
Otherwise the densities are structurally comparable, and
\[
 \frac{a^{s-1}-b^{s-1}}{a-b}
          \le C_{\lambda,\Lambda}(s-1)(a+b)^{s-2},
                         \qquad 1<s\le3/2.
\]
Use
\(\Delta(p\kappa)=\bar\kappa\Delta p+\bar p\Delta\kappa\),
with arithmetic endpoint means, and Young's inequality. Both cases yield
\[
 C_{s,\le R}\le-\frac{s\lambda}{4}\int D\,d\nu\,dz
       +C_{\lambda,\Lambda}(s-1)
          \int(a+b)^s|\Delta_w\kappa_w|^2d\nu\,dz.    \tag{PQM8}
\]
The retained negative term dominates the first term of PQM6 because
\(D\ge4(s-1)|a^{s/2}-b^{s/2}|^2/s^2\).

Let \(g_w=f\kappa_w\). Elementary endpoint algebra gives
\[
 (a+b)^s|\Delta\kappa_w|^2
           \le C_s\{ |\Delta g_w|^2+\Lambda^2|\Delta f|^2\}.
\]
The translation Sobolev inequality
\(\|\Delta_w u\|_2^2\le|w|^2\|\nabla_vu\|_2^2\) then applies.
The exact Hessian PQM3 controls
\[
 (s-1)\bigl(\|\nabla_vg_w\|_2^2
                         +\Lambda^2\|\nabla_vf\|_2^2\bigr)
                         \le C_{\lambda,\Lambda}\mathcal G_v(p,\kappa;w)
                                                               \tag{PQM9}
\]
uniformly for \(1<s\le3/2\). To check the constants, write
\(u=\nabla\kappa+(s-1)\kappa\nabla\log p\). Then
\(\nabla g_w=p^{s/2}[u+(2-s)\kappa\nabla\log p/2]\),
and \(\nabla f=(s/2)p^{s/2}\nabla\log p\); the two positive terms in
PQM3 and \(\kappa\ge\lambda\) prove PQM9. Combining these facts with
\(|w|^2\nu\le B_\Pi(R)\Pi\) proves the core estimate.

The tail keeps an additional useful small-power factor. Young gives
\(sxy^{s-1}\le x^s+(s-1)y^s\). Apply it before integrating the
incoming row. The exact upper tail expression is
\[
 C_{s,>R}\le(s-1)\int p(z)^s\int_{|w|>R}
       [\kappa(z-(0,w),w)-\kappa(z,w)]\nu(dw)dz
 \le(s-1)(\Lambda-\lambda)\nu(|w|>R)H_s.               \tag{PQM10}
\]
No receiving symmetry is used. This proves PQM6.

For positive Gaussian convolutions of finite measures, the entropy
tests are legitimate by bounded smooth approximations. Powers
\(p^{s-1}\) have bounded first two derivatives: Gaussian derivative
estimates followed by Holder yield \(|D^jp|\le C_a p^a\) for every
fixed \(a<1\), and choose \(a\) sufficiently close to one. Finite
annuli establish PQM7; if the Hessian energy is finite, PQM8--9 justify
the small-mark limit. If it is infinite the upper estimate is vacuous.
Spatial cutoffs remove the compact-test restriction in the full forward
constraint. Thus the use of a minimizing representative preserves the
actual entropy pairing, not merely a formal Fourier coefficient.

## 3. What the Gaussian amplitude pays, and the critical mark weight

For a positive definite phase covariance \(A\), let
\(S_v=A_{vv}-A_{vx}A_{xx}^{-1}A_{xv}\). The matrix inequality
\(|\nabla_vu|^2\le\|S_v^{-1}\||\nabla_zu|_A^2\) gives
\[
 C_s\le-\frac{\lambda(s-1)}s\mathcal D_R(f)
       +C B_\Pi(R)\|S_v^{-1}\|[-\partial_\theta E_\Pi]
       +C(s-1)R^{-\sigma}H_s.                           \tag{PQM11}
\]
For the kinetic Gaussian covariance at physical scale \(h\), the
velocity Schur complement is a structural multiple of
\(h^{2/\sigma}I\). Taking \(R=h^{1/\sigma}\), the critical
coefficient \(h^{-1}\) in the middle term requires
\[
                              B_\Pi(R)\le C R^{2-\sigma}.\tag{PQM12}
\]
No FIXED finite \(\Pi\) can satisfy PQM12 at every small radius.
Indeed each disjoint dyadic annulus would have
\[
 \Pi(R/2<|w|\le R)\ge B_\Pi(R)^{-1}
       \int_{R/2<|w|\le R}|w|^2\nu(dw)\ge c>0,
\]
contradicting finite total mass. This exact normalization fact survives
the use of a full-action minimizing row.

For example \(\varpi(w)\asymp|w|^\beta\) near zero with
\(\sigma<\beta\le2\) gives \(B_\Pi(R)\asymp R^{2-\beta}\),
and therefore a coefficient \(h^{-\beta/\sigma}\), more singular
than \(h^{-1}\). A critical power divided by an integrable logarithmic
weight gives the corresponding logarithmic loss. This is a limitation
of a fixed-weight payment, not yet a proof that every different
full-action potential fails.

## 4. An exact non-forward-null test of the fixed-weight critical bound

Here the normalization limitation is visible in the minimized value
itself, rather than only in the sufficient bound PQM11. Work on the
velocity torus with normalized Haar measure, retaining the full real
stable mark measure. Fix an even annulus
\(A=\{1/2<|u|<1\}\), let
\(\psi_A=\int_A(1-\cos u)\nu(du)>0\), and choose a small fixed
\(\delta>0\). For an integer \(n\), write \(A_n=A/n\), and put
\[
 p_n(v)=1+\varepsilon_n\cos(nv),\qquad
 k_n(v,w)=\lambda+
       \delta\frac{1-\cos(nv)}{p_n(v)}1_{A_n}(w).       \tag{PQM13}
\]
Take \(\varepsilon_n\le1/2\) and \(4\delta\le\Lambda-\lambda\).
These are positive common rows in the same structural interval. Their
full forward action is
\[
 F_n=n^\sigma[\delta\psi_A-\lambda c_\sigma\varepsilon_n]
                                                        \cos(nv),\tag{PQM14}
\]
where \(c_\sigma=\int(1-\cos w)\nu(dw)\). This action is NONZERO.
It is not a KJN forward-null perturbation that the quotient may erase.
The finite-annulus perturbation of the stable floor has an actual torus
jump realization by bounded proposal thinning.

At Gaussian covariance \(2a/n^2\), for fixed
\(0<a_0<a_1<\infty\), write \(\eta_a=e^{-a}\). The copied pair is
\[
 p_{n,a}=1+\varepsilon_n\eta_a\cos(nv),\qquad
 F_{n,a}=\eta_a F_n.
\]
The full entropy current, with every baseline negative contribution
retained in PQM14, satisfies for all sufficiently small \(\varepsilon_n\)
\[
                    C_s(p_{n,a},F_{n,a})
                  \ge c_{s,\delta,a_0,a_1}\varepsilon_n n^\sigma.
                                                               \tag{PQM15}
\]
Indeed \(\int\cos u(1+b\cos u)^{s-1}du\) has derivative at least a
positive multiple of \(s-1\) for \(0\le b\le1/2\); its value at
zero is zero. This proves PQM15 directly.

For ANY fixed positive finite probability weight \(\Pi\), the exact
copied feasible row is
\[
 \kappa_{n,a}(v,w)=\lambda+
       \delta\frac{1-\eta_a\cos(nv)}{p_{n,a}(v)}1_{A_n}(w).
\]
It still lies in the same structural interval. Thus its MINIMIZED
absolute power value obeys
\[
 \lambda^2H_s(p_{n,a})\le E_\Pi(p_{n,a},F_{n,a})
       \le\lambda^2H_s(p_{n,a})+C\Pi(A_n).              \tag{PQM16}
\]
Convex contraction makes the amplitude loss nonnegative, while PQM16
and Taylor's formula on \([1/2,3/2]\) give
\[
 0\le E_\Pi(a_0)-E_\Pi(a_1)
          \le C_s[(s-1)\varepsilon_n^2+\Pi(A_n)].       \tag{PQM17}
\]
Because \(\Pi(A_n)\to0\), choose
\(\varepsilon_n=\sqrt{\Pi(A_n)}\), reducing finitely many initial
terms if necessary. Then the normalized integral of the true current
in PQM15 is of order \(\sqrt{\Pi(A_n)}\), whereas the entire minimized
amplitude loss is \(O(\Pi(A_n))\). Hence no structural inequality
\[
 n^{-\sigma}\int_{a_0}^{a_1}C_s(p_{n,a},F_{n,a})da
                 \le C[E_\Pi(a_0)-E_\Pi(a_1)]          \tag{PQM18}
\]
holds for this fixed-weight quotient. The full density jump entropy is
only \(O_s(\varepsilon_n^2n^\sigma)\), so retaining or subtracting
any fixed multiple of its normalized value does not repair PQM18.
Outside \(A_n\) the row is exactly the stable floor; its actual tail
contribution is already included in PQM14, not replaced by a positive
tail estimate.

This is a periodic instantaneous method test, with an actual torus law.
It is not a Euclidean kinetic native family or a counterexample to an
occupation estimate that retains additional physical-time terms.

## 5. A critical radius-dependent weight and its rigorous signed envelope

Let \(\gamma=2-\sigma\), and normalize
\[
 m_R(dw)=\frac{2-\sigma}{|\mathbb S^{d-1}|}
                R^{\sigma-2}|w|^2 1_{|w|\le R}\nu(dw).
\]
Fix \(0<\eta<1\) and a positive probability weight \(\Pi_*\), and use
\[
                          \Pi_R=(1-\eta)m_R+\eta\Pi_*.\tag{PQM19}
\]
The fixed positive component gives uniqueness on all marks, while
\(B_{\Pi_R}(R)\le C(1-\eta)^{-1}R^{2-\sigma}\). Thus PQM11 now
has the desired critical amplitude factor. Its potential, however,
varies with radius.

At FIXED \((p,F)\), put \(E_R=E_{\Pi_R}(p,F)\). A signed envelope
can be proved without assuming a radial trace of a selected minimizer.
For \(0<R<S\), write \(a=(R/S)^\gamma\). The measure identity is
\[
               \Pi_S=a\Pi_R+(1-a)\widetilde\Pi_{R,S},\tag{PQM20}
\]
where \(\widetilde\Pi_{R,S}\) is the probability mixture of \(\eta\Pi_*\)
and the normalized new annulus with weight \(1-\eta\). Applying this
identity first to an arbitrary feasible row and then to a minimizer
at \(R\) proves the two exact inequalities
\[
 aE_R+(1-a)\lambda^2H_s\le E_S
                         \le aE_R+(1-a)\Lambda^2H_s.  \tag{PQM21}
\]
Consequently \(E_R\) is locally Lipschitz in \(\log R\), and almost
everywhere
\[
 -\gamma(E_R-\lambda^2H_s)
       \le R\partial_RE_R
       \le\gamma(\Lambda^2H_s-E_R).                   \tag{PQM22}
\]
In particular \(R^\gamma(E_R-\lambda^2H_s)\) is nondecreasing.
The lower bound retains the positive boundary's baseline cancellation:
it is the EXCESS above \(\lambda^2H_s\), not the full potential, that
can produce the adverse normalization term. Equivalently one can write
\(R\partial_RE_R=\gamma(\mathcal B_R-E_R)\), with a measurable
\(\mathcal B_R\in[\lambda^2H_s,\Lambda^2H_s]\). No pointwise formula
for a rough optimizer on the sphere \(|w|=R\) is assumed.

## 6. The signed radius drop cannot be paid pointwise by core density entropy

Use the same periodic construction with \(p\equiv1\), and prescribe
\[
                         F_n=A n^\sigma\cos(nv),
                  \qquad A=\delta\psi_A>0.             \tag{PQM23}
\]
It is produced by
\(k=\lambda+\delta(1-\cos nv)1_{A_n}\), in the fixed structural box.
For every candidate \(\kappa\), set \(h=\kappa-\lambda\in[0,D]\),
\(D=\Lambda-\lambda\). The full forward constraint tested against
\(\cos(nv)\) gives
\[
 \left|\int dv\int h(v,w)\cos(nv)(1-\cos nw)\nu(dw)\right|
                                                   =A n^\sigma/2.
\]
At \(R=L/n\), the outer part is at most
\(2D\nu(|w|>R)\le C D n^\sigma L^{-\sigma}\). Choose a sufficiently
large FIXED \(L\) so that this is at most \(A n^\sigma/4\).
On the core use \(1-\cos nw\le n^2w^2/2\). It follows that
\[
             \int dv\int h(v,w)m_{L/n}(dw)
                                      \ge c A L^{\sigma-2}>0.
\]
Since \(\kappa^2-\lambda^2\ge2\lambda h\), every feasible row has
\[
                        E_{L/n}-\lambda^2\ge c_*>0,   \tag{PQM24}
\]
where \(c_*\) is independent of \(n\) and every \(1<s<2\).
At \(R=1\), the explicit annular candidate instead gives
\[
                0\le E_1-\lambda^2
                    \le C[n^{\sigma-2}+\Pi_*(A_n)]\longrightarrow0.
                                                               \tag{PQM25}
\]
Hence this SAME fixed \((p,F_n)\) quotient has a genuine negative
radius variation of at least \(c_*/2\) between \(L/n\) and one, for
large \(n\). Every density core entropy \(\mathcal D_R(p^{s/2})\) is
identically zero, since \(p=1\).

Thus the signed envelope is useful and sharper than absolute variation,
but its adverse excess cannot be absorbed POINTWISE by the retained
negative density entropy, even after minimization and even as \(s\)
approaches one. This example has nonzero forward action; the physical
density therefore changes at the next time. A genuinely temporal
balance could pay that change. The example does not refute such a
balance, and it does not claim a stationary native history.

## 7. Exact continuation gate

The positive analytic output is PQM6/PQM11: a full-action power
minimizer pays the physical copied collision current, with a retained
negative core entropy and an \(O(s-1)\) tail clock. A fixed finite mark
weight fails the critical amplitude payment even after quotienting,
as PQM13--18 show. The radius-dependent weight restores that factor
and has the signed envelope PQM21--22; its adverse excess still needs
a PHYSICAL-TIME or other native payment, beyond pointwise core entropy.

For a time-varying actual phase density, kinetic transport must also be
kept. If the Gaussian covariance is \(2A(t)\), then exactly
\[
 (\partial_t+v\cdot\nabla_x)(\mu_t*g_{A(t)})
 =F_t*g_{A(t)}+\dot A:D^2p
          -2\sum_{j,k}A_{v_j,z_k}\partial_{x_j}\partial_{z_k}p.
                                                               \tag{PQM26}
\]
The chosen kinetic observation may cancel or reorganize these terms;
PQM6 does not discard them. The full forward-action constraint is kept
throughout, and no minimizing row is substituted into the original
source/POSTfuture law.

FQM (`adf32f4b731ff034355e5b2afb07989ad928c2c3`) supplies the quotient
architecture; FQS (`7bcbec636dcbc3e14fd894529466f6a7068a99f7`) concerns
the distinct exponent-one colored obstruction. KSE,
`research/2026-11-05-native-overlap/notes/krylov_jump_small_power_entropy_factor_ledger.md`,
blob `833166041517a299f3d810c43cb90c184d5ee06b`, and UCD, blob
`3c32b8cfb5197d9709bdf2d68bedab600fa6c427`, were read completely:
their inherited small-power/scale-sum cautions remain in force.
The new tests here use a NONZERO full forward action and therefore do
not reuse KJN as a claim against the minimized quotient.

For the occupation scope, RLO,
`research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, and KCR,
`research/2026-11-05-native-overlap/notes/krylov_jump_coarse_fractional_smoothing_criterion.md`,
blob `6e00719a9c40c373e326cdeb74fe7d4c7ca93376`, were read completely.
KCR already records the actual singular-phase/smooth-independent-position
proper class and the distinction between a coarse smoothing sum and a
false full-density premise. These are inherited scope guards, not new
counterexamples in this note.
