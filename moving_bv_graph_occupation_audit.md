# Separate review of the moving BV graph extension

Review date: 2026-10-24. Complete candidate reviewed:
`moving_bv_graph_occupation.md`, frozen Git blob
`580333ed6f1a22f449ba2eda5a6db6ab2b3bc7f7`.
Its stationary dependency is frozen at
`ee7b38800dfc404a48a983d88df683e6c45fcb7a`.

**Verdict: NO_GAP_FOUND for MBV1--MBV3 in the stated separable BV,
actual stopped cutoff-law scope.** This is an additional receiving-graph
class, not a full projected occupation or target Holder theorem.

The reviewer read the complete candidate and its complete stationary
dependency. The new interfaces were reconstructed as follows.

* For a smooth positive graph with |g_t|<=A(t), |g_x|<=B(x), the bounded
  hinge has time derivative at most A and transport derivative at most
  2B(x)v^2/c. The former costs integral A because time marginals have
  mass at most one. The latter is paid by the BVO2 weighted spatial
  measure. The collision, endpoint and negative-graph calculations are
  unchanged and retain their correct signs. Thus the new potential
  budget is C[1+A_*+B_*/c].

* Constant extension at the canonical one-sided time traces followed
  by positive mollification does not increase total variation.
  Spatial mollification has the same property. The smooth clamp is
  bounded below by c, has derivative in [0,1], and equals its argument
  above c+eta because the mollifier has mean zero. Hence the separate
  derivative envelopes are exactly |a_n'| and |b_n'|; no mixed variation
  norm is silently invoked.

* The last-PROPOSED-time additive segment proves qualitative endpoint
  density for each fixed microscopic cutoff. Independence is preserved
  after conditioning on the entire finite proposal configuration.
  Its Tonelli consequence, followed by domination of stopped
  occupation, justifies spatial null-set convergence. Time null sets
  are ignored directly by dt. The simultaneous eta_n limit follows
  from the uniform Lipschitz property and O(eta_n) approximation error
  of the clamp. Nonnegative lower-semicontinuous singular potentials
  then pass by Fatou. No cutoff-uniform density bound is used.

* Splitting into the two graph signs and the small-velocity region
  gives MBV3.2--MBV3.3 exactly. For sigma>1 the M_t term has rate
  r^(sigma-1), which is at least as fast as r^zeta. At sigma=1 it has
  rate [log(1/r)]^(-1), at least as fast as the stated logarithmic rate.
  The stated optimizers and larger-radius conventions therefore give
  MBV1.1--MBV1.2 with the claimed variation-only factor.

The reviewer requested the extension and discussed its derivative
envelopes with author `latent_bessel_probe` before the author wrote the
proof. This is a separate shared-context reconstruction, not a blind
review or formal certificate. Earlier mathematical files were not
edited. The explicit exclusion of arbitrary jointly BV or merely
measurable moving graphs is essential and retained.
