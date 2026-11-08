# Upper endpoint Lipschitz control is enough for the paired-source repair

Date: 2026-11-08. Author: /root/paired_trace.
Status: **WRITTEN PROPER-CLASS ADDENDUM; independent audit requested.**
The exact target remains unresolved.

Frozen input: `paired_source_affine_velocity_tilt_endpoint_repair.md`, Git blob `86a08b187f0d921c0e2dbbc0f17531ef42c60470` (PAV). The original candidate remains unchanged. This note weakens its endpoint hypotheses without changing its source proof.

## 1. The stronger lower derivative was optional

For the full affine-tilt or fixed cutoff-tilt class of PAV, retain its full-tail source assumptions and its uniform strong convexity bound

    h_vv(t,x,v)+2b >= m>0

on all velocities needed for uniqueness of the global proximal minimizer. Retain the fixed winner localization into the affine part of the cutoff, when a cutoff is used. Do NOT assume a uniform upper bound on the velocity Hessian.

Suppose the source argument supplies only the upper slope bound

    a_x<=K_+.

The two-sided estimate PAV7 supplies this with K_+=2F_*/r^2. Negative values of a_x need no additional lower bound for the conclusion below.

The actual smooth minimizer still satisfies

    0<g_c=2b/(Phi_vv+2b)<=2b/m=:Rho,
    g_x=a_x/(Phi_vv+2b)<=max(K_+,0)/m=:L_+.             (UL1)

Here the second inequality for a_x<0 is automatic. The individual g_x may be very negative, and g_c may become arbitrarily small along a sequence.

For the same initial position at every offset, the parameter derivative satisfies

    q'=g_x q+g_c,       q(0)=0.

Variation of constants implies q>=0. Consequently

    q'<=L_+ q+Rho,
    0<=q(t,z)<=Rho int_0^t exp(L_+(t-s))ds.             (UL2)

The zero value of L_+ is interpreted by continuity. Thus, for t<=T,

    0<=X^z(t)-X^w(t)<=U_T(z-w),  w<z,
    U_T=Rho T exp(L_+ T).                              (UL3)

These inequalities hold for every continuous center history while the same common-family localization remains valid. They pass directly to every retained endpoint map; no convergence of its classical derivatives is presumed.

The retained map can have flat pieces, but it is continuous and Lipschitz. Its distributional derivative is absolutely continuous, so its singular image defect in SDO is zero. A positive lower derivative bound is not required.

## 2. Quantitative common occupation still follows

Let f be nondecreasing and U-Lipschitz on the sampled offset interval I. Suppose its range contains a spatial interval J, and the sampled offset density p satisfies p>=p_*>0. For any Borel A subset J, put E=f^(-1)(A). Since f(E)=A and a U-Lipschitz real map satisfies |f(E)|<=U|E|,

    int_I 1_A(f(z))p(z)dz >= p_*|E| >= (p_*/U)|A|.     (UL4)

Flat pieces create additional atoms in the pushforward; they do not weaken this lower bound on the covered interval. The assertion uses the actual range, not merely a dense subset of it. Continuity makes a bracketed interval part of the actual range.

For two actual residual families with a common range event E_0 of probability p_0, the same argument yields

    nu_i >= (p_0 p_*/U_T) dt dx

on the common time-space rectangle, just as in PAV18. The same sampled-law, common-localization and true-exit restrictions remain in force. No source budget is transferred to an independently constructed map.

This weakens the sufficient proper-class endpoint assumptions to a LOWER bound on proximal curvature. In the convex full-affine class, that lower bound is simply 2b. It does not require a uniform upper bound on Phi_vv, positive lower center response, or endpoint inverse-Lipschitz control.

## 3. Why it still does not cover arbitrary native proximal graphs

For a general native profile, adding b(v-c)^2 does not yield a uniformly strongly convex objective. Its true global minimizer can switch between separated branches. The corresponding g may have center jumps, and the ordinary differential equation for q used above is then unavailable without a separate measure-valued argument. Strong convexity cannot be imposed by merely selecting a branch or by smoothing the minimizer, because that would change the actual law and may lose the original source ledger.

Even within the affine-tilt shape, removing strong convexity is a separate problem. In that case the global proximal graph has the exact shifted-center form

    G_h(t,x,c)=G_Phi(t,c+a(t,x)/(2b)).                  (UL5)

At a smooth two-branch tie, the tie surface is therefore

    c=s_0(t)-a(t,x)/(2b),
    -s_x=a_x/(2b).                                    (UL6)

PAV pays this spatial slope. The smooth-chart weighted local-time identity OC16 would then be bounded by the existing unweighted local-time budget on such a chart. This is a useful exact observation, but a finite collection of smooth charts is not yet the full native nonsmooth limit. No global endpoint-Lipschitz conclusion is asserted from UL5--UL6 alone.

The remaining analytic test is whether a version of the actual discrete Bregman/reselection ledger controls the accumulated expansion for the shifted monotone graph UL5, with the slope bound PAV7 and without replacing genuine winners by convexified velocities. If that extension is attempted, it must retain center shocks, their local-time weight, source localization and the original mesh-before-native order.
