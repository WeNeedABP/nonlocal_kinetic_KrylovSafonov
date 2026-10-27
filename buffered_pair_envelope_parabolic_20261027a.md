# A floored pair envelope with an ordinary nonlocal parabolic inequality

**Date:** 2026-10-27.  
**Status:** auxiliary envelope lemma; the later VCB note supplies its viscosity passage. No kinetic critical-density conclusion.  
**Inputs:** \`full_dimensional_elliptic_levy_coupling_20261027a.md\` (ELC) and the profile estimates in \`actual_power_contact_velocity_flattening_20261027a.md\` (VFC2).  
**Motivation:** the short-time buffer proposed by the parent investigator after ZEP/QPS.

## BPE1. Scope and setup

Write \(0<\sigma<2\), \(p=1+\sigma\), and
\[
 \rho_0(Y,W)=(|Y|^2+|W|^{2p})^{1/(2p)},\qquad
 P_\alpha(Y,W)=\rho_0(Y,W)^\alpha,
 \quad 0<\alpha\le\alpha_0<\min(1,\sigma).
\]
This note first treats classical functions \(u_1,u_2\) on the entire
velocity fibers, continuous in all variables, with integrable stable
tails and with the stated equations at every receiving point being used:
\[
 \partial_tu_i+v\cdot D_xu_i=L_i u_i+h_i,\qquad |h_i|\le H.
 \tag{BPE1.1}
\]
The two kernels have the original even stable bounds and can be different
at every receiving point. A fixed time translation of one function is
allowed provided both translated equations hold. There is no assumed
symmetry in the receiving variables.

Let \(D\) be a compact spatial-pair set contained in the classical
spatial region. Let \(\psi\ge0\) be \(C^1\) near \(D\), with
\(\psi\ge1\) on \(\partial D\). Assume the sharp comparison
\[
 u_1(t,x,v)-u_2(t,y,u)\le P_\alpha(x-y,v-u)
 \quad ((x,y)\in D,\ v,u\in\mathbb R^d).              \tag{BPE1.2}
\]
For the same function at the same time, a global sharp kinetic
\(C^\alpha\) bound implies this comparison. For different time slices,
one must instead use the corresponding full time-lag cost; (BPE1.2)
is not automatically a consequence of the same-time formula.

Define, with \(V=(v,u)\),
\[
 F(t,V)=\max_{(x,y)\in D}
 \{u_1(t,x,v)-u_2(t,y,u)-P_\alpha(x-y,v-u)
                                      -\alpha B\psi(x,y)\},
\]
\[
 \bar F(t,V)=\max\{F(t,V),-\alpha B/2\},\qquad B>0.
 \tag{BPE1.3}
\]
Then \(-\alpha B/2\le\bar F\le0\). Whenever
\(\bar F>-\alpha B/2\), every winning spatial pair is interior to \(D\),
because a boundary pair gives a value at most \(-\alpha B\).

The pointwise source condition in (BPE1.1) is explicit. This lemma alone
does not repair exceptional representatives of an \(L^\infty\) source,
or transfer from classical functions to arbitrary viscosity limits.
Such transfers require the corresponding truncated-extremal or
approximation arguments; they must not be silently inserted.

The explicit approximation and tail argument is now supplied in
`pair_envelope_viscosity_characteristic_buffer_20261027a.md`, VCB1--3,
for bounded continuous viscosity inputs and then for the ZEP growth
class. The classical computation below remains the base argument.

## BPE2. The exact upper inequality

Consider a pair-velocity region where \(|v|+|u|\le R\) and every active
winning pair obeys
\[
                         \rho_0(x-y,v-u)\ge c_0>0.       \tag{BPE2.1}
\]
It suffices either to separate the spatial pairs from \(x=y\), or to
work where \(|v-u|\ge c_0\). On bounded spatial sets, VFC2 gives
\[
 |(v\cdot D_x+u\cdot D_y)P_\alpha|
       +\int_{\mathbb R^{2d}}
           |\delta_h^2P_\alpha|\,|h|^{-2d-\sigma}\,dh
       \le C\alpha.                                    \tag{BPE2.2}
\]
More precisely the first-order and integral profile bounds scale as
\(C\alpha\rho_0^{\alpha-\sigma}\). The integral in (BPE2.2) follows also
by pushing the isotropic \(2d\)-dimensional stable measure forward under
\((h_1,h_2)\mapsto h_1-h_2\); this is a constant multiple of the
\(d\)-dimensional isotropic stable measure. Since
\(\alpha<\sigma\), a lower bound for \(\rho_0\) suffices for a uniform
bound even when \(|x-y|\) is unbounded.

Let \(\mathcal M^+_*\) be the ordinary nonlocal extremal operator in
\(2d\) dimensions with the ellipticity constants \(\lambda_*,\Lambda_*\)
from ELC. Then, in the usual patched nonlocal viscosity sense,
\[
 \partial_t\bar F-\mathcal M^+_*\bar F
 \le C\alpha+\alpha BR\|D\psi\|_\infty+2H.               \tag{BPE2.3}
\]
Only the upper inequality is proved.

To check it, first take an upper test \(\phi(t,V)\) at a point above the
floor. Hold a winning pair \(x,y\) fixed and put
\[
 g(t,V)=u_1(t,x,v)-u_2(t,y,u)-P_\alpha(x-y,v-u)
                                          -\alpha B\psi(x,y).
\]
The test touches \(g\) from above. Spatial stationarity gives
\[
 D_xu_1=D_xP_\alpha+\alpha B D_x\psi,\qquad
 D_yu_2=-D_yP_\alpha-\alpha B D_y\psi.                   \tag{BPE2.4}
\]
At these two actual receiving points, construct the joint kernel \(J\)
by ELC. Its exact marginals give
\[
 \begin{split}
 \partial_tg-L_Jg
 ={}&L_JP_\alpha-(v\cdot D_x+u\cdot D_y)P_\alpha\\
    &-\alpha B(v\cdot D_x+u\cdot D_y)\psi+h_1-h_2.
 \end{split}                                         \tag{BPE2.5}
\]
Use the full centered-generator identity, not equality of finite radial
cutoffs.

For small joint increments insert \(\phi\); for larger increments retain
\(\bar F\). This patched function lies above \(g\), with equality at the
base point, so its joint generator is at least \(L_Jg\). At a terminal
time contact from the past, \(\partial_t\phi\le\partial_tg\), which is the
favorable direction; at a two-sided time contact they agree. Equation
(BPE2.3) follows from (BPE2.2) and \(L_J\le\mathcal M^+_*\).

At a floor contact, the constant \(-\alpha B/2\) is itself touched from
above. The past time derivative of the test is nonpositive and its
patched nonlocal increments from this global minimum are nonnegative.
Thus the left side of (BPE2.3) is at most zero there. This also directly
justifies taking the maximum with the floor.

All large jumps remain in the envelope or its floor; they are not
discarded or evaluated with a fictitious common original kernel.

## BPE3. Precisely available ordinary point estimate

The primary source is Héctor Chang Lara and Gonzalo Dávila,
*Regularity for solutions of non local parabolic equations*,
arXiv:1109.3247v2, Theorem 4.1 and the class definition (2.3):
<https://arxiv.org/pdf/1109.3247>.
Its point estimate applies to globally nonnegative viscosity
supersolutions of the lower extremal inequality in a unit parabolic
cylinder. It bounds the relative measure of an earlier superlevel set
by \(C[(\inf_{\rm later}G+\|\text{source}\|_\infty)/k]^\varepsilon\).
The kernel class is increment-even, with bounds
\((2-\sigma)\Lambda_{\rm src}^{-1}|h|^{-N-\sigma}\) and
\((2-\sigma)\Lambda_{\rm src}|h|^{-N-\sigma}\).
It requires no receiving-point symmetry.

Take \(N=2d\) and
\[
 \Lambda_{\rm src}\ge
 \max\{1,\Lambda_* /(2-\sigma),2(2-\sigma)/\lambda_*\}.
\]
The source introduction defines twice its symbol \(\delta\) as the
centered second difference. The extra factor two in the lower-bound
normalization above is deliberately harmless and also covers an
unhalved centered-difference convention. Then the ELC class is a
subclass of the chosen source class. For
\(G=-\bar F\ge0\), (BPE2.3) implies the required lower extremal
supersolution inequality. This is a one-sided application; no
unproved equation for the envelope has been asserted.
The source theorem is used as a proved external result, not re-proved
here. Its viscosity time and tail-continuity hypotheses hold under
BPE1's continuous classical setup and the bounded floor.

After ordinary parabolic scaling, write
\[
 H_\alpha=C\alpha+\alpha BR\|D\psi\|_\infty+2H.
\]
On a cylinder of velocity radius \(r\) and time length \(r^\sigma\),
\[
 \frac{|\{G>k\}\cap Q^-_{r/2}|}{|Q^-_{r/2}|}
 \le C\left(
       \frac{\inf_{Q^+_{r/2}}G+r^\sigma H_\alpha}{k}
       \right)^\varepsilon.                           \tag{BPE3.1}
\]
The earlier and later halves have the standard separated time
positions inherited from the unit theorem.

If an exact contact with \(\bar F=0\) lies in the later cylinder,
\(H=0\), and \(k=\theta\alpha B\), this becomes
\[
 \frac{|\{G>\theta\alpha B\}\cap Q^-_{r/2}|}{|Q^-_{r/2}|}
 \le C\left[
 \frac{r^\sigma}{\theta}
       \left(\frac CB+R\|D\psi\|_\infty\right)
 \right]^\varepsilon.                                 \tag{BPE3.2}
\]
Choosing \(B\) and then a sufficiently small fixed \(r\) therefore gives
many earlier velocity states with an interior spatial winner. This is
a genuine local consequence of the floor construction.

## BPE4. What the short-time gain does and does not buy

The source factor in (BPE3.2) is small at time \(T=r^\sigma\), while the
controlled velocity neighborhood has radius \(r=T^{1/\sigma}\).
That spatial radius is part of the conclusion. The estimate does not
reach a fixed order-one change of the relative velocity at arbitrarily
small time with the same constants.

For an isotropic stable process, a jump to a fixed annulus away from its
initial velocity has probability of order \(T\) as \(T\downarrow0\).
Thus any comparison that uses such a remote annulus at short time must
pay a deteriorating constant. In particular a hypothetical \(T\)-uniform
fixed-distance gain cannot be inferred from (BPE3.2) by just enlarging
its velocity ball. This diagnostic is already visible for the constant
coefficient process; it is not a rough-kernel pathology.

The local consequence still allows different velocity states to choose
different interior spatial pairs. It supplies neither a common winner
nor pointwise flatness on the original two fibers. Those are separate
remaining obligations.

## BPE5. No inner spatial boundary is needed away from \(v=u\)

If \(|v-u|\ge c_0\), the full-phase cost \(P_\alpha(x-y,v-u)\) is smooth
even when \(x=y\), and (BPE2.2) is uniform there. Hence an inner spatial
annulus is unnecessary in this velocity region.

This is distinct from AHC5 in
\`actual_holder_contact_20261026.md\`, which used the purely spatial
cost \(M|x-y|^\alpha\). Its diagonal collapse remains correct for that
cost. The present full-phase cost removes that specific singularity
while leaving the order-\(\alpha\) profile source.

For a global ancient classical profile satisfying the sharp comparison
for all \(x,y\), an outer boundary can also be replaced by confinement:
\[
 F_\epsilon(t,V)=\sup_{x,y\in\mathbb R^d}
 \{u(t,x,v)-u(t,y,u)-P_\alpha(x-y,v-u)
                              -\alpha\epsilon(|x|^2+|y|^2)\}.
 \tag{BPE5.1}
\]
The sharp comparison makes the expression coercive from above, so the
supremum is attained. Floor it at \(-\alpha B/2\). At every active winner,
\[
 \epsilon(|x|^2+|y|^2)\le B/2,
\]
and the extra transport source is bounded by
\[
 C\alpha R\sqrt{B\epsilon}.                            \tag{BPE5.2}
\]
For \(|v-u|\ge c_0\), the profile source remains \(C\alpha\), uniformly
in the potentially large winning spatial separation, by the scaling
\(\alpha\rho_0^{\alpha-\sigma}\). Consequently the confined envelope
satisfies
\[
 \partial_t\bar F_\epsilon-\mathcal M^+_*\bar F_\epsilon
 \le C\alpha+C\alpha R\sqrt{B\epsilon}
\]
for a zero-source profile. The localization source can be sent to zero.
The underlying profile source cannot.

This computation is first proved in the classical global setting.
VCB1--2 subsequently transfers it to the ZEP viscosity profiles by
clipping and the audited TVA/TRC approximation. In particular that
passage requires only local comparison slack for the approximants;
preservation of their global sharp seminorm is unnecessary.

## BPE6. Current remaining obligation

The floor resolves the artificial spatial boundary at the level of a
single upper-pair inequality; ELC supplies the appropriate ordinary
elliptic pair-velocity operator. The exact missing step is a transfer
that either controls the spatial winners, or turns their O(alpha)
near-extremality into a contradictory transport configuration without
losing the O(alpha) scale. Neither weak Harnack alone nor taking a
shorter horizon supplies that step.

**Verification record:** author derivation. The ELC input has an
independent focused audit. The BPE argument and its classical/viscosity
interface have not yet received an independent full audit.

