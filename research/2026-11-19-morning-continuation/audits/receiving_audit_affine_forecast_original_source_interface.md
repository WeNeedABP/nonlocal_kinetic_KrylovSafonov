# Independent audit of the original-source interfaces in AFC32

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.

Source: `../notes/native_affine_forecast_exact_holder_corollary.md`,
AFC32 version 1, exact Git blob
`ee68b97e9921d109508a817ad60aea49af8d21ed`.

Verdict: **NO_GAP_FOUND** in the original PDE/domain, class-preserving
extension, null-set, actual-law, and receiving-channel interfaces examined
here. The auditor read the complete AFC32 text, the complete authoritative
`docs/research/TARGET.md`, and the complete original XIH source and audit
at blobs `94d5aba1342b871016686e06c4137afea11b685e` and
`c7f67091f5850bac927673bf26b7548d2c4cdea8`. The complete NDF proof was
also reread, and the new uniform chart lemma was independently audited in
`receiving_audit_uniform_affine_forecast_chart.md`, blob
`6361ed992a332e785748f3d7547740cf85124b93`.

This focused audit complements the separate full corollary audit. It uses
the same established STF/STE/DSC/ROR/MRP/LSP inputs as XIH; it does not
claim to reprove those inherited reductions here.

## 1. The original mathematical problem is unchanged except for the named class

AFC retains the target's dimension, all stable orders, fixed ellipticity
constants, whole-velocity values on D, equation on Q, bounded source,
classical-solution convention, and Euclidean interior norm. Its additional
assumption is explicit: one original row representative depends on the
single d-dimensional affine forecast `b x+(c-bt)v`. The scalars b,c
are fixed within an example but may vary without restriction throughout
a failure sequence. No regularity, small contrast, or reciprocal
source-receiver symmetry is added.

The exact rescaling AFC3 preserves that class, with the same stable
bounds and increment evenness. A varying normalized pair is handled by
the two fixed blocks, not by taking a measurable coefficient limit as
one scalar becomes small. The conclusion's independence of b,c follows
by applying the failure argument to an arbitrary sequence of such pairs
at one fixed structural tuple.

Only earlier original physical times are used in the ancient
research-time strip. A focus at the original final edge creates no need
to extend the original solution or source beyond that edge. No singular
chart is applied at the focus itself.

## 2. Extension and repair preserve the exact coefficient structure

The coefficient is extended in `(t,Y,w)`, not by a separate spatial or
velocity cutoff. This distinction is necessary: either latter cutoff
could make two physical senders with the same Y use different rows.
At any fixed time the map `(x,v) -> b x+(c-bt)v` has rank d, because
its two scalar coefficients cannot both vanish. Thus exceptional
stable/even coefficient sections can be repaired in the forecast
variables, and any values outside the needed sender image can be set
to the fixed even stable baseline. The given original representative
already supplies consistent values whenever several equation senders
share the same Y.

At a focus the relevant sender image may be bounded in Y; this does
not obstruct extending a Borel representative outside it. At other
times the same argument applies to the precise needed equation image.
The proof never requires the original equation outside its original
sender domain. The cutoff of the classical function and the growing
source-box stop are the ROR/XIH ones and do not become cutoffs of the
coefficient in x or v.

The original source/equation null sets are not repaired by changing
the row in a state-dependent way. Instead the fixed-stage phase
absolute continuity pays them. This is compatible with the theorem's
almost-everywhere affine representative and the original pointwise
stable bounds.

## 3. Fixed-stage phase absolute continuity and the original source passage

Replacing only the inner mark ball by the additive lambda-stable row
costs the individual compact velocity Hessian times
`delta_j^(2-sigma)`, with delta_j chosen afterwards. It leaves all
outer receivers and all full stable bounds. The remaining proposal
rate is finite, and its Borel acceptances use the one forecast phase.

Conditional on a finite proposal skeleton, each fixed-mark acceptance
is a partition between identity and a fixed velocity translation.
Both maps preserve absolute continuity. Between proposals, the additive
truncated-stable kinetic noise has a phase density over every positive
time interval. Therefore the same fixed-stage density argument used in
XIH applies despite the acceptance's dependence on position through Y.
Fubini pays the joint equation/source null sets; no uniform density
bound is needed or asserted as the inner cutoff vanishes.

The original classical generator identity, source residual, genuine
exit jump, entire receiving field, and small-power uniform integrability
are consequently unchanged in the ROR/MRP passage. The limiting native
profile is the actual martingale required by the inherited source and
classification arguments. The statement does not replace that law by
a separately projected or tag-dependent Markovization.

## 4. The residual law is the one carrying the classification estimates

The fixed finite channel J is introduced before taking the classical
limit, as in XIH4. Its subtraction is independent of the forecast
phase, so the residual multiplier remains a function of the same
`(t,Y,w)` and has lower bound lambda/2. Below the inner cutoff the
residual additive density stays positive; above it the proposal rate
remains finite. Thus both original and residual recursive laws exist
with the same prescribed initial tags.

The independent channel count, its fixed compensator, and its actual
velocity jump are retained in the joint compactness argument. The
no-channel likelihood at the deterministic terminal time passes as in
XIH, identifying Q_alpha as the particular residual law to which LSP
applies. It also identifies the limit of Q_j. No separate limiting
Markov family is assumed, and the source martingale remains adapted to
the filtration carrying the channel when the change of law is made.

On a selected nonfocus block, the already constructed residual law
transforms to one autonomous Y velocity family. Its common future
coefficient is fixed before conditioning on the block's full past.
The NDF estimate applies uniformly over that random initial state,
without a new density or tag-conditioned coefficient premise.

## 5. Full receiving domains and the later-time support argument

For the direct away-focus PDE chart, the inverse is
`x=tau A`, `v=Y/tau-b A`, and the phase Jacobian is one. Fixing A
while varying Y over its entire space is exactly fixing the original
position x while varying the original velocity over its entire space.
Thus the transformed nonlocal operator uses precisely the original
whole-velocity receiving values; no unprovided spatial exterior values
are imported. The transformed source is `tau^2 h`, and local chart
constants are finite away from zero tau. The separate two-block
failure proof removes these chart-dependent constants from the final
uniform theorem.

For the full-support check in Section 7, upper-row moments put a fixed
positive fraction of each initial tag in a compact phase set at the
beginning of the chosen block. The affine chart is uniformly bounded
there. NDF's actual velocity tube construction, with elapsed clock
bounded above and away from zero, reaches any prescribed original
spatial ball with a uniform positive probability. Using a smaller
ball and a continuous bump makes this lower bound stable under both
weak limits. The uniform Fourier majorant gives continuous tagged
spatial densities at each deterministic time in the later half-block.

The LSP spatial-label identity holds for almost every time, so one can
choose a time in that positive-length block where it and both density
statements hold. Full support and continuity then contradict mutual
singularity exactly as in XIH. Neither phase density of the limiting
law nor a terminal trace at the focus is used.

The supported theorem is therefore the stated proper-class conclusion,
conditional only on the same already established reduction inputs as
XIH. None of these interfaces proves that an unrestricted original row
has a forecast representation or that the new FCF source defect tends
to zero. The unrestricted target remains open.
