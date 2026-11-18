# FOA30 — Actual opposite-color killing is absorbed by the native fold reserve

**Version 2, 18 November 2026.** This is a same-law native refinement of DRE30. It pays the NEGATIVE part of actual opposite-color killed marks by a small fraction of the already established fold-remainder clock, plus an exponentially small ordinary source. It does not pay a separate missing frozen incoming gain in DFG.

## 1. Precise inputs

Use CPB v2 (`9c264371414cff9e6206dfe9c9abb6c36147c00d`), RHI28 (`7b8cb6108da54d0dbe763823c233e2c02f381f58`), and the stronger fold reserve verified in DFB28 (`7597a8e7aba8a05a98f00ea3113374b22d27cd9e`). The exact formula used here is RHI1:
\[
 H=\min(W,1-W),\qquad
 dH=dM-dK+e_jdt,\qquad
 dK\ge \frac{\lambda}{4}
       \left(A_W+\int R_w\,\nu(dw)\right)dt .
 \tag{1}
\]
If the original decomposition has an additional favorable increasing part, it is retained. The actual row is even and bounded above by
\(q_{\max}=\Lambda+\lambda/2\).

At a live lower-color sender \(W=H<g<1/4\), put
\[
 r(w)=H+(W'-W)-H'\ge0,\qquad
 R_w=r(w)+r(-w).
 \tag{2}
\]
For an upper-color sender use the reflected definition. Every \(H'\) in (1)--(2) is the TRUE FOLDED receiving value.

Use an honest polynomial phase fence
\[
 R_{\rm kin}(Z)\le R_\alpha=\alpha^{-M}
 \tag{3}
\]
with fixed \(M\), before any phase exit. Phase-exit deaths themselves are not paid by this note. The two-anchor sharp range envelope of AHB (`1f03dfed40ed048469ae409ca9921d6bc36be82c`) gives, after the fixed-\(\alpha\) classical limit,
\[
 O(t,z'):=\operatorname{dist}(U_\alpha(t,z'),[0,1])
 \le C\alpha[1+\log R_{\rm kin}(z')]R_{\rm kin}(z')^\alpha .
 \tag{4}
\]
Thus the live negative height is bounded by
\(\eta_\alpha\le C_M\alpha[1+\log(1/\alpha)]\to0\).

Let
\[
 \tau(H)=((g-H)_+/g)^m,\qquad m\ge2,\qquad g\to0,
 \tag{5}
\]
and let \(b(y)\ge0\) be any held entropy coefficient. The proof is uniform in \(b\), and does not require a posterior floor.

## 2. Exact opposite-receiver geometry

At a lower-color sender, call a killed receiver opposite if \(W'>1-g\). Then
\[
 r(w)=2W'-1\ge1-2g,\qquad
 H'=1-W'\ge-O(t,z').
 \tag{6}
\]
The upper-color statement is its reflection. In particular,
\[
 (H-H')_+\le g+O(t,z').
 \tag{7}
\]

By DRE30 v2 (`06c5d48190bb77ef9b2206db15b976aedebacbaa`), the COMPLETE mark plus its true removal equals
\[
 bG\tau(H)
 \left[\frac{m(H'-H)}{g-H}-1\right].
\]
Its negative part is therefore bounded by
\[
 bG[-\tau_H(H)]
 \left[\frac{g-H}{m}+(H-H')_+\right]
 \le bG[-\tau_H(H)]
 \left[\frac{g+\eta_\alpha}{m}+g+O(t,z')\right].
 \tag{8}
\]
No receiving \(G'\) remains in this exact killed-mark expression. The true receiver has not been clipped or omitted.

## 3. Moderate physical marks consume only a small fold fraction

Fix any desired fraction \(0<\varepsilon<1\).
Choose a small structural \(\delta>0\), depending on
\(\varepsilon,\lambda,q_{\max}\), and then a small structural \(b_0>0\) so that
\[
 C b_0e^{2b_0}<\delta/2.
\]
Set
\[
 L_\alpha=\exp(b_0/\alpha).
 \tag{9}
\]
For all sufficiently small \(\alpha\), the range envelope (4), the sending fence (3), and \(|w|\le L_\alpha\) imply
\[
 O(t,z')\le\delta .
 \tag{10}
\]
The fixed polynomial sending radius is negligible compared with \(L_\alpha\).

Since \(\int r(w)\nu(dw)=\frac12\int R_w\nu(dw)\), (6) gives
\[
 \int_{\rm opposite}q(w)\nu(dw)
 \le\frac{q_{\max}}{2(1-2g)}\int R_w\nu(dw).
 \tag{11}
\]
Combining (8)--(11),
\[
 \begin{split}
 &\int_{\substack{\rm opposite\\|w|\le L_\alpha}}
   \left[\text{negative part of complete killed current}\right]
       q(w)\nu(dw)\\
 &\quad\le
 bG[-\tau_H]\,
 \frac{q_{\max}}{2(1-2g)}
 \left[\frac{g+\eta_\alpha}{m}+g+\delta\right]
       \int R_w\nu(dw).
 \end{split}                                                \tag{12}
\]
Choose \(\delta\) first so its constant is at most
\(\varepsilon\lambda/8\), then take \(\alpha\) sufficiently small.
Because \(m\ge2\), \(g\to0\), and \(\eta_\alpha\to0\), (12) is at most
\[
 \varepsilon\,bG[-\tau_H]\,
       \frac{\lambda}{4}\int R_w\nu(dw).
 \tag{13}
\]
This is precisely an \(\varepsilon\) fraction of the available favorable fold-remainder part of \(-bG\tau_H\,dK\).

## 4. The remaining huge tail is an ordinary source

For \(|w|>L_\alpha\), the sending fence and (4) imply
\[
 O(t,z')\le C\alpha(1+\log|w|)|w|^\alpha
\]
after harmless fixed constants. Since \(\alpha<\sigma/2\),
\[
 \begin{split}
 &\int_{|w|>L_\alpha}
 \left[\frac{g+\eta_\alpha}{m}+g+O(t,z')\right]
 q(w)\nu(dw)\\
 &\qquad\le C
 \left[g+\eta_\alpha+
       \alpha(1+\log L_\alpha)L_\alpha^\alpha\right]
 L_\alpha^{-\sigma}\\
 &\qquad\le C e^{-c/\alpha}
 \end{split}                                                \tag{14}
\]
for fixed structural \(c>0\). The exact elementary integral contains
\(1/(\sigma-\alpha)\) and \(1/(\sigma-\alpha)^2\), uniformly bounded here.

Thus the huge-tail contribution is at most
\[
 C e^{-c/\alpha}\,bG[-\tau_H]\,dt.
 \tag{15}
\]
It is an ordinary-source coefficient, not a receiving posterior moment.

For the original classical prelimits, split again beyond the true approximation box. Its full receiving bound \(M_j\lesssim R_j^\alpha\) and stable tail give an additional \(O(R_j^{\alpha-\sigma})\to0\) at fixed \(\alpha\). The uniform approximation on the remaining bounded receiving region then recovers (10)--(14). The original stopping jump and true tail are included throughout; no derivative bound uniform in \(j\) is used.

## 5. Result and exact scope

The complete opposite-color killed-mark negative current is bounded by
\[
 \boxed{\quad
 \varepsilon\,bG[-\tau_H]\,
       \frac{\lambda}{4}\int R_w\nu(dw)\,dt
 +C e^{-c/\alpha}bG[-\tau_H]\,dt
 +e_{\alpha,j}\,bG[-\tau_H]\,dt
 \quad}                                                     \tag{16}
\]
on the actual sending occupation before the phase fence, where
\(e_{\alpha,j}\to0\) at fixed \(\alpha\), uniformly on that sending fence.
The prelimit remainder is a SOURCE COEFFICIENT: it is not an unweighted scalar error uniform over arbitrary unbounded \(b\). Its later integrated vanishing uses the same aggregate source-gradient bound as the other ordinary source.
The first term is absorbed in the SAME native folded clock; the second has the form of the original ordinary source and can use any already justified source-gradient bound.

For example, under the honest live gate \(H\le2\kappa\le g/2\),
\(-\tau_H/\tau\le2m/g\), so Euler's identity for a degree-one risk bounds its integrated ordinary-source price by
\(C(m/g)e^{-c/\alpha}\) times the risk. A growing-power variational loss can instead use its actual aggregate source bound, such as VHP30 (7); no bounded raw first variation is required.

True gray receivers are already nonnegative by DRE30. The new result handles opposite receivers through the fold reserve, rather than classifying them incorrectly by their RAW own-height increment.

The following remain separate:

* moderate/negative extra clock-gate deaths;
* continuous gate or phase-fence exits and initial population atoms;
* the full DFG frozen incoming gain. Formula (16) prices the ACTUAL complete killed current. It does not assert that this current is close to \(\tau(H)(G'-G)\), and that missing full-row comparison still has to be written and paid.

The original Hölder target is unchanged and unresolved.


Version 2 writes the classical-prelimit remainder with its actual height-gradient coefficient. The v1 source is `bbb518d0af4f1dbdeef6923b8b28c3d1434425ed`. The fold absorption and huge-tail estimate are unchanged.
