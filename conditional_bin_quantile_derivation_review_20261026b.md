# Reconstruction review of CBQ1–7

Date: 2026-10-27. Reviewer: `/root/entropy_flux`.
Source: `conditional_bin_quantile_transport_20261026b.md`, frozen Git
`85c2329e97d1683578fa4c34095ac354dd0ef8f9`.

**NO_GAP_FOUND in the stated auxiliary refinement.** I proposed the initial
conditional-envelope mechanism, so this is a reconstruction review of the
child's full derivation, not a claim of independent provenance for the idea.
The child independently checked the proposal and supplied the sharp residual
ratio in CBQ7. No global generator sign or target resolution is asserted.

I reconstructed the load-bearing steps as follows.

1. From `F(T)=uM`, the two initial/complement mass bounds give exactly
   `max(uM/A,mu-(1-u)M/a)<=T<=min(uM/a,mu-(1-u)M/A)`.
   The two intersections lie in `[a mu,A mu]` and give the displayed
   fractional bounds. Their bang-bang attainments have the claimed total
   masses. The gap formula is increasing in `u(1-u)` and has maximum
   `mu(A-a)/(A+a)`.
2. The negative-bin inverse is increasing and satisfies the reflected
   `1-u` relation. Every block lift retains both actual conditional laws;
   summing arbitrary partial transport flows therefore restores every
   original marginal. Choosing different modes in different blocks causes
   no row/column inconsistency.
3. Each signed matrix cost retains its sign. The affine gauge vanishes
   after the complete finite even marginals are assembled. The matrix is
   independent of unknown masses, so the existing paired-mass support
   function and finite LP dual apply without a hidden change of adversary.
4. For reversed rank, the finite interval lower and upper endpoints are
   respectively `L_i(s)-R_j(1-s)` and `R_i(t)-L_j(1-t)`. They enclose every
   receiving difference on the entire integration cell. The Lipschitz
   error follows from the endpoint Hausdorff error, with no missing
   quadrature remainder.
5. Fractional synchronization extracts the SAME stable submeasure from
   both marginals, with coefficient `c_i<=theta a`. Its residual ratio is
   at most `(A-theta a)/((1-theta)a)`. Rescaling a residual coefficient
   proves the proposed shape parameters apply to its normalized law;
   they are not substituted for the original mass support. The dual
   penalty uses precisely the fixed capacity `theta a mu_i`.
6. Independent signed extraction may destroy individual residual
   evenness, but the removed first moments agree between coordinates.
   Both raw and coordinate-truncated relative compensation still cancel.
   There is no use of the adaptive three-choice capacity formula here.

The current implementation hashes are recorded in the child's separate
`conditional_quantile_implementation_reconstruction_20261026b.md`.
The numerical output includes finite-u and one-dimensional interpolation
enclosures at the mathematical level, while ordinary floating evaluations
and MILP solver bounds remain diagnostics. They are not outward-arithmetic
certificates. All reported matrices concern the finite annulus; transport
and both original exterior jump components still need separate payment.
