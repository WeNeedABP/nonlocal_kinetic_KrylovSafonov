# Independent audit of SPS35

20 November 2026. Reviewer: `/root`.
Exact source: `alternative_source_weighted_canonical_pushforward_stability.md`,
blob `cb9290bbba64bb0a7ffe7f30e868f67fbc167e92`.
**Verdict: NO_GAP_FOUND in the stated fixed-smooth-test scope.**
The theorem is an auxiliary stability estimate; the target remains open.

I independently derived the homotopy identity P10. Differentiating the
source supplies `−D(v−u)` and differentiating the gradient map supplies
`R_s grad(v−u) dot grad phi`. Integration by parts of the former uses
`D grad u_s=B grad u_s−grad R_s`. Its source-gradient term produces
a SECOND copy of the same gradient-difference term. Thus the factor two
in P10 is correct, and the time, normal-weight, and Hessian terms have
the displayed signs.

The path u_s is admissible with the SAME actual constant C; its reserve
is the convex combination of R_u and R_v. SWB's squared gradient estimate
therefore gives an O(sqrt(epsilon)) bound for the two gradient terms by
Cauchy--Schwarz against the actual reserve. The NMC quadratic-test bound
on `R_s tr Hess u_s`, including its real cutoff terms, pays the Hessian
term by O(epsilon). The remaining terms use the sup-norm difference and
the true local L1 reserve bound. No source has been held fixed while its
potential changes.

For nonsmooth finite-stage potentials, the common transported-coordinate
convolution preserves convexity, the one-sided source bounds, and the
sup-norm difference on smaller patches. At this FIXED stage the reserves
converge strongly in local L1 to their own sources, while gradients
converge almost everywhere. Bounded continuous physical tests then pass
the pushforward integrals. The estimates are uniform in stage even though
this approximation is performed separately at each stage. The note does
not assert strong native-stage convergence of the reserves themselves.

The application to PMC uses its actual new canonical measure and the
Legendre identity `R_e=C+YGamma_e` at its own contact map. Properness of
both normal maps is sufficient for the stated local physical comparison.
The augmented eta proof uses joint convexity, bounded extra slopes, zero
extra transport drift, and a genuine compact parameter cutoff. Its labelled
statement is parameter-integrated. The distinct fixed-parameter SWB variance
bound is correctly kept separate.

The test constant depends on physical derivatives. Consequently neither a
changing original sharp field nor a merely measurable source-dependent row
can be inserted without another estimate. Likewise the theorem does not
compare `R Hess u` after its physical pushforward: an inverse-width Hessian
can retain a face current despite the proved source-weighted map convergence.
These restrictions are explicitly preserved in the conclusion.
