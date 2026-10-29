# Independent audit of the sharp mark-profile entropy threshold

Date: 2026-10-29. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the coefficient criterion and stated extensions.**

Complete frozen source:
`trace_raw_mark_reciprocal_entropy_threshold.md`,
`1b87ba6ae74a1c561ddf2237eab22ac663c9e264` (RMT).
The complete REO, RCG, BCS and SEC inputs were previously reconstructed,
and REO's clamped-ratio likelihood was reconstructed again for this audit.

## RMA1. Sharp edges and the exact statewise criterion

Solving psi_r(z)=+-c/M gives precisely the four endpoints in RMT2.
For r in a fixed positive compact set and M sufficiently large,
their displacement from +-c/M is bounded above and below by positive
multiples of M^-2. The mark density on these strips is comparable
to M^(1+sigma). Their mass is therefore comparable to M^(sigma-1).
The fixed geometric gap makes both the within-shell boundary strips
and the enlarged different-shell strips disjoint.

At one frozen state, the profile difference has value +-epsilon theta_j
on exactly these symmetric differences. Squaring and integrating gives
the stated disjoint sum. The true reciprocal difference is that profile
difference times a bounded invertible Jacobian, plus a term O(|z|).
The latter is square integrable against nu for every sigma<2.
Consequently it cannot cancel a divergent square norm. This proves
BOTH directions of the displayed finiteness criterion.

Near zero the two rows stay in one fixed positive compact interval.
The Hellinger and both relative-entropy integrands are therefore
bounded above and below by fixed multiples of the squared row
difference. The off-zero pole/tail costs are exactly REO's finite
costs and do not differentiate the profiles. Multiplication by the
additional |z| gives the first-moment series M^(sigma-2), which is
summable throughout 0<sigma<2.

For sigma<1, the relevant small-shell square series is uniformly
bounded even when the overall lattice dilation varies: sum only
the scales above the fixed small-mark threshold. Its geometric tail
is bounded by a structural constant. Coarser profiles enter the
off-zero region, where the full row remains bounded and the number
of such profiles need not be counted separately.

## RMA2. Phase almost-everywhere is not path almost-everywhere

At fixed clock and reciprocal velocity the squared cosine average
minus one half is an average of orthogonal integer-frequency cosines.
Its squared L2 norm is O(1/N). Borel--Cantelli on N=k^2, followed by
the bounded interpolation between squares, proves the full-sequence
Lebesgue-a.e. limit one half. Measurable clock dependence permits
Fubini. Thus at sigma>=1 the square-cost criterion diverges at almost
every COEFFICIENT STATE.

The candidate correctly does not apply this assertion to a possibly
singular actual phase occupation. No conclusion about a path likelihood,
a singular occupation measure, an immutable tag, or a PDE failure is
inferred merely from the coefficient-state calculation.

## RMA3. The subcritical raw-shell comparison is a true path comparison

For sigma<1 both entropy rates are uniformly finite. The near-zero
rate ratio need not approach one, but it lies in a fixed interval
[c,C]. On that interval its squared logarithm and compensated log
remainder are controlled by the squared ratio difference. The
uniform square integral therefore supplies the true finite log.

Choose clamp levels beyond both ends of that fixed interval; all
small marks are then untouched by clamping. REO's finite large-mark
products converge, while the entropy bound supplies uniform
integrability of the likelihoods. Strict positivity and the exact
first-moment drift cancellation follow as in REO. This is genuine
finite-horizon equivalence, not a formal generator assertion.

BCS permits the indicator profile because its per-mark Fourier
variation and sparse spatial support are unchanged. Its actual
target law and spatial occupation theorem therefore remain valid.
The clock swap and strict-crossing coarea conclusion transfer with
the same limitations as REO. For exact original global existence
with countable reset clocks, a finite profile's moving endpoints
have mark-Lebesgue measure zero; dominated convergence proves
finite-head generator continuity at every non-reset base.
The unchanged C2 tail estimate pays the remaining shells.

## RMA4. Rounded boundaries and the critical smoothing rate

In dimensionless coordinates u=M_j z the nonlinear displacement has
one sign near each edge and magnitude comparable to h=M_j^-1.
For a transition of width eta, the squared translation difference
has integral comparable to h^2/eta when h is smaller than eta and
to h when h is larger. The upper bound uses bounded height and
derivative; the lower bound uses positivity of the mollifier on a
fixed interior part of the transition. Monotonicity handles the
intermediate ratio, even though the displacement varies with u.

The dimensionless intensity factor is M_j^sigma. Thus the exact
shell cost is comparable to

    M_j^(sigma-2)/max(eta_j,M_j^-1),

as asserted. Different shells still have disjoint supports, so the
same square-integrable Jacobian argument proves the full criterion.
For eta_j=c M_j^-a it becomes M_j^(sigma-2+min(a,1)).
The threshold a=2-sigma for 1<sigma<2 is correct. At sigma=1 and
eta_j=M_j^-1 j^p, the cost is j^-p for p>=0; summation by parts from
the positive limiting average of theta_j^2 gives exactly the stated
a.e. p>1 summability boundary. The p<0 regime is the raw one.

The first-moment estimate uses the L1 translation norm of a bounded
monotone step and is uniform in the transition thickness. No uniform
C1 mark bound is smuggled into this part.

## RMA5. Other preserved inputs and the remaining obligation

The one-band symbol has a uniform positive contribution from a fixed
middle subannulus. Its finite-rate perturbation differentiates the
state phase, not the mark profile. Reference stable Doeblin mixing
and bounded-perturbation C2 estimates on a fixed horizon are therefore
uniform over these rounded profiles. Coarse/fine shell errors use
only support and height. This pays the stated uniform focal-bias
and generator-existence interfaces; it does not pay occupation.

The next obligation above order one is precisely a comparison that
uses the finite first-mark-variation premise, or an actual construction
of positive-measure singular occupation. Divergence of the entropy
series proves neither. The unrestricted classical target remains open.

