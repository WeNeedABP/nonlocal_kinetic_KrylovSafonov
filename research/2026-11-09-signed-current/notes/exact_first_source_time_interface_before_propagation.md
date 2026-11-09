# Exact first-source time interface before a propagated observation

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **STI**.
Status: **exact bounded-operator identity; conditional differential
representation; no propagated-gradient estimate asserted**.

The genuine first-source family has a time relation that an arbitrary
initial product cohort does not have. The relation can be stated
without differentiating the actual rough transition kernel in its
starting time or state. Its differential form exposes the exact
unpaid propagated test. This records a possible live-source use
suggested by the parent after CAM; it does not reclassify SCW's
already proved copied-birth-time formula as new.

## 1. Original evolution and first-source killing

Let \(Q_{s,t}\) be the same actual kinetic Markov evolution as in
DCA/FAS. Its phase generator at physical time \(r\) is
\[
G_r=v\cdot\nabla_x+L_{q(r)},\qquad
0<\lambda\le q(r,z,w)\le\Lambda,\quad q(r,z,w)=q(r,z,-w).
\]
Use the fixed genuine gain source
\[
JF(x,v)=\kappa(v)\int r_b(v')F(x,v')\,dv',
\tag{STI1}
\]
with smooth compact incoming \(\kappa\), faster fixed Student receiver
\(r_b\), and source intensity dominated by the actual jump kernel.
It is a bounded positive operator on bounded functions, with
\(\|J\|_{\infty\to\infty}\le\|\kappa\|_\infty\).

Let \(K_{s,t}\) be the sub-Markov evolution before the first event
of this source. Its generator is \(G_r-J\), not a new physical
conservative row. Equivalently it is the actual path killed at
the marked first event. This interpretation is exact because
the source has finite bounded rate.

Keep the original immutable tag colorwise. For an incoming tagged
law \(\zeta_a\), write
\[
\zeta_s=\zeta_aK_{a,s},\qquad B_s=\zeta_sJ.
\tag{STI2}
\]
The source density is restricted to its chosen time strip only
after these objects are defined. No birth recoloring or further
receiving selection is introduced.

## 2. An unconditional finite-time identity

For \(a\le s_0<s_1<t\) and every bounded measurable terminal test
\(F\), the Markov composition laws give EXACTLY
\[
\boxed{\quad
(B_{s_1}Q_{s_1,t}-B_{s_0}Q_{s_0,t})F
=\zeta_{s_0}
 (K_{s_0,s_1}J-JQ_{s_0,s_1})Q_{s_1,t}F .
\quad}
\tag{STI3}
\]
Indeed \(B_{s_1}=\zeta_{s_0}K_{s_0,s_1}J\) and
\(JQ_{s_0,t}=JQ_{s_0,s_1}Q_{s_1,t}\). This is valid separately
for each original tag, and therefore for every signed combination
of the two colors. All its operators are bounded on bounded tests.

In particular \(F=C_\tau\phi\), with the genuine fixed positive
copy and a bounded observed test, is legal. The order is
\[
(KJ-JQ)\,Q_{s_1,t}\,C_\tau\phi.
\tag{STI4}
\]
The future physical propagation is BEFORE the analytic copy.
The identity neither exchanges those operators nor moves a
starting-state derivative of \(Q\) onto \(C_\tau\).

The elementary bound of the finite commutator is
\(2\|\kappa\|_\infty\) in bounded-operator norm. No bound
proportional to \(s_1-s_0\) follows merely from this norm.
Such a bound on the particular posterior/native test would be
an additional substantive estimate.

## 3. Conditional differential representation and its precise domain

Here is a sufficient domain hypothesis, stated rather than
silently inferred from a smooth TERMINAL copy. On the interval
\([s_0,s_1]\), require that the backward family
\[
F_r=Q_{r,t}F
\]
has a representative in a common backward generator domain,
with \((\partial_r+G_r)F_r=0\), and that \(JF_r\) belongs to the
extended generator domain of the killed law. Require also that
all terms below be integrable against \(\zeta_r\,dr\), so the
killed Dynkin product identity applies. For example a classical
backward family with bounded needed phase derivatives and full
tail bounds is sufficient. These conditions are NOT asserted
for arbitrary bounded measurable physical rows just because
\(F=C_\tau\phi\) is smooth.

Under precisely this hypothesis,
\[
\boxed{\quad
(B_{s_1}Q_{s_1,t}-B_{s_0}Q_{s_0,t})F
=\int_{s_0}^{s_1}
 \zeta_r\big([G_r,J]-J^2\big)Q_{r,t}F\,dr .
\quad}
\tag{STI5}
\]
A direct proof differentiates the legal product
\(\zeta_rJF_r\):
\[
\frac d{dr}(\zeta_rJF_r)
=\zeta_r(G_r-J)JF_r+\zeta_rJ\partial_rF_r
=\zeta_r([G_r,J]-J^2)F_r.
\]
Equivalently, under a common strong-operator core hypothesis,
\[
K_{s_0,s_1}J-JQ_{s_0,s_1}
=\int_{s_0}^{s_1}
 K_{s_0,r}([G_r,J]-J^2)Q_{r,s_1}\,dr .
\tag{STI6}
\]
No derivative of the coefficient \(q\) occurs in these identities.
They do not supply the needed domain or integrability for a
rough propagated posterior test.

## 4. The full source commutator, with the actual receiver

For a legal smooth phase test \(F\), put
\[
\bar\kappa=\int r_b(v')\kappa(v')\,dv'.
\]
The source commutator is exactly
\[
\begin{aligned}
([G_r,J]-J^2)F(x,v)
={}&\kappa(v)\int r_b(v')(v-v')\cdot\nabla_xF(x,v')\,dv'\\
&+(L_{q(r)}\kappa)(x,v)\int r_b(v')F(x,v')\,dv'\\
&-\kappa(v)\int r_b(v')L_{q(r,x,v')}F(x,v')\,dv'\\
&-\kappa(v)\bar\kappa\int r_b(v')F(x,v')\,dv'.
\end{aligned}
\tag{STI7}
\]
In the third line the operator is evaluated at the true receiving
velocity \(v'\), with its own unchanged row \(q(r,x,v',w)\).
It is not the incoming row \(q(r,x,v,w)\) averaged afterwards.

The first line follows from the two velocities in \(T_vJ-JT_v\).
The second and third follow from \(L_qJ-JL_q\); in the first of
these the receiver integral is independent of incoming velocity,
so only \(L_q\kappa\) is taken. The last line is the exact
first-event survival correction \(J^2\).

For bounded derivatives of the test, the first line is bounded
by the compact incoming velocity and the fixed first receiver
moment. The full stable generator bounds \(L_q\kappa\), while
the third line keeps the full collision action on the propagated
test. Thus the faster Student makes the displayed expression
well-defined on its legal core. It does not differentiate the
physical row, and it does not regularize an arbitrary future
propagator in the starting spatial variable.

## 5. What is paid and what is still missing

SCW already controls
\[
\partial_s(B_sC_\tau\phi)=\zeta_s(G_s-J)JC_\tau\phi,
\]
because the source test \(JC_\tau\phi\) is itself smoothed.
STI3 concerns a different expression:
\(B_sQ_{s,t}C_\tau\phi\). Its right side contains the genuine
future propagation before that smoothing.

Consequently copied OUTPUT derivative bounds do not pay
\(\nabla_xQ_{r,t}C_\tau\phi\) in STI7. Nor does a small native
bound for \(T W\) under the ordinary actual occupation
automatically pay it at a different source receiver or after
that propagated test. Those measures and operators must remain
attached exactly as displayed.

The finite identity STI3 is the unconditional starting point
for testing such an estimate without assuming a differentiable
starting-state propagator. One possible next action is to prove
a signed bound for its right side on the SAME DCA posterior
loss, including the physical negative square and native source
energy. A proof via STI5 must first establish the stated domain
and integrability condition; a proof directly from STI3 can
avoid that extra regularity claim.

No estimate in this note closes DCA16, improves FAS's global
characteristic schedule, or contradicts the initial-cohort CAM
test. The genuine first-source time relation is identified
exactly; its useful quantitative sign remains open.

Exact sources:

- SCW, actual_source_commutator_and_copied_birth_time_regularity.md,
  6cb0c6842ea7db8081ee4385c8851b937975a7bb.
- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- FAS v2, fast_student_sources_unify_all_order_current_and_transport.md,
  655afc4010e7585428f10ff8f6827bedbb64d677.
- CAM v2, comparable_age_common_row_microencoding_countertest.md,
  c22972f64af2276be112be5378467986d201d616.

The parent and author independently identified the formal
fixed-endpoint commutator. STI3 is the finite bounded-operator
form that remains valid without the missing backward-domain
assumption.

