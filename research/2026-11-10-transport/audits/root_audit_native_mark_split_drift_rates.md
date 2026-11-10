# Independent audit: order-dependent native drift by mark splitting

Date: 2026-11-10 UTC. Auditor: /root.
Exact source: notes/native_mark_split_and_order_dependent_doob_drift.md,
blob dd50b8948b8b2512961c1e24f83f2c74c042882b.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

The source was read in full and its estimates were reconstructed
from the exact NCE and CWF inputs. This is a written audit, not
formal verification or a resolution of the target.

## 1. Original law and the large-mark bound

Write G(v)=I+(1-2I)f(v)>=0 and A=1+N^tau. For
H_rho(w)=min(|w|,1)1_(|w|>rho), the integrand of J_b is bounded
by C H_rho(G(v)+G(v+w)). At the same incoming state,
\[
\int H_\rho qG(v+w)\,d\nu
 =G(v)\int H_\rho q\,d\nu
  +\tfrac12\int H_\rho q\,\delta_w^2G(v)\,d\nu .
\]
This identity uses the evenness of H_rho and the original row q.
It does not use source-receiver symmetry or move the coefficient
to the receiving state. Since H_rho<=1, NCE's absolute curvature
bound pays the second term. Polar integration gives
\[
\int H_\rho q\,d\nu
 \le C\left(1+\int_\rho^1 r^{-\sigma}dr\right).
\]
The full tail |w|>1 is finite and is included in the constant.
Thus
\[
J_{b,>\rho}\le CD
 \left(1+\int_\rho^1r^{-\sigma}dr\right).
\]
For sigma<1 the same formula is legal with rho=0 and directly
gives J_b<=CD. The proof at these orders needs no entropy regularizer.

## 2. Small marks and the actual balance

On |w|<=rho, the fixed bounded Lipschitz multiplier obeys
|Delta_w b|^2<=C|w|^2. With K_rho=|w|^2 1_(|w|<=rho),
\[
\int K_\rho q\,d\nu\le C\rho^{2-\sigma},
 \qquad K_\rho\le\rho^2.
\]
Applying the same incoming-state even identity, the receiving
factor in weighted Cauchy--Schwarz is therefore at most
\[
C\big[(D+\epsilon)\rho^{2-\sigma}+D\rho^2\big].
\]
The last term really has the factor rho^2: it comes from
K_rho times the absolute centered curvature, not from its
stable total mass. The departure and epsilon terms use the
bounded expected count occupation.

The full nonnegative relative entropy energy NCE7 bounds its
small-mark restriction. Hence
\[
J_{b,\le\rho}\le
 C\sqrt{D L_\epsilon
       [(D+\epsilon)\rho^{2-\sigma}+D\rho^2]}.
\]
For epsilon=D and ell_D=log(e/D), this is at most
CD sqrt(ell_D) rho^(1-sigma/2). Since 0<rho<=1 and sigma>0,
rho^2<=rho^(2-sigma), so no adverse omitted term remains.

For sigma>=1 choose rho=ell_D^(-1/sigma). If 1<sigma<2,
both this small-mark expression and the large-mark bound have
size
\[
CD\,\ell_D^{1-1/\sigma}.
\]
At sigma=1 the small part is O(D), and the large part is
O(D[1+log ell_D]). These are the source's rates. In particular
1-1/sigma<1/2 for every fixed sigma<2.

The constants may deteriorate as sigma approaches an endpoint
between these cases. The note makes no uniform-in-sigma or
optimal-logarithm claim. D=0 is handled at fixed positive
epsilon before invoking the nonnegative energy identity.

## 3. Actual changed field and native order

The multiplier b in the estimate is fixed, bounded and
globally velocity Lipschitz. Taking b=g is legitimate for the
natural Student weight and each fixed faster Student weight.
The exact product-start density retains its terminal factor:
\[
Z_t=\frac{g(V_t)}{a_0}
 e^{-\int_0^t{\cal V}_g},\qquad {\cal V}_g\ge-C_g.
\]
Before the original true exit, the new full count and the old
stopped count coincide on the same path, and
W_h(t-)<=C_a(1+N^tau_(t-)) uniformly in h. Therefore
\[
E^g\int W_h\,\frac{|\Gamma_q(g,f)|}{g(V_t)}dt
 \le C E\int A\,|\Gamma_q(g,f)|dt
 \le C J_g.
\]
The denominator is cancelled by the current-time density before
using its upper bound. The old clipped variation transfers
separately by the bounded full-path density. This proves the
claimed bound on the variation of the ACTUAL stopped changed
field, including the whole transformed row. No bounded full
transformed tail rate is needed.

NCE and NCJ supply the exact drift identity, including clipping
compensators and the actual exiting jump. The new mark split does
not change that identity or its original true-exit convention.
It also does not remove the separate mixture immigration/death
or a derivative of a varying source age.

At fixed alpha, choose epsilon=alpha and
rho=[log(e/alpha)]^(-1/sigma) for sigma>=1 before taking the
classical/exit limit. Applying the displayed unsimplified
bounds with D_j=C alpha+epsilon_j(alpha), then j to infinity,
gives C alpha Phi_sigma(alpha). For sigma<1 the integrable
direct argument gives C alpha. This respects the native limit order.

## 4. Exact scope

The resulting drift rate is
\[
C D\Phi_\sigma(D),\qquad
\Phi_\sigma(D)=
\begin{cases}
1,&0<\sigma<1,\\
1+\log\log(e/D),&\sigma=1,\\
[\log(e/D)]^{1-1/\sigma},&1<\sigma<2 .
\end{cases}
\]
The actual unweighted jump bracket stays at its separately proved
O(D) rate. The deficit-sensitive jump energy retains its NCE
rate; this audit does not improve either by inference.

The result is an integrated native estimate. A pointwise bound
of arbitrary first differences by centered curvature is not
used and would be false: at the center of a bounded nonnegative
odd perturbation of a small constant, the centered curvature can
vanish while a rapidly varying odd slope has a large response.
The counted entropy identity supplies the additional dynamic
information needed above.

In particular the multiplier cannot be replaced by an arbitrary
rough mark row or a copied conditional covariance. The result
does not pay that remaining signed current or the literal normal
trace. The target remains unresolved.

Exact sources read: NMS dd50b8948b8b2512961c1e24f83f2c74c042882b;
NCE 29007ef3adf3fde811316d60c5235b257d13a6de and its independent
audit 5b58934786cfcdbcda44dfb4c46fe6fb2efd7546; CWF
41e902b8db9f8a77f6255e2abbb16c97e4156c9e; NCJ
224316496e8306991e45c30dd9b261adbc79bb2b. The fixed natural/fast
likelihood and count extensions remain the exact GSR, FGT and
DCF versions identified in those sources.

Written and uploaded through the functioning GitHub connector
after the local executor outage. No local execution is claimed.
