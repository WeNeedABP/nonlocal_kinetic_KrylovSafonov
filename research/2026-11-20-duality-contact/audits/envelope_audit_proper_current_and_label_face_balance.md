# Independent audit of LPG35 and LFB35

20 November 2026. Reviewer: `/root/envelope`.

Exact candidates read completely:

- LPG35, `notes/original_local_proper_dual_gradient_current.md`,
  blob `395c7256e7ac147ca6aa41b6f9cec2ddc172232f`.
- LFB35, `notes/original_label_normal_face_boundary_balance.md`,
  blob `20d4bce2b0f93009e72f1b5f18f8af535523dfed`.

The exact NMC35 input
`a184897d6fc9dd7f61f0823978ad869e63374a71` was independently
audited in `envelope_audit_canonical_normal_positive_matrix_current.md`,
blob `91e23a70d9a316ee529bb3134219efb16e31b3e1`.
PND35 `ebbf244de082db52f75b9aa725eef4035eb4cd9f` supplies
the declared local primal bounds in its stated native scope.

**Verdict: NO_GAP_FOUND in either candidate's stated auxiliary scope.**
Neither candidate proves a diffusion floor, an original trace on a
singular matrix carrier, or target communication.

## 1. LPG properness and transported mollification

The primal upper bound on B_(R+2a) gives the dual lower bound
Phi(p)>=(R+2a)|p|-C by testing the supremum in the direction of p.
Uniform coercivity gives a bounded dual value near normal zero.

The transported convolution samples at
(t-s,exp(sB^T)p-exp(-(t-s)B^T)xi), as displayed. The smallest singular
value of exp(sB^T) tends uniformly to one as the mollifier shrinks.
Thus the lower slope survives with R+a. Convexity then yields

    (R+a)|p|-C<=Phi_delta(p)-Phi_delta(0)
                                  <=p dot grad Phi_delta(p).

If the physical gradient lies in B_R, its normal p is uniformly bounded.
The same convex support argument works for every unsmoothed subgradient.

This controls the ENTIRE relevant normal preimage, including temporary
gradients along regularized faces. It is stronger than selecting only
the a.e. original endpoint contacts.

## 2. Vanishing of the vector term is local and exact

The transported rho plateau can contain all those preimages for the whole
fixed time interval. At every point where a compact physical test has a
nonzero derivative, its mollified gradient value lies in B_R, so grad rho
is zero. The normal-boundary vector term therefore vanishes identically
for that test. This is not an estimate that a possibly large vector term
becomes small.

The quadratic NMC estimate still uses the complete compact normal support
and its real local source constant C. Its annular boundary terms pay the
matrix trace before the particular physical test is applied. The local
weak limit therefore gives G7 with a positive finite matrix and no vector
current on B_R.

The occupation is the unweighted gradient image. Legendre reciprocity
identifies it with the Monge--Ampere measure: outside the null set of
nondifferentiable dual normals, each subgradient-image normal has exactly
the one gradient preimage used by the pushforward. Local properness pays
finiteness on compact physical sets.

## 3. The cofactor qualification is necessary

In a smooth strictly convex patch, dp=det(D²Gamma)dz and
D²Phi=(D²Gamma)^(-1). The pushed-forward normal Hessian is therefore the
physical Hessian cofactor. Its rows are divergence free, hence its double
divergence is zero.

The same zero-test identity follows directly from
integral div_p[grad varphi(grad Phi_delta)]dp=0.
Properness makes that normal integrand compactly supported. Local Hessian
mass bounds from convexity provide finite subsequential cofactor-current
limits if needed. Consequently increasing the reserve C can add a positive
null-divergence background without creating physical spreading.

The candidate correctly keeps C and the matrix construction local to the
physical patch. It does not claim compatibility of all such local positive
matrices without an additional construction.

## 4. LFB's exact face interpolation

For Phi=max(Phi_0,eta+Phi_1), eta-only convolution gives

    u=theta_delta(eta-eta_*),
    z=(1-u)z_0+u z_1,
    R=(1-u)R_0+u R_1.

The full face Hessian has the rank-one component
theta_delta' (z_1-z_0,1) tensor (z_1-z_0,1).
Its label-label component is theta_delta'. Changing variables from eta
to u gives the exact matrix carrier L3. A non-strictly increasing
theta is harmless: its derivative pushforward has the same ordinary
change-of-variables identity.

The branch portions of the label vector current integrate chi' to
+chi(eta_*) at label zero and -chi(eta_*) at label one.
The transition itself has vanishing eta volume and bounded factors, so
it creates no extra vector mass. This proves L5.

For H(0)=H(1)=0, integrating the affine-in-u source against H'' gives
R_1 H'(1)-R_0 H'(0). The vector term is exactly its negative.
Thus the zero binary entropy does not force the positive label matrix to
vanish. The broad probability cutoff scales BOTH terms by 1/L, and its
unnormalized counterpart retains both. The diagnostic does not rely on a
one-sided inequality where an exact cancellation is available.

## 5. Endpoint jump representation and scope

Twice integrating the affine-weighted second derivative along the face
gives precisely

    R_0[phi(B)-phi(A)-grad phi(A) dot(B-A)]
     +R_1[phi(A)-phi(B)+grad phi(B) dot(B-A)].

The coefficients in L9 are in the correct order and both compensated
remainders are nonnegative for convex phi. This is an exact representation
for the stated simple face. It does not identify an ordinary kinetic law:
the endpoint difference can include a spatial jump, and general singular
continuous normal curvature is outside that calculation.

Finally, the physical properness argument in LPG cannot be used in the
label direction. The primal domain in that coordinate ends at zero and
one, so the required finite local upper bound beyond both endpoint values
fails. The eta_+ example exhibits the resulting unbounded normal preimage
directly. The two candidates are therefore consistent rather than
contradictory.
