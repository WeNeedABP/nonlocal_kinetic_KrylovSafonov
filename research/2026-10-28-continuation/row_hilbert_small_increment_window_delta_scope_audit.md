# Independent audit of the small-increment-only Hilbert-window extension

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_hilbert_small_increment_window_delta.md`, blob
`21619e33406c5801c6a25e3ae020f9a68f6243cd`.
The initial version was `8ff9b3ba045d734c5e9d3c064c7d5ac3b7333a3b`; the
reviewed revision explicitly retains near-maximization accuracy tending
to one, while using only its lower bound of one half in the scale estimate.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction
of the complete delta note. The complete HSH proof was read for the exact
places where window assumptions are used. STF3's pair inequality and
tail normalization were checked against the previously inspected exact
STF source. EDH1 was read to verify the final coefficient-class inclusion.
No numerical or formal verification was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The new scale-selection argument and its
interface with HSH's inner and outer compactness proof; the claimed EDH
inclusion. The result remains dependent on HSH's other proof interfaces
(STF/STE/DSC, original-classical realization, HGC, LSP and EAD). This is
not a new whole-proof audit of those inherited theorems, nor an implication
obtained merely by citing HSH's original all-window theorem statement.

**VERDICT: NO_GAP_FOUND** for the proposed proof extension within this scope.

## Most fragile step reconstructed: selecting the original scale

Fix the parameters, including the factor bound `R` and row budget `B`.
Negating the asserted existence of a finite sufficient length means that
for every finite `L`, every positive exponent and every finite constant,
the corresponding uniform estimate fails in the small-window class.
Fix one sufficiently small `alpha` for the inner construction and choose
`L_j->infinity`. STF2 then gives arbitrarily large weighted same-time
seminorms inside the jth class. Their sizes may be prescribed after `L_j`.

Choose normalized data with weighted seminorm `S_j` satisfying HSI2.1
and all usual STF conditions. Choose near-maximizing pairs with relative
accuracy `1-epsilon_j->1`, eventually at least one half. The original
amplitude `A_j` is at most two, because interior continuity turns the
normalized essential solution bound into the pointwise bound there.
The selected pair inequality gives

    2 >= A_j >= (S_j/2)(r_j/b_j)^alpha.

Since the fixed boundary weight obeys `b_j<=C0`,

    r_j <= C0(4/S_j)^(1/alpha)
        <= [C0/max(C0,1)] exp(-L_j) j^(-1/alpha)
        <= exp(-L_j).

This is an absolute bound on the actual velocity dilation radius,
not just on its ratio to the boundary weight. No lower bound on `A_j`
or `b_j` is asserted or needed. Taking the relative accuracy merely
equal to one half would not suffice for the downstream sharp limiting
modulus; the reviewed version correctly keeps accuracy tending to one.

Under this deterministic dilation, the normalized central window
`-L_j/2<log|w|<L_j/2` becomes the original window with origin

    q0_j=log(r_j)-L_j/2.

Its upper log endpoint is at most `-L_j/2<0`. Thus the entire selected
window lies in `0<|w|<1` and is covered by HSI1.1. The factor pair is
chosen only after the classical datum, selected pair and deterministic
radius are fixed. This requires countably many ordinary choices, not a
jointly measurable selection in the continuum of window origins.

## Why the remaining compactness argument still applies

The factor pair shared across all original phase bases pulls back under
the same time translation, Galilean change and dilation as the original
coefficient. The increment factor remains deterministic in the new physical
time. Its norms remain bounded by `sqrt(R)`. If it was initially defined
only on the chosen window, extension by zero preserves measurability,
evenness and the bound. Logarithmic measure is dilation invariant, so
the normalized selected-window square error is still at most `B`.

HSH uses a single such factor pair for each inner classical input. For
every fixed normalized annulus `A_Q`, the central selected windows contain
`A_Q` eventually because `L_j->infinity`. The actual scalar-small-jump
cutoff equals the original coefficient on `A_Q` once `delta_j<Q^(-1)`.
Its possible loss of the square constraint below `delta_j` is irrelevant
to this fixed-annulus statement. HGC requires exactly these eventual
annular constraints and the uniform factor bounds. It therefore produces
the same global limiting remainder budget and deterministic time-dependent
increment factor.

The function-tail estimates in original-classical realization use the
full stable upper bound, intermediate growth and the amplified exterior
quantity `e_j->0`. They do not use a factor representation on large
original increments. The additional lower bound on `S_j` is compatible
with, and only strengthens, the usual blowup requirements. In particular,
STF's relation

    e_j <= (C/S_j)(R_j^orig)^(alpha-sigma)

still tends to zero; no unjustified pointwise bound on the original
amplitude is introduced. The growing cutoff, source-null-set, stopping,
overshoot and martingale-passage arguments therefore use unchanged inputs.

After completing this fixed-alpha inner construction, the outer sequence
`alpha_n->0` has the global Hilbert/remainder bounds required by HSH5.
Its extra Gram-control compactness, testing-channel correction and LSP
label argument are unaffected by where the original approximation windows
were situated. Thus the proof's new requirement is fully paid by the
displayed radius selection; it does not assume the strengthened theorem
in order to choose those radii.

## EDH coefficient-class inclusion

The inspected local source is
`research/2026-10-28-window/entropy_approximation_square_dini_holder.md`,
blob `b877ca02d1b0879ebef53d0604fc9ee180a67390`. EDH1 assumes one strongly
measurable Hilbert factor with uniform norm product `R_H` and a uniform
row residual bound

    integral_(|w|<1) |r(t,z,w)|^2 dmu_log <= D^2.

Balance its two factor norms by a fixed reciprocal rescaling, obtaining
separate bounds `sqrt(R_H)`. The same factor pair can be used on every
admitted small-increment window. Nonnegativity of the square integral
then gives HSI1.1 with `R=R_H` and `B=D^2`, at **every** length.
Consequently it also holds at HSI's unknown sufficient length. This
inclusion does not compare two unknown thresholds or require a numerical
relation between them. The bounded but otherwise unrestricted large-
increment residual in EDH creates no additional HSI hypothesis.

## Issues and repairs

The reviewed revision makes explicit that near-maximization accuracy
tends to one; this is needed to retain STF's sharp profile while using
one half only for the elementary radius bound. No material gap remains
in the new proof delta.

The hypotheses still fix finite `R,B` before choosing the sufficient
length. Stable ellipticity alone does not supply those approximation
budgets on arbitrarily long small-increment windows. The unrestricted
target therefore remains unresolved by this extension.
