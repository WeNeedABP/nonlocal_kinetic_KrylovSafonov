# TPG30 — A genuine gray-zero loss with positive polynomial decision profiles

**18 November 2026, version 2.** Exact auxiliary construction and frozen-current corollary. Native height/output coupling remains open. The whole-loss convex-root lemma CRF30 resolves the componentwise low-order warning from version 1; this note still does not assert a complete current inequality.

Version 1 is preserved at `8c71fd220d143c1c69d4d6821e0a279fa8c14284`. CRF30 is frozen at `6155d58c3a40212084c9c2c6780911535a878a0e`.

Sources: EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`; COV30 `38ceb7b2788b0348e88bba839ddf20e18cf11c2b`; CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`.

## 1. Definition and exact positivity

For integers \(m\ge3\), \(r\ge2\), define
\[
 \tau_r(h)=(1-h)_+^r,\qquad
 L_b(h)=\tau_r(h)\{(b+h_-)^m-h_-^m\},\quad b>0.
 \tag{1}
\]
Here \(h_-=(-h)_+\). The inner shift uses only the negative part of the actual height. This is a different loss from the all-sign shifted hinge.

Every \(L_b\) is nonnegative, decreasing, and convex in \(h\). For \(h<0\), both factors in (1) are nonnegative convex decreasing functions, so their product is convex decreasing. For \(0<h<1\), it equals \(b^m(1-h)^r\). At zero the left derivative is
\[
 -r b^m-mb^{m-1},
\]
while the right derivative is \(-r b^m\), an upward jump. At one, value and derivative join continuously to zero for \(r\ge2\).

For EVERY actual height, including positive heights,
\[
 L_b(h)=\sum_{k=1}^m c_k(h)b^k,\qquad
 c_k(h)=\binom mk\tau_r(h)h_-^{m-k}\ge0,
 \tag{2}
\]
where the \(k=m\) coefficient is defined as \(\tau_r(h)\), including at \(h_-=0\). Each coefficient \(c_k(h)\) is itself convex and decreasing. The \(k=m-1\) coefficient has a genuine linear kink at zero; it must not be treated as a high-order hinge.

At every real gray receiver \(h\ge1\),
\[
 L_b(h)=0\quad\hbox{for EVERY decision }b.
 \tag{3}
\]
Thus an honest stop at this threshold has a literally zero receiving loss. This statement does not depend on refitting the decision at the receiver.

## 2. Bayes envelope and exact pure-color face

Use the same three slots as EXF:
\[
 a=1-2p,\quad \alpha_* =a,\quad \alpha_0=\alpha_1=p,
 \quad0<p\le1/3,\quad \rho_*=\rho_0+\rho_1,
\]
and
\[
 F(y)=\inf_{\prod b_j^{\alpha_j}=1}
       \sum_j\alpha_j\int L_{b_j}(h)\rho_j(y,dh).
 \tag{4}
\]
This is concave, coordinatewise nondecreasing, and degree one in the actual positive input populations, because it is an infimum of positive linear losses.

The pure-color endpoint is exactly zero, even when the remaining color has negative heights. Send the star root and the present-color root to zero, while the absent-color root enforces the product constraint. Every term in (2) has strictly positive degree in the root, so the present loss tends to zero under the finite coefficient moments.

Gray inputs contribute no coefficient at all. One may retain them as zero-weight records or use a genuine gray stop; the choice must be consistent with the subsequent native ledger. Returning records and immutable-bit disagreements cannot be discarded merely because some earlier height was gray.

## 3. EXF is a theorem for positive-polynomial profiles

Inspecting EXF's proof shows that the only frozen-height structural input is the following: the three observed decision profiles are positive polynomials with degrees \(1,\ldots,m\), their star coefficients are sums of the two color coefficients, and the original row is common and lies in \([\lambda,\Lambda]\). Formula (2) gives exactly those hypotheses for arbitrary actual heights.

Therefore, at fixed height labels, the complete EXF proof applies to (4):
\[
 J_{\rm frozen}\ge {c_*\over m}\kappa^{\sigma-2}{\cal V}_L
                         -C_*mp\,\kappa^\sigma E .
 \tag{5}
\]
At the actual compatible covariance with
\(\theta_m=\theta_0m^{-2/\sigma}\), the frozen kinetic clock is
\[
 E'\ge \theta_m r_{\rm age}^{2/\sigma-1}{\cal V}_L
                         -{\Gamma_*pm^2\over r_{\rm age}}E .
 \tag{6}
\]
The notation \(r_{\rm age}\) in (6) is the remaining observation age; it is distinct from the taper exponent \(r\).

No positive-height bad-output estimate and no moment-dominance gate are required for this FROZEN conclusion. As in EXF, a full Gaussian receiving current can be positive infinite; (5) is a lower bound and does not certify a finite native upper current or a heavy-tail replacement.

## 4. Initial coarse supply is particularly simple

Put the actual scaled height \(h=H/g\), \(g=\alpha A\). On COV's actual initial output core, each color has a conditional positive-height mean at most \(C\alpha\). Since
\[
 L_b(h)\ge \tau_r(h)b^m,\qquad
 \tau_r(h)\ge(1-h_+)^r_+,
\]
Jensen or Bernoulli gives
\[
 \mathbb E[\tau_r(H/g)\mid Y,i]\ge1-Cr/A.
\]
The raw three-slot variational formula and coordinatewise monotonicity imply, on that core,
\[
 F(y)\ge (1-Cr/A)R_p(P_0(y),P_1(y)).
 \tag{7}
\]
Thus a fixed small bound on \(r/A\) gives a positive actual coarse supply. The negative-only inner shift creates no adverse \(m/A\) term in this lower bound, because it only increases the loss. Finite moments of its coefficients are still required for upper estimates.

The kinetic covariance depends on \(m\). COV's fixed-covariance statement alone does not justify a growing-\(m\) horizon choice: the actual Gramian normalization and the native strip constants must be recalculated if \(m\) varies with alpha.

## 5. A source-safe height shift, with its genuine threshold

Suppose the actual folded process has
\[
 dH=dM-dK+e_t\,dt,\qquad e_t\le\overline e
\]
at the fixed-alpha classical stage. One may define the real, adapted shifted height
\[
 \widehat H_t=H_t-\overline e\,t.
 \tag{8}
\]
Then its remaining drift beyond \(-dK\) is nonpositive. Every coefficient \(c_k(\widehat H_t/g)\) is convex decreasing, so its drift from this error has nonnegative sign. This removes the need for a uniform derivative estimate near the gray boundary.

The honest zero-loss gray threshold is now
\[
 H_t\ge g+\overline e\,t .
 \tag{9}
\]
The threshold shift, its initial convention, every actual jump receiver, and the extra width in the sharp geometric fine-face argument must all be retained. One cannot apply (8) to the source while continuing to use the unshifted stopping time. The fixed-alpha classical error must be included in \(\overline e\) before taking its limit.

This is useful because a naive bounded source slope is false: a rare color with height \(h\uparrow1\) can make the optimized risk behave like \((1-h)^{rp}\), whose derivative is unbounded when \(rp<1\).

## 6. The actual remaining native gate

Convexity of each \(c_k\) gives genuine nonnegative folded drift and jump births, but it does NOT remove the joint height/observation cross term. The actual receiver contains both the new height and the shifted observation. It cannot be replaced by a sum of the frozen current (5) and an independent positive scalar-height current without retaining that cross term.

There is a concrete warning about componentwise receiving estimates. The coefficient
\[
 c_{m-1}(h)=m(1-h)_+^r h_-
\]
contains a genuine first-power negative hinge. A receiving estimate that assumes every EXPANDED coefficient has order at least \(m-1\) is invalid for (1). However, CRF30 proves that the WHOLE loss \(L_b^{1/q}\) is globally convex for every \(1\le q\le\min(r,m-1)\). Thus, when \(r\ge m-1\), the exact full-loss Fenchel identity uses \(q=m-1\) and inverse exponent \(1/(m-2)\). Its two nonnegative receiving reserves and every actual receiver are retained. This resolves the low-order algebraic gate without estimating that coefficient in isolation.

Accordingly, (1) solves the positive-profile and literal gray-receiver interface at the frozen level. It leaves the full original native mark comparison with the retained frozen Fisher term, the real stopping ledger, compatible tail estimates, and the fine bad-input modulus as genuine open obligations.
