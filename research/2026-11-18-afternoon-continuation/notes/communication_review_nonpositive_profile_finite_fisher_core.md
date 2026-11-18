# Independent audit of NPF30's conditional nonpositive-profile core

**C-NPF30-A1, 18 November 2026. Reviewer: /root/communication.**

Source: NPF30 v1, `0ce3f065e91395dcafdf3862f8a4e01ab3eef34e`, `notes/forecast_nonpositive_profile_finite_fisher_core.md`. I read the full source, reconstructed the complete finite-shift proof, and read the GFC28 scalar entropy/secant source (`2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`). SGH30 was independently audited in `16a97777217d3086769a3fb95a00a93e40019585`.

**Verdict: NO_GAP_FOUND, conditional on BOTH nonpositive immutable heights and the declared all-output hypothesis**
\[
 K(y)\ge(\Lambda/\lambda)2^m B(y).
\]
Neither condition is inferred for the actual native population. The all-output condition is needed at receiving endpoints as well as sending endpoints; removing it would create a real boundary-current obligation.

## 1. Positive polynomial geometry

For \(h\le0\), both \(\Phi_j\) and \(D_j\) have nonnegative polynomial coefficients in \(b\). The latter has degrees 1 through \(m\). Every coefficient is a positive Gaussian convolution, so
\[
 (y,t)\mapsto\log D_j(y,e^t)+\tfrac12y^{\mathsf T}\Omega^{-1}y
\]
is jointly convex.

Apply its supporting-plane inequality at the sending optimizer, then sum with weights \(\alpha_j/\eta_j\). The exact constraint cancels the optimizer secants. This proves the global Gaussian semiconvexity of \(\log K\), rather than merely a local formal Hessian. The symmetric relative entropy between \(K\) and its translate is consequently finite and at most \(b_v\int K\). The normalization and signs in NPF (2) are correct.

The same inequality in both orientations proves \(W_j\ge0\). Its weighted sum is exactly \(ZR_v\).

## 2. Global decision Bregman and receiving secants

The differential inequality
\[
 D'_j\ge(m/2)(D_j-2^{m-1}B_j)
\]
integrates forward as a lower bound and backward as an upper bound on \(D_j\). Integrating once more with the reversed orientation for negative shifts gives the stated LOWER Bregman bound for every real decision secant:
\[
 {\cal B}_j(s)\ge2(K-2^{m-1}B_j)\psi(ms/2).
\]
Under the all-output hypothesis this is at least \(K\psi(ms/2)\). No restriction to small \(s\) is needed.

The nonpositive-height condition also gives \(\eta_j\le m\); the dominance condition gives \(\eta_j\ge m/4\). These prove every bound in NPF (5).

The exact change of variables for the paired logarithmic secant retains the factor \(K(y+v)/K(y)\). GFC's scalar Young inequality applied with \(z=(m/2)\Delta t_j\), and the Bregman estimate at BOTH endpoints, gives
\[
 m|C_{j,v}|\le2\varepsilon{\cal D}_{j,v}
                    +(8/\varepsilon){\cal K}_v.
\]
This verifies the factors in NPF (6). A sending-only good set would not justify this step.

## 3. Complete finite original mark

The original even row makes the same \(q\)-weighted profile occur in both orientations. Taylor's identity in the logarithmic root gives the exact linear coefficient \(mKA_j\). Every profile Bregman is pointwise nonnegative in the latent height, so \(q\ge\lambda\) retains \((\lambda/2){\cal D}_v\).

The rewrite using \(W_j\) is exact. The minority \(\beta\)-mass is at most \(8p\), giving the displayed contrast coefficients. I checked the numerical bound
\[
 \int mK(8aW_*+W_0+W_1)
 \le(40+80/\varepsilon)b_v\int K
       +2\varepsilon(8a{\cal D}_*+{\cal D}_0+{\cal D}_1).
\]
The choices in the source absorb at most \(\lambda{\cal D}_v/4\). Hence NPF (8) retains the claimed reserve and an \(O(p)b_vE\) defect, uniformly in \(m\).

This is a full receiving-optimizer estimate for the frozen-height current; no foreign decision or missing incoming tail appears.

## 4. Finite-regret/Fisher bridge

For each polynomial degree \(k\le m\), the remainder in \(D_j=(1/m)\partial_t\Phi_j\) is the same \(\psi(ks)\) as in \(\Phi_j\), multiplied by \(k/m\le1\). Thus NPF (9) is valid for all real \(s\).

After the exact receiver change of variables,
\[
 2Q_{j,v}\le{\cal D}_{j,v}
                  +\int\eta_jK\Delta_v^2t_j
             \le{\cal D}_{j,v}+b_v\int K.
\]
The Gaussian semiconvexity of the fixed-root \(D_j\) then yields
\[
 {\cal D}_{j,v}\ge e^{-1/2}\int K(v\cdot g_j)^2
                      -2b_v\int K,\qquad b_v\le1.
\]
The source's optimized heat form has
\(mKZ\le4K\), and its minority-score variance is at most
\(16p\sum_j(v\cdot g_j)^2\). Therefore
\({\cal V}_v\le64p\int K\sum_j(v\cdot g_j)^2\).
Since \(a\ge p\), summing the preceding regret bounds proves NPF (12), including its \(6pb_vE\) error.

This completes the small-mark finite-shift bridge in the declared conditional regime; it is stronger than identifying a Taylor coefficient.

## 5. Full stable marks, actual copy, and finiteness

The isotropic integral over \(|w|\le1/\kappa\) produces the exact \(\kappa^{\sigma-2}\) Fisher scale and a \(p\kappa^\sigma\) error. On all larger marks, SGH's good branch applies everywhere under the same dominance hypothesis, and \(K\le F\) removes its remaining \(K\). Thus the full original stable current is retained.

The actual compatible Gaussian covariance derivative has the stated negative sign. Choosing its structural amplitude small compares \(\theta^{1-\sigma/2}\) with \(\theta\), independently of \(m,p\), exactly as in DFG.

For finiteness, the binomial estimate and the dominance hypothesis give
\[
 2^{-m}K\le P_jb_j^m\le K.
\]
Taking the weighted product yields
\(R_{\rm raw}\le K\le2^mR_{\rm raw}\). Fixed-root shifted profile costs are consequently controlled by a fixed \(C^m\) multiple of
\(R_{\rm raw}(y)P_j(y+v)/P_j(y)\), plus an integrable shifted negative-height moment. GFC's Gaussian exponential-moment argument pays the former at each fixed shift without a latent phase moment. The extended full-stable interpretation remains necessary, as correctly stated.

The audit does NOT validate an actual-native application before positive heights and bad output/receiving edges are dealt with. It also does not insert the native height drift or true stopping losses into this frozen theorem.
