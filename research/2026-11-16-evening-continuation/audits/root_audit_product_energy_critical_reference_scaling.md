# Audit: critical product-energy scaling

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/native_product_energy_label_has_critical_reference_scaling.md`,
PEL26 v1, Git blob **a33ac62eab74649b2aa6ceeb6dca14d164626bfe**.

Verdict: **NO_GAP_FOUND in PEL3 and PEL10--11 at the stated linear-map
scope.** I reconstructed both scalings and the positive limiting Fourier
profile. The stationary parent satisfies upper activity only, and the
field is not asserted to be harmonic for a native fixed future reward.
Thus this is not a counterexample to a lower-stable actual-parent or
native theorem. It is compatible with GPE's global L2 estimate.

Under v=rz and w=rz', the source energy has the exact prefactor
A_r^2 r^(1-sigma). The bounded Student factor tends to eta(0), and
the compact smooth profile gives the integrable domination
integral |Delta_w psi|^2 dz<=C min(|w|^2,1). The limit is finite and
positive, proving the two-sided energy scaling.

The Fourier numerator has prefactor A_r r^(1-sigma). Its limiting
Dirichlet pairing equals 2 eta(0)|zeta|^sigma psihat(zeta), up to the
fixed Fourier normalization. Absolute integrability follows from the
L1 translation bound for psi and the first exponential difference;
their product is quadratic at zero and bounded on the full large tail.
The resulting bound C(1+|zeta|) is uniform in r.

The kinetic changes k=r^(-1-sigma)kappa and h=r^sigma tau turn the
reference action into the fixed displayed exponential and give output
prefactor A_r r. Uniform dominated convergence on kappa in [1,2] and
t in [t_0,H] is justified by that exponential. Since phi is real and
even, psihat is nonnegative; it is uniformly positive near zero. A
fixed small tau interval therefore supplies a strictly positive lower
limit for every kappa in the block. No finite-r positivity is assumed.

Changing back from d kappa to dk multiplies the squared output norm
by r^(-1-sigma). Its norm is consequently bounded below by
c A_r r^((1-sigma)/2), comparable to sqrt(E_r). Every additional
positive spatial block power relative to that energy alone would fail.
The amplitude choices at sigma>1, sigma=1 and sigma<1 all retain
0<=U_r<=1 and have the limits stated in the note. Full physical tails
and the reference propagation were retained throughout.

