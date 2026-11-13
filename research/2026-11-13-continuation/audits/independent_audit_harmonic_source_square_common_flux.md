# Independent audit of the finite-age source-square and common-velocity flux reduction

Date: 2026-11-13 UTC. Auditor: /root/current_bound.

Exact audited source:
notes/harmonic_source_square_and_common_velocity_flux.md,
HSF v1, Git blob b8ba41dbaba041e45205784d955c6bd6b9aab4ea,
under research/2026-11-13-continuation/.

Verdict: **NO_GAP_FOUND in the stated auxiliary/conditional scope.**
The exact finite-h identity, the negative sign of the physical remainder,
the signed potential payment, and the common/color flux split are correct.
The common-velocity/fresh-receiver term remains an open native obligation.

## 1. Product evolution and all signs

The ordinary tagged spatial continuity equation follows from the actual
phase generator because every velocity jump leaves x fixed. Finite natural
first moment makes its vector flux j_i meaningful. The fresh receiver Y
is independent of the ordinary phase sample before observing O; it is not
the parent's velocity.

Differentiating K_tau=eta_tau*k_tau gives
partial_tau K_tau=-div H_tau+L_cp K_tau. Reversing physical age c=L-tau
then gives R_i'=div(j_i*K_tau-m_i*H_tau)+L_cp R_i, exactly HSF4.

For phi_0=v^2 and phi_1=(1-v)^2 the divergence pairing is
2 int grad v dot(F_1-vF), with F_i=j_i*K-m_i*H. This equals the covariance
in HSF5. Thus the parent velocity has positive sign, while the fresh
receiver appears with negative sign inside that covariance. The copy
Brier term is positive. Its full tempered tail is handled by HVR17--18,
and its bound C B_prod does not absorb the separate dilation of tau Y.

At a fixed positive floor, the product relative score and first moments
make all flux pairings integrable. Spatial cutoffs can be removed.
No derivative of a spatial mass density is needed.

## 2. The exact paid color defect

Disintegrating with respect to m gives j=bm and
j_1=bp m+r. Substitution into F_1-vF yields HSF9 plus exactly HSF10;
no derivative of p or b is taken.

The variation norm estimate follows directly from Holder:
for q=p_*/(p_*-1),
E|I-p(X)|^q<=E|I-p(X)|=2B_X. Hence

  ||r|| <= (2B_X)^(1-1/p_*) (E|V_parent|^{p_*})^(1/p_*).

The original spatial decoder provides the time-integrated B_X bound,
and the natural moment exponent 1<p_*<d+sigma is available since
d+sigma>1. Holder in physical time proves the alpha^{theta_*} budget.
The observation score costs precisely 1/tau. Changing L to c=L-tau
and applying Tonelli on one common strip yields HSF13.

The revised amplification cap delta_*=min(1/8,theta_*/2) is necessary
to cover low-order one-dimensional parameters. It preserves all HPA
bounds and makes alpha^{theta_*} Z G tend to zero. Its deterministic
first-crossing cutoff still tends to infinity. No copied-risk estimate
has been substituted for the ordinary spatial risk used in this step.

## 3. Product commutator and collision square

For Phi=E_copy(U-g)^2, the exact jump product rule gives
L_Q Phi=2E_copy(U-g)(L_Q U-L_Q^z g)+Gamma_Q(U-g along the paired mark).
The natural canonical drift contributes to the linear factor and creates
no extra carré-du-champ term. All physical large receivers remain.

The transport part of (A*Pi-Pi A*)mu is
E_{m eta}(V-b(X)) dot grad_x Phi. Differentiating Phi in x produces
the displayed pair grad_x U-grad g. This proves HSF15 with the positive
collision square. Subtracting the retained physical square cancels it,
rather than producing a second dissipation.

Using GU=0 changes
(V-b) dot grad_x U+L_Q U to -(partial_c+b dot grad_x)U.
This verifies HSF16 and the cancellation with the physical mean term
at the instantaneous product test. HSF explicitly avoids assigning
this product identity to a finite-h recent law through an unproved
uniform Taylor expansion.

## 4. The physical remainder admits the stated absolute bound

The absolute version of HVR's remainder estimate is valid. For small
marks write mean(u)=T_sm(u)+Gamma_sm u. The test-current difference
|T_sm(u)-T_sm(v)| is bounded by Ce/tau. The product test satisfies
|T_sm(v)|<=|mean(v)|+Gamma_sm v, and both terms are bounded by its
risk and explicit label/refit errors. Finally
Gamma_sm u<=2Gamma_sm v+2Gamma_sm(u-v), with the last energy <=Ce/tau
by HVR15. Thus the small mean is bounded in absolute value as in HSF18.

The large physical mean is bounded absolutely by the complete finite
rate and E|U-u|<=2B^U. No receiving-density comparison is required.
The nonnegative copy square has HVR's same risk/error upper bound.
This proves HSF18 without claiming that the energy difference itself
is O(e/tau), or that the full physical tail currents are Lipschitz
under arbitrary posterior changes.

## 5. Finite-h identity and the signed derivative payment

Starting from the exact variance equation
V_h'=R_h-D_h+S_h and the exact product equation
B_prod'=M+F+D_cp^R, subtraction gives

  S_h-D_h=M+F+D_cp^R-R_h+E_h'.

The minus sign before R_h is correct. This is an identity of the actual
finite-h scalar potentials, with no replacement of their phase priors.

The value bound |E_h|<=2 epsilon_h+Ch/tau follows from true-variance/bit
comparison and Brier Lipschitz continuity in the observed colored
variation. The same argument bounds the horizon integral at every
positive tau by C D_alpha+Ch/tau: its shifted physical-age interval is
a subset of the common native strip. At the coarse endpoint c=0 the
source comparison vanishes exactly, leaving only the initial harmonic
label error.

Integration by parts against the fixed deterministic GAC weight has
three terms: the coarse endpoint, the fine endpoint multiplied by
G(Z_alpha), and the integral of -G'=Gamma G against E_h. Since
int Gamma G is at most a structural constant times G(Z_alpha) and
h/tau<=h/tau_min, all three are bounded by

  C G(Z_alpha)(D_alpha+h/tau_min).

This proves HSF20 as a SIGNED derivative estimate. It is not a total
variation bound for dE_h. The source correctly warns that multiplying
by an additional arbitrary rough A clock creates a new A|E_h| pairing
which is not covered. A fixed structural C clock is harmless; a new
current estimate may instead be applied directly to B_prod.

All explicit HSF errors vanish on the adjusted HPA polynomial cap.
The identity does not bound the surviving M term by itself.

## 6. Sources inspected and scope

I read the exact HSF source in full, HVR
39f5d7e13dbbb32466bbae912a7c1c5a05834c14, and the cited BSC/RPI/GAC
use points. HPA
51a5fcb9f517c62ea3155d1cd1c2315f6646427c was separately audited in
d7acd1328e5bb31a967205067c6a6ea31daf102e. The actual NLA v2 adjoint and
linear counted native input remain separate prerequisites, audited by
root at 6b7015a0133bbf424508c04e403df55020babf74.

The exact unresolved expression is

  2 int R Cov(I,b(s,X)-Y_fresh | s,O) dot grad v.

The paid conditional color-velocity remainder and the risk-sized
tempered-copy term do not control it. Neither the finite-h potential
identity nor the collision-square cancellation supplies a new sign.
This review is a scoped written audit, not machine-checked verification.
