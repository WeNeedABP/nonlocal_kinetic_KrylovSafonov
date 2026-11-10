# An own-posterior live-field ballistic current with every source retained

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **LFC**, version 2.
Status: exact native consolidation and conditional current reduction;
independent audit requested. The original even-row covariance remains open.

The physical immutable bit is used for native error estimates and boundary
comparisons. The current below uses the current conditional mean of the
ACTUAL stopped clipped field. Its evolution, true receiving increments,
changed-law drift and extended reset source are all included explicitly.
A frozen Bernoulli completion of that field is not treated as an immutable
physical label.

This note was derived and preserved directly through GitHub after the
recorded runtime outage. No new numerical or local execution is claimed.

## 1. Extended actual record and native inputs

Use the natural GSR law, BSC's product initial velocity \(\eta\), the
same genuine constant reset of rate \(a>0\), and the same original
observed birth coordinates and immutable bit \(I\).
The original row is increment-even and uniformly stable-comparable.
The actual conservative changed velocity kernel is
\[
 Q(t,x,v,w)\nu(dw)
 =q(t,x,v,w)\frac{g(v+w)}{g(v)}\nu(dw),
 \quad g=\varepsilon c_m\langle v\rangle^{-m},
 \quad m=d+\sigma,\quad 0<\sigma<2.
 \tag{LFC1}
\]
No physical channel is removed.

At one classical prelimit retain its ORIGINAL true exit \(\zeta\) and
the stopped clipped field
\[
 F_c=f(c\wedge\zeta,Z_{c\wedge\zeta}),\qquad
 f=\operatorname{clip}_{[0,1]}W,\qquad
 dF=dM^{F,g}+dB^{F,g},\quad 0\le F\le1.
 \tag{LFC2}
\]
The birth time suppressed in \(c\) is still observed. The actual phase
\(Z_c=(X_c,V_c)\) continues after \(\zeta\), while \(F\) remains
frozen at its true stopped value. A jump causing \(\zeta\) uses its
actual receiving value before the field is frozen. The continuous
predictable BV process \(B^{F,g}\) is the one in NCJ/NCE.

Adjoin \(F\), the exit flag and any needed original stopping record to
the latent phase. Let \(\boldsymbol\mu_c\) be this extended actual
law. Forgetting the extra coordinates gives the ordinary phase/tag
law \(\mu_c\). The output channel used below does not reveal \(F\)
or the exit record.

Let \(N\) count all actual constant resets, including those after the
old exit. Let \(\boldsymbol B_c\) be their normalized postreset
receiving law, so that, for a bounded test \(\Phi\),
\[
 \int\Phi\,d\boldsymbol B_c
 =E^g\int\eta(y)\,
        \Phi(\text{actual extended record after a reset to }y)\,dy.
 \tag{LFC3}
\]
If the old exit has occurred, \(F_{\rm post}=F\). If it has not,
\(F_{\rm post}=f(c,X_c,y)\), including a receiving \(y\) which causes
that exit. The phase/tag projection of \(\boldsymbol B_c\) is
exactly \(B_c=m_c\otimes\eta\), where \(m_c=\pi_x\mu_c\).
The extended \(F\)-coordinate is NOT declared independent of the
new velocity.

Use the exact SRC weights on this extended record:
\[
 L_h(c)=e^{-c/h}+(ah)^{-1}\sum_{S\le c}e^{-(c-S)/h},
 \qquad
 \boldsymbol\nu_h(c)=E^g[L_h(c)\delta_{\rm record}],
\]
\[
 \boldsymbol\Xi_h=(1-h)\boldsymbol\mu+h\boldsymbol\nu_h,
 \qquad W_h=1-h+hL_h,\qquad 0<h\le1/2.
 \tag{LFC4}
\]
For each fixed \(h\), the exact extended population source is
\[
 (\partial_c-\boldsymbol A_c^*)\boldsymbol\Xi_h
            =\boldsymbol B_c-\boldsymbol\nu_h .
 \tag{LFC5}
\]
The product at a selected reset uses the true postreset extended
record in LFC3. After forgetting the field this is BSC's phase
source; it is not replaced by a spatial-only source.

The following same-law native estimates will be used. Write
\(D_j(\alpha)=C\alpha+o_j(1)\), with the prescribed fixed-\(\alpha\)
limit. CWF, NCJ, NCE and DCF give
\[
 \begin{split}
 &\sup_{c\le T}E^g[(1+N_c)|F_c-I|]\le C D_j(\alpha),\\
 &E^g\int_0^T W_{h(c)}(c-)\,d|B^{F,g}|_c
             \le C\alpha\sqrt{\log(e/\alpha)}+o_j(1),\\
 &E^g\int_0^{T\wedge\zeta}
        W_{h(c)}(c)\int Q|\Delta F|^2\nu(dw)\,dc
             \le C D_j(\alpha),\\
 &\sup_{0<h\le1/2}\int_0^T
        \int|F-I|\,d\boldsymbol\nu_h(c)\,dc
             \le C D_j(\alpha),\\
 &\int_0^T\int|F_{\rm post}-I|\,d\boldsymbol B_c\,dc
             \le C D_j(\alpha).
 \end{split}
 \tag{LFC6}
\]
In the drift bound the entropy regularizer is fixed as \(\alpha\)
before \(j\to\infty\). Any prescribed positive schedule \(h(c)\)
is allowed in the drift/bracket bounds, since before \(\zeta\)
\(W_h\le1+N/a\le C_a(1+N^\zeta)\), independently of \(h\).
Those two work functionals stop at the original exit.

Here are details of the stopping interfaces in LFC6.
CWF directly pays the stopped count \(N^\zeta\). For the extra
postexit count in the first line, conditional compensation at the
old exit gives
\[
 E^g[(N_c-N_{c\wedge\zeta})|F_c-I|]
 \le aT E^g[1_{\{\zeta\le T\}}|F_\zeta-I|]\le C D_j(\alpha),
\]
because \(F\) is frozen afterward. No restart is used.
DCF's uniform recent PHASE estimate applies to this stopped field
as well: its stopped-count proof already uses it; the added postexit
source events cost at most
\(E^g\sum_{\zeta<S\le T}|F_\zeta-I|/a\le C D_j(\alpha)\)
after integrating each exponential kernel. Equivalently the
uniform exit-replacement bound in DCF Section 5 gives the same
conclusion. Finally, before exit the last line of LFC6 is CFL/NLI's
linear natural-law receiving deficit. After exit it is the ordinary
stopped phase deficit, because \(F_{\rm post}=F\). Resets causing the
exit were already included in the pre-exit receiving integral.

The third line denotes the full actual stopped field jump bracket.
The predictable indicator is the pre-exit one, so the exiting jump
is retained. It vanishes after \(\zeta\). It is not an old
compensator relabeled as a new one.

## 2. Current observation and its own live-field posterior

Use the independent tempered noise and ballistic channel of TBC/BSC:
\[
 {\cal H}_\tau\phi(x,v)
      =\int k_\tau(o-x-\tau v)\phi(o)\,do.
\]
Fix \(L\in[L_0,2L_0]\), \(2L_0\le\min(T,1)\), and set
\(c=L-\tau\). At first hold \(h\) fixed. Let
\[
 P=\boldsymbol\Xi_h(c){\cal H}_\tau,\qquad
 n(do)=E^g[W_h(c)F_c\,k_\tau(o-X_c-\tau V_c)]\,do,
\]
\[
 p(o)=dn/dP(o)=E_{\boldsymbol\Xi_h}[F_c\mid O=o],
 \qquad
 \widehat R_L(\tau,h)=\int p(1-p)\,dP .
 \tag{LFC7}
\]
The measure \(P\) here is the uncolored output measure. All birth
coordinates remain revealed.

At each FIXED age one can add fresh auxiliary randomness \(Y\) with
\(P(Y=1\mid\text{entire latent record})=F_c\). Its two output
densities are \(n\) and \(P-n\), so \(\widehat R\) is its binary
Brier risk. The variable \(Y\) is used only for frozen algebra and
relative-score bounds; it is not carried through physical time.

For \(0\le z,p\le1\), put
\[
 \ell_p(z)=z(1-p)^2+(1-z)p^2=p^2+(1-2p)z.
 \tag{LFC8}
\]
This loss lies in \([0,1]\), and
\(\int\ell_p(F)\,d(\boldsymbol\Xi_h{\cal H}_\tau)=\widehat R\).
The positive kernel scores apply separately to \(n\) and \(P-n\).
Thus TBC's relative posterior estimates hold for this \(p\), with
its own ambiguity \(p(1-p)\), at every positive copy floor.

Let \(U=E[I\mid O]\) be the immutable-bit posterior under the same
current mixture, only for comparison. Since the uncolored \(P\) is
the same,
\[
 |\widehat R-r(P,I)|
 =\left|\int[p(1-p)-U(1-U)]\,dP\right|
 \le E_{\boldsymbol\Xi_h}|F-I|
 \le C D_j(\alpha).
 \tag{LFC9}
\]
This compares two risks; it does not equate their posteriors.

## 3. Exact live-field current and the missing jump cross term

Use
\[
 \bar Q(o,w)=E_{\boldsymbol\Xi_h}[Q(V,w)\mid O=o],\qquad
 C_F(o,w)=\operatorname{Cov}_{\boldsymbol\Xi_h}(F_c,Q(V,w)\mid O=o),
\]
\[
 \Delta_wp=p(o+\tau w)-p(o).
\]
The full copy-minus-physical current with the CURRENT live-field
posterior is
\[
 {\cal T}_F
 =\int P(do)\int
    [\,2C_F(o,w)\Delta_wp
       -(\bar Q(o,w)-A_0\langle w\rangle^{-m})
                                      |\Delta_wp|^2\,]\nu(dw).
 \tag{LFC10}
\]
Small marks are interpreted by symmetric PV, with the even linear
coefficient paired against a posterior second difference and the
odd coefficient retaining its \(O(|w|)\) factor. No unpaired
absolute-integrability claim is made for \(\sigma\ge1\).

Let \(\Delta F\) denote the actual receiving change of the stopped
field at the same physical jump. Before the old exit this is the
literal receiving difference of \(f\), including an exiting mark.
After that exit it is zero. Define
\[
 {\cal C}_F
 =2E_{\boldsymbol\Xi_h,\ {\rm copy}}
       \int Q(V,w)\,\Delta F\,\Delta_wp\,\nu(dw).
 \tag{LFC11}
\]
This cross term is required because the live field changes at a
physical jump. It cannot be omitted by calling the field a label.

The extended birth/death contribution is exactly
\[
 {\cal S}_F
 =\int\ell_p(F)\,d(\boldsymbol\nu_h(c){\cal H}_\tau)
  -\int\ell_p(F_{\rm post})\,
                        d(\boldsymbol B_c{\cal H}_\tau).
 \tag{LFC12}
\]
The same current posterior \(p\) is used on both terms.

In differential-measure form on every positive copy strip,
\[
 \boxed{\qquad
 d_\tau\widehat R_L
   =({\cal T}_F+{\cal C}_F+{\cal S}_F)\,d\tau
          -d{\cal B}_L .
 \qquad}
 \tag{LFC13}
\]
Here \(d{\cal B}_L\) is the measure obtained by pushing the following
signed physical BV pairing through \(c\mapsto\tau=L-c\), WITHOUT
inserting an orientation sign:
\[
 E^g\!\left[
   W_h(c-)\int k_\tau(o-X_c-\tau V_c)
                       (1-2p(o))\,do\ dB^{F,g}_c
       \right],\qquad c=L-\tau .
 \tag{LFC14}
\]
Precisely, its value on a Borel copy-age set \(E\) is the
expectation of the displayed physical integral over
\(\{c:L-c\in E\}\), with the same evaluated integrand. The minus
sign in LFC13 is the reverse-physical-time sign.
If this drift has a time density, LFC13 is the corresponding
almost-everywhere derivative identity. The measure formulation
does not require a fictitious classical PDE for the clipped field.

To verify the formula, apply the product rule to
\(F_c{\cal H}_\tau\phi(Z_c)\). Along \(c+\tau=L\), the flight
part cancels pathwise. The remaining product terms are the
ordinary physical/copy action, the actual field drift, and
\[
 E\int Q\,\Delta F
      [\phi(O+\tau w)-\phi(O)]\,\nu(dw).
\]
The derivative of the homogeneous Brier perspective with respect
to its success measure \(n\) is \(1-2p\). Reversing physical time
therefore turns this last term into
\(+2E\int Q\Delta F\Delta_wp\,\nu\), exactly LFC11.
The phase source uses the actual postreset record in LFC3 and
gives LFC12.

One first uses finite symmetric mark annuli, bounded output
localization and the stopped classical field. TBC's scores pay
the full even/odd/tail density action on a positive floor.
The field cross is locally integrable by the actual jump bracket
and the finite posterior energy on such a floor. The drift has
finite variation by LFC6. The continuous BV chain rule for the
perspective then gives LFC13 after removing those localizations.
There is no extra jump in that time chain rule: the population
law has no deterministic jump, and the field drift is continuous.
All actual receiving jumps are already in LFC11 and LFC12.

## 4. The extra live-field terms are paid on their actual priors

Choose the copy amplitude so that
\(A_0<b_*/2\), where
\(Q(v,w)\ge b_*\langle w\rangle^{-m}\) is DOP's global
tempered floor. Then, pointwise in the latent record,
\[
 Q-A_0\langle w\rangle^{-m}\ge Q/2.
\]
Young's inequality gives
\[
 2Q\Delta F\Delta_wp
 \le \tfrac14Q|\Delta_wp|^2+4Q|\Delta F|^2.
 \tag{LFC15}
\]
Thus LFC11 consumes at most one half of the full negative square
in LFC10 and leaves an error paid by the actual \(O(D_j)\)
jump bracket. This retains the negative square before estimation.

Also \(|1-2p|\le1\), so
\[
 \|{\cal B}_L\|_{\rm TV}
 \le C\alpha\sqrt{\log(e/\alpha)}+o_j(1)
 \tag{LFC16}
\]
uniformly in any prescribed positive source-age schedule, by NCE.
This includes the complete natural Doob drift.

For the source, compare LFC12 with the immutable-bit loss at the
SAME posterior \(p\):
\[
 \ell_p(F)-\ell_p(I)=(1-2p)(F-I).
\]
BSC17 applies to the bit-projected source for every bounded
estimator, including this \(p\). Consequently, when \(h\le\tau\),
\[
 |{\cal S}_F|
 \le C h/\tau+
        \int|F-I|\,d\boldsymbol\nu_h(c)
       +\int|F_{\rm post}-I|\,d\boldsymbol B_c .
 \tag{LFC17}
\]
No product structure of the extended field coordinate is asserted.

The last two terms in LFC17 are paid after averaging the original
horizon \(L\). This limit order matters. For any prescribed
\(h=h(\tau)\), fixed during the inner \(L\)-integral,
\[
 \begin{split}
 &\int_{L_0}^{2L_0}dL\int_{\tau_f}^{L}
       \left[\int|F-I|\,d\boldsymbol\nu_{h(\tau)}(L-\tau)
        +\int|F_{\rm post}-I|\,d\boldsymbol B_{L-\tau}\right]d\tau\\
 &\hspace{4cm}\le C D_j(\alpha).
 \end{split}
 \tag{LFC18}
\]
Indeed Tonelli first fixes \(\tau\). The substitution \(c=L-\tau\)
then integrates a subset of the fixed physical interval \([0,T]\)
at that ONE fixed age \(h(\tau)\); the fourth and fifth lines of
LFC6 apply. Finally integrate over \(0<\tau<2L_0\).
A bound uniform in fixed \(h\) has NOT been silently asserted
on an arbitrary pointwise diagonal \(h=h(c)\).

## 5. Changing source age and the final exact residual

At fixed \(c,\tau\), differentiation of the explicit mixture weight
gives BSC's
\[
 E^g|\partial_hW_h(c)|\le2.
\]
The frozen loss \(\ell_p(F)\) is bounded by one, so the own-field
perspective also satisfies
\[
 |\partial_h\widehat R_L|\le2.
 \tag{LFC19}
\]
Thus for
\[
 h(\tau)=\varepsilon_*\tau^M,\qquad
 M\ge1,\quad0<\varepsilon_*\le1/2,
\]
the BSC source part \(Ch/\tau\) and the explicit \(h'\)-derivative
have total absolute mass at most \(C_M\varepsilon_*\).

After allocating half the square in LFC15, apply DOP's odd/tail
payment with the remaining half-square. A frozen Bernoulli
completion of \(F\) justifies its binary covariance estimates,
and its posterior is exactly \(p\). The odd absorption consumes
at most another quarter of the ORIGINAL square. The even
\(O(|w|^2)\) ground-state correction costs \(C\widehat R\).

With \(S_p=(\Delta_wp+\Delta_{-w}p)/2\) and with \(N_p\)
the original paired negative quantity for \(p,Q,A_0\), the result is
\[
 \boxed{\quad
 d_\tau\widehat R_L
 \le\left[
      C\widehat R_L+
       \int P(do)\int_{|w|\le1}
           \left\{2\operatorname{Cov}_{\boldsymbol\Xi_h}
                    (F_c,q(t,X_c,V_c,w)\mid O=o)S_p
                    -\tfrac14N_p\right\}\nu(dw)
        \right]d\tau
       +de_{\alpha,j,L}.
 \quad}
 \tag{LFC20}
\]
Here \(e_{\alpha,j,L}\) is a nonnegative error measure collecting
the allocated jump work, absolute actual drift, extended-source
deficits and the source-age terms. Its correct uniform statement is
\[
 \int_{L_0}^{2L_0}e_{\alpha,j,L}([\tau_f,L])\,dL
 \le C_M\left[
       \varepsilon_*+\alpha\sqrt{\log(e/\alpha)}\right]+o_j(1),
 \tag{LFC21}
\]
independently of the positive fine floor. The source errors in
LFC18 are age averaged; the work bounds themselves are uniform
under the count domination.

The remaining covariance in LFC20 is under the CURRENT ordinary/
recent extended mixture. It is the covariance of the stopped live
field with the original even row. Neither NCE's physical receiving
entropy nor the reset source changes it into a product-prior
covariance or into the immutable-bit posterior of another law.

## 6. Native faces and remaining obligation

By LFC9 and the audited BSC/CBF bit face,
\[
 \int_{L_0}^{2L_0}\widehat R_L(\tau_f,h(\tau_f))\,dL
 \le C/\log(1/\tau_f)+C\alpha+o_j(1)
 \tag{LFC22}
\]
on the stated normalized-modulus range.
At \(c=0\), \(W_h(0)=1\). The fixed positive product-birth
coarse risk therefore gives, again by LFC9,
\[
 \widehat R_L(L,h(L))\ge c_0-C\alpha-o_j(1).
 \tag{LFC23}
\]
The original product-birth per-color mass and spatial moment
premises of TBC/BSC remain in force.

Choose a polynomial floor \(\tau_f=\alpha^\beta\), \(\beta>0\),
and \(\varepsilon_*=\alpha^\delta\), \(\delta>0\), after the
fixed-\(\alpha\), positive-floor classical/exit passages.
Then every error in LFC21--22 vanishes. A complete proof would
still require an integrable linear/Osgood upper estimate for the
ENTIRE remaining covariance-minus-quarter-square in LFC20.
The generic estimate remains \(C\widehat R_L/\tau\).

This is a legal own-posterior live-field reduction, not a proof of
that missing estimate. Its principal gain is that no time derivative,
field jump cross term, stopped receiving value, source refit, or
age derivative is hidden when the immutable bit is replaced by
the live field in the current.

Exact dependencies:
- CPB `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- GSR `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.
- CFL `78b977763852b4f062973019e640907d09d831bd` and
  NLI `ab373839124c55a376b0e9a88ee5009fe2c7dba8`.
- CWF `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`,
  NCJ `224316496e8306991e45c30dd9b261adbc79bb2b`, and
  NCE `29007ef3adf3fde811316d60c5235b257d13a6de`.
- DCF `8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002`.
- BSC v2 `88882729ae4723847f06e644d59d3a4c33dbae9e`, with
  root audit `4bdbd5f7e7609284732428b9ffec2901aa2f424a`.
- TBC `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc` and
  DOP `998d6c31f1610640cf7a01d08b6c8466d52ad052`.

Any improvement of NCE's logarithmic rate can be substituted in
LFC16 and LFC21 once independently checked. Such an improvement
does not by itself alter the unpaid copied covariance in LFC20.

Version record: the initial immutable draft is preserved at
`../versions/own_posterior_live_field_ballistic_current_with_extended_source_v1.md`,
blob `a09106895a3872e344cc863bb30d827ec45a8009`. This revision
writes the postexit indicator explicitly and fixes the drift-measure
orientation convention before independent audit.
