# A saturating clock-augmented loss with one exact native envelope current

**SAC30 v1, 18 November 2026.** This note gives a single nonnegative convex loss whose native current contains an adjustable positive curvature-clock term. It uses **one** genuine minimizing decision. The extra loss is a positive mixture of lower-power hinges, so its complete receiving term has its own valid Fenchel remainder. No derivative of an externally supplied active decision is dropped, and no difference of one-sided current inequalities is taken.

The loss is uniformly bounded by a fixed multiple of the original powered loss independently of the clock-shift parameter. The exact signed current is established below. A favorable sign for its remaining native reserve minus auxiliary dilation is **not** established.

Dependencies: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`; RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`; FNH30 `dea844896c405a7027642b6d49dd67c5190eb1f7`; FGH30 `e61dc208dbad20ff12859e70775cae676b2cba4b`; FKG30 `c8b280815e3e4b819260dc09a2addd6345481ed4`. The finite raw-tail weighted clock is WFC30, `609928baa2f39b5307d6e4d15a1f5f7ae8c82a90`.

## 1. Actual height, immutable bit, clock, and stop

Use the same classical folded law, immutable original bit `I`, true box stop, and first-own-gray stop as RHI/FGH. On the live population,

\[
 H=\min(W_j,1-W_j)
\]

equals `W_j` for bit zero and `1-W_j` for bit one. The exact stopped folded semimartingale is

\[
 dH=dN-dK+e_j(t)\,dt,
 \qquad K\text{ continuous predictable increasing},
 \qquad0\le e_j\le h_j+C_H\alpha^2.
 \tag{1}
\]

The clock retains its original coercivity against `A_W` and the folded full-mark remainder. It is not refitted to an output or horizon. At any actual velocity jump, `Delta K=0` and the receiving folded height is the true value

\[
 H'=\min(W_j(t,X_t,V_{t-}+w),1-W_j(t,X_t,V_{t-}+w)).
\]

For a decision `a in[-eta,delta+eta]`, set

\[
 a_0=a,\qquad a_1=\delta-a,\qquad s_i=a_i-H.
\]

At every live sender, the original RHI powered loss is exactly
`c_q delta^{-q}(s_i)_+^q`, where `c_q=2^{q-1}`. At receiving states this note explicitly uses the displayed folded, color-retaining extension. It is not silently identified with the original two-sided raw hinge at an opposite endpoint. Its true receiving cost is paid in Section 7.

Take an integer `q>=3` and parameters

\[
 \eta_{\rm aug}\ge0,\qquad \zeta\ge1.
\]

To avoid confusing the augmentation parameter with the decision-range parameter, abbreviate `eta_aug` by `b>=0` in the formulas below.

## 2. A positive finite difference of powers

For `k>=0` define

\[
 P_q(s,k)=(s_+)^q-(s-k)_+^q
        =q\int_0^k(s-u)_+^{q-1}\,du.
 \tag{2}
\]

It obeys

\[
 0\le P_q(s,k)\le
 \min\{(s_+)^q,\ qk(s_+)^{q-1}\}.
 \tag{3}
\]

It is convex in `s` because it is a positive mixture of convex power-`q-1` hinges. Define the single augmented particle loss

\[
 {\cal L}_{b,\zeta}(s,k)
  =c_q\delta^{-q}
       \big[(s_+)^q+bP_q(s,\zeta k)\big].
 \tag{4}
\]

It satisfies the uniform pointwise bounds

\[
 c_q(s_+/\delta)^q
 \le{\cal L}_{b,\zeta}(s,k)
 \le(1+b)c_q(s_+/\delta)^q.
 \tag{5}
\]

In particular no factor involving `zeta K` appears in its raw receiving growth.

Let

\[
 u=c_q(s_+/\delta)^{q-1},\qquad
 u_\zeta=c_q((s-\zeta k)_+/\delta)^{q-1}.
\]

Its derivative in `s` is

\[
 \partial_s{\cal L}_{b,\zeta}
  =\frac q\delta[(1+b)u-bu_\zeta],
 \qquad
 \frac q\delta u\le\partial_s{\cal L}_{b,\zeta}
                   \le(1+b)\frac q\delta u.
 \tag{6}
\]

The derivative bound is independent of `zeta`.

## 3. Exact native clock coefficient

For a held-fixed current decision, `ds_i=-dH=dK-dN-e_jdt` and `dk=dK`. Direct differentiation of (4) gives

\[
 \boxed{\quad
 (\partial_s+\partial_k){\cal L}_{b,\zeta}
 =\frac q\delta
     [(1+b)u+b(\zeta-1)u_\zeta]\ge0.
 \quad}
 \tag{7}
\]

Thus the actual clock contribution is exactly (7) times `dK`. This includes no approximation in `K`.

Two choices illustrate the distinct parameters:

- If `zeta=1`, the coefficient is exactly `(1+b)` times the original powered-loss clock gradient.
- If `b=1` and `zeta` is large, the loss, source slope, and true receiving growth remain bounded by twice their base versions, while the clock gains the additional nonnegative term `(zeta-1)u_zeta`. That gain is concentrated where the accumulated clock has not already extinguished the shifted hinge.

The latter is a saturated gain, not an everywhere constant multiplication by `zeta`. When `zeta K>=s_+`, the shifted gradient vanishes. That restriction is retained in every displayed current.

The adverse source in (1) is precisely

\[
 (\partial_s{\cal L}_{b,\zeta})e_j,
\]

and (6) bounds it by `(1+b)` times the original source slope, independently of `zeta`.

## 4. Every genuine receiving mark has a valid separate remainder

For `m>1`, real `x,x'`, and `R>0`, define

\[
 \begin{split}
 {\cal F}_m(R;x,x')
 ={}&R(x'_+)^m-(x_+)^m
       -m(x_+)^{m-1}(x'-x)\\
 &-(m-1)(x_+)^m[1-R^{-1/(m-1)}].
 \end{split}
 \tag{8}
\]

The positive-part power conjugate identity gives `F_m>=0` for every real receiver. No receiving value is optimized or replaced in the application.

At an actual velocity jump, `k` is unchanged and
`s_i'=a_i-H'`. Let `R=G'/G` be the true observation ratio. Formula (2) gives the exact decomposition

\[
 \begin{split}
 &R P_q(s_i',\zeta k)-P_q(s_i,\zeta k)
            -\partial_sP_q(s_i,\zeta k)(s_i'-s_i)\\
 &\quad=(q-2)P_q(s_i,\zeta k)
                   [1-R^{-1/(q-2)}]
       +{\cal F}_{P}(R;s_i,s_i',\zeta k),
 \end{split}
 \tag{9}
\]

where

\[
 {\cal F}_{P}
  =q\int_0^{\zeta k}
          {\cal F}_{q-1}(R;s_i-u,s_i'-u)\,du\ge0.
 \tag{10}
\]

This is the reason for using the positive finite difference rather than an arbitrary linear clock correction. Its entire cross term is a positive mixture of already valid power-hinge identities.

The upper limit in (10) creates no uncontrolled tail growth: the integrand is zero once `u` exceeds both positive hinge arguments. All full receiving values and all original mark sizes remain in (9)--(10).

For the base term retain `F_q(R;s_i,s_i')`. The two remainders are distinct positive terms in one exact decomposition. Neither is spent twice.

## 5. One genuine minimizing envelope

For a prospective horizon `T`, put `r=T-t` and retain the actual future-free chart

\[
 \Xi_t=(X_t+rV_t,V_t).
\]

Let `G_r(y-Xi_t)>0` be a normalized smooth observation of the type used in FNH/FGH/FKG. Use outer power one. Define

\[
 \begin{split}
 Q_{b,\zeta,a}(t,y)
   &=\sum_{i=0}^1
       E[1_{\rm live,I=i}\,
          G_r(y-\Xi_t){\cal L}_{b,\zeta}(a_i-H_t,K_t)],\\
 B_{b,\zeta}(t,y)&=\inf_{a\in[-\eta,\delta+\eta]}
                         Q_{b,\zeta,a}(t,y),\\
 E_{b,\zeta}(t)&=\int B_{b,\zeta}(t,y)\,dy.
 \end{split}
 \tag{11}
\]

All displayed derivatives below hold the **current minimizing decision of this one functional** fixed. The usual unique-decision regularization, with a deterministic output penalty retained until removed, justifies the envelope passage at fixed classical parameters. Alternatively one may use the ordinary almost-everywhere envelope derivative and the actual finite removal secants.

No term of the form `(partial_a Q_0) da_1/dt` is discarded. The decision in (11) is not borrowed from the unaugmented risk or from an inward-shifted risk.

The KKT gradient for color `i` is

\[
 v_i=(1+b)u_i-bu_{i,\zeta},
 \qquad u_i\le v_i\le(1+b)u_i.
 \tag{12}
\]

The interior balance and the constrained endpoint inequalities are the same as FKG, with `v_i` in place of `u_i`. Its paired estimate has

\[
 v_0v_1\le(1+b)^2\Theta_0\Theta_1,
\]

and the endpoint gradient is bounded by `(1+b)sqrt(Theta_i)`. Thus the corresponding KKT backprojection constants depend on `b` but **not on `zeta`**. This observation does not remove any needed clock moment from a later test.

## 6. Exact signed current before any upper bound

Write

\[
 C=c_q\delta^{-q},\quad
 F_i=(s_i)_+^q,\quad
 P_i=P_q(s_i,\zeta K_t),
 \quad
 \Psi_m=G_r^{-1/(m-1)}.
\]

All quantities in this section are evaluated at the current decision from (11). Let `L_crow` denote the actual physical velocity-jump generator applied to the observation at the current sender.

Define the nonnegative native clock measure

\[
 d{\cal C}_{b,\zeta}
 =\int dy\sum_i E\left[
 1_{\rm live,I=i}\,
 G_r\frac q\delta
   ((1+b)u_i+b(\zeta-1)u_{i,\zeta})\,dK_t\right].
 \tag{13}
\]

Define the nonnegative full receiving reserve

\[
 {\cal R}_{b,\zeta}(t)
 =C\int dy\sum_i E\left[
 1_{\rm live,I=i}G_r
   \int\big\{
     {\cal F}_q(R;s_i,s_i')
       +b{\cal F}_{P}(R;s_i,s_i',\zeta K_t)
       \big\}\,crow(t,Z_t,w)\,\nu(dw)\right].
 \tag{14}
\]

The exact inverse-kernel mark term is

\[
 {\cal M}_{b,\zeta}(t)
 =C\int dy\sum_i E\left[
 1_{\rm live,I=i}G_r
 \left\{
 (q-1)F_i\frac{L_{crow}\Psi_q}{\Psi_q}
 +b(q-2)P_i\frac{L_{crow}\Psi_{q-1}}{\Psi_{q-1}}
 \right\}\right].
 \tag{15}
\]

It is signed until bounded. The actual auxiliary dilation is

\[
 {\cal D\!il}_{b,\zeta}(t)
 =C\int dy\sum_i E[
 1_{\rm live,I=i}(F_i+bP_i)
                  \partial_rG_r(y-\Xi_t)].
 \tag{16}
\]

The native source is

\[
 {\cal S}_{b,\zeta}(t)
 =\int dy\sum_i E[
 1_{\rm live,I=i}G_r
       \partial_s{\cal L}_{b,\zeta}(s_i,K_t)e_j(t)]
 \ge0.
 \tag{17}
\]

Finally, `D_{b,zeta}` denotes the **actual** nonnegative finite-removal secant of (11) at the one true killing measure. It is not replaced by the current loss of an independently selected decision.

The full product formula, (7), and the exact decompositions (8)--(10) give

\[
 \boxed{\quad
 dE_{b,\zeta}
 =d{\cal C}_{b,\zeta}
   +[{\cal R}_{b,\zeta}
      -{\cal M}_{b,\zeta}
      -{\cal D\!il}_{b,\zeta}
      -{\cal S}_{b,\zeta}]\,dt
   -dD_{b,\zeta}.
 \quad}
 \tag{18}
\]

The future-free chart cancels physical transport exactly, so its explicit kernel contribution is `-partial_rG`, which fixes the sign in (16)--(18).

One may first establish (18) on finite mark annuli and bounded clock localizations. At fixed classical `j`, field values are bounded; the additional clock derivative is bounded for fixed parameters, and all receiving power terms have the same raw growth as the base loss. The full-mark limit retains the nonnegative remainders. Every real time face remains when (18) is integrated.

If the declared observation has the two actual-row bounds

\[
 (q-1)\frac{L_{crow}\Psi_q}{\Psi_q}\le C_*/r,\qquad
 (q-2)\frac{L_{crow}\Psi_{q-1}}{\Psi_{q-1}}\le C_*/r,
 \tag{19}
\]

then (15) is at most `C_*E_{b,zeta}/r` and

\[
 dE_{b,\zeta}\ge
 -\frac{C_*}{r}E_{b,\zeta}\,dt
 +d{\cal C}_{b,\zeta}
 +[{\cal R}_{b,\zeta}-{\cal D\!il}_{b,\zeta}]dt
 -{\cal S}_{b,\zeta}dt-dD_{b,\zeta}.
 \tag{20}
\]

The inverse-kernel bounds for both neighboring powers must actually be checked for the selected schedule. The fixed polynomial and eventual growing-power mixture arguments of FNH/FGH provide such bounds when their respective conditions hold for both `q` and `q-1`.

## 7. All original source, gray, box, and static face payments remain visible

The particle loss and its source slope are at most `1+b` times their original base versions, independently of `zeta`. Consequently the FGH high-moment source payment remains valid with this explicit factor.

At a true middle gray receiver,

\[
 H'\ge\delta+\eta\ge a_i,
\]

so `s_i'<=0`. Both the base and finite-difference losses vanish **exactly**, for every clock value and every decision. Thus the actual finite-removal secant is zero there.

At an opposite endpoint receiver, the folded color-retaining extension may differ from the original raw two-sided hinge. Its actual value nonetheless obeys

\[
 {\cal L}_{b,\zeta}(s_i',K_t)
 \le(1+b)c_q
    [1+\eta/\delta+O_*'/\delta]^q.
\]

RHI's actual opposite-receiver probability and FGH's finite high moments therefore pay it by `(1+b)sqrt(alpha)` times the declared power factors. There is one true receiver per stopped path.

At a true box overshoot, the same bound gives the fixed-`alpha,q` power
`R_j^{q alpha-beta}`. There is no additional clock power and no dependence on `zeta` in that tail payment.

At time zero `K_0=0`, so the augmented risk equals the original base risk exactly. Its positive coarse face is unchanged. At any later static face,

\[
 E_{\rm base}\le E_{b,\zeta}\le(1+b)E_{\rm base}.
 \tag{21}
\]

The same good-input decision that makes the base fine loss vanish also makes the augmented loss vanish. Its bad-input upper bound costs only `1+b`. Thus the checked coarse/fine argument applies with that factor whenever the corresponding base schedule is valid.

These conclusions are statements about the current itself. They do not identify its dilation as the derivative of a small externally evaluated potential.

## 8. Optional small-excess estimate and what it does not permit

Let `a_0(t,y)` minimize the base risk. Testing the augmented risk at that decision and using (3) gives

\[
 0\le E_{b,\zeta}-E_{\rm base}
 \le b\zeta\,\frac q\delta
       \int dy\sum_i E[
          1_{\rm live,I=i}K_t u_i(a_0)G_r].
 \tag{22}
\]

If the relevant actual weighted clock second moment is

\[
 M_2(t)=\sum_iE[
 1_{\rm live,I=i}K_t^2\Theta_i(t)],
\]

FKG's base KKT estimate gives, under its declared finite raw-tail moments,

\[
 E_{b,\zeta}-E_{\rm base}
 \le C b\zeta\,\frac q\delta\sqrt{M_2(t)}.
 \tag{23}
\]

For example, **if additionally proved on this same stop** that
`M_2<=C alpha delta`, and if `delta=alpha q D`, then the upper bound becomes

\[
 C b\zeta\sqrt{q/D}.
 \tag{24}
\]

Thus some schedules could allow `zeta->infinity` with small static excess. Equation (24) is conditional on that actual weighted clock moment; it is not inferred merely from `E K=O(alpha)`. WFC's weighted first curvature moment alone does not supply it.

Even when (23) is small at every endpoint, its physical or auxiliary-scale derivative is not automatically small. In particular subtracting (20) from a one-sided current inequality for the base risk would be invalid. The complete exact current (18), or another independently justified signed identity, must be used.

## 9. The remaining native obligation

The new conclusion is the exact one-envelope current (18), its positive full-mark remainder, and the saturated clock gain (13), with all true receiving payments controlled independently of the shift parameter `zeta`.

A sufficient closure would still need a lower bound for the horizon-weighted native expression

\[
 d{\cal C}_{b,\zeta}
 +[{\cal R}_{b,\zeta}-{\cal D\!il}_{b,\zeta}]\,dt
\]

after the actual source, sinks, and both time faces are retained. This note provides no such favorable sign. A large `zeta` also extinguishes the shifted gradient on paths with `zeta K>=s_+`; that dependence cannot be ignored when comparing clock gain to dilation.

The two available exact facts are that the added loss saturates, and that its mark algebra remains convex. They make a legitimate signed-current tool, rather than a free replacement for the unresolved native comparison.
