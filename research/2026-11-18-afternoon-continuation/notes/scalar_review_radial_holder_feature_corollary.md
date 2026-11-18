# SC-RHE30-A2 — Audit of the radial Hölder feature corollary

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND.**

Audited RHE30 v2: \`31aa8e2b81cbcb34707706e3bc6db0111407135a\`, \`forecast_radial_holder_hilbert_feature_corollary.md\`.
Version 1 is \`58b56b5f50fbe115ff28b8b693a6c08f3be8075e\`. Version 2 explicitly clarifies the essential-norm/Fubini interpretation of the large-mark source bound; the estimates are unchanged.

## 1. Exact radial expansion

The uniform radial \(C^\beta\) bound, \(\beta>1/2\), gives a measurable even limit at radius zero. On \(u=r/R\in[0,1]\), successive linear interpolation yields the displayed Faber--Schauder expansion, with
\[
 |d_{\rm lin}|\le B=LR^\beta,\qquad
 |d_{n,k}|\le B\,2^{-\beta(n+1)}.
\]
The latter follows by averaging the two endpoint differences, each over distance \(2^{-n-1}\). The interpolation errors tend uniformly to zero by the original modulus.

At any fixed radius at most one tent is nonzero at each level. Thus the absolute profile envelope is at most
\[
 B+\sum_{n\ge0}B2^{-\beta(n+1)}
 =B/(1-2^{-\beta})\le\lambda/4.
\]
The selected \(R\) enforces this inequality also when the minimum in its definition is attained at \(R=1\).

## 2. Hilbert-profile constants

With \(\eta=\beta-1/2>0\) and \(c_{n,k}=B_n^2\,2^{\eta n}\), the pointwise square budget is bounded by
\[
 2+\sum_{n\ge0}2^{-\eta n}.
\]
The count of tents in the sum of weights is essential:
\[
 \sum_{n,k}c_{n,k}
 =B^2 2^{-2\beta}\sum_{n\ge0}
                         2^{(1-2\beta+\eta)n}
 =\frac{B^2 2^{-2\beta}}{1-2^{-\eta}}.
\]
Thus the displayed \(K_\beta C_f\) is finite and controlled by \(\lambda,\Lambda,\beta\), independently of \(L,R\). This uses HFC's pointwise Hilbert budget, not a false summability of all tent suprema. All normalized coefficient functions are genuine measurable angular features.

## 3. Admissible full feature box

The midpoint \(m_0=(\lambda+\Lambda)/2\) and the angular-limit feature account for half-width \((\Lambda-\lambda)/2\). The interpolation correction envelope adds at most \(\lambda/4\). The enlarged pair
\[
 [\lambda_H,\Lambda_H]=[\lambda/2,\Lambda+\lambda/2]
\]
has the same midpoint \(m_0\) and half-width \(\Lambda/2\), leaving a positive margin. Hence every independent feature sign choice remains elliptic, as HFC's minimizing-selector proof requires. It is not merely the original one row that obeys the bounds.

Replacing marks \(r>R\) by \(m_0\) makes the exact infinite feature representation valid globally. Its budget is preserved under the kinetic rescalings used by the classical bridge. Therefore the resulting Hölder exponent depends on \(\beta\) and the structural tuple, but not on the original radial modulus constant \(L\).

## 4. True larger marks and essential norms

The difference between the original and modified operator is supported on \(|w|>R\). Its complete integral is bounded by
\[
 C_{d,\sigma}\Lambda R^{-\sigma}\|f\|_{L^\infty(D)}.
\]
Both signs and every receiving velocity remain in the original velocity strip. Rewriting this exact operator difference as part of the source is legitimate.

Version 2 now states the required interpretation explicitly: this is an almost-everywhere essential bound after the same CB7 clipping and Fubini repair used in HMC. No pointwise control of arbitrary exceptional exterior representatives is assumed. This is sufficient for the essential source norm in the restricted classical estimate.

The resulting norm estimate has precisely the additional factor \(1+R^{-\sigma}\), while the exponent is independent of \(L\). The cases \(L=0\), zero-amplitude features, and \(\lambda=\Lambda\) are handled consistently.

## 5. Scope

The corollary proves a concrete proper-class Hölder estimate with arbitrary measurable sending-phase and angular dependence and uniform radial \(C^\beta\), \(\beta>1/2\), near zero. The given Hilbert budget fails at the endpoint \(\beta=1/2\); no endpoint or merely measurable radial conclusion is inferred. The unrestricted target remains open.
