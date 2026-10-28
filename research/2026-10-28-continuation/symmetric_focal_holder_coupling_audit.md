# Independent audit of the symmetric-matrix focal Holder theorem

Date: 2026-10-28. Auditor: `/root/coupling`.
Audited source: `symmetric_focal_kernel_exact_holder.md`, blob
`dd1475c8dab5d9d17c311369ce1ed1a7b92b405b`.
Verdict: **NO_GAP_FOUND** with the stated original-classical reduction
and separately audited LTF/NDF dependencies retained.

The auditor read SFH and LTF in full, previously audited FPH, and
independently reconstructed the matrix identities and limit steps.

1. The kinetic/Galilean formula sends S to (S-t0 I)/r^sigma. The
   elapsed-time velocity-reflection convention sends it to -S. Both
   preserve symmetry. The coefficient representative may be handled
   in (t,z,w) since (x,v)->x+(S-t I)v has full rank through its x
   component, including at singular focal times. Fixed-channel removal
   and small-increment replacement preserve the class.
2. Orthogonal eigenvector compactness and extended-real compactness of
   all d eigenvalues give convergent resolvents at a restart time away
   from the finitely many finite limiting eigenvalues. A safe closed
   interval avoids each such eigenvalue. Every eigenvalue of A_n is
   then positive with a uniform lower and upper bound; divergent
   eigenvalues contribute limit one. The inverse and derivative bounds
   follow, and M_n=A_n^(-2) satisfies LTF uniformly along the sequence.
3. Differentiation gives dW=A dV because A'=-C and X'=V. Also
   d(A^-1 X)/dt=A^-1 V+A^-1 C A^-1 X=A^-2 W, using the exact
   commutation of C and A. The focal coordinate equals (S-t0 I)W.
   There is no matrix time change and no missing scalar clock factor.
4. The jump Jacobian is |det A|^-1. Combining it with the two singular-
   value bounds gives precisely lambda_r a_-^(d+sigma)/a_+^d and
   Lambda a_+^(d+sigma)/a_-^d. The truncation correction is odd on an
   integrable centered symmetric annular region and vanishes. No new
   drift or continuous martingale is generated.
5. The literal finite-interlacing baseline becomes a deterministic
   additive process with ellipsoidal cutoff. Transformed proposal marks
   and acceptance depend only on t,W,z, so the common Markov velocity
   family required by LTF exists before the limit. Divergence of S_n
   in the argument (S_n-t0 I)W causes no problem for a merely Borel
   coefficient with uniform stable bounds. No Markov property of Q
   is inferred.
6. LTF gives uniform Fourier decay for each tagged transformed spatial
   law at every deterministic time in the safe interval. Continuous
   position path convergence and A_n^-1 convergence pass this to the
   exact LSP law. Multiplication by A_* preserves smooth densities.
   Segregation at a good time contradicts actual tagged full support.

The argument is uniform over the original S in the qualitative
compactness sense: every symmetric matrix sequence has one of the
handled mixed finite/infinite spectral subsequences. Constants for a
chosen safe interval need only be uniform along that subsequence to
exclude a putative structural failure. No regularity at any focal time
itself is required.

Symmetry is a substantive scope condition, permitting uniformly
conditioned orthogonal spectral compactification. The proof does not
extend to arbitrary nonnormal matrices or separately arbitrary current
velocity dependence. The unrestricted target remains open.
