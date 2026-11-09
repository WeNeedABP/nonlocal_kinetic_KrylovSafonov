# Exact overlap for a core row covariant under initial velocity shifts

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: GRC. Status: proved proper-class actual-law bridge; independent
audit requested. The general CCA overlap gate and exact target remain open.

## 1. The additional symmetry and its precise frame

Retain CCA, `common_core_actual_law_annular_receiver_budget.md`,
blob `63e2d4351ff4dfb4124679ea362681a162dcccb6`. Its general common
source-continuous bounded-jump row does NOT supply a common spatial
occupation component. The following additional symmetry does:
\[
 \widehat k(t,x+tu,v+u,w)=\widehat k(t,x,v,w),
 \quad\text{equivalently}\quad
 \widehat k(t,x,v,w)=\bar k(t,x-tv,w).                \tag{GRC1}
\]
The time origin in GRC1 is the SAME time at which the initial receiving
velocity is sampled. This qualification matters. After an arbitrary time
translation, a row depending on \(x-(t+t_c)v\) need not satisfy GRC1, and
its covariant boost changes the initial position by \(t_cu\). Such an
initial spatial/velocity mixture is not supplied by one receiving fiber.
No general interior Holder theorem for a class defined in a different
frame is being asserted here.

The profile-side exact translations in PSC,
`actual_proximal_shear_covariance.md`,
`bc2b2605cce1decbf737a4c9561fc2789debd7e5`, and SAO,
`transport_aligned_saddle_actual_occupation.md`,
`449fc05319ae611154f029e2078d4925fbb7b1f9`, concern actual proximal
policies for special original profiles. GRC instead assumes a symmetry
of the physical jump row and places no corresponding separated-form
restriction on the original profiles.

Archived SSD, `research/2026-10-28-continuation/row_shear_smoother_design_probe.md`,
`eea7618e121d8115251d4c22efc9f1f97d2ece6d`, and GCO,
`research/2026-11-01-window/direct_galilean_collapsed_occupation.md`,
`b692a41d14d5a87192345bbba0ab9a31dbc10e64`, were read completely. SSD
is a shear-observation commutator analysis. GCO erases physical time
before proving its spatial occupation estimate. Neither is assigned
the present same-time actual-law density claim.

## 2. A common covariant selector from an original covariant row

Here is a sufficient source interface for GRC1, including an essential
source bound. Suppose the common ORIGINAL row in CCA1 has the form
\[
                    k(t,x,v,w)=k^\circ(t,x-tv,w).     \tag{GRC2}
\]
Work on a fixed compact invariant-coordinate box
\([0,T]\times\overline Y\times\overline B_U\) in variables \((t,y,v)\),
whose physical sources \((t,y+tv,v)\), and all CCA receiving enlargements,
lie strictly inside the original classical source/receiver domains.
Every compact is fixed before the native index. Write
\[
 H_i(t,y,v)=h_i(t,y+tv,v),
\]
only as a notation for source values; its velocity differences at fixed
\(y\) are NOT substituted for the physical fixed-position differences.

For each physical source, CCA4 imposes two linear inequalities on its
core row. In invariant coordinates, require them for EVERY
\(v\in\overline B_U\). For almost every \((t,y)\), Fubini supplies the
original source inequalities for almost every such \(v\), with the SAME
row \(k^\circ(t,y,\cdot)\). Continuity of the original profiles, their
physical transport derivative and their finite-radius paired integrals
extends these inequalities to every \(v\) in the compact ball.

Approach an arbitrary \((t,y)\) by this common full-measure set and
extract one weak-star limit of its core rows. The physical second
differences are continuous in \((t,y,v)\), in the weighted \(L^1\) mark
norm, uniformly over the compact velocity ball. Thus the limit row is
feasible for both profiles and ALL those velocities. This is a compact
family of linear constraints, not two rows chosen separately for two
velocities.

At each center \((t_j,y_j)\), freeze one such feasible row. Uniform
continuity over \(\overline B_U\) gives a neighborhood on which it has
error at most \(\varepsilon\) for every constraint. A smooth partition
of unity in \((t,y)\) gives \(\bar k(t,y,w)\), extended by \(\lambda\)
outside the invariant-coordinate compact. It obeys the same CCA8
inequalities on the desired physical sources and has exactly GRC1.
No derivative of the original row is used. The derivatives of the
partition may depend on the fixed classical profiles, but the source
slack and all budgets retain only the fixed \(\varepsilon\).

The selected row need not coincide with the original row. The original
source remains paid by CCA8 on the newly constructed law.

## 3. Exact actual trajectory covariance

For each tag \(i\), construct CCA's finite-cutoff process from the BASE
initial state \((x_i,0)\), using the row GRC1. Denote it by
\((X_i^0,V_i^0)\). Let \(U\) be independent and uniform on \(B_V\), and set
\[
       X_i^U(t)=X_i^0(t)+tU,\qquad
       V_i^U(t)=V_i^0(t)+U.                          \tag{GRC3}
\]
This is the actual process from \((x_i,U)\) under the SAME row, not an
endpoint perturbation. Indeed
\[
             X_i^U(t)-tV_i^U(t)=X_i^0(t)-tV_i^0(t).
\]
Every proposed mark consequently has the same acceptance probability
under the common driving clock. Transport also agrees exactly. Pass the
cutoff to zero using the base-process limit and the independent product
law of \(U\); GRC3 survives pathwise and the common generator remains
CCA9. This proves the claim without uniqueness of the martingale problem
or conditioning an actual future on a freely selected endpoint.

Fix \(\delta>0\), and put
\[
       \Omega_i=\{\sup_{t\le T}|V_i^0(t)|\le\delta\}.
\]
It depends ONLY on the base process, independently of \(U\). Since
\(V_i^0(0)=0\), CCA10 and Doob give
\[
 P(\Omega_i)\ge p:=1-4C_2T\rho^{2-\sigma}/\delta^2,
 \qquad C_2=\Lambda|\mathbb S^{d-1}|/(2-\sigma).      \tag{GRC4}
\]
On this event \(|X_i^0(t)-x_i|\le T\delta\).

## 4. A genuine common same-time density component

Choose \(0<T_0<T_1<T\), a nonempty bounded open set \(E\), and \(V,\delta\)
with
\[
       \max_i\sup_{x\in E}|x-x_i|+T\delta<T_0V.      \tag{GRC5}
\]
Choose the true stopping domain in CCA so that, on \(\Omega_i\), EVERY
boosted trajectory with \(U\in B_V\) stays inside it through \(T\).
For example a product cylinder with velocity radius larger than
\(V+\delta\) and position radius larger than
\(\max_i|x_i|+TV+T\delta\), with strict margins, suffices. Its full
source and receiver enlargements must be available as required in
Section 2. This is a common event for all initial boosts; an individual
survival flag depending on \(U\) cannot replace it for free.

Conditional on the base history, the density of \(X_i^U(t)\) is exactly
\[
       \frac1{|B_V|t^d}\,1_{\{x-X_i^0(t)\in tB_V\}}.
\]
By GRC5 this indicator is one on \(E\) whenever \(\Omega_i\) holds and
\(t\in[T_0,T_1]\). Thus, for every Borel \(A\subset E\), the true stopped
spatial law satisfies
\[
 P_i(X_t\in A,\ t<\tau)
       \ge\frac p{|B_V|T_1^d}|A|,
                 \qquad T_0\le t\le T_1,\quad i=0,1,       \tag{GRC6}
\]
provided \(p>0\). Equivalently both actual spatial occupation measures
dominate the SAME measure
\[
          \eta=\frac p{|B_V|T_1^d}
                         1_{[T_0,T_1]\times E}\,dt\,dx.   \tag{GRC7}
\]
This is genuine same-time domination, derived from the exact independent
random boost. Small-noise closeness alone was not converted into total
variation. The two base laws may differ and their rows may be arbitrarily
rough in the invariant coordinate; only the stated covariance and the
source-continuous actual-law construction are used.

All constants are independent of the source derivative or modulus of
\(\bar k\). One can fix \(V,\delta,E\) geometrically and then choose a
sufficiently small positive \(\rho\) so that \(p\ge1/2\). The resulting
CCA height constants, including \(e^{\beta T}\), are finite and must be
retained; \(\rho\) is not then sent to zero through the native limit.

## 5. Conditional finite-height closure and its exact limitation

Suppose the original initial receiving means on \(B_V\) are uniformly
bounded, both source caps are uniform, and the two original profiles
satisfy CCA18's complementary receiving lower bound. Fix a common
receiving ball \(B_r\) with \(|B_r|>2|B_\rho|\), and choose the finite
annular radius \(R\) larger than the source velocity radius plus \(r\).
All geometry, row selection error and core radius are fixed before a
native limit.

Inserting GRC7 into CCA19 yields
\[
 \frac{|B_r|-2|B_\rho|}{\alpha}
      \frac{p(T_1-T_0)|E|}{|B_V|T_1^d}
   \le C_{\rho,R,T,S,\varepsilon,H_0^0,H_1^0}<\infty.       \tag{GRC8}
\]
Consequently such a native \(\alpha\downarrow0\) family is impossible
UNDER the row-covariance and seed-frame hypotheses. This is a genuine
proper-class resolution of CCA's overlap premise for arbitrary profiles
sharing the displayed covariant original row.

For the unrestricted target, the common original row can change under
\((x,v)\mapsto(x+tu,v+u)\) at arbitrarily small marks. CCA's ordinary
partition of unity does not repair that defect. A change of law to a
frozen or covariant row would have to pay its full small-mark likelihood
cost, which need not be finite from the stable upper and lower bounds.
Thus GRC does not furnish the missing common occupation for general CCA,
and does not alter the unresolved status of the exact target.
