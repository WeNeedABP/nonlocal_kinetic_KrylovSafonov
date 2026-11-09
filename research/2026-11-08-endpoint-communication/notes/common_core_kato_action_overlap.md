# Exponential and kinetic Kato row action transfer a genuine core overlap

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: KAO. Status: recovered KQH likelihood method, refitted to
CCA/GFE's stopped common-occupation interface; independent audit requested.
The Kato method and unbounded-action phenomenon were already proved in
the November 3 window. Neither the action premise nor the reference
overlap is asserted for an unrestricted native selected row.

## 1. Exact law and profile interface

Retain CCA's original nonnegative profiles, original full-row source,
initial receiving distributions and true stopping region. In particular,
the SAME selected even row \(\widehat k\in[\lambda,\Lambda]\) must already
satisfy the paid pointwise inequality
\[
 Th_i+L_{\widehat k,\le\rho}h_i+\frac\lambda2P_i
             \le S+\varepsilon+\beta h_i.                 \tag{KAO1}
\]
See `common_core_actual_law_annular_receiver_budget.md`, blob
`63e2d4351ff4dfb4124679ea362681a162dcccb6`. No reference-law argument
below supplies KAO1.

Let \(Q_i\) be genuine core laws with a common even reference row
\(\bar k\in[\lambda,\Lambda]\), the SAME initial receiving distributions,
and a proved common stopped spacetime-spatial occupation component on a
fixed interval \(J\). The reference may be supplied by GRC or the later
shifted-row SGC, with all their time-origin, actual continuation and true
exit hypotheses retained. More generally any reference overlap theorem
with these exact laws suffices. The reference need not satisfy KAO1.

Let \(\tau_G\) be true exit from the source region, capped at a fixed
horizon \(T\). Use the predictable incoming alive flag, so an exit-causing
jump is included. On each reference path put
\[
 r_t(w)=\frac{\widehat k(t,X_{t-},V_{t-},w)}
                   {\bar k(t,X_{t-},V_{t-},w)},\qquad
 \bar n_t(dw)=1_{|w|\le\rho}\bar k(t,X_{t-},V_{t-},w)\nu(dw),
\]
while alive, and set \(r=1\) afterwards. The notation permits a reference
row written in its own covariant coordinates. Define
\[
 \mathcal A_T=\int_0^T\!\int(r_t(w)-1)^2\bar n_t(dw)dt,
 \quad M=\Lambda/\lambda,
 \quad B=M^2+2M+3.                                      \tag{KAO2}
\]
Thus \(M^{-1}\le r\le M\). The extra hypothesis is
\[
 \sup_{\text{permitted initial seeds}}
       E_Q\exp(B\mathcal A_T)\le K<\infty .             \tag{KAO3}
\]
The bound is conditional on the initial phase and any initial tag; it
therefore holds for their permitted mixtures. All constants, source
regions, seed geometries and bounds must be uniform before a native
realization limit. GFE's deterministic bound on the spatial supremum of
the action implies KAO3, but KAO3 can hold when that supremum is infinite.

## 2. Likelihood with explicit reference-moment constants

For finite mark annuli define
\[
 L=\exp\left\{\int\log r\,dN-\int(r-1)\bar n\,dt\right\}.
\]
For \(p>1\) or \(p<0\), let
\[
 Z_{2p}=\exp\left\{\int 2p\log r\,dN
                         -\int(r^{2p}-1)\bar n\,dt\right\}.
\]
It is a positive stochastic exponential; in particular \(E_QZ_{2p}\le1\).
The exact factorization and Cauchy--Schwarz give
\[
 L^p=Z_{2p}^{1/2}
       \exp\left\{\tfrac12\int b_p(r)\bar n\,dt\right\},
 \quad b_p(r)=r^{2p}-1-2p(r-1),
\]
\[
 E_QL^p\le
       \left(E_Q\exp\left\{\int b_p(r)\bar n\,dt\right\}\right)^{1/2}.
                                                               \tag{KAO4}
\]
For the two powers needed here, the exact algebra is
\[
 \frac{b_2(r)}{(r-1)^2}=r^2+2r+3\le B,
 \qquad
 \frac{b_{-1}(r)}{(r-1)^2}=\frac2r+\frac1{r^2}\le B.
\]
Consequently, uniformly in the annular cutoff,
\[
                     E_QL^2\le K^{1/2},\qquad
                     E_QL^{-1}\le K^{1/2}.              \tag{KAO5}
\]
These are moments under the REFERENCE law; replacing that law by the
desired law inside KAO3 would not prove KAO5.

Here are the infinite-activity details. KAO3 implies finite expected
action. On \([M^{-1},M]\), \(|\log r|\le C|r-1|\) and
\(|\log r-(r-1)|\le C(r-1)^2\). Thus the compensated log integral
converges in \(L^2(Q)\), and its compensator remainder converges in
\(L^1(Q)\). The finite-annulus logarithms converge to a finite real
random variable. Their exponentials are uniformly integrable by KAO5,
so the limit \(L_T\) is positive and has expectation one. Fatou gives
both bounds in KAO5 for this limit. Conditional versions give
\(E_Q[L_T\mid I,X_0,V_0]=1\), preserving the initial distribution.

Under \(P_i=L_TQ_i\), the jump compensator up to AND including exit is
exactly \(1_{|w|\le\rho}\widehat k\nu\). The changed compensator's
first-moment correction is absolutely integrable in spacetime by
Cauchy--Schwarz against \(\mathcal A_T\) and the finite core second
moment. Its vector integral is zero by evenness. There is no introduced
continuous martingale, and \(X'=V\) remains a path identity. After exit
the reference continuation is retained, without a source assertion there.

Hence \(P_i\) is an actual admitted stopped law for KAO1. Apply CCA's
height and receiving-curvature budgets anew on \(P_i\), using its
unchanged seed mean and the true post-exit value. No profile budget is
transferred from \(Q_i\), and uniqueness of a martingale problem is not
required for this construction.

## 3. Common-mass transfer and the direction of Hölder's inequality

For any event \(F\),
\[
 Q(F)=E_P[L_T^{-1}1_F]
       \le(E_PL_T^{-2})^{1/2}P(F)^{1/2},
 \qquad E_PL_T^{-2}=E_QL_T^{-1}\le K^{1/2}.
\]
Thus the useful lower domination is
\[
                         P(F)\ge K^{-1/2}Q(F)^2.        \tag{KAO6}
\]
Adjoin an independent time uniform on \(J\), whose length is \(\ell\),
and a cemetery value after exit. Let \(\mu_i^Q,\mu_i^P\) be the resulting
normalized subprobability occupation measures on the live
\((t,x)\)-space. Suppose
\[
                    \mu_0^Q\ge\eta,\quad\mu_1^Q\ge\eta,
                    \qquad \eta(\text{live space})=q>0.\tag{KAO7}
\]
No density assumption on the common finite measure \(\eta\) is needed.
Then \(\mu_i^P(A)\ge K^{-1/2}\eta(A)^2\) for every Borel \(A\).
Take a Hahn partition \(D,D^c\) so that the mass of the minimum of the
two actual measures equals \(\mu_0^P(D)+\mu_1^P(D^c)\). Since
\(a^2+b^2\ge(a+b)^2/2\),
\[
             (\mu_0^P\wedge\mu_1^P)(\text{live space})
                              \ge\tfrac12K^{-1/2}q^2.  \tag{KAO8}
\]
For unnormalized occupation the mass is at least
\(\ell K^{-1/2}q^2/2\). This common measure is enough for CCA's annular
receiving test when its receiving geometry is retained. It is not a
pointwise lower density bound on either individual actual law.

## 4. A uniform kinetic Kato condition sufficient for KAO3

For a Markov reference family write
\[
 A(t,z)=\int_{|w|\le\rho}
          \frac{|\widehat k(t,z,w)-\bar k(t,z,w)|^2}
                         {\bar k(t,z,w)}\nu(dw).
\]
Use the alive version of this potential. Assume the family is consistent
under conditioning and
\[
 \eta_A(h):=\sup_{s,z}E_Q^{s,z}
       \int_s^{(s+h)\wedge T\wedge\tau_G}A(t,Z_t)dt
                    \longrightarrow0\quad(h\downarrow0).      \tag{KAO9}
\]
The supremum includes EVERY permitted reference start in the source
region, not merely the two original seed laws. Equivalently one can
assume the corresponding conditional bound on each reference
filtration, without separately claiming a Markov realization.

Choose \(h>0\) with \(B\eta_A(h)<1\). The ordered-integral expansion of
the exponential, conditioning successively at its ordered times, gives
\[
 E_Q^{s,z}\exp\left(B\int_s^{(s+h)\wedge T\wedge\tau_G}
                           A(t,Z_t)dt\right)
                    \le(1-B\eta_A(h))^{-1}.             \tag{KAO10}
\]
Partition \([0,T]\) into \(N=\lceil T/h\rceil\) pieces and condition
at their endpoints. A valid explicit constant in KAO3 is
\[
                         K=(1-B\eta_A(h))^{-N}.         \tag{KAO11}
\]
This is the only use of a Kato condition; the main theorem requires
KAO3 directly and accepts a non-Markov reference with that bound.

## 5. A genuinely unbounded action, including rough spatial dependence

Take \(\lambda<\Lambda\), a constant reference core row \(k_b\), and
\(\delta>0\) with \(\lambda\le k_b<k_b(1+\delta)\le\Lambda\).
Let \(0<\gamma<\min(d,\sigma)\). Choose any Borel function
\(a(x)\in[1,2]\), and define the finite-everywhere Borel potential
\[
 u(v)=1+|v|^{-\gamma}1_{\{0<|v|<1\}},\qquad
 U(x,v)=a(x)u(v),\qquad
 \rho_*(x,v)=\rho(1+U(x,v))^{-1/\sigma}.
\]
Define the actual core row by the bounded, even ratio
\[
 r(x,v,w)=1+\delta\,
       1_{\{\rho_*(x,v)<|w|\le\rho\}},
 \qquad \widehat k=k_b r.                               \tag{KAO12}
\]
For \(\nu(dw)=|w|^{-d-\sigma}dw\), its action is exactly
\[
 A(x,v)=\frac{\delta^2k_b|\mathbb S^{d-1}|}{\sigma}
                                      \rho^{-\sigma}U(x,v).  \tag{KAO13}
\]
Its supremum over every spatial region containing velocities near zero
is infinite, at every time. Thus the deterministic supremum premise of
GFE fails. The row may have arbitrary Borel spatial dependence through
\(a\); no spatial regularity of \(a\) is used here.

Nevertheless it satisfies KAO9 for the additive reference. To verify
this directly, the full stable velocity density obeys
\(\|p_t^{\rm full}\|_\infty\le C t^{-d/\sigma}\) for \(0<t\le1\),
by its Fourier formula. The full stable law is the sum of the truncated
core process and an independent compound Poisson process. The latter
has a no-jump atom of mass \(e^{-q_\rho t}\). Consequently the truncated
velocity density exists and is bounded above by
\(e^{q_\rho t}p_t^{\rm full}\), hence has the same short-time supremum
bound. This argument compares measures first and does not assume the
truncated density in advance.

For any initial velocity, split the receiving integral at
\(b=t^{1/\sigma}\le1\). The part \(|v|<b\) is bounded by
\(Ct^{-d/\sigma}b^{d-\gamma}\), and the complementary singular part
by \(b^{-\gamma}\). Therefore, uniformly in every initial phase,
\[
 E_Q u(V_t)\le C(1+t^{-\gamma/\sigma}),
 \qquad
 \eta_A(h)\le C(h+h^{1-\gamma/\sigma})\longrightarrow0. \tag{KAO14}
\]
Stopping only decreases this nonnegative integral, and \(a(X_t)\le2\)
handles the arbitrary spatial factor. KAO11 now supplies uniform
reference exponential moments of every fixed order, including KAO3.

This example proves strict enlargement of GFE's row-action criterion. It
does NOT manufacture original profiles satisfying KAO1 or claim that
CCA's selected rows necessarily have this form. When such original
profiles, a proved reference overlap and its geometric hypotheses are
all present, KAO1--KAO14 give an actual common-occupation bridge with
explicit constants. The unrestricted target still requires a bridge
without these additional action/reference premises.

## Provenance

The deterministic-action likelihood and Hahn-partition architecture are
GFE, `common_core_finite_energy_row_overlap.md`, blob
`742046e5ed1249ac52aeef8bb5bf318dfb2b3a2d`. The complete recovered source
`research/2026-11-03-window/communication_reference_kato_quadratic_holder.md`,
blob `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`, already proves the
uniform-restart Khasminskii expansion, the identical doubled-power
likelihood factorization, true full-row construction, and an
unbounded-action example with even infinite mark-L1 discrepancy. Those
are inherited results, not new discoveries in this note. KAO12's hard
cutoff and bounded Borel spatial factor are a simpler example variant.

The subsequently recovered KQD, blob
`5b2b6b9f3c92f63d13b9786ba39c952bc32364d0`, and KIB, blob
`5c5841ffb8d09a35df417b691290083c14a2ed7b`, already turn the additive
power-Kato premise into stronger proper-class Holder conclusions. LKB,
blob `1065865cfd114e23a1a984cd6caf46db8de1d2f4`, proves that a uniform
LINEAR Kato bound is exactly an essential bounded action density in its
additive setting; the strict examples here and there have a sublinear
power. All four sources were read completely for this reconciliation.

The present use-point is the explicit inverse moment, exact Hahn-partition
constant, and CCA stopped-profile/SGC-reference interface, permitting a
nonadditive reference whose own exponential action and overlap have been
proved. GRC/SGC overlap and CCA's original-source budgets remain separate
inputs with their full scopes intact. No new additive Kato regularity
theorem is claimed.
