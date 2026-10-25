# Complementary collision costs and exact fan weights

Version CCF1, 2026-10-25. Author: `/root/signed_flux`.
**Author-checked auxiliary estimates and exact identities; no Holder proof.**
The complete auxiliary counterexample in `contact_fan_entropy_20261025.md`
shows that uniform-center Moreau fans can concentrate even for actual
smooth stationary target solutions. This note retains the information
that is specific to two opposite extrema, and records the exact weight
needed to convert fan costs into spatial measure.

## CCF1 — Opposite near-extrema force inverse-relative-speed cost

Let 0<=f<=1 on the entire velocity line. Fix 0<eta<1/4 and two distinct
velocities a,b with

    f(a)>=1-eta,       f(b)<=eta.

Write sigma=2s and

    N_plus(a)=integral_R (2f(a)-f(a+w)-f(a-w))_+
                                      |w|^(-1-sigma)dw,
    N_minus(b)=integral_R (f(b+w)+f(b-w)-2f(b))_+
                                      |w|^(-1-sigma)dw.

The integrals may be infinite. Then

    N_plus(a)+N_minus(b)
          >= (1-4eta)/3 * |a-b|^(-sigma).          (CCF1.1)

Proof: exchange a,b by reflection if necessary, so a<b, and put
ell=b-a. For y in [a+ell/3,a+2ell/3], take w_a=y-a and w_b=y-b.
The global bounds on f give

    (2f(a)-f(y)-f(2a-y))_+ >= (f(a)-f(y)-eta)_+,
    (f(y)+f(2b-y)-2f(b))_+ >= (f(y)-f(b)-eta)_+.

The sum of the two right sides is at least
f(a)-f(b)-2eta >=1-4eta. Both |w_a| and |w_b| are at most ell,
so both stable weights are at least ell^(-1-sigma). Integrate over
an interval of length ell/3. This proves the claim. The argument uses
neither pair symmetry nor an extension of the PDE outside its domain.
It uses only the given global-in-velocity bound on f.

For actual upper and lower contact fans meeting at a spacetime point,
with velocities a and b, their backward relative spatial speed is
|a-b|. Thus the sum of their full negative collision costs is bounded
below by a constant times the negative sigma power of that relative
speed. With increment-even elliptic K, each corresponding negative
part of the symmetrized collision integral is bounded below by
(lambda/2) times the displayed N. This is stronger than a fixed positive
complementary fiber deficit when the two contact velocities are close.
It is a pointwise fact, not an integrated crossing estimate.

## CCF2 — Exact original-contact Jacobian

Suppose temporarily that the actual upper Moreau envelope

    G(t,x,c)=max_v [f(t,x,v)-(v-c)^2/(2kappa)]

has a unique smooth interior contact V(t,x,c), with
1-kappa f_vv(t,x,V)>0. All f derivatives in this section are evaluated
at that contact. Stationarity gives c=V-kappa f_v and hence

    V_c=1/(1-kappa f_vv),
    V_x=kappa f_xv/(1-kappa f_vv).                  (CCF2.1)

Along the backward contact fan X_q=-V(t_*-q,X,c), put J=-X_c. Then

    J_q=V_c-V_x J
       =[1-kappa f_xv J]/[1-kappa f_vv],
    J(0,c)=0.                                     (CCF2.2)

In particular, replacing f_xv at an endpoint of a moving affine face
by the face slope derivative p_x is not valid without accounting for
endpoint motion. If f_v(a)=p, differentiation gives
f_xv(a)+f_vv(a)a_x=p_x. This is the correction already isolated in
`moving_face_budget_20261025.md`.

Let g(q,c)=G(t_*-q,X(q,c),c), S=G_t+VG_x, and let B be a constant
such that k=B-S>=0 on the considered contact strip. Then g_q=-S and

    k J = B J + (g J)_q - g J_q.                  (CCF2.3)

Equivalently, with u=1-g,

    k J = B J - (u J)_q + u J_q.                  (CCF2.4)

Consequently the desired spatial cost integral has the exact formula

    integral_0^T integral_I kJ dc dq
      = B integral_0^T integral_I J dc dq
        - [integral_I uJ dc]_0^T
        + integral_0^T integral_I u(V_c-V_xJ) dc dq.
                                                        (CCF2.5)

The map c -> X(q,c) is decreasing when J>0, so the left side is
precisely the spatial integral of k over the fan interval, with its
unique label substituted. This is the correct coarea weight. The
unweighted every-path calibration bounds integral k dq, not integral
kJ dq. Formula CCF2.5 displays the unpaid compression/expansion term
rather than suppressing it. Negative J_q is favorable in CCF2.4,
whereas positive J_q is multiplied by the small deficit u; however,
a bound on net interval growth does not control that term if u varies
with c,q and J has large total variation.

## CCF3 — Why the two new facts do not yet close the argument

For upper and lower families with respective spatial densities n_+
and n_-, their path budgets control integrals k_+ n_+ and k_- n_-.
They therefore control (k_++k_-) min(n_+,n_-), and CCF1 yields an
inverse-relative-speed cost on this overlap. There is no proved
positive lower bound on that overlap for the actual complementary
families. Even strictly ordered smooth fans can have densities that
concentrate on different thin sets; CFE supplies such concentration
for a single actual family. A theorem using both opposite values may
exclude that behavior, but its exclusion is an additional obligation.

An isolated transverse crossing has zero time measure and does not
by itself charge either calibrated path budget. CCF1 cannot be
integrated over crossings by substituting an unproved trace formula.
A successful route must either prove an oscillation-specific overlap
bound, use a justified weighted identity such as CCF2.5, or add a
branching/contact-selection argument which retains the original PDE.
None of these closures is claimed here.
