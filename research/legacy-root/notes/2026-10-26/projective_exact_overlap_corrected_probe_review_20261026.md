# Separate formula and output reconciliation of the focused KP6 rerun

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Reviewed completely: script `projective_exact_overlap_corrected_probe_20261026.py`
(`18c40b52e9e1c7fda7f1ec0e90c59af48608f4ec`), its JSON
(`b3e3c9bf56a1223ebdc3a8ff0bc1772bc478316a`), and computation note
(`2375f0f401d7f94b696ec189f367c9deab92360d`).

Verdict: **NO_GAP_FOUND in the stated finite diagnostic/reporting scope.**
This is not a continuum certificate or an independent LP solve. The
reviewer proposed the two exact allocation corrections after reading KP6;
that shared origin is disclosed. The implemented formulas and reported
stored final values were checked separately.

The code uses the exact full overlap mass 2^(sigma+1)/sigma=4 at sigma=1.
The rate multiplying the two-destination bracket is half this mass times
lambda |D|^(-sigma), exactly KP6. Both target and 2z-target are retained.
There is no independent common-floor term left in `whole`. After all
common excess is synchronized, the full-line positive second-difference
coefficient is (Lambda-lambda)/2; the positive-increment logarithmic
quadrature therefore correctly uses Lambda-lambda. Its weight is
dt exp(-sigma t) under w=exp(t). The LP rows and direct residual
recomputation use that same coefficient.

The auxiliary variables enforce the nonnegative positive parts. The
known base-profile term is moved to the right side with the correct
sign. The transport row is the stated logarithmic homogeneous
expression z[1-z psi'(z)/(1+sigma)]. Policy selection retains a zero
control and finite nonzero shifts. These checks confirm the claimed
corrections; they do not validate uncomputed quadrature tails or angular
interpolation.

The JSON's exact recorded final etas are
-0.18820723769651398, -0.8933081416562574, and -3.392213920257893 at
contrasts 1, 1.2, and 2. Their final stored maximum sampled residuals
are approximately 1.56e-13, 1.51e-6, and 2.90e-5, after 3, 3, and 4
policy iterations. These agree with the computation note. The three
frozen file hashes were recomputed and agree with its ledger.

The finite basis, coefficient bounds, truncated midpoint quadrature,
finite controls and collocation, local policy iteration, and ordinary
floating-point tolerances remain material limitations. Negative sampled
etas are not a proof of failure of all profiles, even within the chosen
basis. The source and note state those limitations accurately. No repair
requested and no new broad search performed by this review.
