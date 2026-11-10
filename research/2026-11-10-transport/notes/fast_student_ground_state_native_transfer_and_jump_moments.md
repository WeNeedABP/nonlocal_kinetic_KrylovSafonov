# Faster ground states: native transfer, arbitrary moments, and jump activity

Date: 2026-11-10 UTC. Author: `/root/transport_alternative`.
Abbreviation: **FGT**.
Status: auxiliary theorem and proof; independent audit requested.

This extends GSR's natural Student ground state to a fixed faster Student.
Root identified the decisive change: the likelihood only needs a uniform
**lower** bound on the potential. A global upper bound is unnecessary.
The transformed large-jump rate is then unbounded in velocity. We retain it,
prove integrability of every finite-cutoff count on the actual changed law,
and state the corresponding precise extension of OPRT. A further Lyapunov
argument pays a full quadratic jump bracket when the weight is sufficiently
fast. No original/transformed law identification or target theorem is claimed.

## 1. Fixed original law and a genuine faster source

Put \(\sigma=2s\in(0,2)\), \(m=d+\sigma\), and
\(\nu(dw)=|w|^{-m}dw\). Use the same original conservative common Hunt
family as DCA/GSR, with generator
\[
 A_t=v\cdot\nabla_x+L_q,\qquad
 L_q f(v)=\frac12\int\delta_w^2 f(v)q(t,x,v,w)\nu(dw),
 \quad q(w)=q(-w),\quad\lambda\le q\le\Lambda.
 \tag{FGT1}
\]
All actual classical-profile and true-exit observables remain the original
specified path functionals. A full conservative continuation with the stated
row bounds, and its common strong Markov property, are supplied inputs.

Let \(r(v)=c_m\langle v\rangle^{-m}\) be the natural probability receiver.
Fix \(M>m\) and choose the same small structural \(\epsilon>0\) for which
the natural product channel \(\epsilon r(v)r(y)\,dy\) lies below the
original row. Define
\[
 h(v)=\epsilon c_m\langle v\rangle^{-M},\qquad
 J_h f(x,v)=h(v)\int r(y)f(x,y)\,dy.
 \tag{FGT2}
\]
Since \(h\le\epsilon r\), this is a genuine marked part of the unchanged
original compensator. It is not necessary for this one part to be even.
The full original row in FGT1 remains even.

The initial cohort has a fixed product receiver:
\[
 B_i(ds,dx,dv)=F_{s,i}(dx)\,ds\,r_0(v)\,dv,
 \qquad p=B(1)\le1.
 \tag{FGT3}
\]
The observed birth coordinate \(s\) and immutable tag \(i\) are retained.
The positive probability density \(r_0\) is independent of \((s,x,i)\).
Let \(M_c\), \(0\le c\le H\), be its actual original continuation, with
a strict future buffer for receiving traces. Assume the original native
ordinary-posterior bound \(r(M_c)\le C_0D\), and retain the original full
row/profile budgets. No new original-law estimate is asserted here.

## 2. A lower potential bound suffices

Set
\[
 V(t,x,v)=\frac{L_qh(t,x,v)}{h(v)}.
\]
There is a structural constant, depending also on the fixed \(M\), such that
\[
 V\ge-C_M,
 \qquad C_M\le C(d,\sigma)\Lambda(1+M)^\sigma.
 \tag{FGT4}
\]
To prove this, let \(\rho=(1+M)^{-1}\). The logarithmic derivative of
\(\langle v\rangle^{-M}\) has norm at most \(M/2\), and its Hessian
divided by itself is bounded by \(C(M+M^2)\). Taylor's formula, with
\(|w|\le\rho\), therefore gives
\(|\delta_w^2h(v)|\le C(1+M)^2h(v)|w|^2\). For \(|w|>\rho\),
positivity gives \(\delta_w^2h(v)\ge-2h(v)\). Integrating yields FGT4.

The potential is Borel and uniformly bounded on each bounded velocity set.
Indeed \(h\) and its first two derivatives are globally bounded, so
\(|L_qh|\le C_M\) absolutely in the centered form, and \(h\) has a positive
minimum on such a set. A finite conservative càdlàg velocity path is bounded
on each compact time interval; hence \(\int_0^c|V(s+a,Z_{s+a})|da\) is
finite on every actual path of the original full-probability set.

For a fixed initial phase at physical time \(s\),
\[
 Z_c^h=\frac{h(V_{s+c})}{h(V_s)}
   \exp\left[-\int_0^cV(s+a,Z_{s+a})\,da\right]
 \tag{FGT5}
\]
is a true martingale on \([0,H]\). The product rule, first stopped on a
bounded velocity set, cancels the drift and gives a local martingale.
The usual compact-test approximation is legitimate because \(h\in C_b^2\)
and the centered generator integral is absolutely bounded. Most importantly,
\[
 0<Z_c^h\le \frac{\|h\|_\infty}{h(V_s)}e^{C_MH}.
 \tag{FGT6}
\]
Thus the local martingale is bounded on the fixed horizon and is a true
martingale, including at bounded stopping times. No upper bound on \(V\)
has been used.

The multiplicative factorization of FGT5 at stopping times defines a common
conservative time-inhomogeneous strong Markov family. On every finite
horizon its law is absolutely continuous with respect to the original
conservative path law. Its paths are consequently still finite càdlàg paths;
no additional explosion is introduced by the unbounded transformed rate.
The new generator is
\[
 A_t^h f=h^{-1}A_t(hf)-Vf,
 \qquad
 k^h(t,x,v,dw)=q(t,x,v,w)\frac{h(v+w)}{h(v)}\nu(dw).
 \tag{FGT7}
\]
Transport is unchanged because \(h\) depends only on velocity. In the
standard compensated small-mark convention, its extra drift is
\[
 b_h=\int_{|w|\le1}wq(t,x,v,w)
       \left[\frac{h(v+w)}{h(v)}-1\right]\nu(dw).
 \tag{FGT8}
\]
It is uniformly bounded for the fixed \(M\). The bracketed factor is
\(O_M(|w|)\), uniformly in \(v\). The row is uniformly stable-comparable
on \(|w|\le1\), but generally neither even nor uniformly bounded above
at large marks. In fact, marks landing in a fixed bounded receiving ball
give, for large \(|v|\), a large-jump rate at least
\(c\langle v\rangle^{M-m}\). This rate must not be replaced by a bounded
one in any subsequent argument.

## 3. Product birth and whole-path domination

Let
\[
 a_0=\int r_0h>0,\qquad r_0^h=\frac{r_0h}{a_0},
 \qquad a_*=\int rh>0,\qquad r_h=\frac{rh}{a_*}.
 \tag{FGT9}
\]
Start the transformed family from \(F_{s,i}(dx)ds\,r_0^h(v)dv\).
Call its age marginal \(M_c^h\). Its per-color spatial birth masses and
spatial moments are exactly the old ones. On the full tagged path space,
including \(s\), its density through any bounded age stopping time
\(\tau\le H\) relative to the original cohort is
\[
 \mathcal Z_\tau
   =\frac{h(V_{s+\tau})}{a_0}
       e^{-\int_0^\tau V(s+a,Z_{s+a})da}
   \le B_H:=\frac{\|h\|_\infty}{a_0}e^{C_MH}.
 \tag{FGT10}
\]
The initial factor \(h(V_s)\) cancels exactly. In particular every fixed
nonnegative measurable full-path observable \(\Psi\) satisfies
\[
 \mathbb E^h\Psi\le B_H\mathbb E\Psi.
 \tag{FGT11}
\]
This includes the actual true-exit event, the same native classical-profile
work, and sums over the same marked jump events. Their values are not
redefined by the new law. Their expectations are taken under different laws.

Under FGT7 the genuine channel in FGT2 becomes
\[
 h(v)r(y)\frac{h(y)}{h(v)}dy=a_*r_h(y)dy.
 \tag{FGT12}
\]
It is therefore a constant-rate reset with a fixed independent receiving
velocity. Its waiting time is exponential relative to the actual past.
The residual evolution is still the true transformed residual family;
it is not free flight and is not assumed independent of source history.

## 4. The receiving-trace hypothesis can be weakened to integrable counts

**Integrable-count version of OPRT.** Suppose a common conservative
càdlàg strong Markov family with immutable tag has an actual jump kernel
\(K_t(z,dw)\), and for each strict prefix \([0,T]\) and each \(\delta>0\),
\[
 \mathbb E N_T^\delta
  =\int_0^T\int\mu_t(dz)K_t(z,\{|w|>\delta\})dt<\infty.
 \tag{FGT13}
\]
Then OPRT's canonical future-average construction gives one ordinary
receiving trace and the energy bound
\[
 \int_0^T\int\mu_t(dz)\int
  |b^{\rm tr}(t,z+(0,w))-b(t,z)|^2K_t(z,dw)dt
 \le r(T)-r(0).
 \tag{FGT14}
\]
No deterministic pointwise upper bound on the cutoff rate is required.

Here is the complete change to the OPRT proof. Its reverse-martingale
regularization, deterministic partition identity and physical jump-square
bound use only the common Markov family. In OPRT14--18, FGT13 provides
both the integrable dominating count and each finite receiving measure.
The weighted sum of those receiving measures and ordinary occupation
therefore still defines a single Borel future-average limit. In OPRT19--20,
the incoming equality holds \(dt\,d\mathbb P\)-almost everywhere. The
cutoff intensity is finite almost everywhere and integrable for that
measure, by FGT13. Multiplying a zero function by that density and using
predictable compensation proves equality at the incoming jump values.
Finally increase the prefixes and decrease the cutoffs by monotone
convergence. These are all uses of the old uniform cutoff-rate hypothesis.
The trace is canonical on ordinary occupation and each cutoff receiving
measure; no receiving absolute continuity with respect to occupation is
asserted.

For FGT7, the needed counts are finite on the actual new cohort, because
\[
 \mathbb E^h N_H^\delta
 \le B_H\mathbb E N_H^\delta
 \le B_HpH\Lambda\nu(\{|w|>\delta\}).
 \tag{FGT15}
\]
For a single fixed initial phase the same proof uses the finite constant
in FGT6. Thus the extension applies without removing large velocities,
changing the actual compensator, or obtaining a false pointwise rate bound.

Let \(b^h\) denote the new law's own ordinary posterior. The old posterior
is a legal comparison decoder, so FGT10 and conditional least squares give
\[
 r(M_c^h)\le B_Hr(M_c)\le C_0B_HD.
\]
Rebuild the receiving trace under the new common family using FGT13--15.
Then, on the same buffered horizon,
\[
 \boxed{\quad
 \int_0^H\int M_c^h\int k^h
       |b^{h,\rm tr}(s,x,v+w)-b^h(s,x,v)|^2dc
       \le C_0B_HD.
 \quad}
 \tag{FGT16}
\]
The old and new posterior traces are not identified.

## 5. Arbitrary fixed moments and the unweighted spatial system

For every \(0\le P\le M\) and every bounded stopping age \(\tau\le H\),
\[
 \mathbb E^h\langle V_{s+\tau}\rangle^P
 \le \frac{e^{C_MH}}{a_0}
       \|\langle v\rangle^Ph(v)\|_\infty p.
 \tag{FGT17}
\]
This follows directly from FGT10 at \(\tau\), before discarding the
endpoint factor \(h\). In particular any prescribed finite moment can
be obtained by fixing \(M\) sufficiently large before the native limit.
The constants depend on that fixed choice; the assertion is not uniform
as \(M\to\infty\) or under an additional shrinking velocity scale.

Write
\[
 m_c^h=\pi_xM_c^h,\quad \beta^h=\frac{dm_{c,1}^h}{dm_c^h},
 \qquad F_{c,i}^h=\int vM_{c,i}^h(dv),\quad F_c^h=F_{c,0}^h+F_{c,1}^h.
\]
The observed coordinate \(s\) is retained in these measures. The reset
conditional-variance identity gives
\[
 a_*\int_0^H\int|b^h-\beta^h|^2dM_c^h dc\le C_0B_HD,
 \qquad
 \int_0^H r(m_c^h)dc\le C_0B_H(H+a_*^{-1})D.
 \tag{FGT18}
\]
The extra receiving refit is nonnegative and is retained inside FGT16.
For \(M\ge2\), let
\(E_F^h=F_{c,1}^h-\beta^h F_c^h\). Cauchy--Schwarz, FGT17 and FGT18 give
\[
 \boxed{\quad
 \int_0^H\|E_F^h\|_{\rm TV}dc\le C\sqrt D.
 \quad}
 \tag{FGT19}
\]
This square-root rate now holds in every \(d\ge1\), \(0<\sigma<2\).
The exact distributional system is
\[
 \partial_cm^h+\operatorname{div}_xF^h=0,
 \qquad
 \partial_c(\beta^hm^h)+\operatorname{div}_x(\beta^hF^h)
       =-\operatorname{div}_xE_F^h.
 \tag{FGT20}
\]
It has no reaction term. Its proof tests the actual generator against a
spatial test; no derivative or renormalization of the rough \(\beta^h\)
is performed. A small total-variation flux defect alone still does not
control a spatial observation score that diverges at its fine face.

## 6. Stronger occupation moments from a restoring Lyapunov drift

Fix \(P>0\) and require
\[
 M>\max\{m,d+P\},\qquad \Phi(v)=\langle v\rangle^P.
 \tag{FGT21}
\]
Two pointwise bounds, uniform in the original \((t,x,q)\), are
\[
 L_qh(v)\ge c\langle v\rangle^{-m}-Ch(v),
 \qquad |L_q(h\Phi)(v)|\le C\langle v\rangle^{-m}.
 \tag{FGT22}
\]
For the first bound, the small-mark negative part and all large-mark
losses are bounded below by \(-Ch(v)\), as in FGT4. For \(|v|\ge3\),
retain large marks landing in \(|y|\le1\); their positive gain is at
least \(c\lambda\langle v\rangle^{-m}\). Adjust \(C\) on the compact
velocity ball. The amplitude of \(h\) is fixed throughout.

For the second bound, put \(N=M-P>d\). The function \(h\Phi\) is a
constant multiple of \(\langle v\rangle^{-N}\). At large
\(R=|v|\), marks \(|w|\le R/2\) contribute at most
\(CR^{-N-2}\int_{|w|\le R/2}|w|^2\nu(dw)=CR^{-N-\sigma}\).
For \(|w|>R/2\), the loss is at most the same size, while either gain
is at most \(CR^{-m}\int\langle y\rangle^{-N}dy\). Since \(N>d\),
this proves the bound. Bounded velocity is handled by the ordinary
\(C_b^2\) estimate. This proof controls the absolute centered integral,
so it does not require regularity of \(q\).

The product formula for FGT7 now gives
\[
 A_t^h\Phi
 =h^{-1}L_q(h\Phi)-\Phi h^{-1}L_qh
 \le C-c\langle v\rangle^{M-m+P}.
 \tag{FGT23}
\]
Indeed before enlarging the compact ball the right side has the form
\(C\langle v\rangle^{M-m}+C\langle v\rangle^P
-c\langle v\rangle^{M-m+P}\); both positive powers are strictly lower.

Apply Dynkin's formula up to the exit from a velocity ball and time \(H\).
All terms are integrable there, including the exit overshoot: the receiving
tail of \(k^h\) from a bounded incoming ball has finite \(P\)-moment
because \(P<M+\sigma\). Alternatively FGT17 at the bounded exit stopping
time gives the required terminal integrability directly. Localize the
martingale, use nonnegativity of \(\Phi\), and then let the balls increase.
Conservativity ensures that the stopping times exhaust the horizon; Fatou
applies to the positive occupation term. Consequently
\[
 \boxed{\quad
 \int_0^H\int\langle v\rangle^{M-m+P}dM_c^h dc
       \le C\left(pH+\int\Phi\,dB^h\right)\le C_{H,M,P}p.
 \quad}
 \tag{FGT24}
\]
The constants in the last inequality use FGT17 at age zero.

## 7. A full integrated quadratic jump bracket

Choose \(P=2\) and \(M>d+2\). This implies FGT21 because \(\sigma<2\).
The full transformed quadratic jump rate obeys
\[
 a_2(t,x,v):=\int|w|^2k^h(t,x,v,dw)
       \le C\langle v\rangle^{M-m+2}.
 \tag{FGT25}
\]
Here the integral includes arbitrarily large receiving marks. For large
\(R=|v|\), the region \(|w|\le R/2\) has bounded ratio
\(h(v+w)/h(v)\le C_M\), hence contribution \(CR^{2-\sigma}\).
On \(|w|>R/2\), set \(y=v+w\). If \(m\ge2\), then
\(|w|^{2-m}\le CR^{2-m}\) there, so the contribution is at most
\(CR^{M+2-m}\int h(y)dy\), with the fixed amplitude absorbed.
If \(m<2\), use
\(|w|^{2-m}\le C(R^{2-m}+|y|^{2-m})\); the corresponding moment of
\(h\) is finite since \(M>d+2\). The small region's power is lower
because \(M>d\). Bounded \(v\) follows from \(M+\sigma>2\).

Combining FGT24 and FGT25 yields
\[
 \boxed{\quad
 \int_0^H\int a_2(t,x,v)dM_c^h dc
       \le C\left(pH+\int\langle v\rangle^2dB^h\right).
 \quad}
 \tag{FGT26}
\]
The constant in FGT26 depends only on the fixed generator parameters and
weight, and is independent of the horizon H. In particular its right side
is at most C p(H+1) for the fixed product receiver. This is the Lyapunov
bound; it does not incur an exponential likelihood factor as H increases.

Thus the compensated full jump integral of the changed velocity law has
an \(L^2\) martingale part on the cohort, with its predictable quadratic
variation controlled by FGT26. The original small-mark drift is FGT8.
The compensation of marks \(|w|>1\) adds their true first-moment drift,
which is integrable in age since \(|w|\le|w|^2\) there. That full drift
is generally unbounded pointwise; it is not omitted. The statement is an
integrated actual-law estimate, not a new globally bounded-coefficient row.

## 8. Source records: only the justified comparison survives

For a source-start receiver \(\eta\), put \(a_\eta=\int\eta h\).
Let \(R^{\rm old}_{t,u}\) be the exact original next-\(J_h\)-source
spatial kernel, killed before that source, and \(R^h_{t,u}\) its new
constant-reset counterpart started from \(\eta h/a_\eta\). The original
killed generator is \(A-J_h\), not \(A-h\operatorname{Id}\).
The same stopping-density calculation as GSR gives
\[
 R^{\rm old}_{t,u}
 =a_\eta\,\mathbb E^h\!\left[
 e^{\int_0^uV(t+a,Z_{t+a})da};\ S>t+u,\ X_{t+u}\in dy\right],
 \qquad R^h_{t,u}=a_*\mathbb P^h(S>t+u,X_{t+u}\in dy).
\]
Using only FGT4 therefore proves
\[
 R^h_{t,u}\le\frac{a_*}{a_\eta}e^{C_Mu}R^{\rm old}_{t,u}.
 \tag{FGT27}
\]
There is no asserted reverse comparison with a structural constant.
For \(n\) consecutive source legs of total age at most \(H\), the first
receiver is \(r_0\) and every later original receiver is \(r\). Thus
the normalizing factors cancel after the first leg, yielding the
count-independent factor \((a_*/a_0)e^{C_MH}\) in this direction.
The true final cap remains a separate full-path observable governed by
FGT10--11. The new constant source still has exact exponential waiting
times and positive mass on fixed positive-age rectangles.

## 9. Scope and exact evidence

FGT gives a conservative auxiliary change of law, native own-posterior
and receiving-energy transfer, a genuine constant reset, arbitrary fixed
one-time moments, an all-order square-root spatial color flux bound, and
the integrated quadratic bracket. It supplies neither renormalization
for the common rough spatial transport nor a spatial communication
minorant for the source chain. Any high-reset, diffusive, or copied-current
argument must still track its actual drift, constants, and receiving
measure. The unrestricted classical Hölder target remains unresolved.

Inputs inspected in full:

- GSR, `natural_ground_state_constant_reset_and_native_transfer.md`,
  blob `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`; independent audit
  `../audits/transport_audit_natural_ground_state_reset.md`, blob
  `5eb47ecbf978f31a926521f7955d11aacd89755c`. FGT reconstructs the
  changed claims rather than treating that audit as covering new bytes.
- OPRT, `research/2026-11-09-signed-current/notes/ordinary_posterior_cadlag_receiving_trace.md`,
  blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, and its root audit,
  blob `f8ebd377492dce6dd5eddc03628be838bda30ab3`. Section 4 above lists
  and proves every change to its cutoff-count hypothesis.
- DCA, `research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, supplies the actual
  product birth, unchanged law/profile package and buffered age horizon.
- CFR, `research/2026-11-09-signed-current/notes/native_small_colored_flux_and_reaction_defects.md`,
  blob `02185e35f4e597933a3e33d227b5e1d211bf8cdb`, and audit
  `96bb8d101faac683cf653bb767d07dfc297a841b`, for the color-flux
  interface; FGT18--20 are rederived with the changed law's own posterior.

Next executable action: audit the Lyapunov localization and the transformed
drift before using FGT26 in a high-reset or spatial occupation estimate.


## Version record

The first draft, blob `f9174f7422607ab80cc12984d87fc4b52fa1e081`, is preserved
in `../versions/fast_student_ground_state_native_transfer_and_jump_moments_v1.md`.
At root review the current version makes the horizon dependence already
proved by FGT24 explicit in FGT26 and fixes a LaTeX delimiter in Section 8.
No two-sided potential or source-record comparison has been added.
