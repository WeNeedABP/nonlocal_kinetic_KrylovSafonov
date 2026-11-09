# Finite first-source intertwiner on the actual optimal loss

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **SIT**.
Status: **exact signed finite telescope with a paid averaged fine face;
the distinct terminal-current residual remains open**.

This uses STI's bounded finite-source identity and DCA's actual
first-source cohorts. It does not differentiate a transition kernel.
When tested against the CURRENT later-birth posterior, the source-time
intertwiner has a favorable negative prior-refit square. After
averaging in birth time and total age, it is bounded from above by
a structural multiple of integrated risk, with no copy-age clock.
The source-time direction is not the terminal collision direction.
The exact difference is displayed in Section 5.

## 1. Same terminal time, same physical law, explicit fiber comparison

Use STI/DCA's fixed genuine first source, original immutable tag,
and full actual evolution. Let \(K\) kill at the first source,
\(\zeta_s=\zeta_aK_{a,s}\), and \(B_s=\zeta_sJ\). Fix a strict
before-cap horizon and positive copy age \(\tau\).

In the DCA variables put
\[
t=s+L-\tau,\qquad
M_{s,L,\tau}=B_sQ_{s,t},\qquad
P_{s,L,\tau}=M_{s,L,\tau}C_\tau,
\]
\[
r_{s,L,\tau}=\operatorname{Risk}(P_{s,L,\tau}),\qquad
u_{s,L,\tau}=p_1/(p_0+p_1).
\tag{SIT1}
\]
These are phase measures in a fixed birth-time fiber; integrating
in \(s\) recovers DCA's observation with birth time recorded.
No birth time or initial tag is hidden.

For a small \(\delta>0\), compare the genuine older cohort
\[
M^-_{s,L,\tau}
=B_{s-\delta}Q_{s-\delta,t},\qquad
P^-_{s,L,\tau}=P_{s-\delta,L+\delta,\tau}.
\tag{SIT2}
\]
The two physical terminal times are EXACTLY equal. The old
birth coordinate is still \(s-\delta\); the right side only
reindexes its phase fiber for this analytic comparison. It is
not a claim that the two observed birth labels are equal, or
that a new physical prior has been created.

Let \(u^-\) be the own phase posterior of \(P^-\). Define
\[
\mathcal I_\delta(s,L,\tau)
=\mathcal L_u(P-P^-),\qquad
\mathcal J_\delta(s,L,\tau)
=\int P^-(do)|u^-(o)-u(o)|^2\ge0.
\tag{SIT3}
\]
The test in \(\mathcal L_u\) is the actual CURRENT DCA loss
\((i-u_{s,L,\tau})^2\), applied also to the older phase cohort.
All these quantities are measurable and finite at a positive
copy floor. The fixed source per-color masses ensure positive
copied densities where needed; ordinary zero-mass conventions
are also possible.

STI3 gives the exact operator interpretation, colorwise:
\[
\mathcal I_\delta
=\zeta_{s-\delta}
 (K_{s-\delta,s}J-JQ_{s-\delta,s})
 Q_{s,t}C_\tau[(I-u)^2].
\tag{SIT4}
\]
Every physical propagation precedes the copy. The test is bounded,
so the finite identity requires no backward-domain hypothesis.

## 2. Exact posterior orthogonality and the favorable orientation

For any finite tagged phase measures \(P,Q\), using \(u_P\) as an
estimator under \(Q\) gives
\[
\mathcal L_{u_P}(Q)
=\operatorname{Risk}(Q)+\int Q|u_Q-u_P|^2.
\]
Applying this to SIT3 proves
\[
\boxed{\quad
\mathcal I_\delta
=r_{s,L,\tau}-r_{s-\delta,L+\delta,\tau}
 -\mathcal J_\delta.
\quad}
\tag{SIT5}
\]
The refit has a NEGATIVE sign. Using instead the older posterior
as the test reverses the Bregman orientation:
\[
\mathcal L_{u^-}(P-P^-)
=r_{s,L,\tau}-r_{s-\delta,L+\delta,\tau}
 +\int P|u-u^-|^2.
\tag{SIT6}
\]
That latter positive square is not paid by the result below.
The current optimal loss and the direction of the finite
source-time difference must therefore be retained explicitly.

## 3. A weighted telescope with no copy-clock loss

Take a nonnegative \(C^1\) weight \(w(s,L)\), compactly supported
strictly inside a birth strip and an age strip
\[
a<s<b,\qquad 0<L_-<L<L_+,\qquad b+L_+<T.
\]
Choose \(\delta\) smaller than the fixed margins, and restrict
\(\tau<L_-\), so all shifted fibers in SIT2 are legal. Let
\(\mathcal O\) be one fixed slightly larger interior strip
containing the supports of both \(w(s,L)\) and
\(w(s+\delta,L-\delta)\) for all such deltas.

Multiply SIT5 by \(w\), integrate in \(s,L\), and reindex the
older risk. This gives the exact finite equality
\[
\boxed{\begin{aligned}
&\int w\,\frac{\mathcal I_\delta}{\delta}\,ds\,dL
 +\int w\,\frac{\mathcal J_\delta}{\delta}\,ds\,dL\\
&\qquad=
\int\frac{w(s,L)-w(s+\delta,L-\delta)}{\delta}
       r_{s,L,\tau}\,ds\,dL .
\end{aligned}}
\tag{SIT7}
\]
No differentiability of \(s\mapsto P_{s,L,\tau}\) is used.
No prior is normalized by its small mass.

Writing \(D_b=\partial_s-\partial_L\), the fundamental theorem
of calculus for the deterministic WEIGHT yields
\[
\int w\,\frac{\mathcal I_\delta+\mathcal J_\delta}{\delta}
\le \|D_bw\|_\infty
        \int_{\mathcal O}r_{s,L,\tau}\,ds\,dL.
\tag{SIT8}
\]
Thus the signed intertwiner itself has an upper bound of the
required risk type, and its negative refit is retained for
possible additional use. The constant is independent of
\(\delta\), the copy floor, and the rough physical row.

This is not an absolute bound on \(\mathcal I_\delta\), nor an
individual upper bound on \(\mathcal J_\delta/\delta\).
Large negative intertwiners can balance that refit. There is
also no claim that these difference quotients have a limit
as \(\delta\downarrow0\).

For a noncompact weight depending only on \(s+L\), the interior
weight difference vanishes exactly. Actual birth/age support
edges would then remain. A compact weight cannot remove those
edges for free; SIT7 records their legitimate smooth-weight
replacement. One may also use a deterministic
\(w(s,L,\tau)\) with the displayed birth-direction derivative
bound. A weight depending on the unknown risk needs its own
shift comparison and is not covered automatically.

## 4. The averaged native fine face is paid

Suppose the DCA native cohort risk/receiving-energy budget is \(D\),
and the fixed genuine additive observation channel has rate \(f_H\).
Enlarge \(\mathcal O\) within a structural interval
\(L\in[\ell_-,\ell_+]\subset(0,T-b)\).
The same argument as DCA9--13 gives
\[
\limsup_{\tau\downarrow0}
 \int_{\mathcal O}r_{s,L,\tau}\,ds\,dL
\le 4(\ell_+-\ell_-)D+D/f_H .
\tag{SIT9}
\]
This follows by the bounded continuous fine estimator for
each \(L\), followed by reverse Fatou and the FULL own-cohort
receiving energy. Birth time remains observed. The same
statement holds for NDC's natural Student, using its joint
characteristic legality.

Consequently SIT8 has a native \(O(D)\) upper fine face,
uniformly in every legal finite \(\delta\). The negative
refit in SIT7 has not been discarded in reaching this fact.
No wrong-prior receiving trace is substituted for the actual
DCA posterior.

## 5. The source-time direction is distinct from the full current

This positive result is not yet a bound on DCA8. In coordinates
\((s,t,\tau)\), the finite comparison SIT2 changes only the
birth time \(s\), keeping terminal time \(t\) and copy age fixed.
In \((s,L,\tau)\) it has direction \(\partial_s-\partial_L\).
The actual DCA characteristic instead keeps \(s,L\) fixed and
has direction
\[
\partial_\tau\big|_{s,t}-\partial_t
\quad\hbox{in }(s,t,\tau).
\]
These are independent directions.

Retain DCA's complete terminal-row current, equivalently
\[
\mathcal T(s,L,\tau)
=A_0\mathcal D_u(P)
 -\mathcal L_u(M_{s,L,\tau}L_{q(t)}C_\tau).
\tag{SIT10}
\]
Its usual expansion includes the full negative square with
coefficient at least \(\lambda-A_0\). All linear increments
are even paired. Define the exact residual
\[
\boxed{\quad
\mathcal E_\delta
=A_0\mathcal D_u(P)
 -\mathcal L_u(M_{s,L,\tau}L_{q(t)}C_\tau)
 -\delta^{-1}\mathcal L_u((M_{s,L,\tau}-M^-_{s,L,\tau})C_\tau).
\quad}
\tag{SIT11}
\]
Then, with no approximation,
\[
\int w\,\mathcal T
=\int w\,\mathcal E_\delta
 +\int w\,\mathcal I_\delta/\delta.
\tag{SIT12}
\]
The second term is paid from above by SIT7--9, with its favorable
refit. A useful route to DCA16 would therefore be an upper bound
on the FIRST term in SIT12 by an integrable copy clock times
the same risk, plus a native error tending to zero. SIT proves
no such estimate.

STI4 shows why the remaining term is substantive: the finite
birth intertwiner occurs at the START of a genuine future
propagation, while \(L_{q(t)}\) in SIT11 acts at its TERMINAL
physical state. Bounded output-copy scores do not interchange
those locations. Nor does the actual OPRT negative jump square
automatically identify the adjacent-birth refit in SIT7 with
its receiving energy. They are different priors and channels.

Thus the averaging gives a precise positive signed control,
but it does not convert the source-time telescoper into the
terminal collision current. The unproved quantity for this
probe is exactly the weighted residual in SIT11--12, with the
same optimal loss, physical law, and full negative square.

## Exact provenance

- STI, exact_first_source_time_interface_before_propagation.md,
  8cd4c6f32ddcb55411f24ea2b9b097aae60bff63.
- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- NDC, natural_student_all_order_deterministic_characteristic.md,
  8051538753ced208baf029f70db0987ca50bc181.

The parent requested the integral/telescoping probe on STI3
rather than an assumed starting gradient. SIT7 is the exact
result of that probe; SIT11 preserves its remaining obligation.

