# A faithful selected ball source does not remove the short-slab pressure defect

Date: 3 November 2026. Author: `/root/intrinsic_pairing`.
Status: auxiliary extension of PCT; independent audit requested.
This note retains the actual GSL first-event chronology, a full stable
residual floor, true PRE/POST values, and all source/time/death faces.
It still lacks the fixed macroscopic sharp-family provenance. It is not a
counterexample to the target or to GSL/GSC's proved conclusions.

## SCP1. The exact small ball and actual first-source tilt

Use the constant stable row and fixed smooth plateau profile `phi` from
`pairing_cross_work_and_pressure_countertest.md`, PCT1--3. Fix

\[
 B_0=1/32,\qquad j_A(w)=j_0 1_{0<|w|<B_0},\qquad
 0<j_0\leq\frac{c}{2B_0^{1+\sigma}},\qquad
 \lambda_A=2B_0j_0.
 \tag{SCP1}
\]

This is BVT1's legal deterministic finite channel, below half the SAME
original stable row. All parameters are fixed as `h` tends to zero.
The residual `K-j_A` retains half the full stable lower floor.

Under each original law `P_i`, split this actual channel and let `tau`
be its first event after zero. Set `T_h=2h` and use exactly the GSL tilt

\[
 \frac{dQ_{i,h}}{dP_i}
 =\frac{e^{\tau/h}1_{0<\tau\leq2h}}{z_h},\qquad
 z_h=\int_0^{2h}e^{r/h}\lambda_Ae^{-\lambda_A r}dr.
 \tag{SCP2}
\]

The original deterministic initial states are `(h,-1)` for color zero
and `(-h,1)` for color one. They remain the true selected initial laws.
The two selected experiments are independent copies, and retain equal
mixture weights one half.

Conditional on its actual past before `tau`, the selected path has the
residual row `K-j_A`; at `tau` its mark is uniform on `(-B_0,B_0)`;
after `tau` the entire original row and original postfuture resume.
The distinguished time has density

\[
 f_h(t)=\frac{(h^{-1}-\lambda_A)e^{(h^{-1}-\lambda_A)t}}
                    {e^{(h^{-1}-\lambda_A)2h}-1},
 \qquad 0<t<2h,
\]

with its continuous exceptional-parameter interpretation. Its hazard is

\[
 q_h(t)=\frac{h^{-1}-\lambda_A}
                     {e^{(h^{-1}-\lambda_A)(2h-t)}-1}.
 \tag{SCP3}
\]

For small `h`, `q_h>=lambda_A` and `f_h<=C/h`. The hazard itself is not
bounded near the terminal time. There is exactly one distinguished event.

## SCP2. Original smooth profile and all true selected fidelity budgets

Keep the SAME original profile

\[
 U_h(t,v)=P_{2h-t}\phi(v),\qquad
 \partial_tU_h+L_KU_h=0,\qquad
 \|U_h-\phi\|_\infty\leq C_0h.
 \tag{SCP4}
\]

Under `Q`, it is not declared a martingale before the source. Its genuine
new-law drift is retained in SCP5 below.

Remove only the distinguished actual mark from the velocity increment:

\[
 R^i_t=V^i_t-V^i_0-1_{\tau_i\leq t}\Delta V^i_{\tau_i}.
\]

This residual process has an even predictable row bounded above by the
original stable row, before and after birth. The stable maximal estimate
obtained by large/small mark splitting therefore gives

\[
 Q_{i,h}\{\sup_{t\leq2h}|R^i_t|>1/32\}\leq C h.
 \tag{SCP5}
\]

No factor `1/z_h` is inserted into this estimate: it is proved directly
for the actual residual compensators of the selected chronological law.
On its complement, the forced mark has size at most `1/32`, so the WHOLE
velocity remains within `1/16` of its incoming value `+1` or `-1`.
Both pre- and postsource velocities therefore lie strictly inside the
corresponding fixed plateau of `phi`.

The exceptional event in (SCP5) has probability `O(h)` and `0<=U_h<=1`.
Consequently, for every actual bounded stopping time `theta<=2h`,

\[
 \mathbb E_{Q_{i,h}}|U_h(\theta,V_\theta)-i|
 +\mathbb E_{Q_{i,h}}|U_h(\theta,V_\theta)-i|^2\leq C h.
 \tag{SCP6}
\]

The same estimate holds at the predictable prevalue `tau-`, and at the
TRUE postvalue `tau`. In particular

\[
 \mathbb E_Q|\Delta U_h(\tau)|+
 \mathbb E_Q|\Delta U_h(\tau)|^2\leq C h.
 \tag{SCP7}
\]

On the good residual event the two values differ by at most `2C_0h`;
on the exceptional event boundedness pays the estimate. This is an actual
POSTvalue calculation, not a compensator substituted for a jump trace.

The original carré-du-champ rate is globally bounded, uniformly in `h`,
by the derivative bounds on `P_t phi`. Thus

\[
 \mathbb E_Q\int_0^{2h}\Gamma_K U_h(t,V_t)dt\leq C h.
 \tag{SCP8}
\]

Under the exact selected row

\[
 K^Q=K+(q_h/\lambda_A-1)1_{t<\tau}j_A,
\]

the additional nonnegative square energy is bounded by the expected
distinguished square increment in (SCP7), using its actual compensator.
Hence the FULL new-law square energy is `O(h)`. The drift of `U_h` is

\[
 b_t=(q_h/\lambda_A-1)1_{t<\tau}
                   \int j_A(w)\Delta_w U_h(t,V_{t-})dw.
\]

Because `q_h>=lambda_A`, the same compensation gives

\[
 \mathbb E_Q\int_0^{2h}|b_t|dt
 \leq\mathbb E_Q|\Delta U_h(\tau)|\leq Ch.
 \tag{SCP9}
\]

The drift cross term with `|U_h-i|<=1` is also `O(h)`. These verify
directly the profile/energy conclusions relevant to GSC and BVT, including
small PRE/POST errors, without asserting the macroscopic selection
premise that the present construction does not have.

## SCP3. Same genuine stops, same pressure lower bound

Use precisely PCT5's individual fidelity and global velocity stops, with
`K>C_0+1` and `R=2`. The good residual event for BOTH paths has probability
`1-O(h)`. There is no death on it, and the velocity difference lies inside
`[7/4,9/4]`. At all other alive times the two color supports still lie on
opposite sides of the intermediate threshold strip, by (SCP4) and the
definition of the fidelity death.

Use one common compact spatial observation, followed by time observation
on the central cutoff from PCT3. For the intermediate strip
`mathcal R=[-1/4,1/4]`, retain the complete actual threshold currents.
The selected extra phase source is exactly

\[
 Q_{{\rm extra},i}(dt,dz)
 =(q_h/\lambda_A-1)J_A^*\nu^0_{i,t}(dz)dt,
 \tag{SCP10}
\]

where `nu^0` is the actual unborn population and `J_A^*` includes its
departure term. Its local color-mass projection is ZERO. After adding the
true deaths, the interior cumulative mass source still satisfies `G<=0`.

Accordingly the EXACT second component is unchanged:

\[
 (DS h_{0,<r})_2
 =j_0+G\rho_0-(\rho_0j_1-j_0\rho_1)\leq
                    -(\rho_0j_1-j_0\rho_1).
 \tag{SCP11}
\]

The scalar clock may now have density `O(1/h)` and total variation
`O(1)` because of the forced source. It occurs in the FIRST chart
component and does not change (SCP11).

On the good paired event, the same increasing difference
`D_t=X^1_t-X^0_t` crosses the support of `g_e` completely inside the
central cutoff. Thus (PCT10)--(PCT12) apply verbatim to these ACTUAL
selected laws. In particular their DS-amplified horizontal original-U
receiver error has an order-one lower bound although ALL the errors
(SCP6)--(SCP9) tend to zero.

This persists if the actual extra ball source is absorbed by BSA's
positive original-threshold vertical connector: its horizontal component
is zero. BVT/BVW pay that connector's true original-U receiver trace by
`O(h)`, with its genuine source boundary. Adding a faithful positive
vertical connector of fixed mass `B_0^2/6` does not remove (SCP11).

## SCP4. Full face ledger and exactly what is not supplied

The initial face is the deterministic two-anchor selected law at zero.
The terminal face is the TRUE selected terminal law under (SCP2).
The extra phase source is (SCP10), with both its arrival and departure
parts, not merely its positive receiver. Death uses the true post-death
phase. The threshold gauge and every smooth-cutoff derivative face remain
those of the original RHF/MC current. The central cutoff has derivative
`O(1/h)` and its work is not declared small. The normal product identities
retain all these faces exactly as in XBW6.

SCP supplies one distinguished finite ball source with order-one selected
probability and small original true POSTvalue error. It uses the legal
SMALL-radius BVT source. It does not supply a source ball that has a
common receiving subball across BOTH separated incoming velocity
populations: here `B_0` is much smaller than their separation. SOT's
common-ball mechanism would use a larger radius and has its own costs.

More fundamentally, (SCP2) is selected from a vanishing original interval
with fresh deterministic initial phases. It is not a good slab extracted
from a fixed macroscopic sharp family with bounded normalized anchors
and small original endpoint error over that fixed horizon. The generic
GSL guarantee has denominator
`1-exp(-lambda_A (b-a)/2)`, which degenerates for this vanishing original
interval; our better small error is proved for this PARTICULAR law.
No transfer of these examples into the fixed macroscopic sharp family is
claimed. Unit-duration kinetic normalization again sends the incoming
velocities to infinity.

Therefore the theorem-level lesson is precise: even the full original
floor, the exact selected-first-source chronology, the small true
postsource error, the positive source connector, and fixed K,R do not
by themselves imply small DS-amplified horizontal receiver error uniformly
over short slabs. A proof for the actual research target must use an
additional macroscopic/sharp-family or sufficiently broad receiver
mechanism. The source-sensitive signed work may still cancel with the
retained faces; no such cancellation is excluded here.

## Sources inspected and verification level

BVT1--6 (`copy_ball_source_vertical_receiver_trace.md`, blob
`165ac2d32d5796e0dd9274425c32ac2bfe47112b`), GSL1--4
(`trace_first_source_good_slab_fidelity.md`, blob
`c31c759024c320ff67c7a42f009d2b4d97ddd1c7`), and GSC1--6
(`copy_good_slab_conservative_chart_and_energy.md`, blob
`0d9f76549b6674b673ce454831ec78ad04db80bd`) were read in full.
The present quantitative estimates and pressure lower bound are written
above. Independent audit and broader sharp-family transfer remain separate.
