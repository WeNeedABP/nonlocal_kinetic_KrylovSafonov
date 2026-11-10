# Ballistic recent-source cancellation on the actual natural law

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **BSC**, version 2.
Status: new auxiliary estimate and complete ballistic mixture ledger;
independent audit requested. The original even-row covariance is unpaid.

This note was derived after the shared execution environment became
unavailable. It is preserved as an immutable GitHub blob. No new local
execution or numerical test is claimed.

The exact phase source of the ordinary/recent mixture is
\(m_c\otimes\eta-\nu_h(c)\). A ballistic observation cannot replace
its first term by the ordinary observed law. Here that source is kept
literally. Its two parts are close in total variation AFTER the same
ballistic copy, with a quantitative \(h/\tau\) bound. This supplies a
whole-characteristic source payment without an \(R/h\) comparison
clock. It does not pay the other collision/copy current.

## 1. Actual law, source, mixture and observation

Fix a finite horizon \(T\), \(0<\sigma<2\), \(m=d+\sigma\), and
the conservative natural GSR law with velocity generator
\[
 {\cal L}^gF
 =\operatorname{PV}\int [F(v+w)-F(v)]
       q(t,x,v,w)\frac{g(v+w)}{g(v)}\,\nu(dw),
 \qquad \nu(dw)=|w|^{-d-\sigma}dw,
 \tag{BSC1}
\]
where \(q(w)=q(-w)\), \(\lambda\le q\le\Lambda\), and
\(g=\varepsilon c_m\langle v\rangle^{-m}\). All actual jumps
remain. In particular the generator contains the genuine constant
reset of rate \(a>0\) into
\(\eta=rg/\int rg\), with \(r=c_m\langle v\rangle^{-m}\).

The immutable bit and every original observed birth coordinate
remain part of the record. Write \(\mu_c\) for its full unstopped
tagged phase law and \(m_c=\pi_x\mu_c\). For simplicity normalize
the total mass to one; every bound scales linearly with a finite
initial mass. Assume the initial phase law is
\[
 \mu_0=m_0\otimes\eta.
 \tag{BSC2}
\]
This is exactly the natural transform of an original product birth
with receiver \(r_0=r\). No regularity or density is required of
the tagged spatial birth measures \(m_{0,i}\).

Let \(N\) be the actual rate-\(a\) reset count. Define, as in SRC,
\[
 L_h(c)=e^{-c/h}+(ah)^{-1}\sum_{0<S\le c}e^{-(c-S)/h},
 \qquad \nu_h(c)=E^g[L_h(c)\delta_{(X_c,V_c,I)}].
 \tag{BSC3}
\]
These are descendants along the complete actual continuation. With
\(B_c=m_c\otimes\eta\), their exact equations are
\[
 (\partial_c-A_c^g{}^*)\nu_h=(B_c-\nu_h)/h,
 \qquad
 \Xi_h=(1-h)\mu+h\nu_h,\qquad
 (\partial_c-A_c^g{}^*)\Xi_h=B_c-\nu_h
 \tag{BSC4}
\]
for each fixed \(0<h\le1/2\). Thus \(\Xi_h\) has the actual path
weight
\[
 W_h(c)=1-h+hL_h(c)
 =1-h+he^{-c/h}+a^{-1}\sum_{S\le c}e^{-(c-S)/h}.
 \tag{BSC5}
\]
The phase birth and death terms in BSC4 each have unit mass.

Use TBC's independent tempered kinetic noise \(W_\tau^{\rm copy}\)
with density \(k_\tau\), scale
\(a_\tau=\tau^{1+1/\sigma}\), and copy generator with coefficient
\(A_0\langle w\rangle^{-m}\nu(dw)\). Its scores satisfy
\[
 \|\nabla k_\tau\|_1\le C/a_\tau,\qquad
 \|D^2k_\tau\|_1\le C/a_\tau^2.
 \tag{BSC6}
\]
The observation is
\[
 {\cal H}_\tau\phi(x,v)
   =\int k_\tau(y-x-\tau v)\phi(y)\,dy,
 \qquad 0<\tau\le1.
 \tag{BSC7}
\]
The original birth coordinates are revealed alongside this output.
The notation \(W_h\) for a weight and \(W_\tau^{\rm copy}\) for
noise denotes different objects.

For tagged measures, let
\(\|P-Q\|_{\rm col,1}=\sum_{i=0}^1\|P_i-Q_i\|_{\rm TV,1}\),
where the last norm is the variation mass, equivalently the \(L^1\)
norm when densities exist. This is twice the supremum-over-events
distance for probability measures of equal mass.

## 2. Focal Dynkin estimate on one actual short leg

**Lemma.** For any actual starting state at time \(s\), any
\(0<u\le\tau\le1\), and \(c=s+u\), the observation at the end of
the actual leg differs from its free focal value by
\[
 \left\|
 {\cal L}(X_c+\tau V_c+W_\tau^{\rm copy})
 -
 {\cal L}(X_s+(\tau+u)V_s+W_\tau^{\rm copy})
 \right\|_{\rm TV,1}
 \le C u/\tau.
 \tag{BSC8}
\]
The second term uses the given initial state and an independent copy.
The estimate is uniform in that state, the starting time and the
measurable row \(q\).

To prove it, put \(b_r=c+\tau-r\), \(s\le r\le c\), and test the
focal quantity \(X_r+b_rV_r\). Its flight derivative cancels
pathwise because \(b'_r=-1\) and \(dX_r=V_rdr\). A velocity mark
\(w\) shifts that focal quantity by \(b_rw\).

Write \(Q(v,w)=q(t,x,v,w)g(v+w)/g(v)\). On \(|w|\le1\), its
even and odd parts obey
\[
 |Q^{\rm e}|\le C,\qquad |Q^{\rm o}|\le C|w|.
 \tag{BSC9}
\]
These follow from the original increment evenness and the bounded
relative derivatives of the natural Student weight. The odd part
includes the actual compensated drift; it is not removed.
GSR also gives the full large-mark rate bound
\[
 \int_{|w|>1}Q(v,w)\nu(dw)\le C
 \tag{BSC10}
\]
uniformly in the actual incoming state.

Translation and BSC6 imply
\[
 \|\Delta_{b_rw}k_\tau\|_1
     \le C\min(1,\ell_r|w|),\qquad
 \|\delta_{b_rw}^2 k_\tau\|_1
     \le C\min(1,\ell_r^2|w|^2),
 \quad \ell_r=b_r/a_\tau.
\]
Here \(\ell_r\le2\tau^{-1/\sigma}\) and \(\ell_r\ge1\).
The even action has \(L^1\) norm at most
\[
 C\int_{|w|\le1}\min(1,\ell_r^2|w|^2)\nu(dw)
 \le C\ell_r^\sigma\le C/\tau.
\]
For the odd action, when \(0<|w|\le1\) and \(\ell_r\ge1\),
\[
 |w|\min(1,\ell_r|w|)
 \le \min(1,\ell_r^2|w|^2).
\]
It is therefore bounded by the same \(C/\tau\). The complete
large-mark action costs at most \(2C\) by BSC10. This proves the
uniform \(L^1\) generator bound \(C/\tau\).

Apply Dynkin to the bounded test
\[
 (r,x,v)\longmapsto
     \int\phi(y)k_\tau(y-x-b_rv)\,dy,\qquad |\phi|\le1.
\]
The time derivative and transport term cancel before estimation.
One may localize the actual path and finite symmetric jump annuli;
the just-proved integrable even/odd/tail bounds remove the annuli.
The focal identity removes any separate unbounded \(v\)-drift term.
Localization can then be removed by boundedness of the test and
the common generator bound. Integration over the leg and supremum
over \(|\phi|\le1\) prove BSC8. No derivative of \(q\), transition
density or spatial marginal is used.

## 3. Actual descendants versus the instantaneous product source

The density \(\eta\) is a fixed smooth Student density of exponent
\(2m\). For \(\eta_b(y)=b^{-d}\eta(y/b)\),
\[
 \|\nabla\eta_b\|_1\le C/b,\qquad
 \|\eta_{\tau+u}-\eta_\tau\|_1\le C u/\tau
 \quad(0\le u\le\tau).
 \tag{BSC11}
\]
For the second inequality differentiate in \(b\):
\(\|\partial_b\eta_b\|_1
 =b^{-1}\int|d\eta+y\cdot\nabla\eta|\,dy\le C/b\),
then integrate from \(\tau\) to \(\tau+u\).

The ordinary actual natural law has a uniform first velocity moment,
by GSR/NLI. Hence, on the same tagged path coupling,
\[
 E^g|X_c-X_{c-u}|
 \le\int_{c-u}^cE^g|V_r|\,dr\le C u.
 \tag{BSC12}
\]
This estimate requires no moment of the spatial location itself.
After convolution with \(\eta_\tau*k_\tau\), BSC11--12 give
\[
 \|(m_{c-u}-m_c)*\eta_\tau*k_\tau\|_{\rm col,1}
 \le C u/\tau.
 \tag{BSC13}
\]

Let \(Q^g_{s,c}\) be the full actual continuation. Start at time
\(c-u\) from the actual product source \(B_{c-u}\).
BSC8 compares \(B_{c-u}Q^g_{c-u,c}{\cal H}_\tau\) with
\(m_{c-u}*\eta_{\tau+u}*k_\tau\).
BSC11 compares that free focal law with
\(m_{c-u}*\eta_\tau*k_\tau\), and BSC13 replaces \(m_{c-u}\)
by \(m_c\). Adding these three estimates gives
\[
 \boxed{\quad
 \|B_{c-u}Q^g_{c-u,c}{\cal H}_\tau
                   -B_c{\cal H}_\tau\|_{\rm col,1}
 \le C\min(1,u/\tau),\quad 0\le u\le c .
 \quad}
 \tag{BSC14}
\]
For \(u>\tau\), the bounded total mass supplies the displayed
constant bound. Every later reset and every other jump remains in
\(Q^g\).

The exact source representation, proved by conditioning on the
postreset state before compensating the marked count, is
\[
 \nu_h(c)
 =e^{-c/h}\mu_c
   +\int_0^c h^{-1}e^{-u/h}
                    B_{c-u}Q^g_{c-u,c}\,du.
 \tag{BSC15}
\]
It is also the mild form of BSC4. The future is never inserted as
an anticipative integrand in an incoming compensator.

Because \(\mu_0=B_0\), the same three-part argument used for
BSC14, now with \(u=c\), gives
\[
 \|\mu_c{\cal H}_\tau-B_c{\cal H}_\tau\|_{\rm col,1}
 \le C\min(1,c/\tau).
 \tag{BSC16}
\]
For \(c>\tau\), again use the mass bound. Combining BSC14--16
and the identity \(e^{-c/h}+\int_0^c h^{-1}e^{-u/h}du=1\),
\[
 \begin{split}
 \|\nu_h(c){\cal H}_\tau-B_c{\cal H}_\tau\|_{\rm col,1}
 &\le C e^{-c/h}\min(1,c/\tau)
      +C\int_0^c h^{-1}e^{-u/h}\min(1,u/\tau)du\\
 &\le C h/\tau,\qquad 0<h\le\tau\le1.
 \end{split}
 \tag{BSC17}
\]
The seed term uses \(c e^{-c/h}\le h/e\); the integral is
bounded by the first moment \(h\) of the exponential age.
This proves the claimed **uniform observed source cancellation**,
including the coarse boundary \(c=0\).

The estimate is on the natural law with its bounded full
large-mark rate. A fixed fast polynomial transform has a different
large-mark rate and is not covered by this proof without a new
averaged generator estimate.

## 4. Exact full ballistic mixture current

Fix \(L\in[L_0,2L_0]\), with \(2L_0\le\min(T,1)\), set
\(c=L-\tau\), and, first, fix \(h\). Put
\[
 P=\Xi_h(c){\cal H}_\tau,\quad U=P_1/P,\quad
 A=\mu_c{\cal H}_\tau,\quad
 Q_h=\nu_h(c){\cal H}_\tau,\quad
 B=B_c{\cal H}_\tau .
 \tag{BSC18}
\]
Here \(B\) is the product-source observation. In general \(B\ne A\).

For a tagged measure \(M\), define
\({\rm Loss}_U(M)=\sum_i\int(i-U)^2\,dM_i\).
The Brier perspective derivative in a signed tagged direction
\(\dot P\) is \({\rm Loss}_U(\dot P)\).
Thus the source BSC4 contributes, in reverse physical age,
\[
 {\cal S}_h
 ={\rm Loss}_U(Q_h)-{\rm Loss}_U(B).
 \tag{BSC19}
\]
Equivalently, using \(P=(1-h)A+hQ_h\),
\[
 {\cal S}_h
 =\frac{r(P)}h-\frac{1-h}{h}{\rm Loss}_U(A)
                         -{\rm Loss}_U(B).
 \tag{BSC20}
\]
This identity keeps both birth and death. Its final term cannot be
added as a new negative reset square while retaining the same
unchanged physical current.

Since the loss is between zero and one, BSC17 gives the stronger
absolute estimate
\[
 \boxed{\qquad |{\cal S}_h|\le C h/\tau.\qquad}
 \tag{BSC21}
\]
It uses the SAME current posterior \(U\), so no refit between
unrelated priors is hidden.

All other terms are exactly TBC's current evaluated under the
mixture prior. In particular, put
\[
 \bar Q(o,w)=E_{\Xi_h}[Q(V,w)\mid O=o],\qquad
 C_Q(o,w)=\operatorname{Cov}_{\Xi_h}(I,Q(V,w)\mid O=o).
\]
With \(\Delta_wU=U(o+\tau w)-U(o)\), the following mark integral
is understood by symmetric cutoff at zero, equivalently by even
pairing of its small-mark linear part:
\[
 \boxed{\quad
 \frac d{d\tau}r(P)
 =\int P(do)\int
   [2C_Q(o,w)\Delta_wU
      -(\bar Q(o,w)-A_0\langle w\rangle^{-m})
                               |\Delta_wU|^2]\nu(dw)
       +{\cal S}_h .
 \quad}
 \tag{BSC22}
\]
For \(\sigma\ge1\), the unpaired linear term in BSC22 is not
asserted to be absolutely integrable. Its even coefficient is paired
with the posterior second difference, and its odd coefficient has
the additional \(O(|w|)\) factor in BSC9. These paired quantities,
and the displayed negative square, are integrable at every positive
copy floor. This is the same PV convention as TBC21 and BSC1.

Transport cancels before expectation, exactly as in the focal
proof. The actual physical reset is part of \(Q\); BSC19 is the
separate auxiliary immigration/death term. Both are present once.

At every positive copy floor the TBC score bounds, the even/odd
decomposition and the bounded large-mark rate justify the full
density derivative and perspective chain rule. The weight
\(W_h\le1+N_T/a\) has finite moments at every fixed \(h\), and
BSC4 makes its actual forward generator and source explicit.

## 5. A changing source age with no source Gronwall amplifier

For each fixed \(c\), differentiation of BSC5 gives
\[
 \partial_h W_h(c)
 =-1+(1+c/h)e^{-c/h}
     +(ah^2)^{-1}\sum_{S\le c}(c-S)e^{-(c-S)/h}.
 \tag{BSC23}
\]
The deterministic part lies in \([-1,0]\). Constant reset
intensity gives the expectation of the last, nonnegative term as
\(1-(1+c/h)e^{-c/h}\). Hence
\[
 E^g|\partial_h W_h(c)|\le2.
 \tag{BSC24}
\]
For any common observation independent of \(h\), the bounded
perspective derivative therefore satisfies
\[
 |\partial_h r(\Xi_h(c){\cal H}_\tau)|\le2.
 \tag{BSC25}
\]
This follows either directly from the loss derivative or from
difference quotients and the \(L^1\) differentiability of the
explicit weight. It does not require posterior derivatives.

Choose, for \(0<\epsilon\le1/2\) and fixed \(M\ge1\),
\[
 h(\tau)=\epsilon\tau^M,\qquad 0<\tau\le L\le1.
 \tag{BSC26}
\]
Then \(h(\tau)\le\tau\), and the additional age derivative is
bounded by \(2|h'(\tau)|\). BSC21 and BSC25 give
\[
 \int_{\tau_f}^{L}
   \left(|{\cal S}_{h(\tau)}|+
         |h'(\tau)\partial_h r(P)|\right)d\tau
 \le C\epsilon\int_0^L\tau^{M-1}d\tau
      +2\epsilon L^M
 \le C_M\epsilon .
 \tag{BSC27}
\]
This is uniform in every positive fine floor \(\tau_f\), the
native parameter and \(L\in[L_0,2L_0]\).
Unlike a bound obtained from BSC20 by dropping its last two terms,
BSC27 introduces no \(r(P)/h\) clock. Therefore the known
\(h_0e^{C/h_0}\) source-comparison amplifier does not arise in
this particular payment. Any amplification caused by an UNPAID
remaining current still has to be accounted for.

## 6. Native interfaces and the exact remaining covariance

CWF gives uniform-in-\(h\) linear spatial fidelity and moments for
the ordinary/recent mixture, since \(W_h\le1+N_T/a\). NCJ adds
its actual natural-law full jump bracket and changed-field drift
bounds. They retain the original true exits and receiving marks.
CBF's normalized-modulus argument consequently gives the
age-averaged ballistic fine trace
\[
 \int_{L_0}^{2L_0}
    r(\Xi_{h(\tau_f)}(L-\tau_f){\cal H}_{\tau_f})\,dL
 \le C/\log(1/\tau_f)
 \tag{BSC28}
\]
on its stated native range and after the prescribed fixed-parameter
classical/exit limits. The constants are uniform in the chosen
\(h(\tau_f)\). A polynomial native floor
\(\tau_f=\alpha^\beta\), \(\beta>0\), and
\(\epsilon=\alpha^\delta\), \(\delta>0\), therefore make the
source/age error and this fine face tend to zero simultaneously.

At the coarse face \(c=0\), BSC5 gives \(W_h(0)=1\), so
\(\Xi_h(0)=\mu_0\) exactly. TBC's fixed positive product-birth
coarse overlap is unchanged. Its hypotheses on per-color birth
masses and fixed spatial moments remain explicit.

DOP/TBC pay the complete large marks, odd small marks and the
even \(O(|w|^2)\) natural-weight correction by \(Cr(P)\), using
at most half of the exact negative square. With \(S\) the paired
half-second difference of \(U\) and \(N\) the retained paired
negative quantity, BSC22 therefore implies
\[
 \begin{split}
 \frac d{d\tau}r(P)
 \le{}&Cr(P)
 +\int P\int_{|w|\le1}
       \left[2\operatorname{Cov}_{\Xi_h}
          (I,q(t,X,V,w)\mid O)S-\tfrac12N\right]\nu(dw)\\
 &+C h(\tau)/\tau+2|h'(\tau)|.
 \end{split}
 \tag{BSC29}
\]
The covariance in BSC29 is under the CURRENT mixture prior.
It is not a covariance under the instantaneous product source.
The generic TBC bound is still \(Cr(P)/\tau\), which is not
integrable at the fine face. Neither BSC17 nor the paid native
field work supplies the sharper bound needed there.

The product-source loss in BSC20 does not provide a free extra
coercive term: for short source age it is paired with a death
population whose observed loss differs by only \(O(h/\tau)\).
Any attempt to reserve a genuine physical reset square must first
subtract precisely that subchannel from the physical current.
BSC29 keeps the full original negative square accounting intact.

## Evidence and relation to earlier approaches

- GSR `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`:
  actual natural conservative law, endpoint moments, constant reset,
  small odd bound and uniformly bounded complete large-mark rate.
- SRC `0902b10295b966c4f4f785e91f00b5370c97144e`:
  exact seeded actual source and its full postarrival continuation.
- TBC `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc` and
  DOP `998d6c31f1610640cf7a01d08b6c8466d52ad052`:
  tempered kernel scores, full scalar ledger and negative-square
  accounting. Their exact texts were reread for this derivation.
- CWF `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`,
  NCJ `224316496e8306991e45c30dd9b261adbc79bb2b`,
  NLI `ab373839124c55a376b0e9a88ee5009fe2c7dba8`, and
  CBF `938529b7a5bb5f0cd8a5a514b8c591de0e652fa2`:
  the exact same-law native interfaces, not a replacement proof of
  their individual field estimates.
- BCM `207d3b3f9874271190e66aa64703f9c5b06465f9`
  already supplies the ordinary/recent mixture, its bounded
  count weight and finite phase birth/death equation. Those
  mechanisms are credited rather than claimed anew.
- CST `884c5052649665bcac71244547ff76267aeabbb1`
  and RSC `b3e36907824075263398e3104cde262d2a70e309`
  previously analyze short-age/free-flight spatial response and
  first-order source cancellation on their own original-even-row
  scopes. The new use-point here is the full natural-Doob
  BALLISTIC observation, including its odd part and complete
  large marks, the uniform seeded estimate BSC17, and the
  whole-characteristic BSC27 without substituting a spatial-only
  source.

Next executable action: audit BSC8--17 and BSC22--29, then estimate
the retained original even-row covariance together with its
negative half-square on this SAME mixture prior. Source payment
alone is not a complete resolution of the exact research target.

Version record: the initial frozen source is preserved unchanged at
`../versions/ballistic_recent_source_cancellation_and_full_mixture_current_v1.md`,
blob `092c9d8ddaf50ac85d4d0bca5cac29a160d6bea1`. Version 2 makes
the existing symmetric-PV convention in BSC22 explicit and repairs
two source-hash delimiters. It does not change an estimate or scope.
