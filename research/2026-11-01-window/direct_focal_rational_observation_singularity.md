# A fixed kinetic-shear rational observation can retain singular occupation

Date: 2026-11-02 (written during the fixed 2026-11-01 research window).
Author: `/root/direct_route`. Status: exact transformation of the inherited,
audited AVS construction; independent audit requested. This does not refute
spatial absolute continuity or the authoritative Holder estimate.

## FRO1. The actual singular input, with its precise source

Use AVS1 in
`../2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md`,
blob `5f78f1e140f75db3cb166590e10f0c04935012a6`, retrieved at repository commit
`1fdcb0814fed5887c27e7a7e84e37d566928c9f9`.
For every 0<sigma<2 and strict lambda<Lambda it supplies an actual real
cadlag process W with jump density

    kappa(W_(r-),z) |z|^(-1-sigma) dz dr,

zero symmetric-truncation drift, and lambda<=kappa<=Lambda, with kappa
even in z. Its initial law has a smooth compact density g. Its ENTIRE
interior occupation dr Law(W_r) is carried by a Borel null set in (r,y).
This singularity is the separately audited HPS/SSP input; no new proof
of that substantive input is claimed here.

## FRO2. Convert that velocity law to a fixed focal-coordinate law

Fix 0<T<tau and put

    a(s)=tau-s,     A(s)=integral_0^s a(u)^sigma du,
    Y_s=W_(A(s)).

Independently of the entire Y process choose V_0 with a smooth compact
probability density h. On [0,T] define the deterministic semimartingale
integral and the position by

    V_s=V_0+integral_0^s a(u)^(-1) dY_u,
    X_s=Y_s-a(s)V_s.                                  (FRO1)

The multiplier and its derivative are bounded on this interval, so the
integral is well-defined at all stable orders. The pathwise product
formula gives dX_s=V_s ds, with no position jump. Changing variables
z=a(s)w in the jump compensator gives the EXACT physical velocity row

    k_s(x,v,w)=kappa(x+a(s)v, a(s)w),
    nu_s(dw)=k_s(X_s,V_(s-),w)|w|^(-1-sigma)dw ds.      (FRO2)

The time-change factor a(s)^sigma cancels the Jacobian and the stable
power exactly. Thus the original constants lambda,Lambda are retained.
Evenness removes the drift correction between symmetric truncation
conventions. No continuous martingale is introduced. The initial joint
phase law is smooth: X_0=Y_0-tau V_0 is a nonsingular linear image of
the independent smooth pair (Y_0,V_0).

Since A is a C1 increasing bijection with derivative bounded above and
below, the null occupation carrier of W pulls back to a null Borel
carrier N for ds Law(Y_s) on every positive interior interval.

## FRO3. The transport-compatible rational noise preserves the carrier

Let U be independent with the fixed rational density

    p_R(u)=2 c_1 R^3/(R^2+u^2)^2,

where R>0 is fixed and c_1 is the Cauchy normalization. Define the
observation with one fixed terminal shear

    Xbar_s=X_s-a(s)U=X_s+(s-tau)U,
    Vbar_s=V_s+U.                                     (FRO3)

Then Xbar'=Vbar and

    Xbar_s+a(s)Vbar_s=Y_s.                            (FRO4)

In particular this observation creates no transport commutator. It is
itself an actual kinetic law with the SAME physical coefficient FRO2,
because its focal coordinate is unchanged, and its velocity jumps are
the original jumps. Enlarging the initial filtration by U is harmless.

Nevertheless its full occupation is carried by

    {(s,x,v): (s,x+a(s)v) belongs to N}.               (FRO5)

For each fixed s the displayed linear map has rank one; Fubini in
(y,v) shows that FRO5 has zero ds dx dv measure. Consequently fixed
R>0 does NOT give an absolutely continuous, much less L^gamma, full
phase occupation for this transport-compatible observation. The
failure holds throughout a positive time interval separated from tau,
not merely at the particular terminal time tau.

## FRO4. This does not obstruct the physical-current observation

Write I_s=integral_0^s a(u)^(-1)dY_u and F_s=Y_s-a(s)I_s. Then

    X_s=F_s-a(s)V_0,       V_s=V_0+I_s.

Conditional on the Y path, X_s has density

    a(s)^(-1) h((F_s-x)/a(s)).

Thus the actual spatial density is smooth and uniformly bounded on
[0,T], with all spatial derivatives bounded there. This already
distinguishes the claim from a spatial-occupation counterexample.

The CURRENT, purely vertical rational observation (X_s,V_s+U) has,
conditional on the same Y path, full phase density

    a(s)^(-1) h((F_s-x)/a(s))
      p_R(v-I_s-(F_s-x)/a(s)).                        (FRO6)

Its L^gamma(dx dv) norm to the power gamma is exactly

    a(s)^(1-gamma) ||h||_gamma^gamma ||p_R||_gamma^gamma.

Jensen therefore gives the same uniform bound for the averaged density,
for every finite gamma>=1. Thus changing from the CURRENT rational
observation to a fixed terminal shear can destroy the very absolute
regularity one wants to use. One cannot silently use the latter to
eliminate the former's transport commutator.

The coefficient FRO2 belongs to the already resolved scalar focal class
in `../2026-10-28-continuation/focal_kernel_exact_holder.md`, source blob
`b76783d4bd6fa256cbd3e6757b4735d948f180ff`. Accordingly this singular
observation is entirely consistent with the authoritative Holder target.
The remaining route must exploit the CURRENT observation's physical
transport algebra, or pay an additional shear-change edge explicitly.
