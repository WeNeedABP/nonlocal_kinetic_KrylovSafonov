# Independent audit: unequal-row Gaussian current diagnostic

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/duality_unequal_row_gaussian_current_diagnostic.md,
blob **9be10a771c666baaab4ca514bc77124a507b575e**.

Verdict: **NO_GAP_FOUND in D1--D4 and the declared instantaneous
incoming-law scope.** This is not a native-feature or target
counterexample.

I read the complete candidate. A common state coefficient A(x)>0 gives
the same original stable row with scalar amplitude A(x)^{sigma/2}
under the Gaussian variance-mixture representation. Since x is fixed
during a current operational noise interval, the two source positions
legitimately retain their different original A_i throughout that
bridge. The coefficient is not selected after Gaussian observation.

For V_i=C+qA_i s, the Gaussian identity is
\[
 \partial_v(vG_{V_i})=-V_i\partial_v^2G_{V_i}.
\]
Consequently
\[
 -\frac1{2s}\partial_v(vn_i)
   -\frac C{2s}\partial_v^2n_i
 =\frac{V_i-C}{2s}\partial_v^2n_i
 =\frac{qA_i}{2}\partial_v^2n_i,
\]
which verifies both equalities of D3 with the actual-variance convention.

Common continuity transport by v/(2s) contributes zero to the integral
of the degree-one homogeneous Brier function. The common heat identity
has factor two, hence the negative coefficient -C/(2s) contributes
-C F/s exactly.

The ratio n_1/n_0 has a nonconstant quadratic v exponent whenever
A_0!=A_1. Both spatial Gaussian weights are positive, so partial_v beta
is nonzero on a set of positive measure and F>0. Gaussian moments and
the positive fixed variances make the displayed integrals finite.

The immutable features can distinguish the two source positions and
remain constant during each velocity-only current bridge, so the
square-root bridge birth is exactly zero. This establishes the stated
failure of a universal absorption of the whole adverse current by only
a strict fraction of positive Fisher and that birth.

The observation is an explicitly declared common Gaussian channel. The
candidate does not assert that its diagonal covariance is a typical
sample of the later random future-Gramian observer, nor that the
incoming measures/features satisfy native solution chronology. The
scope limitations in Section 3 correctly retain these distinctions.
The diagnostic is compatible with the audited risk-log remainder,
which is not claimed to vanish in this example.
