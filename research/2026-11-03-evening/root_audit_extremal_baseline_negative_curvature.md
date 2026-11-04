# Independent audit of the extremal baseline decomposition

Date: 3 November 2026. Auditor: /root.
Candidate: counter_extremal_baseline_negative_curvature.md,
frozen Git blob 0874f4d23bef6391f1e64b4200b2ca564a5a7ff8.
Disposition: NO_GAP_FOUND in the stated auxiliary scope. This is an
independent written reconstruction, not formal verification.

## 1. The new extremal control and its closed constraints

For either immutable bit, Y=I+(1-2I)U has the same absolute centered
curvature as U. With l=lambda/2 and u=Lambda+lambda/2, the new finite
annulus choice satisfies (k-a)D Y >= (lambda/2)|D Y| on BOTH signs.
Its likelihood ratio is uniformly positive and bounded for each fixed
annulus, whose compensator mass is finite. The inherited TSC finite
change-of-law argument therefore applies. The proof recomputes moments,
overshoots and the decreasing clock on the new law; it does not pay
them by a likelihood constant that would diverge with the cutoff.

The two zero integrands (a-l)(D Y)_+ and (u-a)(D Y)_- are nonnegative
and continuous in the actual phase for fixed marks, with linear
dependence on the compact relaxed control. On each fixed finite
annulus, uniform continuity on localized compacts and the spare moment
give the claimed limit. This proves the extreme coefficient identities
only at strictly positive or negative curvature. A coefficient choice
at zero curvature is not closed under this argument, and is correctly
left unspecified.

The field-action identity then follows by multiplication: on positive
curvature the difference from l is zero; on negative curvature it is
Delta, where Delta=u-l=Lambda. The factor one half is the centered
generator convention. The inherited absolute raw-curvature budget makes
the full paired integral absolutely finite on the actual occupation.
An additional nonnegative limiting finite-variation clock is correctly
retained. Its continuity is the inherited TSC conclusion; no equality
of clocks is inferred from the curvature domination.

## 2. Source rearrangement and the coarse receiving estimate

Substituting (L_a-l L_nu)Y=-(Delta/2) integral(D Y)_- into
dY=dN-dA gives exactly B^l=-A+(Delta/2) integral(D Y)_-. Its total
variation is bounded by the sum of the two paid nonnegative clocks.
The martingale remains the actual controlled-law martingale. This
identity does not produce an additive physical evolution.

For a nonnegative clipped tagged deficit F, (D F)_-<=2F at the source.
Writing the raw deficit as F+R and applying the triangle inequality to
its two receiver values proves EBN10 with its stated factors. Integrating
over |w|>r gives the exact r^(-sigma) source factor. The two true receiver
overshoots are paid by the deterministic global range envelope and the
actual spare moment; the large-mark logarithmic tail is finite uniformly
when the growth exponent stays below a fixed fraction of sigma. This
does not justify sending r to zero or inserting a clipped principal
value at every source.

## 3. The calibration has the advertised signs and scope

For b(t)=exp[-a0*kappa_sigma*(T-t)], b'=a0*kappa_sigma*b, while
L_nu cos(v)=-kappa_sigma*cos(v). Hence U=epsilon(2+b cos(v)) is
an exact backward h=0 profile for a0 L_nu. Its centered response is
-2 epsilon b cos(v)(1-cos(w)), so the EBN extreme choice is u where
cos(v)>0 and l where cos(v)<0. Under this chosen law its drift is
epsilon*b*kappa_sigma*(a0-a_Q(v))*cos(v)<=0 on both regions.

A bounded positive scalar time change of a symmetric stable process
constructs that actual Borel row, including the symmetric truncation
convention. The upper stable maximum estimate gives probability at least
one half of staying in |v|<pi/3 on a fixed sufficiently short horizon.
On that event every mark in 1<=|w|<=2 has excess intensity Delta.
The compensator lower bound is therefore (Delta*q_J/2)T, independent
of epsilon. The full raw curvature is O(epsilon), and the actual jump
energy is O(epsilon squared), by direct integration of the cosine mode.
The source is decreasing and O(epsilon). These assertions all concern
the same controlled process and the same original classical profile.

The example has one small-amplitude color and lacks normalized opposite
anchors. It refutes the proposed generic implication from small field
action to rare excess activity; it does not refute the target, or a
comparison that genuinely uses the omitted sharp-family structure.

## 4. Remaining mathematical obligation

The excess small-mark response is paid only on the controlled law.
Replacing its future by the low additive baseline changes the occupation
where that response must be evaluated. Neither the exact field action
nor the finite-band wrong-color bound pays that changed source. This is
the surviving interface, and the candidate does not claim otherwise.
