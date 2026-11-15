# Independent audit of the all-mark radial stability extension

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND in the stated finite-library scope.**

## Binding and provenance

Reviewed in full:
`../notes/lag_radial_coupling_removes_the_finite_physical_activity_restriction.md`,
MTS v1, blob `829a206ea3694248868a90b38d7df827371eae99`.

The reviewer did not derive this small-coefficient-restoration argument
or the MTE extension. The reviewer did derive the related native FCL
deletion coupling cited by MTS; that shared radial comparison principle
is disclosed. MTS's distinct original-even construction, lack of mark
regularity, and all-mark limiting interface were checked independently.

Also read in full: MTE v1
`9fabdc59f96d7ca4a7ddca780af55255cd94c800` and its extension audit
`6eae2be2c055a5c14824ac42fea6e233e4a31dcc`. WPI v1
`2973016110a34394105d2222f94bbc72d4601e3b` has this reviewer's separate
fresh audit `f12d96b5b8c2bfdd863e2387b691e5891c1d4251`.

## 1. Radial realization with only measurable mark dependence

The positive radial tail is continuous, strictly decreasing from
infinity to zero, and has a measurable inverse. Matching it to
s^(-sigma)/sigma pushes the auxiliary stable radial measure onto
q(t,z,w)1_(|w|<1)nu_sigma(dw), with the same angular normalization.
Ellipticity gives the claimed comparison with min(s,1).

For two inverse radii R'<=R, evaluation of the two tails at the
common radius R gives

    lambda(R'^(-sigma)-R^(-sigma))
       <=L|z-z'|(R^(-sigma)-1).

This yields R'>=R(1+(L/lambda)|z-z'|)^(-1/sigma), and hence
R-R'<=C L|z-z'|R, using the trivial radius bound when the state
separation is large. Combining with the structural inverse-radius
comparison proves the pointwise and L2 Lipschitz estimates MTS10.
No derivative of q in the radial mark is used or required.

Evenness makes the amplitude odd. Its square is integrable over ALL
auxiliary marks. Compensating auxiliary marks larger than one adds
zero drift because that amplitude integral is absolutely integrable
and odd. The original physical small linear term cancels by the same
evenness. Thus MTS12 has precisely the original-even small-mark
generator; no natural-ground drift is being omitted.

## 2. Exact fixed-state discrepancy after restoring the baseline

For q_delta the physical coefficients agree with q above delta, so
their complete radial tails agree at every R>=delta, including the
threshold at delta. The inverse maps are therefore identical whenever
the physical inverse radius is at least delta. Otherwise both radii
are below delta, and the corresponding auxiliary radius is at most
C delta. Each amplitude is bounded by C|xi| on that region.

Integrating its squared discrepancy gives C delta^(2-sigma), exactly
MTS11. This is stronger than a bare weak generator convergence and
does not differentiate the discontinuous physical cutoff. Both q and
q_delta remain uniformly elliptic at every physical mark.

## 3. Actual processes, heavy tails, and the coupling estimate

The global L2 Lipschitz estimate and bounded physical small jumps give
a direct Picard construction for the compensated small-jump equation
with linear kinetic drift. Borel time dependence is enough for the
predictable integrands and time-integrated estimates.

The complete |w|>1 tail is constructed by common proposals of finite
intensity Lambda nu_sigma(dw)dt and a common uniform acceptance mark.
This retains the literal row. Proposal increments are finite almost
surely, although their moments need not be finite. Interlacing thus
constructs a nonexplosive actual process without a large-tail moment
assumption.

Before the first unmatched large proposal, matched physical increments
cancel from the phase difference. The decomposition MTS13 uses the
FULL q map's state Lipschitzness and the fixed-state map discrepancy;
the maximal inequality and Gronwall give the squared difference
O(delta^(2-sigma)). The mismatch intensity is bounded by C L times
that difference, because the complete large stable tail has finite
mass. Its integrated probability is O(delta^((2-sigma)/2)). One may
localize the common large increments first; the difference estimates
are independent of their sizes and survive removal of this localization.

Paying a bounded path functional by its Lipschitz constant on the
no-mismatch event and by twice its supremum on the mismatch event
proves MTS4. The fixed Fourier test gives MTS5, uniformly in time and
the deterministic initial state. The global Lipschitz hypothesis is
used here; the proof does not imply stability for merely measurable
state rows.

## 4. Full stable mark space for the finite envelope library

For the finite library MTS15, the deterministic envelope sum bounds
the row between a_0-epsilon_* and a_0+epsilon_*. Differentiating only
the finitely many phase exponentials gives the stated global state
Lipschitz constant on a finite horizon. Measurable time and mark
amplitudes cause no additional derivative term.

Restoring the a_0 baseline below delta gives exactly an MTE row with
envelopes gamma_j 1_(|w|>delta). Their common support has finite stable
intensity. The already audited MTE/WPI estimate therefore applies with
constants independent of delta and of this particular row's Lipschitz
constant. The actual cutoff laws in that construction have the same
generator as the interlaced/radial realization used here.

For each fixed row and Fourier frequency, MTS5 gives convergence of
the actual characteristic functions uniformly in physical time. Its
uniformity in the deterministic initial state allows integration
against any finite signed initial measure. Passing the single-frequency
bounds is therefore legitimate. The row-dependent Lipschitz constant
only affects how small delta must be; it does not enter the inherited
uniform final constants.

The small-ball estimate is then proved on the limiting law's OWN
Fourier transform using the positive sinc or Fejer kernel. No supremum
over balls is passed through weak convergence. Rescaling preserves the
finite library and the deterministic envelope sum, so the stated
kinetic scaling interface remains valid.

## Scope retained

MTS removes finite physical activity for each finite deterministic
envelope library, while retaining every small mark and full receiving
tail. It permits arbitrary Borel even time/mark coefficients within
those envelopes. The estimate is uniform over the finite library, but
an infinite-library passage still needs an actual-law construction or
stability theorem of its own.

The result remains a proper-class single-frequency and small-ball
power estimate. It does not prove arbitrary-set nonconcentration,
colored overlap, spatial density, or unrestricted Holder smoothing.
The source states these limitations correctly. No revision was required
by this audit.
