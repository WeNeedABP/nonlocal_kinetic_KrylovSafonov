# LAB30 — A linear-alpha coercive barrier gives deterministic modified-height bounds

**18 November 2026. Status: auxiliary theorem, independent audit requested.** This strengthens BGS30 on a fixed physical strip. It does not prove the integrated native Fisher inequality. Its useful new consequences are a deterministic \(O(\alpha)\) negative-height bound, arbitrarily short fixed exponential decay scales, and a polynomial bound on the live phase region.

Sources: CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`; AHB, blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`; BGS30 v2, blob `3731817f0b410dea1d7c3945bef981f0535c2523`; FPC30, blob `59ab65b8053452e6887e471fbdaec349f38619a3`.

## 1. Fixed strip and the exact inherited range bound

Fix a finite strip \([0,T_*]\), chosen structurally before \(\alpha\). Write
\[
 R(t,x,v)=(1+|x-tv|^2+|v|^2)^{1/2}\ge1.
\]
The AHB two-anchor range estimate gives, for the sharp field,
\[
 H_\alpha(t,x,v):=\min(U_\alpha,1-U_\alpha)
 \ge-C_{T_*}\alpha(1+\log R)R^\alpha .
 \tag{1}
\]
All constants in this note may depend on this fixed strip. No horizon-uniform assertion is made.

Fix \(0<\beta<\min(1,\sigma)\), and take \(0<\alpha\le\beta/2\). For \(R\ge1\),
\[
 (1+\log R)R^{\alpha-\beta}
 \le (1+\log R)R^{-\beta/2}
 \le 1+\frac{2}{e\beta}=:c_\beta .
 \tag{2}
\]
The last estimate follows from \(\sup_{x\ge0}xe^{-\beta x/2}=2/(e\beta)\).

Choose one fixed
\[
 D\ge 2 C_{T_*}c_\beta,
 \qquad B_\alpha(t,x,v)=D\alpha R(t,x,v)^\beta .
 \tag{3}
\]
Equations (1)--(3) yield the stronger global lower comparison
\[
 H_\alpha+B_\alpha\ge\frac D2\,\alpha R^\beta\ge0.
 \tag{4}
\]
The amplitude is linear in alpha. This replaces BGS's smaller amplitude \(\alpha^P\); its initial contribution is now \(O(\alpha)\), which must be kept.

## 2. Exact source-free actual height

Use the same original classical law and row as CPB/BGS. On the fixed strip before the true box stop,
\[
 dH_j=dM_j-dK_j+[h_j+\eta_\alpha(t)]\,dt,
 \qquad \int_0^{T_*}\eta_\alpha(t)\,dt\le C\alpha^2.
\]
The free-flight barrier has zero material derivative. The complete stable generator estimate in BGS gives
\[
 |L_{q_j}B_\alpha(t,z)|
 \le D C_{\beta,\sigma,d,\Lambda_0}\alpha(1+t)^\sigma.
 \tag{5}
\]
Define
\[
 E_{\alpha,j}(t)=h_jt+\int_0^t\eta_\alpha(s)\,ds
  +D C_{\beta,\sigma,d,\Lambda_0}\alpha
                      \int_0^t(1+s)^\sigma ds ,
\]
\[
 \widehat H_j=H_j+B_\alpha-E_{\alpha,j}.
 \tag{6}
\]
Then, with its ACTUAL barrier martingale included,
\[
 d\widehat H_j=d\widehat M_j-d\widehat K_j,\qquad
 d\widehat K_j\ge dK_j .
 \tag{7}
\]
In particular, no ordinary source-gradient coefficient remains.

On this fixed strip,
\[
 E_{\alpha,j}(T_*)\le T_*h_j+C_*\alpha,
 \tag{8}
\]
for a fixed \(C_*\). The \(\alpha^2\) term is included in \(C_*\alpha\).

If one needs the extra clock to dominate the barrier's absolute paired curvature, increase the generator majorant in (6) by another fixed constant. Indeed
\[
 \int|\delta_w^2 B_\alpha|\,\nu(dw)
 \le C D\alpha(1+t)^\sigma.
\]
The additional increasing clock then dominates a declared structural multiple of this quantity. This operation changes \(C_*\), not the limit order or the physical law.

## 3. The comparison holds for all true classical receivers

Let \(\delta_j\) be the uniform approximation error on CPB's \(2R_j\) box. Inside that box, folding is 1-Lipschitz, so
\[
 H_j+B_\alpha\ge\frac D2\alpha R^\beta-\delta_j .
 \tag{9}
\]
Outside it, CPB's GLOBAL cutoff bound is
\[
 |W_j|\le C_{T_*}(1+R_j)^\alpha.
\]
For fixed alpha and all sufficiently large \(j\), invertibility of the free-flight coordinates on the fixed strip gives
\[
 B_\alpha\ge c_{T_*}D\alpha R_j^\beta
 \ge2 C_{T_*}(1+R_j)^\alpha+1 .
\]
Thus \(H_j+B_\alpha\ge0\) outside the approximation box as well. This comparison concerns the complete phase space, including every receiving overshoot.

First take the prescribed classical limit at fixed alpha, choosing \(\delta_j\le\alpha\) and \(T_*h_j\le\alpha\) when an explicit finite-stage bound is needed. Equations (8)--(9) imply
\[
 \boxed{\qquad
       \widehat H_j(t,z)\ge-C_{**}\alpha
       \quad\hbox{for EVERY sender and receiver on }[0,T_*].
       \qquad}                                          \tag{10}
\]
Here \(C_{**}\) is independent of alpha and of sufficiently large \(j\). It may depend on the fixed strip and the fixed chosen barrier coefficient.

Every true sufficiently distant box receiver has \(\widehat H_j\ge g\), for any prescribed fixed-alpha finite \(g\), by the same dominance. For TPG it therefore has exactly zero loss, just as in BGS.

## 4. Honest live populations are confined to a polynomial phase region

Use the actual original own-height stop
\[
 S_j=\tau_j\wedge\inf\{t\ge0:
             Y_I(t,Z_t)+B_\alpha(t,Z_t)-E_{\alpha,j}(t)\ge g\},
 \qquad g=\alpha A,
 \tag{11}
\]
where \(A\to\infty\) and \(\alpha A\to0\). For all sufficiently small alpha,
\(g+E_{\alpha,j}(T_*)<1/4\); hence every live sender is on its own folded branch, \(Y_I=H_j\), as in BGS.

On the approximation box, (9) and liveness give
\[
 \frac D2\alpha R^\beta
 <g+E_{\alpha,j}(T_*)+\delta_j
 \le \alpha(A+C_{**}+1).
\]
For large enough \(j\), outside that box the stronger barrier dominance precludes liveness entirely. Consequently
\[
 \boxed{\qquad
      R(t,Z_t)\le C(1+A)^{1/\beta}
           \quad\hbox{at EVERY live sender}.
      \qquad}                                           \tag{12}
\]
The same holds for every surviving receiver. There is no probabilistic exceptional set in (12). True killed receivers are still retained and need not satisfy it.

This confinement is a consequence of the actual stop and range envelope; it is not a replacement of a genuine receiving phase by a bounded projection.

## 5. Fixed-power consequences without a random overshoot-moment hypothesis

For the scaled live height \(h=\widehat H_j/g\), (10)--(11) give
\[
 -C_{**}/A\le h<1 .
 \tag{13}
\]
Thus, for every fixed pair of powers \(m,\ell\),
\[
 (1-h)_+^\ell(1+h_-^m)
 \le(1+C_{**}/A)^{m+\ell}\le2
 \tag{14}
\]
for all sufficiently large \(A\). This is a deterministic bound for the actual latent population. The fixed-power REF moment in FPC therefore no longer needs a random raw-overshoot estimate if LAB's modified height is used.

On the compact original initial support, \(B_\alpha(0,Z_0)\le C\alpha\). COV's actual initial conditional first moment consequently gives the same taper lower bound \(1-C\ell/A\), including the genuine initial filter. Also \(E_{\alpha,j}(T_*)/g=O(1/A)+o_j(1)\), so the fine contrast is
\[
 1-2[g+E_{\alpha,j}(T_*)]
 =1-2\alpha A-O(\alpha).
\]
The strict geometric margin in FPC is unchanged.

BGS's opposite-kill absorption uses \(g+\bar\eta\to0\), now with \(\bar\eta=C_{**}\alpha\). It remains valid, with the same full even-row inverse current and the actual terminal mark.

Therefore LAB can replace the barrier/moment portions of FPC in its fixed-power conditional reduction. It does not supply the NC inequality.

## 6. Exponential losses are now legal at any fixed decay scale

Fix ANY \(c>0\) and put
\[
 \Phi_c(H)=\exp[-H/(c\alpha)].
 \tag{15}
\]
Equation (10) gives the deterministic bound
\[
 0<\Phi_c(\widehat H_j)\le\exp(C_{**}/c)
 \tag{16}
\]
for every actual sender and receiver. No exponential integrability of the original raw overshoot is required. The constant can be very large and depends on \(c\), but is independent of alpha and \(j\).

For a genuine gray receiver \(\widehat H'_j\ge g=\alpha A\),
\[
 \Phi_c(\widehat H'_j)\le e^{-A/c}.                     \tag{17}
\]
At an opposite nonzero receiver the bound is instead (16); its true removal must be paid by the original fold mechanism, with the exponential ratio
\[
 \Phi_c/(-\Phi_c')=c\alpha.
\]
For a compact initial color posterior, Jensen and the \(O(\alpha)\) initial positive-height mean give a positive lower bound \(e^{-C/c}\) before the small original initial exclusions. Thus short fixed decay scales do not automatically destroy the coarse supply.

The source-free height makes \(\Phi_c(\widehat H_{t\wedge S})\) a bounded submartingale after the usual localization, because both its negative derivative times the increasing clock and its convex receiving remainders are nonnegative. Its total expected positive native measure is bounded by the fixed constant in (16). This is a finite budget, not a claimed small budget.

**A small removed WEIGHT is not yet a small optimized removal CURRENT.** Equation (17) does not bound an unbounded output first variation by itself. True gray receipts, continuous boundary deaths, opposite receivers, all original tails, and the full native height/observation comparison still require their exact arguments for an exponential envelope. In particular no exponential-loss version of FPC is claimed here.

## 7. Limits and next action

All coefficients \(D,\beta,T_*,c\), when used, are chosen before alpha, and the classical \(j\)-limit is first. The constants grow with the selected strip; a growing-horizon application needs a new explicit schedule.

The new checked-use candidates are (10), (12), (14), and (16). They allow the exponential all-horizon receiving calculation to be investigated without an unjustified raw exponential moment. The next obligation is an actual first-variation payment for its exponentially small gray receipts, followed by a full same-law native coercivity estimate. The exact unrestricted Hölder target remains OPEN.
