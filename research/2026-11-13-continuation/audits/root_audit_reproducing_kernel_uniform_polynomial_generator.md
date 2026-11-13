# Root audit: uniform reproducing-kernel physical estimate

Date: 2026-11-13 UTC. Auditor: /root.
Source: RKU v1, notes/reproducing_kernel_uniform_natural_polynomial_generator.md,
Git blob 8b01af2e73168634b05d9cdff1469b252cb72211.
Verdict: NO_GAP_FOUND in the stated fixed-dimensional pointwise estimate.

I read RKU completely. For the Student ground state, the small transformed
row and canonical small drift are uniformly bounded, the full large-mark
rate is finite uniformly in the sender, and Peetre's inequality gives
Q>=c< w >^(-n-sigma) against the stable base measure. These are the
actual full natural characteristics, not those of a symmetrized law.

Choose a real even Schwartz psi with Fourier transform equal to one on
a neighborhood of zero. Its mass is one and every nonzero polynomial
moment vanishes. It therefore reproduces every polynomial, not just
polynomials up to a chosen degree.

The signs in H_v are correct for the representation with f(v+y):
the drift kernel is -b dot grad psi, and a jump w gives psi(y-w).
Taylor's second-order remainder, |w|<=1, and the frozen row bounds
give all uniform Schwartz seminorms of H_v. Its integral is zero.
Fubini on a polynomial then gives the exact small-generator formula.

The square of H_v divided by the fixed lower row is integrable:
the reciprocal is O(|y|^(n+sigma)) at zero and has only polynomial
growth at infinity. Cauchy--Schwarz therefore pays the small action
with the FULL Gamma, with one constant depending on dimension and
structural parameters. The large action is paid separately by its
uniform finite rate. Adding these two estimates proves RKU7.

The proof is uniform over all degrees for which the actual energy
exists in that fixed dimension. It does not provide additional moments
or a dimension-uniform constant. PGRS's separate global current
legality conditions continue to apply.

The same argument applies to the specified reproduced low-frequency
functions when the convolution/energy is meaningful. The note correctly
does not pass an L2 regression limit through unbounded multiplication
by D. Its non-completeness example for polynomial-tail weighted L2
uses a Schwartz Fourier-gap function divided by the polynomial weight,
which remains square integrable. Compact/Gaussian weights would change
the lower-tail estimate and cannot be substituted into this proof.
No infinite-dimensional transport cancellation or target result follows.
