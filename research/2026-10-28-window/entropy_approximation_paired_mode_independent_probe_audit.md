# Reconstruction of the independent paired-mode asymptotics

Date: 2026-10-28. Reviewer: `/root/entropy_approximation`.
Candidate: `entropy_approximation_paired_mode_independent_probe.md`, blob
`d40f8eca00eee8ae4042ab209bb847e262949e4d`.
Verdict: **NO_GAP_FOUND** within its necessary/formal-response scope.

I read PM1--PM8 in full and reconstructed the Fourier resolvent, fixed-n
sideband error, second coefficient, sequential limit, and free delta-source
calculation. The exact mode hierarchy was independently derived by both
workers. The new fixed-n OU asymptotic belongs to the candidate's author.
No existence or analyticity of a stationary density family is imported.

The zero-drift no-stationary-probability argument uses a bounded cosine and
only tightness of a probability marginal. Stable evenness factors the actual
generator into a uniformly positive multiplier times the cosine. It therefore
needs no velocity moment and applies to history-dependent characteristics.
The compact-test extension has a uniform stable generator bound.

The x-Fourier coefficient at n of the paired coefficient is cos(mv), so the
source factors 1/2 in velocity Fourier and the physical marginal factor two
are correct. The adjoint is L_m(c rho), not c L_m rho. The backward Fourier
characteristic eta'=n-gamma eta gives the stated positive-resolvent sign.
Its eventual nonzero limiting frequency kills the homogeneous term. The
source bound by c_sigma|eta|^sigma gives the global 1/a0 bound used later.

For PM4, choose s0 so the characteristic stays between m/2 and 2m in absolute
value before s0. With s=tau/m^sigma, the main sideband moves by at most
C tau m^(1-sigma); the exponent differs from a tau by at most
C(tau/m+tau^2/m^sigma). Both estimates are valid throughout that early
interval. The two exponentials are bounded by exp(-c tau), so the integrated
Lipschitz errors are O(m^(1-sigma)). The other sideband is exponentially
small. After s0, the semigroup decomposition and global 1/a0 bound give
O(exp(-c m^sigma)). This proves the uniform compact-u remainder stated.
The use of sigma>1, making the displacement small, is essential and explicit.

The second-mode characteristic remains in the fixed interval [0,2n/gamma].
Thus multiplying Q_m=m^(sigma-2)kappa_sigma eta^2+O(m^(sigma-4)) by the two
sideband expansions yields the positive C_n term and error O(m^-1), with
integrable fixed killing factor. The first spatial mode has the claimed
exponentially small bound. The result is a second formal coefficient only;
it does not bound the remainder of a fixed-amplitude infinite series.

For PM6, on xi<=n/gamma the multiplier n/(2n-gamma xi) is bounded and converges
to 1/2, while xi^2 exp(-b xi^sigma) is integrable. On the remaining interval,
write E'=-a xi^sigma E/(2n-gamma xi). After extracting exp(-b(n/gamma)^sigma),
the residual tail is at most C n^(3-sigma). The stated limit and Gamma-factor
are correct. Its sequential nature is necessary: the fixed-n error has not
been made uniform as n grows with m.

Finally, the free delta-source calculation has the correct prefactor pi,
second-resolvent factor 1/4, and positive exponent. The one-sided Fourier
flow leaves only the 0<eta<2m branch. Scaling shows a strictly positive
exponent function on a compact interval and hence the uniform C/m bound.
The candidate correctly treats this as a sigma-finite distributional
response, rather than a probability spatial marginal.

The exploratory quadrature is consistent with these formulas but is not
used as proof. Neither the formal hierarchy nor its asymptotics constructs
a stationary probability for the original unconfined stable kinetic law,
and neither establishes a target counterexample or a full regularity result.
