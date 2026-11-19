# Independent audit of GPM31: Gibbs and focused material identities

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/native_gibbs_and_focused_proximal_material_identities.md`,
GPM31 v2, blob **db1838f7ef3cd7e08d9779353866b942be60807e**.
The original v1, blob `16d3a0c0943aa88aa282e01401e296a15a0acc85`,
was also read completely. The v2 change makes the moving-focus
center-drift distinction explicit.
Verdict: **NO_GAP_FOUND at the exact identity and receiving-scope level**.

For the normalized diagonal Gaussian Gibbs reference,
integration by parts gives `q=E h_y`, `p=E h_v` and `U_t=E h_t`.
Keeping v inside the spatial integration gives
`E[v h_y]=Vq-Cov(y,v)/delta`. Direct covariance differentiation
also gives `U_xc=-2b Cov(y,v)/(delta tau)` and
`V_x=Cov(y,v)/(delta tau)`. These verify every sign in GPM1.

The Gibbs variational identity is exactly
`U=E h+tau KL(Gibbs||Gaussian)`. The Gaussian mean relative-entropy
bound yields the displayed sum of quadratic mean penalties.
Differentiating the log partition gives the stated Hessian upper
bound by the penalty matrix. None of these facts controls the
original nonconvex h at the receiver mean; the distinction from a
true minimizer is necessary and is retained.

For the compatible metric, write
`A=x-y-s(c-v)`, `s=t-T_*`. Its three transport derivatives give
`[-(c-v)+c-v]A/delta=0`. The normalizer is independent of s because
the shear has determinant one. Thus

    U_t+cU_x=E[h_t-v Q_y]=E[Th],

where the second equality is the same literal Gibbs integration
by parts in y. At a true stationary minimizer, `h_y=-Q_y` gives
the unaveraged counterpart. The free-coordinate representation and
the distinction `Y=R+sV` are exact.

At a terminal focus, conditioning a free Brownian center on its
initial and terminal velocities gives
`X_T=x_0+T(z+c)/2+sqrt(2)a integral beta`, so its z derivative
at fixed c is T/2. The stated true-Y response factor follows at
s=0. An integrated source estimate for each fixed focus does not
control the focus-dependent diagonal receiving trace; the source
correctly does not invoke Fubini for that conclusion.

The v2 clarification is also exact. If the focus moves with physical
time while the comparison drift stays c, the diagonal metric has

    U_t+cU_x=ETh+(c-V)U_x+Cov(y,v)/delta.

Changing the drift to V gives GPM1. A true minimizer removes the
covariance term but retains `(c-V)U_x` under drift c. No derivative
of the moving focus or implicit drift change is dropped.

Finally the velocity penalty curvature at a fixed source is
`2b+s^2/delta`, so the stated true-minimizer negative-curvature
comparison remains available. There is no corresponding pointwise
minimization argument for a Gibbs barycenter. The note proves no
rough contact passage, source estimate at that barycenter, or
resolution of the target.
