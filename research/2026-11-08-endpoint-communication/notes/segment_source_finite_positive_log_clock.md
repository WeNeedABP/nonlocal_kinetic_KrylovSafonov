# The variable-rate segment source has a finite positive logarithmic cost

Date: 2026-11-09 UTC. Authors: /root/scalar_endpoint and /root, independently deriving the same tagged-error identity.
Abbreviation: SLC.
Status: **exact addendum to SSR; independent audit requested.**
The unrestricted target remains unresolved.

This does not change the frozen SSR note, actual_segment_tensor_source_and_aligned_clock.md, blob 8f47f6ada11c42eeccc6981fd85bf13532666ea2. It extends CAP/LHP's positive logarithmic source bound to SSR's variable-rate, possibly history- and tag-dependent receiver channel. It does not need a common state-only row, an observed Markov channel, or a favorable difference of birth and incoming information.

## 1. The exact source and its two positive populations

Use SSR's ONE fixed radius \(R\), its actual channel \(c_R\), upper rate \(\bar a_R\), positive weight \(W\ge\vartheta\), and deterministic nonnegative \(f\) with \(\int f\le1-\vartheta\). After the SAME independent joint reflected kinetic copy, let \(p_i,\rho_i\) be the ordinary and weighted phase densities, and let
\[
 m_i=\bar a_R^{-1}(\mathcal D_R^i*k_\tau),\qquad
 g_i=\bar a_R^{-1}(\mathcal A_R^i*k_\tau)
 \tag{SLC1}
\]
be the actual normalized incoming partner and true POSTbirth densities. All these are at their same actual physical and copy times. SSR gives
\[
 0\le m_i\le p_i,\qquad
 \rho_i\ge\vartheta p_i,\qquad
 \int g_i=\int m_i .
 \tag{SLC2}
\]
The incoming masses can depend on time and can have tag fractions different from the ordinary population. The last equality holds tag by tag because the actual source changes only velocity. The source contribution to the directed equation \(D=\partial_t-\partial_\tau\) is exactly \(f(\tau)(g_i-m_i)\).

The copied birth in (SLC1) is
\[
 g_i=\frac{\gamma}{\bar a_R R^2}
                    (\operatorname{tr}\boldsymbol J_R^i*k_\tau).
 \tag{SLC3}
\]
Its direction-marked variant retains the full tensor. These are genuine receiving populations. The incoming partner \(m\) is not replaced by \(p\).

## 2. The tagged-error identity has no missing mass correction

For any positive colored pair \(q=(q_0,q_1)\) and any \(0\le b\le1\), define
\[
 {\rm Err}_q(b)=\int[q_0b^2+q_1(1-b)^2].
 \tag{SLC4}
\]
This definition allows subprobabilities and arbitrary tag fractions. It satisfies exactly
\[
                  \int(2bq_1-b^2q)=\int q_1-{\rm Err}_q(b).
 \tag{SLC5}
\]
Set \(b_\rho=\rho_1/(\rho_0+\rho_1)\), and let
\[
 r_\rho={\rm Err}_\rho(b_\rho)
       =\pi_1-\int\rho_1^2/\rho ,
\]
where the CAP martingale preserves the original tag mass \(\pi_1\).
The full-phase information source is therefore
\[
 \begin{aligned}
 S_R&=f(\tau)\int[2b_\rho(g_1-m_1)-b_\rho^2(g-m)]\\
    &=f(\tau)[{\rm Err}_m(b_\rho)-{\rm Err}_g(b_\rho)] .
 \end{aligned}                                                   \tag{SLC6}
\]
The term \(\int(g_1-m_1)\) cancels EXACTLY by (SLC2). No equality of either population's tag fraction with \(\pi_1\) is required.

Since \(m_i\le p_i\) and \(\rho_i\ge\vartheta p_i\),
\[
 {\rm Err}_m(b_\rho)\le{\rm Err}_p(b_\rho)
                          \le\vartheta^{-1}r_\rho .
\]
The true birth square is nonnegative, hence
\[
          S_R\le f(\tau)r_\rho/\vartheta,\qquad
 \frac{(S_R)_+}{r_\rho+\eta}\le f(\tau)/\vartheta
                       \quad(\eta\ge0).
 \tag{SLC7}
\]
This proof works even when the predictable row and source retain the tag or complete history. It does not assert that copying commutes with a state-dependent physical Markov channel. Even for a physical Markov birth, its copied information difference need not have the sign of its uncopied information difference.

If a separate killing operation is introduced, (SLC5) displays the exact additional term \(f\int(g_1-m_1)\). Its true death/exit contribution and the resulting varying tag mass must be retained in the complete phase/risk balance. The present theorem is conservative, as are SSR and the raw all-horizon TSC law. It does not remove any actual exit value from a localized construction.

## 3. All source pressure is bounded by its deterministic clock

Let \(\mathcal T_\rho\) be the genuine residual joint-phase information current of the weighted actual physical row and the fixed copy. At positive copy times the exact equation is
\[
                  D E(\rho)=\mathcal T_\rho+S_R .
 \tag{SLC8}
\]
The physical generator has the weighted original row, not a row assigned to an observed state. Along a diagonal \(t=t_0-\tau\), fixed tag masses give
\[
 \frac d{d\tau}\log(r_\rho(t_0-\tau,\tau)+\eta)
            =\frac{\mathcal T_\rho+S_R}{r_\rho+\eta}.
\]
Thus
\[
 \int_{\tau_0}^{H}\frac{\mathcal T_\rho}{r_\rho+\eta}d\tau
 \ge
 \log\frac{r_\rho(t_0-H,H)+\eta}
          {r_\rho(t_0-\tau_0,\tau_0)+\eta}
      -\vartheta^{-1}\int_{\tau_0}^{H}f(\tau)d\tau .
 \tag{SLC9}
\]
The positive source cost is at most \((1-\vartheta)/\vartheta\), independently of \(R\), the variable source rate, and the copy floor. The physical endpoints remain the actual different times on that diagonal.

On a rectangle the unnormalized identity is instead
\[
         \int w\mathcal T_\rho
                   =\mathcal B_w(E(\rho))-\int w S_R,
 \tag{SLC10}
\]
where \(\mathcal B_w\) is the complete FOUR-face functional in SSR20. The initial face on a later physical block is not zero. A diagonal logarithmic bound is not substituted for a same-time rectangle comparison.

LHP's independent coarse/fine information hypotheses can now be attached to this source without its constant-rate or additive-convolution premise. For example, if on a unit \(t_0\)-strip the coarse risk is at least \(c_*>0\) and the integrated fine risk is at most \(\epsilon\), Jensen in (SLC9) gives the pressure
\(\log[(c_*+\eta)/(\epsilon+\eta)]-(1-\vartheta)/\vartheta\).
Those endpoint hypotheses still need their own actual-law proof.

## 4. A paid native replacement inside the exact birth square

Use SSR Section 6's raw TSC law, fixed horizon, and \(0<R\le1\). Put \(F=\operatorname{clip}_{[0,1]}U_\alpha\). For any observed \(b\in[0,1]\),
\[
             |(I-b)^2-(F-b)^2|\le2|I-F|.
 \tag{SLC11}
\]
The field in a true birth error is evaluated at the TRUE receiving physical phase; the field in the incoming error is evaluated at the original incoming phase. The same observation is then added to that phase. These locations are not interchanged.

Let \({\rm Err}_m^F(b)\) and \({\rm Err}_g^F(b)\) denote the latent incoming and true-receiving expectations of \((F-b(O))^2\), with precisely those normalized measures. SSR23--24 and the ordinary deficit estimate imply
\[
 \int_0^T
   \bigl(
     |{\rm Err}_m(b)-{\rm Err}_m^F(b)|
     +|{\rm Err}_g(b)-{\rm Err}_g^F(b)|
   \bigr)dt
      \le C_T\alpha ,
 \tag{SLC12}
\]
uniformly over all positive copy horizons, all observed functions \(b\in[0,1]\), and \(0<R\le1\). The inequality follows before taking the copy expectation, so no copy score or likelihood-ratio comparison enters.

Consequently, on a fixed physical/copy rectangle with regularization \(\eta>0\), replacing both errors in the exact source (SLC6) by these SAME-field errors costs at most
\[
                         C_T\alpha/\eta
 \tag{SLC13}
\]
after division by \(r_\rho+\eta\) and integration against the deterministic clock \(f\). The proof uses the uniform bound in (SLC12) pointwise in the chosen copy horizon and \(\int f\le1\). It is also valid on a diagonal strip after changing coordinates and enlarging the finite physical interval. The long-history version requires the explicit AHB/LHP range envelope in place of \(C_T\alpha\); it is not asserted from an unspecified horizon constant.

The retained negative receiver square is therefore genuinely
\[
 -\,\frac{f(\tau)\gamma}{\bar a_RR^2}
   \mathbb E\!\int\!
      \bigl(F(t,X,V_{\rm rec})-b_\rho(O_{\rm rec})\bigr)^2
            \,d(\text{actual segment receiver and copy}),
\]
with its exact normalization supplied by (SLC3). This is useful bookkeeping for RIC's paired receiver/posterior commutator. It does not bound that commutator by instantaneous physical purity: the posterior at a shifted observation remains a different object from the physical receiving field.

## 5. Supported improvement and remaining step

The finite positive logarithmic clock now holds for the exact tensor source, with NO common-state or Markov-channel restriction. The incoming rate bias is paid by the ordinary floor, and the potentially unequal incoming tag fractions cancel between true birth and its incoming partner. Native raw fidelity may replace the tag by the same physical field in BOTH error squares at the displayed regularized cost.

What remains is a signed temporal estimate linking the retained receiver square, the original-row phase current and the transport/copy commutator. Neither (SLC7) nor (SLC12) supplies this estimate, and neither permits an unrecorded \(R(\tau)\) selection or removal of the complementary large-jump action.

Exact supporting references: CAP 8d7628339d889c1fb8b759d78be4474338b9de7e; LHP dccb2993af8d7b11044a9082357c4e4ec7ac2c76; RIC f9e9157554d5f8b78ac50cce236b7fba2271027d; SSR 8f47f6ada11c42eeccc6981fd85bf13532666ea2. The present source-error identity is derived in full above.

