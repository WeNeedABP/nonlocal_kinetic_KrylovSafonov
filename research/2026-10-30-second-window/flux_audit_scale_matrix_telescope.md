# Independent reconstruction of the scale-matrix telescope diagnostic

Date: 2026-10-30. Auditor: `/root/fractional_flux`.
Audited note: `root_scale_dependent_matrix_telescope_obstruction.md`,
Git blob `a98afafafa1f59fd6a70da92a939130e3b78ace5`.
Verdict: **NO_GAP_FOUND in the stated static-prior scope**. This is not
an audit of an actual positive-time occupation or a resolution of the
kinetic target.

## Reconstruction

In dimension one, the factor one half in the small-mark matrix cancels
the two signs of the even mark integral. Consequently its constant
part is exactly `a/(2-sigma)`, each complete shell contributes

    e [1-2^(-(2-sigma))]/(2-sigma) (rho_k/R)^(2-sigma) cos(n_k x),

and `R partial_R B_R=(sigma-2)B_R+k(x,R)` almost everywhere.
Disjoint annuli ensure the full row retains the positive lower bound
`a-e`; the matrix series converges absolutely under the stipulated
lacunarity. The normalized radial derivative is bounded.

For the observed coordinates `U=Y_x+tau Y_v`, `W=Y_v`, the coarse
Gaussian variable cancels from U exactly. Direct integration gives

    Var(U-X)=2 theta A tau^(q+3),
    Cov(U-X,W)=2 theta b tau^(q+2),
    Var(W)=R0^2+2 theta c tau^(q+1),

with the constants A,b,c stated in SMT. Gaussian regression therefore
gives precisely SMT5, including its sign, powers, and denominator.
Its leading term and its theta derivative are uniform on `[1,2]`;
the correction is relatively `O(tau^(q+1))`. In particular the
conditional variance is increasing in theta for all sufficiently
small tau.

The uniform circle prior makes U uniform and independent of W, even
though its observation error and W are correlated. Conditional
Fourier coefficients are therefore exactly the wrapped-Gaussian
coefficients in SMT9. Integration over U removes every cross term of
distinct integer frequencies and every cross term with the constant
coefficient. The Gaussian W power integral gives the stated factor
`Z_p`; thus SMT10 is an equality, not an estimate. It also verifies the
uniform boundedness of the absolute-power fine edge.

On each lag band `tau in [rho_j^sigma,(1+gamma)rho_j^sigma]`,

    n_j^2 tau^(q+3) ~ n_j^2 rho_j^(2+2 sigma)=1.

The selected shell coefficient stays bounded below by a fixed positive
multiple of e. The theta-variance difference then gives a strictly
positive lower bound for its exponential amplitude loss. All other
terms have nonnegative amplitude loss, since both their exponentials
and `Z_p` decrease in theta. Retaining the j-th term proves SMT12.
The disjoint bands have the same positive logarithmic length, proving
the divergent integral SMT13.

## Scope retained

The example invalidates a telescope based only on ellipticity, finite
matrix dimension, a bounded logarithmic radial derivative, and fixed
coarse velocity smoothing. Its numerator changes with lag through the
genuine matrix `B_R`; this is the precise obstruction to applying the
fixed-label HZS telescope. The prior is static and monokinetic. It is
not asserted to persist under the indicated positive stable jump
activity, so actual dynamics remain available to a stronger argument.
