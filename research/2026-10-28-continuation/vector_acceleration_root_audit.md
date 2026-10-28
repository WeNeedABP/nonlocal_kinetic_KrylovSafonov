# Root reconstruction of the controlled transverse-acceleration theorem

Date: 2026-10-28. Reviewer: /root.
Source: vector_acceleration_bounded_ratio_holder.md,
blob2caa6d3d930cd1a78c512a713cae54be1ff64745.
Verdict: NO_GAP_FOUND, importing the explicitly audited QPU/QLP/DMT
and original-classical sharp-failure foundations.

The order restriction in VAP1 is essential to the affine-cone estimate:
qperp_r=qperp r^(sigma-1), while
|a|<=r|a_r|+|q1||t0|+|v01|. For sigma>=1 and r<=1 this gives the
uniform enlarged cone 2B(1+|a_r|+|q1_r|). Constants do not multiply
indefinitely: use the total rescaling from the original cylinder.

In the bounded branch the triangular correction R_y=qperp/W removes
transverse deterministic drift. Its global extension in E1, together
with the global monotone h, is uniformly biLipschitz with bounded
Hessian. DMT therefore accounts for every jump compensation term.
The derivative of (1/W,(Eperp+R)/W) has the claimed determinant;
additional first-column terms do not change it.

In the large branch delta=qperp/L is bounded. At fixed clock y, the
entire rough coefficient is recovered through W and
Z=Eperp+qperp T+delta H. Differentiating before substitution verifies
that H_y=G1 cancels the residual deterministic drift exactly. The
arrival correction Xperp+qperp(t^2-T^2)/2 then has transport
(Eperp+delta H)/sqrt(B)+delta T G1, with the same nonzero triangular
determinant. This is an additive observable of the retained Markov
state, not a coefficient secretly depending on the arrival time.

Fixed E-confinement first bounds U1 and then Uperp. The identities
Vperp=Eperp+delta H-delta U1 and
Xperp=Uperp-delta T U1-delta U1^2/(2L) supply physical confinement.
Together with the QLP longitudinal formulas they pay the specific
killed-Q limit. The limiting spatial map is invertible; along constant
original V both E1 and Eperp are constant, so the common-support tube
construction has a strict fixed-energy margin. LSP supplies the final
contradiction only after these exact interfaces.

The all-order exact-ratio corollary |qperp|<=B|q1| follows separately
from a simultaneous bounded-condition shear of x and v. The transformed
equation region has structural interior margins depending on B, and
standard smaller-cylinder covering pays the original Euclidean norm.
Neither argument covers arbitrary transverse dominance or the broader
affine cone at subcritical order. Those limits must remain explicit.
