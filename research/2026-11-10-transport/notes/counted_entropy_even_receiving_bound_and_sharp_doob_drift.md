# Counted entropy and a sharper actual ground-state drift bound

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **NCE**.
Status: new count/curvature corollary of archived EMR; independent
audit requested. No copied covariance or target closure is claimed.

This sharpens NCJ's actual changed-field drift from \(O(\sqrt D)\)
to \(O(D\sqrt{\log(e/D)})\) on the ordinary/recent mixture, uniformly
in its source age. The regularized convex entropy itself is the
archived EMR mechanism. The additions are the actual counted
classical/exit ledger, an even-curvature receiving bound, and the
ground-state endpoint cancellation on that same law.

The note is preserved directly as a GitHub blob after the recorded
runtime outage. It does not claim any new local execution.

## 1. Exact original-law input

Use the original CPB classical law, its immutable bit \(I\), full
increment-even row
\[
 \lambda\le q(t,x,v,w)\le\Lambda,\quad q(w)=q(-w),\qquad
 \nu(dw)=|w|^{-d-\sigma}dw,\quad 0<\sigma<2.
 \tag{NCE1}
\]
Let \(f=\operatorname{clip}_{[0,1]}W\), and let \(\tau\) be the
original true exit. Set
\[
 F_t=f(t\wedge\tau,Z_{t\wedge\tau}),\qquad
 G_t=|F_t-I|,\qquad F=F_0+M^F+B^F .
 \tag{NCE2}
\]
The predictable finite-variation part \(B^F\) is continuous.
The actual jump at the exit is included. For \(t<\tau\), write
\(G_y=|f(t,X_t,y)-I|\); a receiving velocity outside the original
box uses its full actual clipped value.

Let \(N^\tau\) count the genuine original product channel
\[
 J(v,dy)=g(v)r(y)\,dy
\]
through \(\tau\), including a selected event that causes that exit.
It stops increasing after \(\tau\). Put \(A_t=1+N^\tau_t\).

We use the already proved CWF/CFL bounds, on a fixed finite horizon
\(T\), in the following precise form:
\[
 \begin{split}
 &E G_0+\sup_{t\le T}E[A_tG_t]
       +E\int_0^T A_{t-}\,d|B^F|_t\\
 &\qquad
       +E\int_0^{T\wedge\tau}A_t
              {\cal A}_f(t,Z_t)\,dt\le C D,\\
 &E\int_0^{T\wedge\tau}\int J(V_t,dy)G_y\,dt\le CD,\\
 &E\int_0^T A_t\,dt\le C_T,\qquad
 {\cal A}_f=\int|\delta_w^2 f|\nu(dw).
 \end{split}
 \tag{NCE3}
\]
The last count bound follows from the bounded original source rate.
These are actual expectation bounds, not a pointwise control of
curvature by bit deficit. They retain every original overshoot and
receiving mark.

At the classical prelimit one can take
\(D=C\alpha+\epsilon_j(\alpha)\), with
\(\epsilon_j(\alpha)\to0\) at fixed \(\alpha\), or keep the
individual errors on the right of NCE3. The final logarithmic
estimate is first used at a fixed positive regularizer and then in
the prescribed native order.

The natural \(g=\varepsilon r\) is covered. A fixed faster Student
weight is covered when the corresponding CWF count inputs are used,
as proved in DCF Section 7. No uniformity over a varying weight
exponent or an accelerated reset rate is asserted.

## 2. Counted convex entropy with the true selected receiver

For \(0<\epsilon\le1\), define
\[
 \psi_\epsilon(s)
  =\int_0^s\log\frac{u+\epsilon}{1+\epsilon}\,du,
 \qquad 0\le s\le1,\qquad
 L_\epsilon=\log\frac{1+\epsilon}{\epsilon}.
 \tag{NCE4}
\]
Then
\[
 \psi_\epsilon(0)=0,\quad
 -L_\epsilon s\le\psi_\epsilon(s)\le0,\quad
 |\psi_\epsilon'|\le L_\epsilon,\quad
 \psi_\epsilon''(s)=\frac1{s+\epsilon}.
\]
This differs from EMR's entropy only by an affine function, so its
Bregman remainder is identical:
\[
 {\cal B}_\epsilon(s,t)
 =\psi_\epsilon(t)-\psi_\epsilon(s)
                   -\psi_\epsilon'(s)(t-s)
 \ge \frac{(t-s)^2}{2(s+t+\epsilon)} .
 \tag{NCE5}
\]
Indeed the second derivative along the segment is at least
\(1/(\max(s,t)+\epsilon)\), and the Taylor weight integrates to
\(1/2\).

Binary affinity gives \(dG=(1-2I)dF\). Apply the semimartingale
product rule to \(A_t\psi_\epsilon(G_t)\), first after bounded
count/clock localization. At a selected event, the two product
jump terms combine to \(\psi_\epsilon(G_{\rm post})\), not to its
incoming value. Taking expectations therefore gives
\[
 \begin{split}
 E[A_T\psi_\epsilon(G_T)]-E\psi_\epsilon(G_0)
 ={}&E\int_0^T A_{t-}\psi_\epsilon'(G_{t-})
                           (1-2I)\,dB^F_t\\
 &+E\int_0^{T\wedge\tau}A_t
       \int {\cal B}_\epsilon(G_v,G_{v+w})
                                      q\nu(dw)\,dt\\
 &+C_{\rm cont}
   +E\int_0^{T\wedge\tau}\int J(V_t,dy)
                                      \psi_\epsilon(G_y)\,dt ,
 \end{split}
 \tag{NCE6}
\]
where \(C_{\rm cont}\ge0\) denotes any continuous martingale
convexity contribution. In the classical pure-jump setting it is
zero, but no argument needs it to be deleted.

The terminal term is nonpositive. The initial term and original
drift cost at most \(L_\epsilon\) times the first line of NCE3.
The selected receiving term has a minus sign when moved to the
other side and is at most \(L_\epsilon\) times NCE3's receiving
deficit. Thus NCE5--6 prove
\[
 \boxed{\quad
 {\cal E}_\epsilon
 :=E\int_0^{T\wedge\tau}A_t
       \int\frac{|f(v+w)-f(v)|^2}
                    {G_v+G_{v+w}+\epsilon}\,
                         q\nu(dw)\,dt
 \le C D L_\epsilon .
 \quad}
 \tag{NCE7}
\]
There is no source-count factor on the last term of NCE6: the
increment of \(A\) is one at each designated event.

For completeness, one may instead use EMR's nonnegative entropy
\(\Phi_\epsilon(s)=\int_0^s\log(1+u/\epsilon)du\).
Its terminal term is paid by
\(E[A_TG_T]\le CD\), while its selected receiving term is
nonnegative on the favorable, subtracted side. This yields the
same NCE7. Both versions retain the exact postevent value.

All martingales are first localized. The original clipped bracket
and count moments justify fixed-\(\epsilon\) stochastic integrals;
nonnegative convexity terms pass by Fatou. Bounds in NCE3 pay the
remaining signed terms. The actual exit jump is included before
the count and field are stopped, so no postexit receiving trace is
invented.

## 3. Even pairing pays the receiving second factor

Let \(b:\mathbb R^d\to\mathbb R\) be a fixed bounded globally
Lipschitz function. In the application \(b=g\). Write
\[
 H(w)=\min(|w|^2,1),\qquad
 |b(v+w)-b(v)|^2\le C_b H(w).
 \tag{NCE8}
\]
Both \(H\) and the original row are even in the increment.
Since \(G(v)=I+(1-2I)f(v)\), their receiving integral is exactly
\[
 \begin{split}
 \int H(w)q(w)G(v+w)\nu(dw)
 &=G(v)\int Hq\,d\nu
       +\frac12\int Hq\,\delta_w^2G(v)\nu(dw)\\
 &\le C G(v)+C{\cal A}_f(v).
 \end{split}
 \tag{NCE9}
\]
This is pairing at the SAME incoming state. It is not
source-receiver symmetry of the physical kernel.

Also \(\int Hq\,d\nu\le C\). Consequently
\[
 \begin{split}
 {\cal F}_\epsilon(b)
 &:=E\int_0^{T\wedge\tau}A_t\int
       |\Delta_w b|^2
          (G_v+G_{v+w}+\epsilon)q\nu(dw)\,dt\\
 &\le C_b E\int_0^{T\wedge\tau}
             A_t(G_v+{\cal A}_f+\epsilon)\,dt
 \le C_b(D+\epsilon).
 \end{split}
 \tag{NCE10}
\]
The full large tail is included through \(H=1\) there.
No fourth velocity moment or global upper bound on the
TRANSFORMED row is used.

Cauchy--Schwarz on the same original path-time-mark measure,
using NCE7 and NCE10, now gives
\[
 \boxed{\quad
 E\int_0^{T\wedge\tau}A_t\int
          |\Delta_w b|\,|\Delta_w f|q\nu(dw)\,dt
 \le C_b\sqrt{D(D+\epsilon)L_\epsilon}.
 \quad}
 \tag{NCE11}
\]
In particular, for \(0<D\le1/2\), choosing \(\epsilon=D\) proves
\[
 E\int A_t\int|\Delta_w b|\,|\Delta_w f|q\nu(dw)\,dt
       \le C_b D\sqrt{\log(e/D)} .
 \tag{NCE12}
\]
If \(D=0\), use NCE7 first at fixed \(\epsilon\) and conclude
that the left side vanishes. The estimate is not a pointwise
bound on an odd first-difference operator by centered curvature:
such a pointwise statement would be false for general smooth
near-bit profiles.

## 4. Actual natural or fixed fast ground-state drift

Assume \(g\) is the fixed source weight in NCE3, is positive,
bounded and globally Lipschitz, and its product-start transform
has the exact bounded likelihood
\[
 Z_t=\frac{g(V_t)}{a_0}
     \exp\!\left[-\int_0^t{\cal V}_g(s,Z_s)\,ds\right],
 \qquad {\cal V}_g=L_qg/g\ge-C_g,\quad a_0>0.
 \tag{NCE13}
\]
This is GSR for the natural weight and FGT for each fixed fast
Student weight. The lower potential bound suffices; a global
upper bound is not required here.

Under that actual law the designated channel has constant rate
\(a=\int rg>0\) into \(\eta=rg/a\). Let \(N\) denote its full
un-stopped count, and let
\[
 W_h(t)=1-h+h e^{-t/h}
           +a^{-1}\sum_{S\le t}e^{-(t-S)/h},
 \qquad 0<h\le1/2 .
 \tag{NCE14}
\]
This is the ordinary/recent mixture weight. Before the original
exit,
\[
 0\le W_h(t-)\le1+N_{t-}/a\le C_a A_{t-}.
 \tag{NCE15}
\]
The full count and stopped original count coincide there.
The actual \(h\) may be fixed or replaced by a prescribed
positive parameter schedule when only these nonnegative work
bounds are used.

NCJ's exact semimartingale change of drift for the SAME stopped
clipped field is
\[
 dB^{F,g}_t=dB^F_t+
      1_{\{t<\tau\}}
       \frac{\Gamma_q(g,f)(t,Z_t)}{g(V_t)}dt,
 \quad
 \Gamma_q(g,f)=\int\Delta_wg\,\Delta_wf\,q\nu(dw).
 \tag{NCE16}
\]
The full compensated drift, including every odd and large-mark
effect of the transform, is represented by this term.

Keeping the endpoint \(g(V_t)\) in NCE13 cancels the denominator:
\[
 \begin{split}
 E^g\int_0^{T\wedge\tau}
     W_h(t)\frac{|\Gamma_q(g,f)|}{g(V_t)}dt
 &\le C_{T,g}E\int_0^{T\wedge\tau}
                  A_t|\Gamma_q(g,f)|dt\\
 &\le C_{T,g}\sqrt{D(D+\epsilon)L_\epsilon}.
 \end{split}
 \tag{NCE17}
\]
The first inequality uses the conditional density at the current
time and the same nonnegative path functional; it is not a
change of the field or its actual exit.

The old variation term transfers by bounded full-path density and
NCE3. Thus, uniformly in \(h\),
\[
 \boxed{\quad
 E^g\int_0^T W_h(t-)\,d|B^{F,g}|_t
       \le C_{T,g}\big[D+\sqrt{D(D+\epsilon)L_\epsilon}\big]
       \le C_{T,g}D\sqrt{\log(e/D)}
 \quad}
 \tag{NCE18}
\]
at \(\epsilon=D\), for \(0<D\le1/2\).

This is an actual changed-field drift estimate. It is distinct
from the mixture's separate immigration/death term in its measure
equation. NCE18 does not erase that source or a copy derivative.

## 5. Optional transfer gives actual relative jump energy too

The nonnegative optional sum
\[
 {\cal J}_\epsilon
 =\sum_{0<t\le T}
      A_{t-}\frac{|\Delta F_t|^2}
                   {G_{t-}+G_t+\epsilon}
 \tag{NCE19}
\]
has original expectation bounded by \(CDL_\epsilon\), by
NCE7 and original compensation. It includes a selected exiting
jump and every other actual jump up to the original exit.

The bounded full-path density in NCE13 transfers this SAME
optional observable. Compensating after the change of law and
using NCE15 gives
\[
 \boxed{\quad
 E^g\int_0^{T\wedge\tau}W_h(t)
      \int\frac{|\Delta_w f|^2}
                   {G_v+G_{v+w}+\epsilon}\,
                q(t,x,v,w)\frac{g(v+w)}{g(v)}
                         \nu(dw)\,dt
 \le C_{T,g}D L_\epsilon .
 \quad}
 \tag{NCE20}
\]
Thus the improved relative jump energy is for the full ACTUAL
new kernel. It is not obtained by simply relabeling an old
predictable compensator. No symmetry or bounded full large-mark
rate of the transformed law is required for this transfer.

The unweighted full actual jump bracket remains \(O(D)\), as
proved in NCJ. NCE20 supplies a different, deficit-sensitive
weight and does not replace that sharper unweighted estimate.

## 6. Native order, scope and exact antecedents

At fixed \(\alpha\), first choose the entropy regularizer,
source age and positive observation floors as required by the
downstream use, and remove the classical/true-exit errors.
For the final rate one can take \(\epsilon=\alpha\) in that
fixed-\(\alpha\) calculation, then obtain
\(C\alpha\sqrt{\log(e/\alpha)}\) after \(j\to\infty\).
There is no unproved interchange of a singular entropy limit
with the classical approximation.

The fixed natural law is covered by the existing audited GSR,
CWF and NCJ inputs. The fixed fast-weight extension uses the
same count inputs from DCF Section 7 and FGT's lower potential
bound; its possibly unbounded large-mark rate is not suppressed.
Constants may depend on that fixed weight and fixed horizon.

Sources:
- EMR, `research/2026-11-03-evening/defect_entropy_moving_cutoff_residual.md`,
  `badd6e46f0e7380cf14d952d7efcbc87311aee0f`, read completely.
  Its EMR5--8 are the regularized convex-entropy baseline;
  that mechanism is explicitly credited.
- CPB `9c264371414cff9e6206dfe9c9abb6c36147c00d`,
  CFL `78b977763852b4f062973019e640907d09d831bd`,
  CWF `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`,
  and NCJ `224316496e8306991e45c30dd9b261adbc79bb2b`:
  original full clipped/count/receiving work and the exact
  changed semimartingale identity.
- GSR `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4` and
  FGT `fae39520f1f63fe17a4e092914784ccfa9e8b9be`:
  the stated bounded product-start likelihoods.
- DCF `8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002`,
  especially Section 7, for the fixed fast-weight count extension.

The new gain is NCE10--20, with the counted classical/exit
entropy formula NCE6--7. No estimate of the copied original-row
covariance follows merely by substituting the native deficit
\(G\) for the copied posterior ambiguity. A same-prior current
or source-normal trace is still needed for a target resolution.
