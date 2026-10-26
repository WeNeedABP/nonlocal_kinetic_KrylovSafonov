# Separate review of the fixed-profile assignment diagnostic

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Complete script and note reviewed: `projective_fixed_assignment_probe_20261026.py`
(`8d43299adfe0032a56ceb046367cb6859299b7b0`) and its note
(`a03b1c555fcdb69f6e73f1ad10e20e31481f8434`). Structured JSON reviewed
and its permutation/margin invariants checked programmatically:
`f5f81387147a1359ca2d09dd9a1be058fbd809cb`.

Verdict: **NO_GAP_FOUND in the stated finite diagnostic scope.** This is
not a certification of actual control improvement or a continuum sign.
The reviewer separately audited FAC and suggested this general next
direction, but did not write or execute the candidate assignment loop.

The positive bin edges and representatives invert the stable cumulative
mass exactly at endpoints and mass midpoints. Reflection supplies the
negative bins. The 24 bin masses sum to M=19.9375. The cost matrix uses
the correct relative increment w-z and subtracts the current profile
value. Multiplying the assignment sum by the common bin mass gives
FAC's exact representative normalization, with no extra factor N or M.

The reference transport and unmatched-kernel cost are those of the
already reconciled KP6 script. The comparison takes the minimum over
assignment, all prior KP6 controls, and an explicit zero synchronization
option. It therefore does not identify diagonal representative cost
zero with the actual product-bin diagonal coupling.

For the fixed profile, |d log(1+x^2)/dx|<=1 and the derivative maximum
of a Gaussian bump of width s is exp(-1/2)/s. The displayed global L
and FAC error 2MLh follow. The last bin is extremely wide, giving
h about 30.84 and error bounds about 3.94e5--4.16e5. The note correctly
states that these overwhelm every sampled improvement. It draws no
certified generator sign from the representative assignments.

All stored row permutations were checked to be permutations of 0,...,23.
The identity 24m=M was checked. Recomputing the normalized margins
from the stored sampled generators gives respectively
-0.18820723769676012, -0.8932865151456435, and -3.3922613127169656,
agreeing with the report. The bins, old profiles, angular grid and
quadrature are fixed; no new profile optimization or broad sweep is
claimed. Small differences from old LP eta are correctly attributed
to its stored floating feasibility residuals.

The actual new result is an executed representative diagnostic with
an explicit, presently vacuous bin-error bound. Improving that bound,
optimizing profiles, and proving all angular/tail/exponent and PDE
interfaces remain open. No repair requested.
