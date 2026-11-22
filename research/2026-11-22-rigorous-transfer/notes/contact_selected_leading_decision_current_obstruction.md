# The selected leading decision current does not vanish with the gray gauge

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **NDS35**.
Status: proved scoped consequence of audited JZF35 and NCA35.
Independent audit requested. This is not a native-history counterexample.

## 1. The proposed cancellation and its exact obstruction

NCA35, current
**616db0c2580d130098cb78f1ee33dc29e02be3eb**, retains

    D_R=sum_l g_l delta_w^2 phi_l
                  -(R-1)^(-1)sum_(l,s)|Delta_s phi_l|^2.

The second term tends to zero as R grows for a fixed bounded Gaussian
decision family. It is tempting to cancel the leading signed term
against a full constant stable floor or an actual Gaussian copy,
and conclude that only an O(1/R) defect remains.

That conclusion does not survive the negative-part restriction in
the constrained height repair. The following exact auxiliary
calibration proves this. It also identifies the separate material
subtraction that cannot be discarded.

Use the COMPLETE JZF35 source
challenge_joint_gray_zero_face_free_row_obstruction.md,
current **aa833b1396099952e5c8ad9373f68eaccf208bbf**.
It was read and independently audited at
contact_audit_joint_gray_zero_face_free_row.md,
**5d31c5c0733693ff78ba95a809db60776cc17268**.

Fix JZF's finite prior, its source colors, fixed Gaussian, source rows
k_l in [a,b], beta>0 and the zero-height reference backprojections
phi_l^0. These data are independent of R. At a source of color i put

    A_i^0(w)=delta_w^2[phi_i^0+ell phi_(1-i)^0].

The complete reference passive integral obeys

    int mu(dz)int k(z) A_i^0(w)nu(dw)/2=J_0<-j_*<0.          (D1)

All paired integrands are dominated by C min(|w|^2,1).

## 2. The actual root-family asymptotics

For every sufficiently large R, JZF supplies its self-consistent
implicit source heights and old Gaussian decision. Denote their
active-height paired increment by d_R and their literal NCA
decision quantity by D_R^dec, to distinguish it from the gauge
parameter.

JZF's full C_v^2 root expansion and the O(1/R) change in the old
Gaussian decision give, at every source,

    beta R d_R(w)=A_i^0(w)+O(R^(-1))min(|w|^2,1),            (D2)

    D_R^dec(w)=A_i^0(w)+O(R^(-1))min(|w|^2,1).               (D3)

For D3, the active feature is 1+O(1/R), the inactive feature is
ell, and phi_l^R-phi_l^0 is O(1/R) in bounded C_v^2 norm.
The squared-increment term has the same integrable majorant with
the explicit prefactor 1/(R-1). Thus it contributes O(1/R) to
the FULL stable integral.

These identities are initially exact asymptotics on the uncut
source fibres. Use JZF's legal common-plateau cutoff V_R after R,
with V_R tending to infinity and R V_R^(-sigma) tending to zero.
On every fixed compact mark annulus, the same formulas then hold
literally for the compactified smooth caps. All constraints and
the actual source jet are those of JZF, not newly chosen fields.

## 3. A nonvanishing selected negative part

From D1 and k<=b,

    int mu int (A_i^0)_- nu/2 >= j_*/b.                      (D4)

Choose one fixed compact symmetric mark annulus E_0 retaining at
least half this negative mass. On E_0 the actual sign of d_R
converges to the sign of A_i^0 wherever A_i^0 is nonzero.
At its zero set the error in D3 tends to zero. Bounded convergence
therefore yields

    lim_(R->infinity)
      int mu int_(E_0, d_R<0) (D_R^dec)_- nu/2
       =int mu int_E_0 (A_i^0)_- nu/2
       >= j_*/(2b)>0.                                      (D5)

This is an actual height-curvature-selected set, not an arbitrary
new weighting. The explicit squared-decision-increment penalty
vanishes, while the selected negative part of the LEADING decision
curvature remains of order one.

For comparison the constant-row signed leading integral is
nonnegative: it is the ordinary passive sqrt-entropy production
of the same two observed arrays under one constant even stable
row. D5 shows why that signed statement cannot be passed through
the source/mark-dependent negative part used by the constrained
repair. Its favorable contributions lie outside the selected
negative set.

## 4. What the exact aligned height credit does

NCA does not simply replace its entire defect by the quantity in
D5. It correctly retains the additional positive linear term
b_i d_R. In this calibration

    b_i d_R=-A_i^0+O(R^(-1))min(|w|^2,1).

It balances the leading decision term on the uncut raw zero fibre,
where A=delta_w^2 Psi is exactly zero. Thus D5 is NOT a claim that
NCA's complete positive-part error itself has a positive lower bound.

The complete physical current still contains the ORIGINAL material
subtraction. JZF gives

    int mu int [q A-k sum_i b_i delta_w^2 f_i]nu/2
       =J_0+o(1)<0

for EVERY allowed q after the legal cutoff. The fixed Gaussian has
zero covariance copy in this diagnostic. Consequently the leading
height/decision interaction cannot be declared paid merely because
the separate explicit square penalty is O(1/R).

Any proposed use of a passive-floor/copy identity must preserve
that source-dependent selection and the original material term.
The passive identities alone do not make the whole constrained
defect O(1/R).

## 5. Native-history scope

This is the same instantaneous auxiliary family as JZF. It has no
uniform preceding native low-height/source history. At a fixed R,
its original own source heights are a positive fraction of H/R;
making R large also changes the gauge and its height derivatives.
No uniform native entrance or fixed-horizon source budget is
created by the limit in D5.

The result only rules out the indicated algebraic cancellation
shortcut. It does not rule out a future-history estimate, a
separated-support native argument, or an unrestricted Holder proof.
In particular it does not contradict the positive sourcewise
localization bound NLR35.

This note was preserved through the GitHub blob API during the
observed execution-environment outage. No local save or branch
update is claimed.
