# Root audit of dense interaction-word geometry

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND; the weighted summation remains open**.

Full source reviewed:
`../notes/alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
Git blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82` (DWG v1).
The exact DBI first-interaction formula and its mark budget were also
read in full for this review.

The backward-age recurrence gives
`eta_j(b)=b(n+S_j)+Z_j-tS_j` with each physical modulation evaluated
at its actual jump time. At the initial endpoint the velocity argument
is `tn+Z_K`. The mark factor is evaluated before the backward shift,
which is the correct output-symbol orientation. Thus DWG3 is the
actual adjoint coefficient formula, with the expected `(-1)^K` and
`2^(-K)` factors and no factorial in the Taylor coefficient.

For fixed ages, either one of the K fixed gaps contains an interval
of length `h/(K+1)`, or their sum is less than `Kh/(K+1)` and the
last interval contains such a fixed segment for every admissible
observation time. The chosen segment is independent of both n and t.
Affine finite-dimensional norm equivalence gives the two terms in
DWG4 for every positive stable order; convexity when sigma<1 is not
assumed.

On the dyadic spatial block, a prefix shift of size at least N/2
allows time integration along that shift, giving the factor
`C l^(-1/sigma)/N`. If the prefix is smaller, the intermediate
frequency is at least N/2 and half of its exponential absorbs N,
with the stated larger polynomial factor in `l^(-1)`. The remaining
lattice sum is a translate by an integer prefix and contributes
`C l^[-d(1+sigma)/sigma]`. This verifies DWG7, including its
polynomial dependence on word length and the K=0 case.

Separately, the first-backward-jump induction may be applied with
arbitrary shifted output frequencies. Summing the two signs cancels
the factor one half and summing mark symbols gives at most
`|eta|^sigma`. Its integral against the preceding survival exponential
is at most `1/c`. Induction proves DWG8 and the geometric Fourier
majorant for `|epsilon|<a_0`, without requiring an auxiliary process
nonexplosion theorem.

The wordwise geometric estimate and the summed row-mass estimate
are not interchangeable norms: their mark weights depend on the
same observed n and t. Multiplying their separate bounds would
be invalid. The note retains this precise common-prefix obligation
and imposes no matching between mark scale and phase frequency.
It is not an all-order spatial occupation theorem.
