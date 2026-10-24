# Bessel flux probes: arbitrary priors versus actual free laws

**Status: written, self-checked auxiliary results; independent audit pending.** These calculations concern the exact linear Bessel flux, not an arbitrary small drift. BF1–BF2 show that an estimate uniform over arbitrary instantaneous priors cannot replace the physical-time argument. BF3–BF4 give positive physical-time mechanisms. No result here settles the actual full-class stopped-law criterion PP5.4.

Read/verified dependencies: `bessel_potential_bridge.md` blob `ec1a7315d199f68aac831d57d81caf6d6eebdcc7`, `projected_potential_bridge.md` blob `97f18f53ff0425574eb01974ecea36dc177a4be7`, `posterior_flux_probe.md` blob `26cb7e2ec49db412fa3fbc9bc643ca8f4e638fbf`, and `scalar_entropy.md` blob `b38f928464bd6784d3904bd2f47507a0cd29cb7c`. The global score estimate used only in BF4 is the checked S7/N13 interface in `source_checks.md`, blob `0431ed1fe2049231618fa32c3eb9c891c7ec61e6`.

Throughout d=1, `1<sigma<2`, `beta=2-sigma`, `J_beta=(1-partial_vv)^(-beta/2)`, and `R=(1-partial_vv)^(-1)`. Let S_h be the triangular convolution whose exponent is

\[
 \Phi_h(k,l)=c c_{1,\sigma}\int_0^h(1-r/h)|l-rk|^\sigma\,dr,
 \qquad c>0.
\]

For a positive prior mu put `p_h=S_h J_beta mu` and

\[
 \mathcal B_h(\mu)
 =\beta\int\partial_v Rp_h\,\partial_x\log(1+p_h),
 \qquad
 I_\epsilon(\mu)=\int_\epsilon^1\mathcal B_h(\mu)\,dh.
 \tag{BF0.1}
\]

## BF1 — An exact periodic arbitrary-prior calculation

On the phase torus with normalized Haar measure, take

\[
 \mu_k=1+a\cos(kx+lv),
 \qquad 0<a<1,\quad l\in\mathbb N\text{ fixed},\quad k\in\mathbb N.
\]

Here J_beta, R and S_h mean their periodic Fourier multipliers; no periodic kinetic flow is being asserted. Then

\[
 p_h=1+B_h\cos(kx+lv),\qquad
 B_h=a(1+l^2)^{-\beta/2}e^{-\Phi_h(k,l)}.
\]

Direct integration over one phase gives the exact identity

\[
 \mathcal B_h(\mu_k)
 =\frac{\beta kl}{1+l^2}
       \left(2-\sqrt{4-B_h^2}\right)>0.
 \tag{BF1.1}
\]

Indeed the two differentiated factors are `-l B_h sin(theta)/(1+l^2)` and `-k B_h sin(theta)/(2+B_h cos(theta))`; use

\[
 \frac1{2\pi}\int_0^{2\pi}
 \frac{B^2\sin^2\theta}{2+B\cos\theta}\,d\theta
 =2-\sqrt{4-B^2}.
\]

Set `a_sigma=sigma/(1+sigma)` and

\[
 \kappa=\frac{c c_{1,\sigma}}{(1+\sigma)(2+\sigma)}.
\]

For h=`t k^(-a_sigma)`, the exponent tends to `kappa t^(1+sigma)`. Moreover `Phi_h(k,l)>=c_1 k^sigma h^(1+sigma)`, by the positive minimum of the affine-function integral after rescaling. Consequently, for any `epsilon_k k^(a_sigma)->0`, dominated convergence yields

\[
 k^{-1/(1+\sigma)}I_{\epsilon_k}(\mu_k)
 \longrightarrow
 \frac{\beta l}{1+l^2}\int_0^\infty
 \left[2-\sqrt{4-a^2(1+l^2)^{-\beta}
                     e^{-2\kappa t^{1+\sigma}}}\right]dt>0.
 \tag{BF1.2}
\]

The entropy of every p_h stays bounded, since `0<=p_h<=1+a`. Thus no uniform bound `I_epsilon<=theta H(p_epsilon)+C` is available for this class of periodic arbitrary priors, even with the exact special flux and fixed beta>0.

## BF2 — The same obstruction for compact probability priors on real phase space

The periodic diagnostic has a real-space version: there are smooth probability densities mu_k supported in a single fixed compact subset of `(-1,1)^2`, uniformly bounded in L-infinity, and `epsilon_k->0`, such that

\[
 I_{\epsilon_k}(\mu_k)\geq c k^{1/(1+\sigma)}
 \quad\text{for sufficiently large }k,
 \qquad
 \sup_k\mathscr H(S_{\epsilon_k}J_\beta\mu_k)<\infty.
 \tag{BF2.1}
\]

Here and below k ranges along a sequence of positive frequencies, not necessarily all integers.

Choose fixed nonnegative smooth compact probability densities a(x), b(v) supported inside `(-1/2,1/2)`. Arrange that `hat a(k)=0` on an unbounded arithmetic sequence: for example convolve a normalized indicator of a sufficiently short centered interval with a still shorter smooth probability bump. Fix `0<delta<1`, and choose l>0 later. Set

\[
 \mu_k(x,v)=a(x)b(v)[1+\delta\cos(kx+lv)].
 \tag{BF2.2}
\]

The Fourier zero gives mass exactly one. Positivity, common compact support, and the uniform L-infinity bound are immediate. Define

\[
 B=J_\beta b,\quad C=J_\beta(be^{ilv}),\quad D=\partial_v RC.
\]

All three functions are smooth rapidly decreasing, and `|C|<=B` by positivity of J_beta. For fixed t>0 put `h=t k^(-a_sigma)` and `q(t)=exp(-kappa t^(1+sigma))`. The fixed-frequency Fourier multiplier limit gives

\[
 S_hJ_\beta\mu_k
 =aB+\delta\operatorname{Re}
       [e^{ikx}q(t)aC]+o(1),
 \tag{BF2.3}
\]

with the analogous limits for `partial_v R` and for `k^(-1)partial_x`; the remainders tend to zero in both L2 and L-infinity in the forms needed in the flux product. To verify this directly, write the positive-frequency component as `e^(ikx) U_(k,t)` in Fourier variables (zeta,eta). Its multiplier is `exp[-Phi_h(k+zeta,eta)]`, which tends to q(t) for each fixed pair. The Fourier transforms of a and C are rapidly decreasing, so dominated convergence proves the assertions. The zero-frequency component tends to aB. Denominators in the flux are at least one.

Average the fast phase in x. The baseline contribution has zero phase average because it multiplies a full phase derivative of a logarithm. The remaining limit is

\[
 \lim_{k\to\infty}k^{-1}\mathcal B_{t k^{-a_\sigma}}(\mu_k)
 =G(t)
 :=\beta\delta^2q(t)^2\int a(x)^2
       \operatorname{Im}(D(v)\overline{C(v)})
       W(1+a(x)B(v),a(x)\delta q(t)|C(v)|)\,dx\,dv,
 \tag{BF2.4}
\]

where

\[
 W(A,E)=\frac1{2\pi}\int_0^{2\pi}
          \frac{\sin^2\theta}{A+E\cos\theta}\,d\theta
       =\frac1{A+\sqrt{A^2-E^2}}.
\]

Phase averaging is justified, for example, by the absolutely convergent Fourier series in the phase: `E/A<=delta<1`, and all nonzero modes vanish by the Riemann–Lebesgue lemma. Products are integrable by the L2 bounds. Uniformly in x,v,t and l,

\[
 0<w_0:=\frac1{2(1+\|a\|_\infty\|b\|_\infty)}
 \leq W\leq1.
\]

For large l, elementary Fourier splitting at `|eta-l|=l/2` gives

\[
 C=e^{ilv}\{l^{-\beta}b+O_{L^2\cap L^\infty}(l^{-\beta-1})\},
 \qquad
 D=e^{ilv}\{i l^{-\beta-1}b
                   +O_{L^2\cap L^\infty}(l^{-\beta-2})\}.
 \tag{BF2.5}
\]

On the inner region these are the first-order expansions of the smooth multipliers `(1+eta^2)^(-beta/2)` and `i eta(1+eta^2)^(-1-beta/2)`; the outer contribution is smaller than any required inverse power because hat b is Schwartz. Thus

\[
 \operatorname{Im}(D\overline C)
 =l^{-1-2\beta}b^2+O_{L^1}(l^{-2-2\beta}).
\]

Choose l fixed and sufficiently large. The bounds on W imply `G(t)>=c q(t)^2>0` for every t>=0, and also `|G(t)|<=C q(t)^2`. This choice does not depend on k or t.

For completeness the passage from a fixed t to the full h integral has a uniform domination. Write `p_h=p_h^0+O_h`, where `p_h^0=S_h(aB)` and O_h is the modulated component. The exponent bound `Phi_h(xi,eta)>=c h^(1+sigma)|xi|^sigma`, followed by a split at `|xi|=k/2`, gives for every fixed N

\[
 \|O_h\|_2+\|O_h\|_\infty
 \leq C e^{-c k^\sigma h^{1+\sigma}}+C_N k^{-N},
 \qquad
 \|\partial_xO_h\|_2
 \leq C k e^{-c k^\sigma h^{1+\sigma}}+C_Nk^{-N}.
 \tag{BF2.6}
\]

The rapidly decreasing Fourier transform of a pays for the low-xi region. The fixed baseline p_h^0 has uniform L2 bounds for its x derivative and its `partial_v R` derivative. The multiplier norm of `partial_v R` on L2 is at most 1/2. Expanding the flux difference and using denominators at least one therefore yields

\[
 |\mathcal B_h(\mu_k)-\mathcal B_h(ab)|
 \leq C(k+1)e^{-c k^\sigma h^{1+\sigma}}+C_Nk^{-N}.
 \tag{BF2.7}
\]

For the denominator-difference term use `|1/(1+p_h)-1/(1+p_h^0)|<=|O_h|`. The baseline flux is uniformly bounded in h. Rescaling h and applying dominated convergence to BF2.4/BF2.7 proves

\[
 k^{-1/(1+\sigma)}I_{\epsilon_k}(\mu_k)
 \longrightarrow\int_0^\infty G(t)dt>0
\]

whenever `epsilon_k k^(a_sigma)->0`; take, for example, `epsilon_k=k^(-2)`. Finally J_beta and S_h are probability convolutions, so all p_h are bounded by the same L-infinity bound as mu_k and have mass one. Their entropies are uniformly bounded. This proves BF2.1.

**Exact limitation.** BF2 uses an arbitrary prior at one physical time. Holding that prior fixed over a time interval does not make it an admissible forward law with uniformly bounded source. The result does not refute PP5.4, which integrates the actual physical evolution. It shows why such evolution cannot be discarded in a proof of that inequality.

## BF3 — Frequency transport pays the flux of one free mode

For the constant-coefficient kinetic stable equation on real phase space, the bounded positive plane-wave solution

\[
 \mu_t=1+A(t)\cos(kx+\eta(t)v),\qquad
 \eta(t)=l-kt,
 \quad
 A(t)=a\exp\left[-a_0c_{1,\sigma}
                         \int_0^t|l-kr|^\sigma dr\right]
\]

has infinite total mass; the following calculation is explicitly a per-phase diagnostic, not a probability-law theorem. For its smoothed Bessel potential the phase-averaged flux equals

\[
 \frac{\beta k\eta(t)}{1+\eta(t)^2}
 G_0\left(A(t)(1+\eta(t)^2)^{-\beta/2}
                 e^{-\Phi_h(k,\eta(t))}\right),
 \qquad G_0(r)=2-\sqrt{4-r^2}.
 \tag{BF3.1}
\]

Assume k>0. If l<=0 the flux is nonpositive at every t>=0. If l>0 its positive part is confined to t<l/k. Since `G_0(r)<=C r^2`, the substitution `eta=l-kt` gives, uniformly in k,l,h and the horizon,

\[
 \int_0^T(\mathcal B_h(t))_+dt
 \leq C a^2\beta\int_0^\infty
             \frac{\eta}{(1+\eta^2)^{1+\beta}}d\eta
 =\frac{Ca^2}{2}.
 \tag{BF3.2}
\]

Integrating h over any subinterval of (0,1) preserves that bound. Stable damping was not needed for this estimate. The exact useful structure is that transport moves the velocity frequency through the finite logarithmic variation budget of the Bessel multiplier. This explains, in a concrete case, why the positive arbitrary-prior divergence in BF1 need not persist over physical time.

## BF4 — An absolute flux bound for genuine un-killed free probability laws

Let mu_t be the law of the constant-coefficient kinetic stable process, with any initial probability measure, and with no killing. Then, for `0<T<=1`,

\[
 \int_0^T\int_0^1
 \left|\beta\int\partial_v Rp_h\,
                          \partial_x\log(1+p_h)\right|dh\,dt
 \leq C(d=1,\sigma,a_0,c)\,
       \beta T^{1-1/\sigma}.
 \tag{BF4.1}
\]

Here p_h=S_h J_beta mu_t as before, and no density or entropy of the initial probability enters. This uses the already checked global logarithmic derivative bounds from S7/N13: the free kinetic density k_t satisfies `|partial_x k_t|<=C t^(-1-1/sigma)k_t`, and the triangular density satisfies the corresponding h bound. Their source is Hou–Zhang, arXiv2410.18614v2, Theorem 1.1 and Remark 1.3, whose exact constant-reference interface was independently checked in `source_checks.md`; this note relies on that recorded source check rather than claiming a fresh primary-source audit.

Indeed mu_t is k_t convolved with the deterministically transported initial law. Thus p_h is a convolution containing both k_t and the triangular density, as well as positive probability measures. Either pointwise density-derivative estimate passes through those convolutions, giving

\[
 |\partial_x\log(1+p_h)|
 \leq C\min(t^{-1-1/\sigma},h^{-1-1/\sigma})
 \leq C'(t+h)^{-1-1/\sigma}.
\]

The resolvent R has kernel `e^(-|v|)/2`, whose first derivative has L1 norm one, hence `||partial_v Rp_h||_1<=1`. Therefore the absolute flux is at most `C beta(t+h)^(-1-1/sigma)`. Finally

\[
 \int_0^T\int_0^1(t+h)^{-1-1/\sigma}\,dh\,dt
 =\frac{\sigma^2}{\sigma-1}
   [T^{1-1/\sigma}+1-(T+1)^{1-1/\sigma}]
 \leq\frac{\sigma^2}{\sigma-1}T^{1-1/\sigma},
\]

which proves BF4.1. The displayed estimate has an explicit factor beta, but this note has not verified that the source's score constant stays bounded as sigma tends to two, so it makes no uniform near-local asymptotic claim. Domination of a killed or state-dependent density by a free density would not imply its logarithmic derivative bound, so no such extension is asserted here.

## BF5 — Independent reconstruction of the retained-energy scalar benchmark

The parent worker proposed the following stronger positive benchmark after BF4. This section independently checks its algebra; the main exposition is being maintained in `bessel_flux_analysis.md`. It does not assume a pointwise entropy-gap estimate.

Suppose an existing nonnegative subprobability law solves

\[
 T\mu=A_0(a\mu)+\mathcal S,
 \qquad \lambda\leq a\leq\Lambda,
 \qquad \|\mathcal S\|_{\rm TV}<\infty,
\]

with the finite-source/trace convention of PP3–PP5. Here A0 is the fixed isotropic stable generator, and a is one scalar field independent of the increment. Put `c=lambda/2`, `m=lambda/2`, `M=Lambda-c`, and

\[
 r_h=S_h\mu,\qquad Q_h=S_h[(a-c)\mu],\qquad
 b_h=Q_h/r_h,
 \qquad p_h=J_\beta r_h,\qquad
 \bar b_h=(J_\beta Q_h)/p_h.
\]

Both coefficients lie in [m,M]. Their two auxiliary posterior-variance identities each give a uniform bound for the integrated coefficient energy N_A0, by SE11–SE12. This statement is valid for mass at most one, with lower variance bound zero.

Retain, rather than discard, the physical dissipation and terminal entropy in SE13. Integrating physical time and h, with the PP5 finite-source bound, gives

\[
 \int_\epsilon^1\mathscr H(r_h(T))\,dh
 +\frac m2\int_0^T\int_\epsilon^1 E_{A_0}(r_h)\,dh\,dt
 +\int_0^T\int_\epsilon^1 E_{M_h}(r_h)\,dh\,dt
 \leq C(1+T+\|\mathcal S\|_{\rm TV}).
 \tag{BF5.1}
\]

The initial smoothing entropy has the integrable logarithmic h bound even from a point-mass start, and the source contributes the same integrable logarithm. No initial entropy of mu is required.

For a symmetric translation-invariant generator A, convolution by J_beta contracts E_A. Indeed the pair integrand

\[
 (u'-u)[\log(1+u')-\log(1+u)]
\]

is jointly convex: it is the sum of the two relative-entropy divergences between `1+u` and `1+u'`. Jensen followed by translation invariance proves `E_A(J_beta r)<=E_A(r)`. This applies both to A0 and to the sheared M_h. Jensen also gives `H(p_h(T))<=H(r_h(T))`.

The upper companion to SE10 is

\[
 E_{A_0}(p_h,\bar b_h p_h)
 \leq(M+m/2)E_{A_0}(p_h)
       +\frac1{4m}N_{A_0}(p_h,\bar b_h),
 \tag{BF5.2}
\]

where the left side means the physical bilinear entropy production. For `p'>=p`, write `b'p'-bp=b'(p'-p)+(b'-b)p`, use b'<=M, and apply Young to the last term. The inequality `p^2 Delta log/(p'-p)<=p` gives exactly the coefficient shown. Reverse the roles for the other ordering.

The equation for p_h has the exact Bessel flux. Its physical entropy identity, integrated over the same rectangle, expresses I_epsilon as the terminal-minus-initial entropy, plus the bilinear collision production and E_Mh, minus the finite-source entropy contribution. Drop the nonpositive initial term. Apply BF5.1, Jensen contraction, BF5.2 and the second posterior-variance budget. This proves

\[
 I_\epsilon
 \leq C(1+T+\|\mathcal S\|_{\rm TV}),
 \tag{BF5.3}
\]

uniformly in epsilon and the initial probability. Thus the exact signed flux criterion is established for this scalar-coefficient benchmark without a pointwise-prior bound, in agreement with BF2's obstruction to such a bound.

**Cutoff precision.** Replacing an original scalar `a(z)nu(dw)` by `lambda nu(dw)` below a microscopic cutoff produces two radial profiles, not literally the displayed scalar equation. Its uniform retained-energy estimate requires the already developed finite-partition or separated-profile proof with two labels. The small-jump difference cannot simply be placed in a cutoff-uniform finite measure source. The parent worker is recording that extension separately. BF5 as displayed proves only the stated one-profile scalar law with its bounded finite measure source; it supplies no unrestricted radial closure.
