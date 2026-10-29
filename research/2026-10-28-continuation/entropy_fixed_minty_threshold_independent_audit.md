# Independent audit of the fixed-Minty threshold correction

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `entropy_compatibility_fixed_minty_threshold_correction.md`,
Git blob `e73bb16e796c8d1dce9e49610c067f267a8c7433`.
Verdict: **NO GAP FOUND**, under the explicitly imported MAR decomposition.
This is an exact algebraic/distributional reduction, not a finite-boundary
or source-transfer theorem.

On R, put d=rho/(1+trace A), b=-dv and a=dv^2. The physical mass
and momentum currents lie in the null direction of A, so their
ordinary-area lifts are respectively (d,-b) and (-b,a). On E, DP=Id,
which gives the exact zero extensions

    L0=(d,-b)-1_E(1,0),
    L1=(-b,a)-1_E(0,1).

Since a=Psi_11, b=Psi_12 and d=Psi_22, commutation of distributional
derivatives gives div(d,-b)=0 and div(-b,a)=0. Thus the lifted
boundaries are -partial_1 1_E and -partial_2 1_E, with the signs stated
in EMT1. Both are locally Radon precisely when 1_E is locally BV,
equivalently when E has locally finite perimeter.

The forward current push is consistent: on R, DG acts as identity on
these null-direction vectors and det DG=(1+trace A)^-1, giving the
physical currents after the area formula. They vanish on E. A finite
lifted boundary may push to zero by cancellation in collapsed fibers;
the source does not infer that it must vanish before pushing.

For the upper hinge, on R,

    -b-cd=d(v-c),  a+cb=dv(v-c).

Hence its ordinary lift is exactly the positive-selector vector in
EMT2.1. For H_c=P1+cP2,

    grad H_c=(a+cb,b+cd),
    J grad H_c=(-b-cd,a+cb).

On E the gradient is (1,c), so the full canonical field is
1_{c<0}(-c,1). Subtracting that exceptional-set field yields L_c.
Its divergence correction is therefore

    +1_{c<0}(c partial_1 1_E-partial_2 1_E),

exactly as stated. At c=0 the exceptional field is zero; the chosen
upper-hinge orientation is the corresponding one of HHE's two hinge
currents.

For a compactly supported smooth threshold weight psi,

    eta(0)=integral_(c<0)(-c)psi(c)dc,
    eta'(0)=integral_(c<0)psi(c)dc.

Integrating the exceptional canonical field consequently gives
1_E(eta(0),eta'(0)), with no further sign or factor. The fields are
locally integrable, indeed bounded on the Minty side: on R the
linear growth of eta is bounded by a constant times
rho(1+v^2)/(1+trace A), and the E correction is constant. Thus Fubini
for this field identity and subsequent distributional differentiation
are legitimate, without assuming finite variation of the perimeter
distribution.

The affine extension is correct. For eta(v)=A+Bv, use A times the
full mass field (d,-b) plus B times the full momentum field (-b,a).
Subtracting their zero extensions leaves precisely 1_E(A,B), equal
to 1_E(eta(0),eta'(0)). Combining this with the hinge integral gives
the stated correction for an additional affine entropy term.

Positive finite physical hinge sources do not, by these identities
alone, bound either independent derivative of 1_E or the corrected
canonical boundary. The source explicitly retains that obligation
and does not replace it by a generic inverse-Piola or Fubini argument.
No actual-law graph exclusion or unrestricted regularity conclusion
is claimed.
