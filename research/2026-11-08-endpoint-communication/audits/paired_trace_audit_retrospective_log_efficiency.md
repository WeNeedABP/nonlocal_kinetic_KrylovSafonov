# Independent audit of the retrospective source logarithmic criterion

Date: 2026-11-09 UTC. Reviewer: /root/paired_trace.
Candidate: `notes/retrospective_source_overlap_log_efficiency.md`.
Frozen candidate blob: `d865219d53068abac403b414c2510386ef7220f9`.

**NO_GAP_FOUND in the stated finite-alpha criterion.** It is a necessary
efficiency bound for a retrospective analytic subcoupling, not a
constructed coadapted coupling or a payment of the native flight trace.

The candidate and the entire TSF source were read. MRP,
`research/legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, was also read completely.
The TSL comparison is within the scope of this reviewer's own frozen
TSL source, `ecf851df063de98e7022913d358dbe2d0f056804`.

MRP1.1 gives the SAME-TIME global modulus with constant exactly one,
for the metric
`|v-v'|+|x-x'|^(1/(1+sigma))`. The raw TSC field is the same native
field after the stated reflection; this imports the field modulus,
not the original MRP law. No separate-time STE factor is needed when
both records are evaluated at the common terminal time s+u.

TSF's source convention is important. Each ordered-source measure is
compensator-normalized by the two constant rates, and both integration
intervals have length one. The tag is immutable. Hence the total mass
of each complete-record measure is exactly its original tag mass.
The first source has the ordinary PRElaw, the second mark is drawn
from the actual source at its genuine receiving time, and the intervening
future is the original full TSC future. The claimed normalization does
not condition a future event inside a predictable compensator.

TSF9 pays the clipped own error at rate O_H(alpha). Its actual received
range envelope also pays the raw-to-clipped difference. For I in {0,1},
`|U-I|=|clip(U)-I|+dist(U,[0,1])`, so their sum gives precisely the
alpha-linear raw error used in RLE2. Replacing this by an O(sqrt(alpha))
decoder estimate would indeed destroy the bounded B_alpha premise.

For each (s,u), the free output has the genuine two-mark density in
TSF12. The source records form a standard Borel space, so disintegration
conditional on that free output is available. Pairing the two conditional
record kernels against the minimum of their free densities gives the
claimed finite joint measure. Its marginals are dominated by the
original record measures, since the minimum density is bounded by each
one. The common endpoint, common times, positive overlap mass and transfer
of every nonnegative record cost are therefore exact. No joint adapted
filtration or common transition law is inferred from this anticipative
disintegration.

Pointwise triangle inequality and the exact modulus give
`1 <= |1-U(Z1)|+|U(Z0)|+d_k(Z1,Z0)^alpha`. Under the normalized joint
measure, the power alpha/beta lies in (0,1), so Jensen has the upper
direction recorded in RLE5. Restoring the mass produces exactly
`m^(1-alpha/beta) D_beta^(alpha/beta)`. Thus RLE6 follows when
alpha B<m. The bound `log(1-z)>=-z/(1-z)` gives RLE7 with the correct
denominator m-alpha B and sign. If m_alpha tends to m>0 and D_beta tends
to D<m, solving RLE5 for B_alpha and taking its lower limit yields
`(m/beta)log(m/D)`, as stated. If D=0 while B_alpha stays bounded,
RLE7 itself supplies the contradiction, without taking a logarithm of
zero in an intermediate equality.

The distance in RLE9 is a metric because its spatial exponent is below
one. Raising its triangle inequality to beta<=1 gives the two-term
bound with constant one. Marginal domination then transfers the two
actual-versus-free costs. The terminal second source mark cancels in
the velocity difference. Conditional upper-stable maximal estimates
give the cited O(u^(beta/sigma)) bound: the velocity part uses the beta
moment of its increment supremum; the spatial part is the time integral
of that increment and has exponent beta/(1+sigma). No supercritical
stable moment or source-count moment is required. At u in [1,2] this
bound is merely structural, and does not establish the required small
distance regime.

The censoring paragraph states the cost of the AVAILABLE likelihood
estimate, rather than a lower bound on every possible native error.
Suppressing the unselected finite outer clock over a fixed block has
a likelihood upper factor exp(C rho^(-sigma)); the retained core
displacement improves only polynomially in rho, hence its logarithm
only at logarithmic rate. That particular payment cannot establish
the efficient regime in RLE8. The candidate leaves open a sharper
source protocol or an independent signed trace estimate.

All free/actual distinctions and finite-alpha constants are retained.
The result is a useful quantitative test for a future construction,
and is not yet the communication estimate needed by the target.
