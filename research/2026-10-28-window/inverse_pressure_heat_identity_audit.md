# Independent audit of the inverse-pressure heat identity

Date: 2026-10-28. Auditor: `/root/mixed_current`.
Source: `entropy_approximation_inverse_pressure_heat_identity.md`, frozen
blob `3e14dd9b913f47b41692483bf389f43f45d32104`.
Verdict: **NO_GAP_FOUND in the stated auxiliary identities and scope**.

I reconstructed the algebra directly from heat evolution of p,j,P.
With l=p_x/p, u=j/p and theta=P/p-u^2, quotient differentiation gives
u_epsilon=u_xx+2l u_x and
theta_epsilon=theta_xx+2l theta_x+2u_x^2. For H=p^3/theta,
subtracting H_xx from H_epsilon gives

    -6H l^2+4H l a-2H a^2-2H u_x^2/theta
    =-2H[(a-l)^2+2l^2+u_x^2/theta],

where a=theta_x/theta. This confirms IPH2, including the coefficient
of the mixing variance term. Spatial integration still requires the
explicitly stated finite-integral/cutoff hypothesis.

The IPR cubic flux is
-integral (p^2/theta^2)_x C3
=2 integral H(a-l) mu3/theta. Apply
2|XY| <= 2 delta X^2+(2 delta)^(-1)Y^2 with
X=sqrt(H)(a-l), Y=sqrt(H)mu3/theta. The first term is bounded
by delta times the full nonnegative heat dissipation. Conditional
Cauchy mu3^2<=theta mu4 gives exactly the remainder
(2 delta)^(-1) integral p^3 mu4/theta^2. Thus IPH3 has the correct
signs, powers, and constant.

IPH4 also states the correct boundary limitation: an inequality
Hbar_t+delta Hbar_epsilon<=0 propagates toward increasing epsilon;
backward characteristics from small epsilon can reach the unknown
epsilon=0 boundary. Neither this audit nor IPH supplies the weighted
fourth-moment bound or that boundary control. No general inverse-pressure
bound, rank-trace theorem, or resolution of the unrestricted target follows.
