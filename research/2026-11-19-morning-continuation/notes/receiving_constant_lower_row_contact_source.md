# A constant lower row pays true-contact source at every stable order

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **LRS32**, version 1.
Status: auxiliary actual-law theorem and all-order extension of the
same-position sharp-native gate SER32; independent audit requested.
The unrestricted target and its sharp-pair selection obligation remain open.

The source estimate below is proved on the newly chosen additive stable
law. Its adverse term is the original contact's negative curvature, with
the full height-sensitive bound \(C A_Q^{\sigma/2}U^{1-\sigma/2}\).
After the genuine same-time endpoint records of SER32, identical fresh
stable noise gives equal terminal center positions pathwise. No density,
spatial freezing, or velocity-displacement deletion is needed.

## 1. Inputs, exact contacts, and full receiving tails

Fix \(d\ge1\), \(0<\sigma<2\), \(0<\lambda\le\Lambda\), a finite physical
time strip, and \(b,\delta>0\) and a focus time \(T_*\). Put
\[
 \nu(dw)=|w|^{-d-\sigma}dw,\qquad q_0=\lambda/2,\qquad
 \vartheta=1-\sigma/2\in(0,1),
\]
\[
 Q_t(x,c;y,v)=\frac{|x-y-(t-T_*)(c-v)|^2}{2\delta}
                       +b|c-v|^2,\qquad
 A_Q(t)=b+\frac{(t-T_*)^2}{2\delta},
\]
\[
 U(t,x,c)=\inf_{y,v}\{h(t,y,v)+Q_t(x,c;y,v)\}.          \tag{LRS1}
\]
Assume exactly the classical receiving scope of UGL32: \(h\ge0\),
\(C^1\) in time and position and \(C^2\) in velocity with locally
continuous bounded derivatives, and
\[
 h(t,y,v)\le C_h(1+|y|^p+|v|^p),\qquad
       0<p<\beta<\min(1,\sigma).                       \tag{LRS2}
\]
On an open ORIGINAL source region \(\mathcal O\), assume
\[
 (T+L_k)h\le A-R,\quad A\ge0,\quad R\ge0\text{ continuous},\qquad
 \lambda\le k(t,y,v,w)=k(t,y,v,-w)\le\Lambda,
\]
\[
 L_kh=\frac12\int k\,\delta_w^2h\,\nu(dw).             \tag{LRS3}
\]
The inequality is pointwise at the classical sources as in UGL32.
An essential-source version first requires the corresponding continuous
finite-receiving-radius extremal extension; no exceptional original row
is evaluated on a contact by fiat.

Nonnegativity and the zero-penalty competitor give \(0\le U\le h\).
On compact center sets the contacts are attained, compact and locally
bounded. The envelope is continuous and locally Lipschitz. Write
\(\mathcal M(t,x,c)\) for its set of TRUE minimizing original points.
At any contact \((y,v)\), put
\[
 b_w=\delta_w^2h(t,y,v),\qquad a_w=\delta_w^2U(t,x,c),
\]
\[
 G_w=h(t,y,v+w)+Q_t(x,c;y,v)-U(t,x,c+w)\ge0,
 \qquad g_w=G_w+G_{-w}=b_w-a_w\ge0.                   \tag{LRS4}
\]
These are original same-penalty receivers, not values at a new
minimizer substituted for the old receiver.

The compatible free-flight competitor gives the material derivative
\(T_cU=T_vh(t,y,v)\) at directional differentiability times along a
center free flight. The equality holds for every active branch at
such times; uniqueness or differentiability of the contact map is
unnecessary. These are the PJL/UGL compatible identities.

All large receivers remain prescribed by \(h\). At a fixed classical
stage, its full absolute paired curvature \(A_h=\int|b_w|\nu(dw)\)
is finite and continuous at original source points: use the local
Hessian at zero and LRS2 at infinity. For any fixed inner radius
\(\rho>0\), the same holds for \(A_U^{>\rho}\). The full \(A_U\) can
be infinite at an envelope corner; it is controlled only under the
actual law constructed below.

## 2. Exact lower-row algebra and the only adverse term

For every real \(a\le b\), put \(g=b-a\ge0\). For every
\(\lambda\le k\le\Lambda\),
\[
 q_0a-kb=-(k-q_0)b-q_0g
       \le\Lambda b_--\frac{\lambda}{2}(|b|+g)
       \le\Lambda b_--\frac{\lambda}{4}(|b|+|a|+g).
                                                               \tag{LRS5}
\]
For \(b\ge0\) the first inequality uses \(k-q_0\ge\lambda/2\);
for \(b<0\) it uses \(k-q_0\le\Lambda-\lambda/2\).
The second follows from \(|a|\le|b|+g\).

The ORIGINAL contact has a lower quadratic support in its velocity:
comparison of the fixed-center minimum with \((y,v+w)\) and
\((y,v-w)\) gives
\[
                        b_w\ge-2A_Q(t)|w|^2 .
\]
Nonnegativity at both original receivers also gives
\(b_w\ge-2h(t,y,v)\). Since \(h(t,y,v)\le U(t,x,c)\),
\[
 (b_w)_-\le2\min\{A_Q(t)|w|^2,h(t,y,v)\}
                \le2\min\{A_Q(t)|w|^2,U(t,x,c)\}.     \tag{LRS6}
\]
This bounds the entire negative tail, not only a small-mark part.
For \(u\ge0\),
\[
 \int\min\{a|w|^2,u\}\nu(dw)
 =|\mathbb S^{d-1}|
   \left(\frac1{2-\sigma}+\frac1{\sigma}\right)
                      a^{\sigma/2}u^{1-\sigma/2}.     \tag{LRS7}
\]
The zero-height case follows directly; otherwise split at
\(|w|=(u/a)^{1/2}\).

Define
\[
 K_Q(t)=\Lambda|\mathbb S^{d-1}|
       \left(\frac1{2-\sigma}+\frac1{\sigma}\right)
                          A_Q(t)^{\sigma/2}.
\]
At the formal differentiability level, LRS3--7 imply
\[
 T_cU+L_{q_0}U+R(t,y,v)
       +\frac{\lambda}{8}\left(A_h(t,y,v)+A_U(t,x,c)
                                      +\int g_w\nu(dw)\right)
       \le A+K_Q(t)U(t,x,c)^\vartheta .               \tag{LRS8}
\]
The paired factor \(1/2\) in \(L_k\) is included. In particular the
reserve on \(\int g_w\) is \(\lambda/8\), while
\(\int g_w=2\int G_w\). Both \(A_h\) and \(A_U\) and a positive
piece of the full receiving gap are retained simultaneously.

This is a new source inequality for a constant row on ALL marks.
It does not transfer a curvature estimate from the original row or
from a minimizing-selector law. It is valid for every original row
in LRS3, regardless of its source or mark dependence.

## 3. The actual additive law, including nonsmooth envelopes and exits

Here is a direct actual-law passage, parallel to UGL32 but with the
constant row \(q_0\). It avoids a smooth-contact or nonsmooth Itô
assumption.

Fix a compact center set \(K\) whose neighborhood has all its true
contacts in \(\mathcal O\). Choose a smooth cutoff \(0\le\chi\le1\),
equal to one near \(K\), with compact support in that all-contact-valid
region and inside the original future time buffer. Introduce physical
time \(\Theta\) and the slowed generator
\[
 \mathcal A_\chi=\chi(\Theta,X,C)
                [\partial_\Theta+C\cdot\nabla_X+L_{q_0}]. \tag{LRS9}
\]
Delete only \(|w|\le r\) temporarily. The finite-rate stable proposals
and the free-flight ODE construct an actual law. Along each free
flight \(U\) is absolutely continuous; its active-branch derivative
is the derivative used in LRS8 at almost every physical time.

Apply LRS5 on the included annulus. In subtracting the original
full source, the sole missing original inner integral is bounded
in absolute value by \(C_Kr^{2-\sigma}\), using the ORIGINAL \(h\)
Hessian on the fixed contact compact. No envelope Hessian is used.
The negative-curvature debit on the included marks is bounded
above by the complete LRS7. Thus the finite-annulus source has the
same RHS as LRS8, an error \(C_Kr^{2-\sigma}\), and all the
nonnegative \(>r\) residues in LRS8.

For precision about multiple contacts, at each fixed \(\rho>0\) retain
\[
 \ell_\rho(t,x,c)=
 \min_{(y,v)\in\mathcal M(t,x,c)}
 \left[R(t,y,v)+\frac{\lambda}{8}
       \left(A_h^{>\rho}(t,y,v)+\int_{|w|>\rho}g_w\nu(dw)\right)\right].
                                                               \tag{LRS10}
\]
This is nonnegative and lower semicontinuous by compact contact
selection and continuity of the finite-radius integrands. As
\(\rho\downarrow0\), it increases to the minimum of the full
nonnegative cost, denoted \(\ell\). To check interchange with the
minimum, take minimizing contacts along a decreasing-radius sequence,
extract a compact subsequence, and use each fixed-radius continuous
cost before increasing its radius. The reverse inequality is immediate.
At states with finite \(A_U\), the full cost is finite at every
contact, and a Borel minimizing contact may be chosen. Elsewhere
an arbitrary Borel contact suffices for notation.

The same upper-row maximal estimate as UGL7 bounds
\[
 P\!\left(\sup_{s\le t}|C_s-C_0|>R_0\right)
               \le\min(1,Cq_0tR_0^{-\sigma}),
\]
uniformly in the deleted inner radius and in the slowdown.
LRS2 with the spare exponent \(\beta>p\) therefore makes the
literal \(U\) values at all bounded stopping times uniformly
integrable. This includes unbounded jump-exit receivers.

The finite-annulus laws are tight. For a compact smooth test the
generator error is \(O(r^{2-\sigma})\), and the full slowed
constant-row generator is continuous. Passing the martingale
identities identifies LRS9, its full jump compensator, and no
additional continuous covariance. The latter also follows from
the vanishing omitted small-jump bracket. There are no fixed-time
jumps.

Pass conditional source inequalities first at deterministic times,
with bounded nonnegative past cylinder tests. The \(U\) endpoint
passes by continuity and the preceding uniform integrability.
The RHS \(\chi[A+K_Q U^\vartheta]\) is bounded continuous. For
each fixed \(\rho\), use lower semicontinuity for \(\chi\ell_\rho\)
and continuity for \(\chi A_U^{>\rho}\), then let \(\rho\downarrow0\).
The result is the source supermartingale
\[
 U(\Theta_s,Z_s)
  +\int_0^s\chi\left[\ell+\frac{\lambda}{8}A_U\right]du
  -\int_0^s\chi[A+K_Q(\Theta_u)U^\vartheta]du.          \tag{LRS11}
\]
It is of class D: the endpoint values are uniformly integrable,
the nonnegative increasing cost has finite terminal expectation,
and the RHS integral is bounded on the active compact.

Only now stop at the HONEST exit \(\tau\) from \(\operatorname{int}K\),
capped by the specified physical horizon. Before exit \(\chi=1\).
The stopped law therefore has \(X'=C\) and the constant full row
\(q_0\). Its law is the stopped additive symmetric stable kinetic
law; this follows either from uniqueness of that constant-coefficient
martingale problem or directly from its Lévy exponent. Continue
with the same additive row from the true exit state. Thus the
entire future used here can be the ordinary additive stable process.
No exit-time convergence through a weak limit has been used.

With the minimizing true contact in LRS10, optional stopping gives
\[
\begin{split}
 E U(t_0+\tau,Z_\tau)
 +E\int_0^\tau\left[
   R(t_0+s,Y_s,V_s)+\frac{\lambda}{8}
   \left(A_h(t_0+s,Y_s,V_s)+A_U(t_0+s,Z_s)
                         +\int g_w(s)\nu(dw)\right)\right]ds\\
 \le E U(t_0,Z_0)
       +E\int_0^\tau[A+K_Q(t_0+s)U(t_0+s,Z_s)^\vartheta]ds.
\end{split}                                                     \tag{LRS12}
\]
All original source and receiving values refer to the same \(h\).
All original far tails and the literal nonnegative exit value remain.

Positive compensation, including the exit jump, gives
\[
 E\sum_{0<s\le\tau}G_{\Delta C_s}
       =\frac{\lambda}{2}E\int_0^\tau\int G_w\nu(dw)ds
       =\frac{\lambda}{4}E\int_0^\tau\int g_w\nu(dw)ds.
\]
Consequently half the expected complete realized gap sum is paid
by its displayed reserve in LRS12. One may spend smaller fractions
of that reserve if additional curvature fractions are desired.

The construction and source inequality are valid for every initial
phase in the safe region and every finite-mean mixture. The constant
future is a Borel strong Markov kernel. Restarting it at an actual
record time therefore does not require a new source-law selection.

## 4. Two useful quantitative source bounds

Let \(\overline K=\sup K_Q\) on the physical strip and
\(b_0=E U(t_0,Z_0)\). If an additional honest height stop keeps
the live \(U<H\), LRS12 directly gives the linear debit
\[
                 b_0+(A+\overline K H^\vartheta)t.    \tag{LRS13}
\]
An entrance already above \(H\) stops immediately and retains its
actual height.

A height stop is unnecessary for a useful short-time bound. Let
\(\mathcal S(t)\) be the expected stopped terminal height plus all
the nonnegative LRS12 residue up to \(t\wedge\tau\). Since the
stopped endpoint is nonnegative, Jensen gives
\[
 \mathcal S(t)\le b_0+At+
                   \overline K\int_0^t\mathcal S(s)^\vartheta ds.
                                                               \tag{LRS14}
\]
Indeed the pre-exit \(U\) moment is at most the complete stopped
endpoint moment. For \(M(t)=\sup_{s\le t}\mathcal S(s)\),
\[
 M(t)\le b_0+At+\overline KtM(t)^\vartheta.
\]
If \(M(t)>2(b_0+At)\), this yields
\(M(t)\le(2\overline Kt)^{1/(1-\vartheta)}\). In all cases,
\[
 \boxed{\quad
 \sup_{s\le t}\mathcal S(s)
 \le2(b_0+At)+(2\overline Kt)^{2/\sigma}.
 \quad}                                                        \tag{LRS15}
\]
This argument may first be made with bounded localizations and then
passed through the preceding nonnegative inequalities.

At zero birth, the extra debit has order
\[
       C_{d,\sigma,\lambda,\Lambda}
          \big(\sup A_Q\big)t^{2/\sigma}=o(t)
       \quad\text{as }t\downarrow0
       \text{ with the metric fixed}.                 \tag{LRS16}
\]
The order \(2/\sigma>1\) holds for every \(0<\sigma<2\).
This statement is not uniform as the metric is strengthened while
time is kept fixed. The metric is chosen before the small time.

For a subprobability entrance packet of mass \(m\) and total
entrance height \(B\), apply LRS15 to its normalized probability:
\[
 \text{total stopped height and residue}
        \le2B+2mAt+m(2\overline Kt)^{2/\sigma}.         \tag{LRS17}
\]
No birth height has been divided by a later smaller mass.

## 5. Genuine same-time endpoint packets with synchronous futures

Use SER32 v1.1 Sections 1--3, with its fixed immutable labels and
SEPARATE original envelopes. That actual record construction works
for every \(0<\sigma<2\). It gives a common record label \((t,y)\),
\[
 0<t<\eta h,\qquad m=\frac{k_*}{2}\eta h,\qquad
 c_i=\frac{y-X_i(t-)}{h-t},
\]
\[
 |c_0-c_1|\le
 \frac{|X_0(0)-X_1(0)|+2Mt}{h-t}
 \le\frac{2R+2M\eta}{1-\eta},                         \tag{LRS18}
\]
under \(|X_i(0)|\le Rh\). Every retained history has its genuine
first receiving jump at that SAME time \(t\). Its full original
receiving height and penalty are paid by the original pre-record
source, with total bound \(B_i\). In particular its center entrance
height is at most \(B_i\).

Conditional on the joined packet, sample ONE fresh isotropic
\(q_0\)-stable velocity process \(L_s\), \(L_0=0\). For both colors
use the actual constant-row future
\[
 C_i(t+s)=c_i+L_s,\qquad
 X_i(t+s)=X_i(t-)+s c_i+\int_0^s L_r\,dr,\quad
                         0\le s\le h-t.              \tag{LRS19}
\]
Its two marginals are exactly the own-law constant-row processes
to which LRS12 applies. The color and original field are unchanged.
At the common terminal time,
\[
 \boxed{\quad X_0(h)=X_1(h)=y+\int_0^{h-t}L_sds,\qquad
                  C_0(h)-C_1(h)=c_0-c_1.\quad}        \tag{LRS20}
\]
This is equality of actual coupled center positions, not merely
overlap of smoothed positions or an equality of free endpoints.
Their initial center positions need not be equal at receipt.

Use the true original source exits for each marginal, and keep
the ordinary additive future after exit to define the coupling.
Let \(e_i\) be the mass exiting before \(h\), supplied by the
original source-domain localization. LRS17 bounds each stopped
terminal height by
\[
 B'_i=2B_i+2mA_i h+m(2\overline K h)^{2/\sigma}.       \tag{LRS21}
\]
Here \(h-t\le h\); one common upper \(\overline K\) is enough.
Deleting exits and terminal values \(U_i(h)>H\) leaves a paired
submeasure of mass at least
\[
                       m-e_0-e_1-(B'_0+B'_1)/H.       \tag{LRS22}
\]
On it both actual terminal contacts have \(h_i\le H\), \(Q_i\le H\).
There is no spatial strip exit and no velocity-closeness deletion.

With the focus \(T_*=h\), LRS20 gives for ANY chosen true contacts
\[
 |Y_0-Y_1|\le2\sqrt{2\delta H},\qquad
 |V_0-V_1|\le\frac{2R+2M\eta}{1-\eta}+2\sqrt{H/b}.     \tag{LRS23}
\]
These are the literal original contact coordinates at the actual
common time. The coupling has not replaced an original value by
a center value.

## 6. All-order same-position sharp-native exclusion

Assume exactly SER32 Section 5's native premise: the original
unit-sharp same-time modulus in ZBU32's stated metric; two normalized
anchors with identical spatial position and bounded velocities;
the separate nonnegative original fields with vanishing classical
own-anchor births; and source rates \(A_i\le A_*\) structurally.
The native source/domain and approximation limits are those of
ZBU32, not a new coefficient regularity assumption.

For the conservative implementation keep SER's UGL laws until the
first records. Then its exact zero-birth estimate is
\[
                   B_i/m\le2C_{\rm src}A_*/k_*+o_j(1).
\]
Choose a structural \(H\) large enough that LRS21--22 leave, say,
at least \(m/2\) once their additional time debits are small.
Choose \(L>2H+2c_0+10\), where \(c_0\) is the ZBU barrier constant.
Next choose \(\eta>0\), \(b\) sufficiently large, and \(\delta\)
sufficiently small that, with \(R=0\),
\[
 \frac{2M\eta}{1-\eta}+2\sqrt{H/b}\le e^{-L}/2,\qquad
                  [2\sqrt{2\delta H}]^{1/(1+\sigma)}
                                                \le e^{-L}/2.   \tag{LRS24}
\]
For \(h\le1\), use the fixed bound
\(\overline A_Q=b+1/(2\delta)\) and its corresponding \(\overline K\).
Choose \(h>0\) LAST, making the SER prequiet bound valid and
\[
                 2A_*h+(2\overline K h)^{2/\sigma}
\]
as small as required. All earlier parameters are fixed. No
restriction \(\sigma<1\), mollification radius, row regularizer,
or coefficient-freezing radius occurs.

At fixed \(\alpha\) and these parameters, take the classical index
\(j\to\infty\). The normalized entrance errors
\(b_i/(\eta h)\) and original-domain exit masses \(e_i/m\) vanish
in the ZBU order. A positive paired submeasure remains in LRS22.
At any one of its pairs, LRS23--24 put the original kinetic
distance at most \(e^{-L}\). ZBU's raw-profile lower difference
and the EXACT unit sharp modulus give
\[
       1\le e^{-\alpha L}+2\alpha(H+c_0)+o_j(1).
\]
Then \(\alpha\downarrow0\) contradicts the choice of \(L\).
Thus SER's same-position sharp-native exclusion holds in every
dimension for every \(0<\sigma<2\).

The ENTIRE experiment can alternatively use the constant row.
Apply LRS15 before the first record for time \(\eta h\).
Since LRS12 pays half the full realized gap sum, the literal
retained first-record receiver height has the bound
\[
 B_i\le 2\{2b_i+2A_i\eta h+(2\overline K\eta h)^{2/\sigma}\}.
\]
After division by \(m=k_*\eta h/2\),
\[
 \frac{B_i}{m}\le
 \frac{8b_i}{k_*\eta h}+\frac{8A_i}{k_*}
 +\frac{4(2\overline K)^{2/\sigma}}{k_*}
                          (\eta h)^{2/\sigma-1}.      \tag{LRS25}
\]
The last term tends to zero with \(h\) at fixed metric and
\(\eta\); the first vanishes in the prescribed \(j\) limit.
Thus one may choose the structural cap from the middle term and
then choose \(h\) last to pay both LRS25 and LRS21. This uses a
source estimate proved on that constant pre-record law itself.

As in SER, a sufficiently narrow fixed cone
\(|X_0(0)-X_1(0)|\le2Rh\) is also admissible when its contribution
in LRS23 fits the velocity margin. This is a geometric gate, not
every normalized sharp pair.

## 7. Provenance and what remains open

The following complete sources and indicated audits were inspected:

- PJL31 v2, ../../2026-11-18-late-continuation/notes/alternative_compatible_proximal_stable_center_lift.md,
  f1617115dd5b8abf30d52d03d140a15eb4926d56: exact compatible
  true-contact receiver identity and strict curvature/gap reserve.
- UGL32, native_subcritical_growth_compatible_source_law.md,
  5c721217102b734b832735f360707121a55f0c78: finite-annulus source
  passage, spare receiving moments, and honest stopping.
- JSE, ../../2026-11-04-window/core_joint_stable_envelope_actual_law.md,
  e63712914b06e38720522aef1134762d1bae7f0c, audit
  6965536c7eedffd1a595c1b169c36bce0575ef7e: compatible contact
  curvature and the earlier constant SMALL-core replacement debit.
- CLG, ../../2026-11-04-window/root_constant_row_log_envelope_tradeoff.md,
  fc0f21673892231e97a28ceedbdafdb03036864b, audit
  f6841026faa98c8bbaef07b38bcc152c45d58c09: earlier all-mark
  constant-row logarithmic-envelope source and its power/loglog loss.
- EBN, ../../2026-11-03-evening/counter_extremal_baseline_negative_curvature.md,
  0874f4d23bef6391f1e64b4200b2ca564a5a7ff8: negative curvature is
  the baseline replacement debt, which must be paid on the new law.
- CCA, ../../2026-11-08-endpoint-communication/notes/common_core_actual_law_annular_receiver_budget.md,
  63e2d4351ff4dfb4124679ea362681a162dcccb6, audit
  502ae33a92e732d78819832376982ec84c5a7474: a different new-law
  outer-tail removal with a variable small core and a height debit.
- SER32 v1.1, receiving_same_time_endpoint_records_velocity_anchor_gate.md,
  ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f, audit
  d5f6d09c8f4687a231fd0713ea4d31c08a2f4c8a: genuine same-time
  endpoint records and the precise sharp-native gate.

The new useful combination is the height-sensitive ALL-mark lower-row
bound LRS8, its actual uncapped small-time consequence LRS15, and the
same-time endpoint record coupling LRS20. It is not the first constant
stable envelope construction.

The unrestricted target still requires a sharp-pair normalization
giving the same-position/narrow-cone geometry while preserving the
structural ZERO-BIRTH original source. A velocity-only normalization
with a nonunit joint modulus does not automatically do that. Likewise
an unsheared anisotropic barrier can introduce a large material source.
The full original target is not resolved by LRS.

For a unit spatial separation, the same rare ballistic record mass
can decay as \(h^{1+\sigma}\); then dividing an \(O(h)\) source by
that mass again raises the height requirement. The power tradeoff
has not disappeared for that geometry. No claim that every general
native pair satisfies LRS25's \(m\asymp h\) premise is made.
