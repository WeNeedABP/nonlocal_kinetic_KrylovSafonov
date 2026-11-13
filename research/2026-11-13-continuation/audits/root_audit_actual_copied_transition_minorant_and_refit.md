# Root audit: actual copied-transition lower bound and posterior refit

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: CTM v1, exact blob 08c224ae24e6b444567706e1dab0fd0fc9baace7.
Source: notes/actual_copied_transition_minorant_and_posterior_refit.md.
Verdict: **NO_GAP_FOUND for the actual-law comparison at a positive copy floor and its homogeneous risk/refit consequence.** No zero-copy overlap or closing current is established.

## 1. The pointwise kernel input

I read CTM in full and re-read the complete exact TGL source
e667ac43b34b61b50d2e313fbb5fff8040d355d8. Its TGL7 is a full-mark
pointwise absolute paired-difference bound, and TGL8 is the required
small-mark odd first-difference bound. Both use the unchanged TBC
copy kernel and have right side C k_tau/tau.

For the Student natural row, the small even part is bounded, the
small odd part is bounded by C|w|, and the full large-mark rate is
uniformly bounded. These are the precise hypotheses needed below.
No source derivative or continuity modulus is used.

## 2. Reconstructing the subsolution calculation

With b_r=tau+a-r and F_r(x,v)=k_(b_r)(y-x-b_r v), the explicit
r derivative of the ballistic center cancels v dot grad_x F_r.
The derivative of the actual copy is the focal symmetric generator
with increments b_r w. The physical focal generator retains the
actual natural row, including its odd compensated action.

On the unit mark ball, even pairing and the odd first difference
are bounded in absolute value by C F_r/b_r using TGL7--8. The
tempering factor in TGL7 is bounded below on that ball. On its
complement, physical gains are nonnegative, physical losses are
at most C F_r by the full natural large rate, and the absolute
copy action is bounded by C F_r/b_r. Since b_r<=1, this proves
CTM5 with the claimed sign.

This is legal directly along the focal semimartingale. On every
positive b strip, the copy and its needed derivatives are bounded,
the compensated small-mark remainder is integrable, and the
large-mark action is integrable. The cancellation is made before
estimating the kinetic transport; no global first moment of an
unweighted large velocity is silently required. Localization
and then the integrable generator bounds give the stated
distributional differential inequality for m(r)=E F_r.

Integrating 1/b_r from 0 to a gives log((tau+a)/tau).
Consequently m(a)>=(tau/(tau+a))^C m(0), exactly CTM6.
The proof is valid on each supplied actual martingale law with
the displayed row; it does not claim uniqueness for arbitrary
Borel coefficients.

## 3. The separate event check

At a small physical cutoff ell, the correct remaining drift is
the integral over |w|<=ell. The compensation over ell<|w|<=1
must be subtracted. Its bound C ell^(2-sigma) and the small
martingale bracket bound C a ell^(2-sigma) agree with the
displayed check when ell=tau^(1/sigma) and a<=A tau.

One can realize the large proposals with a deterministic
dominating clock and the remaining small noise independently
at the classical constructed stage. On the event of no large
proposal, the conditional small-law estimates still have
the same structural bounds. This check is not needed for
the all-a theorem, which already follows from the subsolution.

## 4. Actual two-color loss and source mark

The pointwise lower kernel inequality integrates separately
against each original color and any unchanged observed birth
coordinate. If rho_i>=c sigma_i for both colors, testing the
actual rho posterior under sigma gives

    B(rho)>=c Loss_(u_rho)(sigma)
           =c B(sigma)+c int sigma |u_rho-u_sigma|^2.

This is the exact quadratic refit identity, with the correct
prior on the refit term. It applies to the immutable binary
label; it is not an unproved comparison of two independently
chosen live fields.

For a genuine critical SAC receiver, the selected set
|w|<=C0 ell has fixed positive mass. At bounded a/tau, its
focal shift is bounded by a structural multiple of the copy
scale. The relative score compares the translated copy
kernel pointwise. Integrating that positive submeasure
therefore gives the last assertion of Section 4 while
retaining the full physical continuation.

## 5. Remaining scope

The factor in CTM6 is a power of tau/(tau+a). Repeated
comparisons alone give the generic power clock already known
to be insufficient for LFB/GAC. Selecting ages of order tau
from an exponential source of mean M tau has weight of
order 1/M, so no uniform contraction is supplied in that
large-age regime.

The copy floor stays strictly positive in every calculation.
Thus CTM neither contradicts the saved zero-copy endpoint
examples nor supplies spatial occupation regularity. The
connection between its refit debit and the unpaid signed
physical/source current remains an explicit obligation.

The original Hölder target remains unresolved.
