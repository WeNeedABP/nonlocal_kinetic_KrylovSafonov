# CFP30 — A common folded-gray stop retains opposite jumps and pays their fine-label error

**18 November 2026, version 1.** Proposed same-law stopping and fine-face lemma; independent audit requested. This removes the need to kill an original color at an opposite jump. Such a jump remains a genuine live record; the probability of ever acquiring the wrong original label while live is \(O(\alpha)\). No native Fisher comparison is proved here.

Sources read at their exact global folded statements: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`, Sections 3--5; RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`, RHI1; DFB28 `7597a8e7aba8a05a98f00ea3113374b22d27cd9e`; LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`; BGS30 v2 `3731817f0b410dea1d7c3945bef981f0535c2523`; REF30 v2 `379379cf0fa5064782958c4bd77341b3e287677f`; EPR30 `22e95d47ac3da2c5960677cf964a88578719cc61`. Root supplied the first-live-crossing proof below after the common-fold stop was proposed here.

## 1. The global folded law does not require an own-color branch

Fix the original classical CPB law on \([0,T_*]\), with immutable initial bit \(I\) and true box exit \(\tau_j\). The folded field is
\[
 H_j=\min(W_j,1-W_j).
\]
CPB's concave Tanaka construction and RHI1 hold on BOTH branches, globally before the original box:
\[
 dH_j=dM_j-dK_j+e_jdt,\qquad
 dK_j\ge{\lambda\over4}
       \left(A_{W_j}+\int R_j(w)\nu(dw)\right)dt .
 \tag{1}
\]
Here
\[
 R_j(w)=s(W_j)\delta_w^2W_j-\delta_w^2H_j\ge0,\qquad
 s(W)=1\ (W\le1/2),\quad s(W)=-1\ (W>1/2).
\]
The actual row is the same increment-even \(q_j\), independent of the initial color. Nothing in (1) requires \(s(W_j)=1-2I\). That equality is used only up to the first label crossing below.

Use LAB's actual barrier and cumulative source subtraction:
\[
 \widehat H_j=H_j+B_\alpha-E_{\alpha,j},\qquad
 d\widehat H_j=d\widehat M_j-d\widehat K_j,\quad
 d\widehat K_j\ge dK_j,
\]
\[
 B_\alpha\ge0,\quad
 E_{\alpha,j}(T_*)\le C\alpha+o_j(1),\quad
 \widehat H_j\ge-C\alpha
 \tag{2}
\]
at all actual receivers, with the fixed-alpha classical limit first.

Define the COMMON stop
\[
 \boxed{\qquad
 S_j=\tau_j\wedge\inf\{t\ge0:\widehat H_j(t,Z_t)\ge g\},
 \qquad g=\alpha A .
 \qquad}                                                   \tag{3}
\]
Unlike the former own-color stop, (3) is a function of the actual common phase path and the common folded field alone. It is independent of \(I\), the output, and every prospective observation horizon. No terminal strip cap is counted as a death of all remaining paths.

At each live sender,
\[
 H_j<g+E_{\alpha,j}(T_*)=:\kappa_{\alpha,j}<1/4
 \tag{4}
\]
for small alpha. The LAB coercive comparison therefore confines every live phase to its same polynomial region. This deduction is direct from \(\widehat H_j<g\); it no longer needs an own-branch identification.

At every true death, \(\widehat H'_j\ge g\) for sufficiently large \(j\). This is immediate for the first-entry part of (3), and follows from LAB's full receiver barrier domination for an actual box exit. Thus every actual death is a folded-gray receiver. Opposite-color jumps with \(\widehat H'_j<g\) survive.

## 2. First live color crossing costs the original fold remainder

Call an original color correct at a live time if
\[
 I=0,\ W_j<1/2,\qquad\hbox{or}\qquad
 I=1,\ W_j>1/2 .
\]
The tie \(W_j=1/2\) is not live under (2)--(4) for small alpha.

Initial incorrect labels have probability \(O(\alpha)+o_j(1)\), because the prescribed initial law has
\(E|W_j(0,Z_0)-I|\le C\alpha+o_j(1)\).

Start from a correct initial label. A continuous crossing to the other branch while live is impossible: at a continuous crossing \(H_j=1/2\), so
\[
 \widehat H_j\ge1/2-E_{\alpha,j}(T_*)>g.
\]
The common stop has already occurred.

Therefore the FIRST incorrect live state must be created by an actual marked jump from the correct branch. The sending state has \(Y_I=H_j<\kappa_{\alpha,j}\), where
\(Y_I=I+(1-2I)W_j\). A wrong but still live receiver satisfies
\(Y'_I>1-\kappa_{\alpha,j}\). The actual one-mark fold remainder at this correct sender is
\[
 r_j(w)=H_j+(1-2I)(W'_j-W_j)-H'_j
       =Y'_I-H'_j
       =2Y'_I-1
       \ge1-2\kappa_{\alpha,j}\ge1/2 .
 \tag{5}
\]
Its paired sum is exactly \(R_j(w)\) in (1).

Use the original mark compensator until the common stop and the first crossing. Evenness gives
\[
 \int_{\rm first\ live\ crossing}q_j(w)\nu(dw)
 \le {q_{\max}\over2(1-2\kappa_{\alpha,j})}
                          \int R_j(w)\nu(dw).
\]
The original stopping mark is included by the predictable sending trace \(1_{\{t\le S_j\}}\). The clock in (1), together with LAB's stopped supermartingale budget, yields
\[
 \boxed{\qquad
 P(\text{ever incorrectly labeled while live on }[0,T_*])
                \le C\alpha+o_j(1).
 \qquad}                                                   \tag{6}
\]
The initial incorrect probability is included. Returning to the correct branch later does not change this upper bound.

This is a statement about actual paths and actual jumps. It does not replace a surviving opposite receiver, reassign its immutable initial color, or assume that ordinary-time graph equality holds at marks.

## 3. The fine geometric contrast remains on every correctly labeled record

For a correctly labeled live color-0 record, (4) gives
\(W_j<\kappa_{\alpha,j}\). For a correctly labeled live color-1 record,
\(W_j>1-\kappa_{\alpha,j}\). Thus any such opposite-color live pair at the same physical time satisfies
\[
 W_j(z_1)-W_j(z_0)>1-2\kappa_{\alpha,j}.
 \tag{7}
\]
The actual sharp-field same-time modulus, with its fixed-alpha approximation error, excludes both colors from a common good fine output whenever its input diameter \(\rho_f\) obeys
\[
 \rho_f^\alpha+2\delta_j<1-2\kappa_{\alpha,j},
 \tag{8}
\]
with the source's structural modulus factor included if that convention is used.

For the usual fixed-parameter choice
\(r_f=e^{-\sigma K A}\), good normalized Gaussian noise radius polynomial in \(A\), and sufficiently large fixed \(K\), the left side has the required strict margin against
\(1-2\alpha A-O(\alpha)\). Every additional independent seed/noise-tail condition remains the declared condition of the chosen observation.

At such an output, the correctly labeled good population has only ONE original color. The exact pure-color risk is therefore zero. The incorrect live records are not erased from the experiment; they belong to the fine bad population with the mass in (6).

## 4. Exponential and polynomial fine prices

For the exponential weight
\(\Phi_c=e^{-\widehat H_j/(c\alpha)}\), LAB gives
\(\Phi_c\le M_c=e^{C/c}\). Consequently
\[
 \int \Phi_c\,1_{\rm incorrect}\,d\mu^{\rm live}
                         \le C_c\alpha+o_j(1)
 \tag{9}
\]
uniformly at every physical time. For the raw two-slot geometric risk
\(Q_0^{1-p}Q_1^p\), \(0<p\le1/2\), or the three-slot raw power risk, the usual positive-population Hölder/subadditivity bound gives a fine error at most
\[
 C_{c,p}\alpha^p+o_j(1)
 \tag{10}
\]
from this bad population. The total weighted population is bounded by \(M_c\); the proof uses the integrated bad mass, not conditional output probabilities.

For the fixed-degree TPG loss, LAB instead gives the deterministic live coefficient bound
\[
 (1-h)_+^\ell(1+h_-^m)\le2,\qquad h=\widehat H_j/(\alpha A).
\]
Thus the bad coefficient moment is \(O(\alpha)+o_j(1)\). REF's coefficient-floor finite-increment proof applies to any positive subpopulation with that moment bound; its independence hypothesis was used only to identify a noise flag's moment as exactly epsilon times the full moment. Applying that same proof directly gives
\[
 C_{m,p}\alpha^\vartheta+o_j(1),\qquad
 \vartheta={p\over m(1-p)+p},
 \tag{11}
\]
for the TPG fine bad-label contribution.

For either fixed exponent \(p\) or \(\vartheta>0\), an age face multiplier
\(r_f^{-\gamma}=e^{\gamma\sigma K A}\) preserves the vanishing error when
\(A=o(\log(1/\alpha))\). This does not pay any unrelated bad-noise or covariance error; it only prices the original-color mismatch retained by the common stop.

## 5. Receiving consequences, with the full original mark block intact

For TPG, every death in (3) has literal zero loss for every decision. CRF/BGS also retain the same FULL even-row inverse term: at a gray killing mark,
\[
 {\cal J}^{\rm kill}\ge(\ell-1)G L,\qquad
 {\cal I}\ge-(q-1)G L,\qquad q=m-1\le\ell,
\]
so \({\cal J}^{\rm kill}+{\cal I}\ge0\). There is no opposite-death absorption and no loss of a fraction of the original fold clock. The clock is used only to establish the label-error probability (6).

For an exponential envelope, the actual gray weight is at most \(e^{-A/c}\). EPR's live-mass/global-likelihood proof applies to the common stop with an even simpler death partition: gray and true box only. Its actual first-variation gray price remains the stated one, and there is no opposite removal term. Every opposite receiving gain remains in the full native current.

This is also the natural stop for a pure-Gaussian gray-killed two-atom experiment. It avoids an additional non-gray death in that calculation. A general-mixture native coercivity theorem is still separate.

## 6. Coarse and conditional mass checks

The stopped budgets used above hold under each original initial color:
\[
 E\widehat K_j(t\wedge S_j)+
 E(\widehat H_j(t\wedge S_j))_+
                    \le C\alpha+o_j(1).
\]
The proof is the same localized optional sampling as LAB/EPR and uses the globally bounded negative endpoint. Thus gray removal probability is \(O(1/A)\), and the original nontrivial color masses remain positive.

On the initial compact posterior core, the modified height has positive mean \(O(\alpha)\). TPG has coarse taper factor \(1-C\ell/A\); the exponential has a positive Jensen lower bound depending on the fixed \(c\). The common initial filter removes only gray points. It does not create a separate initial opposite exclusion.

All these statements retain the fixed-alpha classical limit before alpha decreases. They preserve the same law and the same original immutable labels. The exact unrestricted target remains open at the native horizon comparison.
