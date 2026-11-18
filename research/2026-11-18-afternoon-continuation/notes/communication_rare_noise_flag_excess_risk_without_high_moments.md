# REF30 — An actual rare-noise flag pays excess-risk first variations without high seed moments

**18 November 2026, version 2.** Proved variational estimate. Independent audit requested. This is a statement about the actual optimized first variations, not only about a scalar risk difference. It applies to the common rare-noise subdensity in RSD30 and requires no inverse-entropy-exponent moment of the Student seed.

Sources: EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8` (independently audited after this note's v1); VHP30 `3ceca443914ede5043cb4bc14407d4ab7cf0c9e7`. The coefficient-floor argument below is independent of the RSD kernel proof.

## 1. The two loss families and the moment actually used

Let \(m\ge3\) be an integer, \(0<p\le1/3\), and
\[
 \beta_* = a=1-2p,\qquad \beta_0=\beta_1=p .
\]
The original colored latent measures are \(\mu_0,\mu_1\), with \(\mu_*=\mu_0+\mu_1\). A latent record retains its phase, its actual height \(h\in\mathbb R\), and any original history. The observation noise is independent of ALL these latent variables.

The argument covers either of the following losses:
\[
 L_b(h)=\omega(h)\big[(b-h)_+^m-(-h)_+^m\big],
 \tag{1a}
\]
or
\[
 L_b(h)=\omega(h)\big[(b+h_-)^m-h_-^m\big],
 \qquad h_-=(-h)_+ .
 \tag{1b}
\]
Here \(\omega(h)\ge0\) is measurable and independent of the decision \(b>0\). The motivating choices are \(\omega=1\) in (1a), and
\(\omega(h)=(1-h)_+^\ell\), with integer \(\ell\ge1\), in (1b). In (1b) this last choice gives exact zero for all actual gray heights \(h\ge1\), and a positive polynomial in \(b\) of degrees \(1,\ldots,m\) for every height. None of the following estimates asserts a native mixed-current inequality for that polynomial loss.

Write
\[
 {\cal W}_m=\int \omega(h)(1+h_-^m)\,d\mu_*<\infty .
 \tag{2}
\]
This is the only latent moment in the theorem. No moment of a random noise score, likelihood ratio, or seed displacement appears.

At each observation output, define
\[
 F(\rho)=\inf_{\prod_j b_j^{\beta_j}=1}
                 \sum_j\beta_j\int L_{b_j}(h)\,d\rho_j(h),
 \qquad \rho_*=\rho_0+\rho_1 .
 \tag{3}
\]
The risk is nonnegative, monotone and concave in the two colored measures, and homogeneous of degree one. The concavity follows directly because it is an infimum of positive linear functionals of those measures. At pure effective color it is exactly zero: send the active color root and the star root to zero and compensate with the absent root. The finite moment in (2) justifies this limiting assertion.

We use the integrated risk \({\cal E}=\int F(\rho_y)\,dy\). All arguments can first be made with positive effective color profiles and bounded latent heights, where the logarithmic minimizer is unique; the displayed uniform estimates then give the corresponding limiting directional statement. If all effective mass or one effective color vanishes, the direction formed by deleting an existing subpopulation has zero risk throughout and is interpreted accordingly.

## 2. A feasible coefficient floor

Fix \(0<\delta<1\). From ANY feasible roots \(b_j\), form
\[
 b'_j=\max(e^{-t}b_j,\delta),
 \tag{4}
\]
where \(t\ge0\) is chosen so that \(\prod_j(b'_j)^{\beta_j}=1\). Such a \(t\) exists uniquely: the weighted sum of logarithms in (4) is continuous, starts nonnegative, and strictly decreases until all roots reach \(\delta\), when its value is \(\log\delta<0\).

If \(b_j\ge\delta\), then \(b'_j\le b_j\). If \(b_j<\delta\), then \(b'_j=\delta\). Therefore the increase of any slot objective is at most its value at \(b=\delta\). Moreover
\[
 \delta\le b'_j\le
 \delta^{-(1-\beta_j)/\beta_j}
 \le \delta^{-(1-p)/p}.
 \tag{5}
\]
The upper bound follows from the product constraint and the lower bounds on every other root.

Both families (1) obey
\[
 0\le L_\delta(h)
 \le m\delta\,\omega(h)(\delta+h_-)^{m-1}
 \le m2^{m-1}\delta\,\omega(h)(1+h_-^m),
 \tag{6}
\]
and, for arbitrary \(b\ge0\),
\[
 L_b(h)\le 2^{m-1}\omega(h)(b^m+h_-^m).
 \tag{7}
\]
For (1a), positive heights only reduce the left side; for negative heights both formulas reduce to the same difference of powers. Formula (1b) has that difference for every height.

The star/color weights count a given colored record with total coefficient
\(a+p=1-p\le1\). Hence replacing any near-minimizer by (4) raises its integrated objective by at most
\[
 m2^{m-1}\delta\,{\cal W}_m.
 \tag{8}
\]

## 3. Finite increment and actual first variation of a rare subpopulation

Let \(E\) be an event of probability \(\epsilon\in(0,1)\) belonging solely to the independent observation noise. It need not be determined by the observed output. Let \(\rho^E\) and \(\rho^{E^c}\) be the unnormalized observed subpopulations, retaining the original latent heights and colors. Then
\[
 \rho=\rho^{E^c}+\rho^E,\qquad
 \int\!\!\int \omega(h)(1+h_-^m)\,d\rho^E_y(h)\,dy
       =\epsilon{\cal W}_m.
 \tag{9}
\]
This equality uses independence at the input/noise level. No conditional independence given the output is asserted.

Use a near-minimizer for \(\rho^{E^c}\), apply the floor (4), and evaluate the SAME feasible roots on \(\rho\). Equations (5)--(9) give, with
\[
 q_m={m(1-p)\over p},
\]
\[
 0\le {\cal E}(\rho)-{\cal E}(\rho^{E^c})
 \le C m2^m{\cal W}_m
       [\,\delta+\epsilon\delta^{-q_m}+\epsilon\,].
 \tag{10}
\]
The floor error is bounded by the full moment \({\cal W}_m\), while the added population has exactly the \(\epsilon\)-scaled moment in (9). Optimizing at
\[
 \delta=\epsilon^\vartheta,\qquad
 \boxed{\quad \vartheta={1\over q_m+1}
          ={p\over m(1-p)+p}\quad}
 \tag{11}
\]
proves
\[
 \boxed{\quad
 0\le {\cal E}(\rho)-{\cal E}(\rho^{E^c})
       \le C m2^m{\cal W}_m\epsilon^\vartheta .
 \quad}
 \tag{12}
\]
Approximate minimizers suffice in (10), so no unproved measurable compact selection is needed. One can first restrict output and roots, use positive regularization, and let the near-minimization error tend to zero.

At a positive effective-color prior, the held first variation for a color-\(i\) record of height \(h\) is
\[
 D_iF(h)=aL_{b_*}(h)+pL_{b_i}(h)\ge0 .
 \tag{13}
\]
Concavity at the FULL prior gives pointwise
\[
 DF(\rho)[\rho^E]\le F(\rho)-F(\rho-\rho^E).
\]
After integration, (12) yields the stronger current estimate
\[
 \boxed{\quad
 0\le\sum_i\int\!\!\int D_iF_y(h)\,d\rho^E_{i,y}(h)\,dy
       \le C m2^m{\cal W}_m\epsilon^\vartheta .
 \quad}
 \tag{14}
\]
The derivative in (14) is computed at the actual full prior. It is not the derivative at a padded or floored optimizer. The floor was only a comparison tool in the finite-increment proof.

For a possible zero effective color, apply (14) under positive mixing and then take the directional limit. The right side is uniform and finite. Since the flag only removes an existing subpopulation, no new absent color is introduced.

## 4. Applying the exact RSD30 rare kernel

Use precisely the observation kernel \(K_r\) and its actual independent flag subkernel \(K_{E,r}\) from RSD30. RSD's flag is the event of exactly one auxiliary Poisson mark in normalized ages \([1/2,1]\), with
\[
 \epsilon_\zeta=(\zeta\log2)e^{-\zeta\log2}\asymp\zeta .
\]
Its two complete kernel bounds are
\[
 |{\cal T}_r|\le {C_{\rm ker}\over r}K_{E,r},
 \qquad
 {\zeta\over r}(q_{M,r}*K_r)
          \le {C_{\rm ker}\over r}K_{E,r}.
 \tag{15}
\]
The first is the SIGNED accumulated-seed transport after its cancellation inside the kernel density. The second includes every incoming new auxiliary Poisson mark.

Because the first variations (13) are nonnegative, (14)--(15) imply
\[
 \boxed{\quad
 |{\mathsf T}_F(r)|\le
 {C_{\rm ker}C m2^m\over r}{\cal W}_m\zeta^\vartheta .
 \quad}
 \tag{16}
\]
For the full new-Poisson production, the usual common-channel concavity identity is nonnegative. Its upper bound discards only its nonnegative receiving-risk subtraction and retains the full incoming first variation. Thus
\[
 \boxed{\quad
 0\le {\mathsf P}^{\rm CP}_F(r)
 \le {C_{\rm ker}C m2^m\over r}{\cal W}_m\zeta^\vartheta .
 \quad}
 \tag{17}
\]
The same actual kernel, same flag, and same native latent population occur in both estimates. There is no fitted output source, inverse-power likelihood bound, or hidden restriction on original marks.

Consequently the structural Student exponent in RSD30,
\[
 M>\max\{2d+2,\ \sigma[d(1+2/\sigma)+1]\},
\]
need not depend on \(p\), \(m\), or \(1/\vartheta\). The constants in (16)--(17) retain RSD's Gaussian-covariance dependence. If that covariance is \(\theta_m\Sigma_0\), they must be carried with their stated polynomial dependence on \(\theta_m^{-1}\).

## 5. Growing taper powers: which latent moments suffice

Suppose the actual raw negative overshoot satisfies
\[
 E[O^k]\le (C_0\alpha k)^k
 \tag{18}
\]
for every integer \(1\le k\le m+\ell\). Set \(g=\alpha A\),
\(h=\widehat H/g\), and assume \((-\widehat H)_+\le O+\varepsilon_{\rm drift}\). The deterministic drift shift, if used, must be included in this right side.

For the taper \(\omega(h)=(1-h)_+^\ell\),
\[
 \omega(h)(1+h_-^m)\le(1+h_-)^{m+\ell}.
 \tag{19}
\]
If first \(\varepsilon_{\rm drift}=0\), use \(k^k\le e^k k!\) and
\(\binom nk k!\le n^k\), with \(n=m+\ell\), to get
\[
 E(1+O/g)^n
 \le\sum_{k=0}^n(C_0e\,n/A)^k .
\]
Thus \({\cal W}_m\le2\) for a probability prior whenever
\(C_0e(m+\ell)/A\le1/2\). A deterministic shift is harmless only after checking its actual size in the same binomial estimate; for example
\(\varepsilon_{\rm drift}/g=o(1/(m+\ell))\) preserves a fixed bound. This section does not assume an unproved all-orders moment bound beyond (18).

For EXF's proposed regime \(m\asymp cA\) and
\(p=\varepsilon_0/m^2\), one has \(\vartheta\asymp\varepsilon_0/m^3\).
Therefore a choice such as \(\zeta=\exp(-BA^4)\) can make
\(m2^m\zeta^\vartheta\) exponentially small in \(A\), with \(B\) chosen after the fixed constants. This is only the auxiliary seed arithmetic. It does not by itself check coarse faces, native height/output coupling, true exits, or all original receiving tails.

## 6. Scope

The theorem pays the accumulated-seed and new-Poisson first variations for the exact excess risk, including the tapered negative-only polynomial loss. It removes the earlier artificial requirement of a seed moment of order \(1/p\) or \(1/\vartheta\).

The exponent is \(\vartheta=p/[m(1-p)+p]\), not the raw binary exponent \(p\). Replacing it by \(p\) would give false parameter arithmetic. The native current still needs its exact changing-height contribution. The negative-only polynomial has a first-power height coefficient, so treating that coefficient alone as a high-order hinge would be incorrect. This is no longer an obstruction for the WHOLE loss: CRF30 `6155d58c3a40212084c9c2c6780911535a878a0e` proves global convexity of its (m−1)-st root when the taper exponent is at least m−1, and hence the complete true-receiver Fenchel identity with inverse exponent 1/(m−2). The present note supplies the rare-noise first-variation payment; CRF supplies that distinct native algebra. Neither result alone retains the frozen Fisher current.


Version 2 updates only the audit/source status and the now-resolved whole-loss low-order warning. The variational proof, constants, and rare exponent are unchanged from v1 `09397388638cc0cdd63ca0f29c4f4d51d2287a1e`, independently audited by `6da04301da7b1606faf3c3b747aeb4871b46e3ed`.
