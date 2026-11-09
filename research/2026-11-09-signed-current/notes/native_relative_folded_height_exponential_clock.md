# Exponential control of the native curvature divided by corrected folded height

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: NRH.

Status: **written auxiliary theorem; independent audit requested**.
This is an estimate on FPR's same actual common law. It does not control a
coefficient likelihood action, a receiving-density ratio, or a copied-score
refit. Those distinctions are retained in Section 5.

## 1. Exact native inputs

The complete input sources read are:

- FPR, research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md,
  blob 7c1ff7b4ed5a69584c75f81e158f04698308def3, with paired-trace audit
  7b5937872c29589b921b3048a48f503e08561798.
- AHB, research/2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  blob 1f03dfed40ed048469ae409ca9921d6bc36be82c, specifically AHB2--3.
- NEL, research/2026-11-05-native-overlap/notes/receiving_geometry_native_exponential_positive_ledger.md,
  blob 2990772868628cd36ecafeaba00b213c478fd78c.
- ESH, research/2026-11-08-endpoint-communication/notes/cohort_exponential_source_history_ledger.md,
  blob dc1505f10ade2a17533aba95ed87870938beee7b.

NEL gives exponential positive-work bounds on the selected Brownian-center
scheme; ESH gives source-count weighted native deficit and curvature bounds.
Neither is being transferred to the FPR law here. The estimate below comes
directly from FPR's folded supermartingale, a pointwise range corrector, and
a positive integrating factor.

Fix a finite horizon \(T\), \(0<\beta<\min(1,\sigma)\), and
\(0<\alpha\le\beta/8\). On the selected FPR family set

\[
U_t=U_\alpha(t,Z_t),\qquad H_t=\min(U_t,1-U_t).
\]

FPR17 supplies

\[
H_t=H_0+M_t^H-K_t+e(t),\qquad K\ \hbox{continuous increasing},
\quad
dK_t\ge c_0 A_\alpha(t,Z_t)dt,\quad c_0=\lambda/4,             \tag{NRH1}
\]

where

\[
A_\alpha(t,z)=\int|\delta_w^2U_\alpha(t,z)|\,|w|^{-d-\sigma}dw.
\]

The full receiving tail is retained. FPR uses
\(e'(t)=\eta(t)=(\Lambda/4)J_{d,\sigma}\varepsilon(t)\).
For the native choice \(\varepsilon(t)=\alpha^2/(1+t)^2\),

\[
0\le\eta(t)\le C_\eta\alpha,\qquad 0<\alpha\le1.              \tag{NRH2}
\]

The initial tagged law has \(E|U_0-I|\le C_{\rm init}\alpha\)
and a uniformly bounded \(\beta\) phase moment.

## 2. A pointwise positive corrected height

Put

\[
Q(x,v)=(1+|x|^2+|v|^2)^{\beta/4}\ge1.
\]

AHB3's pointwise two-anchor range estimate, on the fixed time strip, gives

\[
\operatorname{dist}(U_\alpha(t,z),[0,1])
\le C_{T,\beta}\alpha Q(z),\qquad 0\le t\le T.               \tag{NRH3}
\]

To see the polynomial domination explicitly, its gauge is at most a
fixed \(C_T\) multiple of \(1+|v|+|x|^{1/(1+\sigma)}\).
The factor \((1+\log R)R^\alpha\), with \(\alpha\le\beta/8\), is
bounded by \(C_\beta(1+|z|)^{\beta/2}\). This is a deterministic
pointwise bound; no random-exit overshoot has been replaced by a
deterministic-time expectation.

For every kinetic row bounded above by FPR's fixed upper constant,

\[
\left|v\cdot\nabla_xQ\right|
+\frac12\int|\delta_w^2Q|\,
q(t,z,w)|w|^{-d-\sigma}dw
\le C_Q Q(z).                                               \tag{NRH4}
\]

For the transport term use
\(|x||v|/(1+|x|^2+|v|^2)\le1/2\). For small marks Taylor's
formula gives a bounded relative second derivative. For the remaining
marks use \(Q(z+(0,w))\le C[Q(z)+|w|^{\beta/2}]\);
\(\beta/2<\sigma\) makes the tail integrable. These are the standard
Lyapunov estimates also reconstructed in QOC5.

The actual martingale formula for the smooth \(Q\), first localized,
therefore reads

\[
dQ(Z_t)=dM_t^Q+a_Q(t,Z_t)dt,\qquad a_Q\le C_Q Q.             \tag{NRH5}
\]

Its needed local martingale is legitimate under the actual fixed generator.
The stable maximal moment from AHB2 pays the localization and fixed-time
integrability. In particular \(EQ(Z_0)\) is uniformly bounded.

Choose \(B=C_{T,\beta}+1\) and define

\[
G_t=H_t+B\alpha Q(Z_t).
\]

Then

\[
G_t\ge\alpha Q(Z_t)\ge\alpha,\qquad
EG_0\le C_{T,\beta,\rm init}\alpha.                          \tag{NRH6}
\]

The upper initial estimate uses \(H_0\le|U_0-I|\).
Combining NRH1, NRH2 and NRH5 gives a local semimartingale decomposition

\[
dG_t=dM_t-dK_t+a_tdt,\qquad
a_t=\eta(t)+B\alpha a_Q(t,Z_t)\le bG_t,                      \tag{NRH7}
\]

where \(b=C_\eta+B C_Q\) is independent of \(\alpha\) on the fixed strip.
A negative value of \(a_Q\) only improves this inequality.

## 3. The integrating factor pays the complete relative clock

Define the continuous increasing clock

\[
\mathcal A_t=\int_0^t\frac{dK_s}{G_{s-}}.                    \tag{NRH8}
\]

It is finite at every finite horizon almost surely because
\(G_{s-}\ge\alpha\) and \(K_T<\infty\). Since \(K\) is continuous,
the use of the left value is the predictable convention and introduces
no jump correction. Set

\[
Y_t=\exp(\mathcal A_t-bt)G_t.
\]

The product formula with a continuous finite-variation integrating factor
has no quadratic covariation term and gives

\[
dY_t=\exp(\mathcal A_t-bt)
\left[dM_t+(a_t-bG_t)dt\right].                              \tag{NRH9}
\]

The \(dK_t\) terms cancel exactly. Thus \(Y\) is a nonnegative local
supermartingale, hence a supermartingale. To verify the last implication
directly, stop so the local martingale and the integrating factor are
bounded, take expectations, and use conditional Fatou on the nonnegative
left side. No uniform integrability of the unbounded exponential is assumed.

NRH6 now proves

\[
\boxed{\quad
E\exp(\mathcal A_T)
\le e^{bT}\frac{EG_0}{\alpha}
\le C_T.
\quad}                                                      \tag{NRH10}
\]

Since NRH1 is a measure inequality, \(G>0\), and the countable phase-jump
times have zero Lebesgue-time mass, this includes

\[
\boxed{\quad
E\exp\!\left(
c_0\int_0^T
\frac{A_\alpha(t,Z_t)}
     {\min(U_\alpha(t,Z_t),1-U_\alpha(t,Z_t))
            +B\alpha Q(Z_t)}dt
\right)\le C_T.
\quad}                                                      \tag{NRH11}
\]

The denominator is everywhere positive by NRH3. The bound is uniform in the
native exponent and retains the full absolute raw receiving curvature.
It is not an estimate with denominator \(\alpha\) alone.

The same supermartingale gives, at actual stopping times \(S\le T\),

\[
E\!\left[
e^{\mathcal A_T-\mathcal A_S-b(T-S)}G_T
\mid\mathcal F_S\right]\le G_S.                             \tag{NRH12}
\]

This conditional statement retains its random height \(G_S\).
It does not claim a structural conditional exponential bound from an
arbitrary birth point. At the prescribed near-bit initial law the
expectation of that height is \(O(\alpha)\), which is precisely why NRH10
is structural.

## 4. Optional relative Gronwall consequence

A useful exact consequence is the following. Suppose a nonnegative
absolutely continuous quantity \(R_t\) on the same probability space
satisfies pathwise

\[
R_t\le R_0+\int_0^t\theta R_s\,d\mathcal A_s+N_t,
\quad 0<\theta<1,
\]

where \(N_t\) is increasing and
\(R_0+N_T\le\delta\) deterministically. Stieltjes Gronwall gives

\[
R_T\le\delta e^{\theta\mathcal A_T},\qquad ER_T\le C_T^\theta\delta.
                                                                    \tag{NRH13}
\]

The deterministic bound can be replaced by an \(L^p\) bound on
\(R_0+N_T\) when \(p>1\) and \(\theta p/(p-1)\le1\), by Hölder's
inequality and NRH10. A bare \(L^1\) smallness bound on a correlated
error is insufficient for this replacement. This limitation is important
for any proposed copied-current application.

## 5. What remains unpaid

NRH11 is more structured than an expected total-curvature estimate: it
gives an exponentially integrable, dimensionless relative-curvature clock
on the native common law. It is nevertheless not one of the following:

1. A bound for \(\int|q_\varepsilon-q_{\rm ref}|^2\,d\nu\,dt\).
   In FPR the coefficient can depend on arbitrarily small folded
   curvature divided by \(\varepsilon\min(|w|^2,1)\).
2. A comparison of this law with CFC, YCD, a free flight, or a different
   observed prior.
3. A payment of a new receiving trace or of the copied collision current.
4. An exponential moment of the unweighted \(K_T/\alpha\).
   Its denominator \(G\) is essential and can exceed \(\alpha\).
5. A uniform event lower bound or a spatial communication theorem.

The concrete next test is to derive a signed, field-dependent current
estimate whose multiplier is \(dK/G\), with a coefficient below the
available exponential rate and with errors of the strength required in
NRH13. Replacing a mark-dependent inverse weight by this clock without a
proved inequality would be invalid. No such current estimate is claimed
in this note.

