# Exact receiving-age bracket measure for the native harmonic reward

Date: 2026-11-16. Author: /root/challenge_geometry.
Version: BAT26 v1. Status: complete auxiliary identity, independent audit
requested. It retains the genuine product reset, the fixed future reward,
and the SAME actual natural law. It does not pay the instantaneous
receiving trace required by GPE26.

## BAT1. Native data and a fixed separation

Use NLA v2, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, at
research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md.
Fix the native classical index before taking any age limit. The actual
natural law has its constant-rate product reset \(a_*\eta(v)dv\), its
complete physical row \(Q^g\) and canonical drift, and the original
observed birth coordinate \(S\). Its immutable bit is \(I\).

The SAME bounded field satisfies, before \(T_1\),

\[
 M_t=U(t,Z_t)=\mathbb E^g[Y\mid{\cal F}_t],\qquad
 |M_t-I|=\mathbb E^g[|Y-I|\mid{\cal F}_t],\quad0\leq U\leq1,       \tag{BAT1}
\]

where the single reward \(Y\) is supported in the fixed strip
\((T_1,T_2)\). NLA17 pays

\[
 \mathbb E^g[(1+N_H)|Y-I|]\leq C d.                              \tag{BAT2}
\]

Let \(\Delta>0\) be FIXED. Select source resets \(R_k\leq T_1-\Delta\)
after birth with a predictable gate \(0\leq G_t\leq1\).
Set \(G_k=G_{R_k-}\) for the selected source event, including an actual
exit-causing receiver if the gate so specifies. Continue the original
law after that event; do not condition on later survival. The count
\(N_H\) bounds the number of selected resets pathwise.

Write

\[
 \Gamma_t(z)=\int[U(t,z+(0,w))-U(t,z)]^2Q^g(t,z,w)\nu_\sigma(dw).
\]

All marks are included. At the fixed classical index \(\Gamma\) is
bounded and continuous in time/phase: bounded phase derivatives pay
small marks and NLA12 pays the complete large row. These bounds need
NOT be uniform in the native index.

## BAT2. The exact positive receiving-age identity

For \(0\leq h\leq\Delta\), define

\[
 B(h)=\mathbb E^g\sum_kG_k(M_{R_k+h}-M_{R_k})^2,\qquad
 A(h)=\mathbb E^g\sum_kG_k\Gamma_{R_k+h}(Z_{R_k+h}).               \tag{BAT3}
\]

The sums range only over the chosen source resets. Then

\[
 B(h)=\int_0^h A(r)dr,\qquad B(0)=0,\qquad A(r)\geq0.              \tag{BAT4}
\]

Indeed, condition the bounded harmonic martingale square identity at
each \(R_k\), multiply by its nonnegative \({\cal F}_{R_k}\)-measurable
gate, and sum by Tonelli:

\[
 \mathbb E[(M_{R_k+h}-M_{R_k})^2\mid{\cal F}_{R_k}]
 =\mathbb E\left[\int_{R_k}^{R_k+h}\Gamma_t(Z_t)dt
                                               \mid{\cal F}_{R_k}\right].
\]

There is no exchange of a receiver with a future conditional density.

At the fixed classical index, right continuity, absence of predictable
jump times, and the individual bounded \(\Gamma\) imply continuity of
\(A(h)\) on \([0,\Delta]\). In particular

\[
 B'(0+)=A(0)
 =\mathbb E^g\int_S^{T_1-\Delta}
      a_*G_t\int\eta(v)\Gamma_t(X_t,v)\,dv\,dt
 ={\cal E}_{\rm src}.                                           \tag{BAT5}
\]

The middle equality is the genuine marked Campbell formula, applied
at the ACTUAL receiving state. The gate is predictable, so it does not
reweight the receiver after looking at its future.

Equivalently, if \(P^g_{t,t+h}\) denotes the actual smooth natural
propagator from NLA4,

\[
 A(h)=\mathbb E^g\int_S^{T_1-\Delta}a_*G_t
       \int\eta(v)
           P^g_{t,t+h}[\Gamma_{t+h}](X_t,v)\,dv\,dt.              \tag{BAT6}
\]

Thus \(A(h)\) is the literal newborn energy observed at ACTUAL age
\(h\), while GPE's instantaneous product trace is \(A(0)\).
Replacing the actual propagator in (BAT6) by a constant reference
would be an additional, unproved step.

## BAT3. All positive-age mass is paid by the same fixed reward

For each selected reset, conditional martingale variance gives

\[
 \begin{split}
 \mathbb E[(M_{R_k+h}-M_{R_k})^2\mid{\cal F}_{R_k}]
 &\leq \mathbb E[(Y-M_{R_k})^2\mid{\cal F}_{R_k}]\\
 &\leq\mathbb E[|Y-I|\mid{\cal F}_{R_k}].
 \end{split}
\]

For the last bound, conditional variance is no larger than the
conditional squared error from the known bit \(I\), and
\((Y-I)^2\leq|Y-I|\). Therefore

\[
 0\leq B(h)\leq
 \mathbb E\sum_kG_k|Y-I|
 \leq\mathbb E[N_H|Y-I|]\leq C d,\qquad h\leq\Delta.              \tag{BAT7}
\]

Combining (BAT4) and (BAT7) gives the positive measure bound

\[
 \int_0^\Delta A(h)dh\leq C d.                                  \tag{BAT8}
\]

In particular, for every deterministic \(0<h_0\leq\Delta/2\),

\[
 \frac1{h_0}\int_{h_0}^{2h_0}A(h)dh\leq C d/h_0.                 \tag{BAT9}
\]

The bound is uniform in the classical index and source gate, with
the retained finite cohort normalization absorbed in \(C\).
The age measure is paid before any derivative at age zero is taken.

There is also an exact original-path version. Define the recent
source count

\[
 C_h(t)=\sum_kG_k1_{\{R_k\leq t<R_k+h\}}.
\]

Then Tonelli gives

\[
 B(h)=\mathbb E^g\int\Gamma_t(Z_t)C_h(t)dt.                       \tag{BAT10}
\]

The expected count \(a_*h\) cannot be factored out of this expression:
\(\Gamma_t(Z_t)\) depends on the same intervening dynamics and resets.
The pointwise inequality \(C_h(t)\leq N_t\) recovers the ordinary
counted bound but does not supply an extra factor \(h\).

## BAT4. The entropy version pays the entire age measure too

For \(\phi(u)=u\log u+(1-u)\log(1-u)\), define

\[
 B_{\rm ent}(h)=
 \mathbb E\sum_kG_k[\phi(M_{R_k+h})-\phi(M_{R_k})].
\]

Use the endpoint regularizations of NET26 and the same optional
convex martingale identity. Their nonnegative Bregman productions
give, after the endpoint limit,

\[
 B_{\rm ent}(h)=\int_0^h A_{\rm ent}(r)dr\geq0,                  \tag{BAT11}
\]

where \(A_{\rm ent}(r)\) is the sum of the COMPLETE actual one-sided
Bernoulli productions at age \(r\). Since \(\phi\leq0\),

\[
 B_{\rm ent}(h)
 \leq\mathbb E\sum_kG_k\,[-\phi(M_{R_k})].
\]

For a bit \(I\), the last entropy equals
\(h_{\rm bin}(|M_{R_k}-I|)\).
The source counting measure has structural finite mass, and (BAT1)--(BAT2)
give total receiving error at most \(Cd\). Concavity of binary entropy
on that finite measure therefore yields

\[
 \int_0^\Delta A_{\rm ent}(r)dr
              \leq C d\log(e^2/d).                              \tag{BAT12}
\]

The extended endpoint convention is inherited from NET26. No continuity
or derivative-at-zero statement for \(A_{\rm ent}\) is needed here.
Since Bernoulli Bregman production is at least twice the quadratic
jump work, this is compatible with, but weaker than, (BAT8).

## BAT5. What the exact identity decides

The native receiving trace question is precisely a boundary derivative
question for the nondecreasing function \(B\):

\[
 {\cal E}_{\rm src}=B'(0+),\qquad
 B(h)=\int_0^hA(r)dr,\qquad B(\Delta)\leq Cd.                     \tag{BAT13}
\]

All quantities here arise from one actual full-tail harmonic process,
one fixed future reward and genuine product events with a positive
source/reward gap. No artificial prior or snapshot is substituted.

The established native bounds control the TOTAL positive age measure.
They do not by themselves bound its density at age zero uniformly in
the classical index. A sufficient additional assertion would be
\(B(h)\leq C h d\) for all sufficiently small \(h\), with constants
independent of that index. Such an assertion is not proved here.

For constant references or a class with a suitable carré-du-champ
propagation inequality one may try to compare \(A(0)\) with
\(\Delta^{-1}\int_0^\Delta A\). In the original arbitrary row, that
comparison would require a paid transport/row commutator estimate;
it is not supplied by optional sampling or the count compensator.

Conversely this note constructs no actual native counterexample to
that comparison. The inherited short-horizon KEC/XVW constructions
do not meet the fixed-future gap and cannot be inserted here.
The positive-age measure (BAT8), rather than a guessed point trace,
is available for an exact HVR or aged-source argument.
