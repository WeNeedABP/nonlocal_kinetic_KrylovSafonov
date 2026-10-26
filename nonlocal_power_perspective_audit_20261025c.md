# Independent check of the jump power-perspective identities

Date: 2026-10-25. Reviewer: `/root`, separate from author
`/root/phase_selection`, with shared project context. LLM mathematical review,
not formal verification. Source read in full, including the final sharper
pair and shift estimates: `nonlocal_power_perspective_20261025c.md`, Git blob
`cf9b9b40c55df102d808e6e47c62037dd4c5f926`.

Verdict: **NO_GAP_FOUND in the stated smooth algebraic and convolution
identities.** There is no closed full-class occupation estimate here.

For F(p,q)=q^2 p^(gamma-2), direct differentiation gives the Hessian

    p^(gamma-2) [[(gamma-2)(gamma-3)c^2, 2(gamma-2)c],
                [2(gamma-2)c, 2]],       c=q/p.

Completing its square gives exactly NPP1.1. The density-ratio lower bound
follows by retaining the first square and bounding p on the affine segment;
its R^-4 factor and factor 1/3 are valid uniformly for 1<gamma<=3/2.
At gamma=1 direct substitution gives (u+v)(a-b)^2.

For the sharper pair estimate put r=gamma-1. Adding
`mxy-(m^2/2)x^2` to the normalized Hessian quadratic form gives the
discriminant gap

    8r(1-r)c^2+8m(1-r)c-5m^2.

For c>=m this is increasing in c and at least m^2(3-8r^2)>=m^2.
The x-diagonal coefficient is at least m^2/4 and the y-diagonal is 2.
Thus the quadratic form is positive definite. Integrating along the affine
segment, which remains in q>=mp, proves the exact coefficient
(gamma-1)/m. There is no concealed upper coefficient bound in this argument.

The shift comparison also reconstructs. With c0=epsilon/a_theta in
[0,1/2], the shifted square is
`(1-c0)S+c0(2a_theta'/gamma)`. Convexity bounds it by
`S^2+2(a_theta')^2/gamma^2`. The resulting first coefficient is 2/gamma,
at most twice 2(2-gamma)/gamma precisely on the stated gamma interval.
The other coefficient does not increase. Integrating proves the factor 2
comparison of the two complete symmetric Bregman divergences. It permits
using original frozen labels in the auxiliary smoothing derivative.

In the sheared variables the forward generator is
`(1/2) integral delta_(L_s w)^2(a_(s,w) mu_s) nu(dw)`.
Convolution commutes with these translations. Differentiating the lower
endpoint of the reference characteristic exponent supplies minus epsilon
times the same stable generator, hence the label a_bar_w-epsilon.
The integration-by-parts factor is correctly 1/2: for a fixed increment,
`integral h delta_w^2 k=-integral delta_w h delta_w k`.
The stated negative density-production coefficient gamma lambda/8 follows
with m=lambda/2. Applying the shift comparison only changes the bounded
coefficient of the error term.

For a common symmetric convolution evolution of p and q, symmetrization
of `integral grad F(U).B U` yields exactly minus one half the symmetric
Bregman edge integral. This is the jump de Bruijn identity; a differential
quadratic chain rule has not been substituted for it. The source correctly
distinguishes reference edges over all r in [s,t] from the physical endpoint
edge carrying the same frozen label w.

All identities retain their stated integrability and limiting hypotheses.
In particular, they do not justify an infinite-rate rough-law passage or a
sum of bounded perspectives over infinitely many jump labels. The displayed
three-point weighted-path test has endpoint cost (1+delta)(a-b)^2 while the
path costs only 2delta(a-b)^2, so an unweighted Fourier comparison cannot
be promoted to the claimed nonlinear weighted comparison without more work.
The actual balanced-shell examples also show why the positive information
majorant can lose an exact signed cancellation. The review accepts the
finite-difference replacement, not the unproved diagonal-label budget.
