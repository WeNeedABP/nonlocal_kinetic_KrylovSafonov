# Independent audit of PJL31: full-row compatible proximal lift

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_compatible_proximal_stable_center_lift.md`,
PJL31 version 2, exact blob
`f1617115dd5b8abf30d52d03d140a15eb4926d56`.

Verdict: **NO_GAP_FOUND at the smooth true-minimizer and existing-law scope.**
Neither existence for a general Borel selected row nor common-center
overlap is inferred by the source.

## 1. Exact material and mark identities

For `r=x-Y-s(c-V)`, the center derivatives of the penalty are
`Q_x=r/delta` and `Q_c=2b(c-V)-s r/delta`.
They are exactly the negatives of the corresponding receiving
derivatives. Stationarity therefore gives both gradient equalities
in PJL2, including its velocity cross term. The fixed-focus identity
`(partial_t+c.grad_x+v.grad_y)Q=0` then gives the stated material
derivative at the true winner.

Simultaneously shifting the center velocity and the candidate true
velocity by w leaves both `c-v` and the spatial shear unchanged.
Thus PJL3 is exact for every mark. The receiving global infimum is
bounded above by this literal candidate, so G_w>=0 and PJL5 has
the displayed negative gap sign.

Pairing w and -w with the ONE original row evaluated at the sending
winner gives PJL7. Only increment evenness is used to replace half
the two gap integrals by the single full integral. No receiving row
is substituted, and no exchange symmetry is assumed.

## 2. Integrability and the actual experiment

At zero, G_0=0 and its gradient is `h_v-U_c=0`; the stated smooth
classical-stage hypotheses therefore give G_w=O(|w| squared).
At large marks, nonnegativity of the receiving U gives its complete
upper bound by the original receiving h plus the fixed sender
penalty. The growth exponent strictly below sigma makes this tail
integrable. Both the source and envelope generators are consequently
defined as full paired integrals.

For any existing center law with the displayed predictable row,
Dynkin's formula applied at the honest source-validity exit gives
PJL9 with the literal nonnegative receiving U. The argument does
not replace that value by an artificial zero. The stated growth
and stable maximal-moment condition justify the stronger stopped
uniform-integrability passage when used; the localized budget is
also correctly retained as an alternative scope.

The source contains no penalty-curvature cost because it comes from
the exact full-row jump comparison rather than a separate Brownian
Hessian bound. Its constant still includes its actual entrance value,
as explicitly stated.

## 3. Geometry and limits of the conclusion

Each term of the nonnegative penalty is at most U, proving both
geometric bounds in PJL10. These bounds are under the NEW selected
kinetic center law. The row can differ between colors and can change
with the focus; no Gaussian bridge law, old CPB budget, or previous
completed-current floor is imported.

The positive minimization gap is not automatically the full original
receiving curvature. Likewise a global receiving infimum does not
make a multivalued sending contact smooth or select a law. Those
limitations and the missing diagonal receiving trace are explicit.
The result is a valid new source-preserving lift, conditional on
its stated actual-law and genuine-contact premises.

## 4. Version 2: margin row, original curvature and absolute transport

I checked the added Sections 5--6 against the unchanged base identity.
At a paired increment a, the enlarged-interval exact minimizing row
beats every original k in [lambda,Lambda] by `(lambda/2)|a|`.
The smooth replacement loses at most `(Lambda/2)epsilon r_0`.
The paired generator factor 1/2 therefore gives exactly the
lambda/4 gain and `(Lambda epsilon/4) int r_0 nu` loss in PJL12.

The exact receiver identity is
`delta_w^2 h=a_w+G_w+G_-w`. Taking absolute values gives PJL14,
without changing either row or either true receiver. Since k>=lambda,
the reserve `lambda A_U/4+int k G nu` dominates lambda A_h/4.
The proposed simultaneous retained portions also check: using
`A_h<=A_U+2 int G`, their sum is at most
`lambda A_U/4+(3lambda/4) int G`, below the available reserve.
They are correctly presented as portions of one budget.

The notation A_U is the full integral of the ABSOLUTE PAIRED second
difference. Thus `|L_qU U|<=q_+ A_U/2` is valid with precisely the
factor used in Section 6. The original source implies
`(Th)_+<=A+(Lambda/2)A_h`. Dynkin with the literal nonnegative exit
gives `-E int Th<=E U_0+(q_+/2)E int A_U`. The identity
`|Th|=2(Th)_+-Th` then proves PJL16 as written.

These additions are valid on the newly constructed q_U law, at its
true smooth minimizers, with its actual entrance and exit. No work
budget is transferred to a Brownian law or a completed image. The
source explicitly retains the genuine rough-envelope obstruction:
downward corners can make A_U infinite, and a lower-test viscosity
statement alone is not a Dynkin formula.

Verdict for version 2: **NO_GAP_FOUND at the same conditional scope.**
The complete version-1 audit, blob
`dec284166ea6e79027310ae37f2ec2b98a61da99`, is preserved at
`../versions/native_audit_compatible_proximal_stable_center_lift_v1.md`.
