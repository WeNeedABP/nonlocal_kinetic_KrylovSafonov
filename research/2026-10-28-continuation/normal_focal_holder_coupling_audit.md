# Independent audit of normal and controlled-similarity focal matrices

Date: 2026-10-28. Auditor: `/root/coupling`.
Audited source: `normal_focal_kernel_exact_holder.md`, blob
`9e7210dadbf55a100d7afb4a9daf27231bc290d5`.
Verdict: **NO_GAP_FOUND** for NFH1 and the precisely quantified NFH5
corollary, retaining the separately audited reduction/LTF/SFH inputs.

The complete source was read. The auditor previously reconstructed
LTF and SFH; the new normal-block and similarity compactifications
were checked independently as follows.

1. Real normal matrices admit orthogonal scalar and real complex-
   multiplication blocks. There are finitely many block-size patterns;
   after fixing one, the orthogonal matrices have a convergent
   subsequence. Every block parameter has a finite complex limit or
   diverges in modulus. A complex block tending to a real scalar is
   allowed and its real limiting value is included among the forbidden
   restart times.
2. On a real time interval avoiding all finite real limits, a finite
   nonreal limit is at positive distance from every time. The ratio
   (lambda-t)/(lambda-t0) is therefore bounded and bounded away from
   zero. Its modulus is exactly BOTH singular values of the real
   two-dimensional complex block. Diverging block parameters give
   ratio one and inverse resolvent zero, independently of their complex
   argument. This proves the uniform norm/inverse bounds and convergent
   resolvents claimed in NFH2.
3. A,C commute as functions of S even without symmetry. Therefore
   dW=A dV, Y'=A^-2 W and the focal-coordinate identity remain exact.
   The M derivative estimate follows from M'=2A^-3 C. The minimum
   singular value of A^-2 is at least ||A||^-2; no positive matrix
   order is needed. The determinant, evenness, truncation and literal
   raw Markov arguments are precisely those already audited in SFH.
4. In NFH5, combining P with an orthogonal block diagonalizer preserves
   its condition number. Scalar normalization to ||P||=1 makes
   ||P^-1||<=L, so the matrices lie in a compact set whose limits have
   minimum singular value at least 1/L. Conjugation of the convergent
   block resolvents therefore gives convergent C_n and uniformly
   invertible A_n, with constants depending on the FIXED L. This class
   is invariant under the sharp-failure scalar shifts, dilations and
   orthogonal rotations, using the same condition bound.
5. LTF then supplies the common spatial Fourier majorant. Its passage
   to the exact LSP law and the contradiction between continuous tagged
   densities, segregation and full support use exactly the audited
   SFH interface. The quantitative constants need only be uniform along
   each selected compactness subsequence to exclude structural failure.

The first theorem is uniform over real normal S. The second has an
explicit additional similarity-condition parameter L. Neither permits
defective matrices or unbounded eigenbasis condition numbers without
further work. The unrestricted exact target is not resolved.
