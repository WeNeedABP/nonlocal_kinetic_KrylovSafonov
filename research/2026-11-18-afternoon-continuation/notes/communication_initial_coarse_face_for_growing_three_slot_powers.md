# COV30 — A genuine initial coarse face for growing three-slot powers

**Version 1, 18 November 2026.** The actual compact initial ensembles admit a positive coarse face for VHP/SGH's growing shifted powers, with an \(O(m/A)\) loss and no \(c^p\) debit. The proof uses a bounded-likelihood output core at PHYSICAL TIME ZERO. It does not flatten an evolved native law or estimate later conditional heights.

This is a refinement of LHC28 (`0b8fd498fd8458e503a34f96b17d8a9e6a24310c`; audit `d51512823f4cf5f6a404f411d0a97dfbbb455663`), together with the exact VHP30 risk (`3ceca443914ede5043cb4bc14407d4ab7cf0c9e7`). Root proposed applying LHC to this initial coarse-face question.

## 1. Exact initial input and fixed horizon order

Let the original initial tagged measures \(\mu_i^\alpha\), \(i=0,1\), be supported in one fixed compact phase set \(|x|+|v|\le R_0\). Suppose
\[
 \pi_i^\alpha=\mu_i^\alpha(1)\longrightarrow\pi_i>0,
 \qquad \pi_0+\pi_1=1,
 \qquad
 \sum_i\int H_0^+\,d\mu_i^\alpha\le C_{\rm init}\alpha .
 \tag{1}
\]
Here \(H_0\) is the actual initial FOLDED height. The prescribed CPB near-bit input implies (1), since
\[
 \min(U_\alpha,1-U_\alpha)_+
       \le |U_\alpha-I|.
\]
The labels and their height dependence may be completely irregular within the initial compact set.

Any initial gate/filter used here is already included in \(\mu_i^\alpha\). For example, a legal initial filter deleting mass \(o(1)\) in each color preserves the positive limits \(\pi_i\), and deleting inputs cannot increase the unnormalized positive-height moment. Such filtering is at birth, with no future survival condition. If instead an exact initial population secant is retained in a current ledger, that secant remains separate.

Fix the SMALL structural Gaussian amplitude \(\theta>0\) required by DFG. Choose a large but FIXED number \(H_{\rm c}\), and let the prospective horizon satisfy
\[
 T\in[H_{\rm c},2H_{\rm c}].
\]
At physical time \(t=0\), the exact forecast signal is
\((x+Tv,v)\). LHC's Gramian computation gives
\[
 \left|\Gamma_T^{-1/2}(x+Tv,v)\right|
 \le C_{\theta,d,\sigma}R_0 H_{\rm c}^{-1/\sigma}
 =:\eta_{H_{\rm c}} .
 \tag{2}
\]
The \(Tv\) shear is included in this estimate.

The original law used for subsequent currents is constructed on the fixed strip \([0,2H_{\rm c}+1]\), with the CPB future buffer. The same law and initial measures are used for every \(T\) in this band. Choosing a large observation age in (2) does not evolve the initial prior.

## 2. A fixed output core has uniformly bounded likelihood ratios

First use the pure Gaussian observation and standardize its covariance. Its density is \(\varphi(y)\). On a fixed ball \(B_R\), (2) gives
\[
 \frac{\varphi(y-m(z))}{\varphi(y)}
 =\exp\{y\cdot m(z)-|m(z)|^2/2\}
 \in[1-\delta,1+\delta]
 \tag{3}
\]
once \(H_{\rm c}\) is sufficiently large, uniformly in the initial state and \(T\). Here \(0<\delta<1/4\) is fixed first.

The same claim holds for SGP's Gaussian plus rare independent Poisson seed, without enlarging the Gaussian amplitude. In these standardized coordinates write its density as
\[
 k_\zeta(y)=\mathbb E\varphi(y-V_\zeta).
\]
The seed satisfies \(\mathbb E|V_\zeta|\le C_\theta\zeta\). On each fixed \(B_{R+1}\), \(k_\zeta\) has a positive lower bound uniform for small \(\zeta\): restrict to \(|V_\zeta|\le1\). Its gradient is uniformly bounded by \(\sup|\nabla\varphi|\). Hence, after increasing the fixed \(H_{\rm c}\),
\[
 (1-\delta)k_\zeta(y)
 \le k_\zeta(y-m(z))
 \le(1+\delta)k_\zeta(y)
 \quad(y\in B_R)
 \tag{4}
\]
uniformly in small \(\zeta\), initial state, and \(T\).

Choose \(R\) large so that
\[
 \int_{B_R}k_\zeta(y)\,dy\ge1-\delta
 \tag{5}
\]
for all sufficiently small \(\zeta\). These choices occur before \(\alpha\to0\): first \(R,\delta\), then the fixed \(H_{\rm c}\). No alpha-dependent large-horizon normalization is used.

Let \(\rho_i(y,dh)\) be the observed initial height measures and \(P_i(y)\) their masses. Equations (1) and (4) give
\[
 (1-\delta)\pi_i^\alpha k_\zeta(y)
 \le P_i(y)\le
 (1+\delta)\pi_i^\alpha k_\zeta(y),
 \tag{6}
\]
and
\[
 \frac{\int h_+\,\rho_i(y,dh)}{P_i(y)}
 \le \frac{1+\delta}{1-\delta}
       \frac{\int H_0^+\,d\mu_i^\alpha}{\pi_i^\alpha}
 \le C_1\alpha
 \quad(y\in B_R).
 \tag{7}
\]
The same bound holds for the aggregate star profile. The constant \(C_1\) is structural once the two initial color masses are bounded below. In particular, on this core every color posterior is bounded away from zero, uniformly in \(p,m,\alpha\).

## 3. Jensen and Minkowski give an O(m/A) height loss

Use the fully shifted VHP risk, with
\[
 g=\alpha A,\qquad m\ge3,\qquad 0<p\le1/3,\qquad a=1-2p.
\]
For each fixed root \(b_j>0\), the function
\(h\mapsto(b_j-h/g)_+^m\) is convex and decreasing. Replace \(H_0\) by \(H_0^+\), then apply Jensen and (7):
\[
 \int(b_j-h/g)_+^m\,\rho_j(y,dh)
 \ge P_j(y)(b_j-\varepsilon_A)_+^m,
 \qquad \varepsilon_A=C_1/A.
 \tag{8}
\]
Thus the actual risk is bounded below by the common-positive-height risk at height \(\varepsilon_A\). No \(m\)-th positive-height moment is used.

For any feasible roots
\(b_*^a b_0^p b_1^p=1\), put
\[
 R=P^aP_0^pP_1^p,\qquad
 W=\sum_j\alpha_jP_j=(1-p)P.
\]
Minkowski on the three weighted slots, using
\(b_j\le(b_j-\varepsilon_A)_++\varepsilon_A\), gives
\[
 \left[\sum_j\alpha_jP_j(b_j-\varepsilon_A)_+^m\right]^{1/m}
 \ge
 \left[\sum_j\alpha_jP_jb_j^m\right]^{1/m}
     -\varepsilon_A W^{1/m}
 \ge R^{1/m}-\varepsilon_AW^{1/m}.
 \tag{9}
\]
The last inequality is the exact raw three-slot variational formula.

By the core posterior bounds, \(R/P\ge r_*>0\), uniformly for
\(p\le1/3\). Therefore
\((W/R)^{1/m}\le C_2\), uniformly for \(m\ge3\). Taking the infimum in (9) proves
\[
 \boxed{\quad
 F_{\rm shift}(y)
 \ge R(y)(1-C_2\varepsilon_A)_+^m
 \ge R(y)\left(1-C_3\frac mA\right)
 \quad(y\in B_R),
 \quad}                                                     \tag{10}
\]
where the second inequality is Bernoulli's inequality, used when its right side is positive.

The fixed-star variant is no smaller than the fully shifted risk after the replacement in (8), because its star term is not decreased by a positive height shift. Thus (10) applies to it as well.

This argument does not invoke LHC's uniformly bounded-loss theorem for the present unbounded decision class. The bounded core, conditional first moment, Jensen inequality, and three-slot Minkowski estimate are the full justification.

## 4. Uniform positive coarse supply

Raw \(R_p\) is coordinatewise nondecreasing and degree one. Equation (6) therefore gives
\[
 R(P_0(y),P_1(y))
 \ge(1-\delta)k_\zeta(y)
       R_p(\pi_0^\alpha,\pi_1^\alpha).
\]
Integrate (10) on the core, use (5), and discard the nonnegative risk outside:
\[
 \boxed{\quad
 E_{\rm shift}^T(0)
 \ge(1-\delta)^2
       \left(1-C_3\frac mA\right)
       R_p(\pi_0^\alpha,\pi_1^\alpha)
 \quad}                                                     \tag{11}
\]
uniformly for \(T\in[H_{\rm c},2H_{\rm c}]\).
The harmless fixed-\(\alpha\) classical errors vanish first.

Choose a fixed \(c>0\) with \(C_3c<1/4\), and let \(m/A\to c\).
Since \(\pi_i>0\), the right side has a strictly positive structural lower bound, uniformly for \(0<p\le1/3\). The exponent \(p\) may be chosen much smaller than \(c\log(1/c)\) afterward; this coarse lower bound does not deteriorate to a \(c^p\) estimate.

Any actual initial removal of \(o(1)\) mass can be incorporated in (1). If the current uses a finite secant for an initial atom instead, that exact atom is not erased by the coarse calculation. The declaration of where initialization occurs must match the chosen ledger.

When the prescribed compact initial law is chosen as equal atoms at the two exact common-time sharp anchors, the initial own/folded height is zero after the fixed-\(\alpha\) classical limit. Then the shifted risk equals the raw risk exactly at \(t=0\), so even the \(O(m/A)\) height loss is unnecessary. The common CPB family permits those initial births; no post-birth joining is involved.

## 5. What this resolves and what it does not

VHP's rare-height countertest concerns arbitrary conditional populations. It remains valid. It is inapplicable to the core (6), where both actual initial colors have uniformly positive posterior proportions and the conditional positive-height mean is \(O(\alpha)\).

Thus a direct modified-risk proof need not compare its risk with raw risk at every later time. Its COARSE initialization is legitimate with \(m\sim cA\), a small fixed \(c\), and the small structural DFG Gaussian amplitude. SGP's rare seed preserves the same core.

This result supplies no evolved-time likelihood flattening. The native small-mark/Fisher estimate, actual mixed-height current, true moderate/continuous gate deaths, bad fine-input costs, and all exact receiving conventions remain to be proved separately.
