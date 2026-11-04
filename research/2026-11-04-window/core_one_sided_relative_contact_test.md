# One-sided relative-velocity contacts and their actual collision scale

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: ORC. Status: exact one-dimensional contact calculation;
the ordered meeting face remains unpaid.

Inputs: JCR, frozen 190197575e994ad06b7d97e9f23a8d0f7e003967;
IPC, challenge_inward_power_contact_scale_test.md.
This refines the one-sided penalty test by using the RELATIVE velocity
as its single argument. The actual collision price then decreases at
the same rate as the common-receiver coupling when the two velocities
are much more inward than their prescribed centers.

## ORC1. Penalty, source and contact assumptions

Work in one spatial/velocity dimension on the ordered region
\[
Y=x_0-x_1>0,\qquad R=Y.
\]
Let
\[
w=v_0-v_1,\quad \Delta=|w|,\quad
u=w/R^\theta,\quad
P_v=B(u+A)_+^2,
\tag{ORC1}
\]
with A,B>0 and theta>=0. The usual positive native pair of JCR gives
Z=w_0(z_0)+w_1(z_1)>0 and F=-log Z. Suppose F-P_v-P_x has a global
velocity contact at the current spatial pair and that its height
bound gives P_v<=D. Choose
\[
BA^2\ge4D.
\tag{ORC2}
\]
Then u<=-A/2, so w<0 and
\[
\Delta\ge(A/2)R^\theta.
\tag{ORC3}
\]
When u<=-A the penalty is exactly flat and imposes no upper bound
on the inward speed.

Use JCR's exact original-marginal even coupling: its finite common
receiver component and the independent even marginal residuals.
No control law is substituted for the original source rows.

## ORC2. A sharper collision allowance

There is a structural constant C such that at this contact
\[
T_{\rm pair}F
\ge\Delta^{-\sigma}
 \left[
  c\lambda\,\frac{S_R}{Z}
       -C\Lambda\{1+(A\sqrt B)^\sigma\}
 \right],
\tag{ORC4}
\]
where S_R is JCR's common-velocity receiver lower bound on the ball
of radius Delta/4 about (v_0+v_1)/2. A literal signed source debit
must be added if the positive native pair does not have the source
in JCR4's favorable direction.

Here is the direct proof of the negative allowance. For an independent
single-coordinate residual mark q, the relative velocity changes by
q or -q. If
\[
(A/2)R^\theta\le\Delta\le2A R^\theta,
\]
the global C^(1,1) upper curvature of r->B(r/R^theta+A)_+^2 is
2B R^(-2theta). The paired exponential contact bound therefore costs
at most C Lambda B^(sigma/2)R^(-sigma theta), which is at most
\[
C\Lambda(A\sqrt B)^\sigma\Delta^{-\sigma}.
\tag{ORC5}
\]
If instead Delta>=2A R^theta, the current penalty is zero and remains
zero at both receiving relative velocities whenever |q|<=Delta/2.
The corresponding paired log integrand is then nonnegative. On larger
marks its negative part is at most one. Their total rate costs only
C Lambda Delta^(-sigma).

For JCR's common receiver component, the relative increment in its
positive branch is exactly -w, independently of the receiver c;
the negative branch changes w to 2w. The entire component has mass
C lambda Delta^(-sigma). Positivity alone bounds its paired integrand
below by -1. On the selected receiver ball, the common positive branch
adds S_R/(2Z). Integrating this positive addition and combining the
two marginal residual bounds proves ORC4. The factor two is absorbed
in the structural constant c.

Thus the full collision price is controlled by Delta^(-sigma), even
when Delta/R^theta is arbitrarily large. The separate-quadratic
estimate B^(sigma/2)R^(-sigma theta) would miss this improvement in
that flat-penalty regime.

## ORC3. Favorable transport throughout the allowed velocity region

At fixed physical velocities, TR=w. Therefore
\[
T u=-\theta R^{\theta-1}u^2,\qquad
T P_v=-2\theta B R^{\theta-1}u^2(u+A)_+\le0.
\tag{ORC6}
\]
For an increasing spatial penalty P_x=C_xR^a,
\[
T P_x=C_xaR^{a-1}w=-C_xaR^{a-1}\Delta<0.
\tag{ORC7}
\]
No upper bound on the inward speed is required for these signs.

Ignoring the favorable S_R/Z term, an interior contact is excluded
whenever
\[
C_xaR^{a-1}\Delta^{1+\sigma}
>C\Lambda\{1+(A\sqrt B)^\sigma\}.
\tag{ORC8}
\]
Using ORC3, it is sufficient that
\[
c C_xa A^{1+\sigma}
 R^{a+\theta(1+\sigma)-1}
>C\Lambda\{1+(A\sqrt B)^\sigma\}.
\tag{ORC9}
\]
Thus theta<1/(1+sigma) and a<1-theta(1+sigma) give the favorable
ideal power without IPC's adverse more-inward-speed term.
If a separate high-score argument confines R to a fixed or
polylogarithmically growing interval, the large-A comparison in
ORC9 can be checked directly. It is not itself a global contact
placement theorem.

## ORC4. The common receiver also handles high inward speed near meeting

At a legitimate contact with
\[
F-P\ge\log(1/\alpha)-D_{\rm anchor},\qquad P=P_v+P_x,
\]
the exact bound is
\[
Z\le\alpha\exp(D_{\rm anchor}-P).
\tag{ORC10}
\]
For a fixed finite strip, JCR's sharp same-velocity estimate gives,
when alpha log(1/R)<=1+sigma,
\[
S_R\ge c_H\alpha\log(1/R).
\]
Consequently the positive bracket in ORC4 contains
\[
c_H e^{P-D_{\rm anchor}}\log(1/R)
-C\Lambda\{1+(A\sqrt B)^\sigma\}.
\tag{ORC11}
\]
For fixed parameters this is positive at sufficiently small positive
R. The Delta^(-sigma) factor is common to both terms. Thus the
absence of an upper inward speed no longer causes a receiving-cost
power mismatch. The exact actual penalty P can strengthen the gain;
replacing it prematurely by zero discards information.

## ORC5. Why this still does not close the ordered contact argument

The boundary R=0 is not an interior spatial point of the ordered
domain. At that face the inward relative velocity w<0 points OUT
of the domain. A maximum over R>=0 therefore does not supply the
transport inequality T_pair F<=T_pair P needed to combine ORC4
with ORC6--7. A positive receiving source at that boundary is not,
by itself, a contradiction.

This remains true when theta=0: the relative-velocity penalty is
then nonsingular, but extending the same inward orientation across
Y=0 makes it outward on the opposite side. A spatial penalty
increasing in |Y| has the wrong transport sign there. For theta>0,
a naive smoothing of the sign/orientation over a small Y layer can
reintroduce a derivative cost with a power of the layer width;
the logarithmic receiver gain cannot automatically pay that cost.

A possible more careful parametrization uses
s=Y/|v_0-v_1|^(1+sigma), for which, at fixed velocities,
\[
T s=\operatorname{sgn}(w)\Delta^{-\sigma}.
\]
A bounded transition in this dimensionless ratio has the same
transport scale as ORC4. Its VELOCITY receiving derivatives are
nonquadratic, however, and a complete contact penalty and its source
estimate have not been constructed here. This is a concrete next
test, not a proved replacement for the ordered boundary.

ORC removes one quantitative obstacle in the one-sided relative
penalty, while preserving the genuine meeting-face and future-source
obligations. It supplies neither a full Hölder proof nor a target
counterexample.
