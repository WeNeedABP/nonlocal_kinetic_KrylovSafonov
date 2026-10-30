# Independent audit: temperature constants and the entropy edge

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_temperature_scaling_entropy_edge.md`, frozen Git blob
`f396dd43585336b7c1e21cf8e1ce37ebb1e83ae5`.
Status: **NO GAP FOUND in TEE1--5 and their stated scope.**

## TEEA1. Exact full-fraction integral

Put z=q ell_* and A=1+theta z. The unsaturated integrand is
z/(A-theta z u). Saturation starts at

    u_*=(1+theta z)/[(1+theta)z].

For z<=1 this is beyond the interval and direct integration gives
W_theta(z)=theta^(-1)log(1+theta z). For z>=1, the rational integral
up to u_* is theta^(-1)log(1+theta); the remaining integral of 1/u
is log[(1+theta)z/(1+theta z)]. Both branches agree at z=1.
The second branch is increasing in z and has the stated limit

    sup_z W_theta(z)=log(1+theta)/theta+log(1+1/theta).

The Young coefficient shown in the source is correct: applying
ab<=epsilon a^2+b^2/(4epsilon) with epsilon=theta q/4 and
b=(integral |K|^2/n)^(1/2)/(2u) gives 1/(4 theta q u^2).
Thus the total error coefficient has large-theta scale
(log(theta)+1)/theta^2. This statement concerns that error only.

## TEEA2. Scaling the entire future covariance

If S_*=theta G and y=q ell_G, the unsaturated ratio is

    theta^(-1) y u/[1+(1-u)y].

The stable change of variables gives the prefactor ell_G^alpha.
Bounding min(1,a)<=a leaves theta^(-2) times

    integral_0^1 integral_0^infinity
                   y^(-alpha)/[1+(1-u)y] dy du.

Rescale y by 1-u. The inner integral is
(1-u)^(alpha-1) pi/sin(pi alpha), and the outer integral contributes
1/alpha. This verifies every power and the constant in TEE3. The
integrals converge precisely for 0<alpha<1.

For theta>=1, restricting u to [1/4,1/2] and y to [1,2] keeps the
ratio below one, so the same integrand yields a strictly positive
structural lower bound times ell_G^alpha theta^(-2). This lower
claim is for the untruncated stable integral. A fixed upper cutoff
preserves the upper bound; it need not preserve that particular
restricted-domain lower argument. The source states only the former
for the cutoff case.

The hypothesis that the ENTIRE future covariance is theta-scaled is
necessary. A separately fixed terminal velocity variance changes both
the leverage and the physical production coefficient, as the source
explicitly warns.

## TEEA3. The constant-row entropy edge

For a common Gaussian current increment of variance a q u, integration
by parts in that increment gives D_f=-a q u grad_v f, regardless of
the incoming mixture. For two predictable incoming weights,

    K_D=-a q u n grad_v log(n/m).

Substitution into the exact ICE entropy identity gives

    H'(u)=((theta-a)q/2)F_v(u).

For theta>a, integration therefore yields

    (theta q/2)integral F_v
       =[theta/(theta-a)] [H(1)-H(0)].

The coefficient exceeds one and decreases to one from above. Large
temperature cannot make this terminal entropy contribution an
absorbable coefficient below one merely because the separate history
error shrinks. For theta<a the sign reverses and entropy decreases;
that is a different diffusion-versus-observation regime. No statement
in TEE excludes a new signed chronological argument with all its
actual boundaries retained.

The audit validates this precise diagnostic, not an impossibility
theorem for the broader research approach or a resolution of the
original target.
