# Root audit of passive Gaussian tag projection

Date: 2026-10-28. Reviewer: /root.
Verdict: NO_GAP_FOUND in PGT1--6, source
84238009d7622200bb6cfaddcd993fb265b81968.

The product channel is pointwise dominated by the original stable
lower bound: after scaling by epsilon, its ratio to that bound is
at most q_epsilon epsilon^sigma M=lambda_0/2. Its total rate is
finite for each epsilon and tends to infinity only in the final
separate family of arguments. Splitting an even finite channel
does not introduce a truncation drift.

The raw interlacing construction permits an exact variation of the
first passive Gaussian mark with every other driver fixed. The
active history and ALL future acceptances remain unchanged because
neither passive position nor passive velocity occurs in the kernel.
The passive endpoint changes by epsilon(t-tau)G. This checks the
strong independence needed for the Gaussian representation; mere
independence of the first mark at its arrival would not suffice.

For fixed epsilon,t, the covariance lies in a compact uniformly
positive matrix interval. Tightness of endpoint submeasures implies
tightness of their Gaussian centers by the displayed tail inequality.
Consequently the convolution representation and domination by each
full tagged endpoint survive a subsequence. No assertion about an
auxiliary event in the limiting law is needed.

Disintegration gives strictly positive conditional passive densities
everywhere, hence equivalence with active projection times passive
Lebesgue measure. Opposite full-tag singularity therefore implies
opposite active-subprojection singularity. Their missing masses are
at most exp(-q_epsilon t/2), so the common mass of the full active
projections tends to zero as epsilon decreases. Using separate
subsequences for each fixed time is legitimate because the conclusion
is a statement about the already designated endpoint measures.

The projected actual jump compensator has stable bounds after
integrating passive increments; odd truncation differences vanish.
Conditional expectation onto the active filtration preserves the
bounds. This establishes only an actual-law dimension reduction.
It does not identify a limiting Borel coefficient by freezing a
vanishing phase argument, and it does not derive weak-law uniqueness
from a classical lower-dimensional Holder estimate.
