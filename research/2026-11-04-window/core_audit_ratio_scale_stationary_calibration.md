# Independent audit of the optimized ratio-scale calibration

Date: 2026-11-04. Auditor: /root/core_response.
Source: challenge_ratio_scale_stationary_calibration.md, frozen Git
blob 91b472f90c28f1a4492b0493f70d6ee0703f601e.
Result: **NO_GAP_FOUND in the stated penalty-calibration scope.**
This is not an audit of a native counterexample or a completed proof.

## Exact derivatives

I recomputed the derivatives while keeping the variables prescribed
in RSC fixed. With \(y=1+w/A\), \(d=1-y\), \(L=\log A\), and
\(C_A=L^r\),
\[
 A\partial_A(KLy^2)=Ky^2+2KLy d.
\]
The ratio denominator \(1+w^2\) is independent of \(A\), so the only
parameter derivative of its coefficient is
\((rC_A/L)\arctan s\). This gives RSC5 with the displayed sign of
\(q+\sigma h\).

For the velocity derivative, \(Y\) is fixed, hence
\[
 \partial_w s=-\frac{pws}{1+w^2}.
\]
At \(w<0,s<0\) this is negative. Thus the ratio gradient has the
opposite sign to the positive hinge gradient. Substituting \(Y=tw\)
before differentiating would change this derivative and would
incorrectly remove the obstruction.

## Exact nearby stationary family

Set \(h=\sqrt{C_A}H\) and \(y=\sqrt{C_A}J/L\). On every compact
subset of positive \(H,J\), the two rescaled equations converge in
the first derivatives as well as in value to
\[
 2KJ-p/H=0,\qquad \sigma H-2KJ=0.
\]
The Jacobian determinant is nonzero; equivalently the reduced scalar
derivative is \(\sigma+p/H^2>0\). The omitted terms tend to zero:
\(q/\sqrt{C_A}\to0\), \(\sqrt{C_A}/L\to0\), and
\(C_A/L\to0\), using \(0<r<1\). A local implicit-function argument
therefore gives actual roots for all sufficiently large \(A\), not
only formal leading-order solutions.

At these roots,
\[
 h/\sqrt{C_A}\to\sqrt{p/\sigma},\qquad
 Ly/\sqrt{C_A}\to\sqrt{p\sigma}/(2K),
\]
and \(KLy^2=O(C_A/L)\to0\). Thus a fixed upper bound on the hinge
height does not exclude the family.

## Physical transport and the retained cosh

Physical transport holds \(w,A\) fixed. Hence it differentiates the
explicit time penalty to \(A^{-\sigma}\) and the ratio to
\[
 \frac{C_Aw}{(1+w^2)^{p/2}(1+s^2)}.
\]
Multiplying by \(A^\sigma\) and using the stationary asymptotics
gives \(1-\sigma/p=1/p>0\). This is the adverse sign for a
maximum-contact contradiction.

At common mean zero, the two physical velocity gradients are
opposite copies of the single \(w\) derivative. Both vanish exactly.
The retained-cosh term from RCGC therefore has no positive gradient
contribution at this configuration. Bounding the hinge gradient alone
would not be a bound on the total contact gradient.

For a frozen spread \(S>0\), the same calculation replaces the
leading stationary equation by
\[
 \sigma=\frac{pC_AS}{S^2+h^2},
\]
and consequently gives
\[
 -\frac{C_A/S}{1+h^2/S^2}=-\frac{\sigma}{p}
\]
for the leading ratio transport. The same positive \(1/p\) remainder
follows. This proves the fixed-\(S\) statement in RSC5. If a spread
varies between constructions, its asymptotic conditions must still
make the rescaled stationary equations nondegenerate; if it varies
with the optimized \(A\) inside one construction, its parameter
derivative must be included, as RSC explicitly requires.

## Scope and implication

The calculation can be placed on the cheap normalized characteristic
\(x_i=tv_i\), where ATP's favorable phase transport term vanishes
(\(y_i=0\)). Thus that term does not automatically repair this
particular penalty cancellation. RSC still does not supply native
source fields, sharp anchors, or all spatial contact equations.

The supported conclusion is that total-gradient coercivity plus
\(A\)-stationarity alone does not justify the previously proposed
bound \(t/A^\sigma=O(1)\), nor the corresponding favorable transport
sign. It also blocks the tentative small-\(\sigma\) parameter balance
based on that unproved bound. A proof using this score would need a
new native or spatial-contact exclusion of these configurations.
