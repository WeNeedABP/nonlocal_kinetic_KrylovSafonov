# Independent audit of the actual-clock spatial Krylov estimate

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Result: **NO_GAP_FOUND** in the stated one-dimensional nearest-neighbor
finite-activity scope, conditional on the explicitly inherited BMK theorem.

Frozen source: `regularization_lattice_clock_spatial_krylov.md` (LCK),
Git blob `3082050377f656297ae941eaa8c534b2b005c9ab`.
The complete local source and its complete quantitative input
`../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md` (BMK)
were read. BMK's proof was reconciled with the application, not claimed
as a new result. The audit does not extend LCK to the target stable row.

## 1. Stopping-time clock bounds

For a counting process with predictable total intensity between
`lambda/epsilon^2` and `Lambda/epsilon^2`, the conditional probability of
no jump for a duration `s` after a stopping time is at most
`exp(-lambda s/epsilon^2)`. One can derive this by the compensated-count
identity stopped at the first subsequent jump and Gronwall. The marked
first-jump measure is bounded by the upper marked intensity multiplied
by this survival probability. The same argument applies after the next
actual jump, conditionally on its entire available past.

This remains valid for arbitrary predictable feedback and external
randomness. It uses no conditional independence of future intensities.
For the second survival step, the deterministic test along the ensuing
flight is measurable from the first stopping state, sign and elapsed
time. Since there is no other velocity motion, its position is exactly

`x+v(s+u)+sign*epsilon*u`.

The two-time integral in LCK5 therefore follows. The transformation
`ell=s+u`, `y=v*ell+sign*epsilon*u` has absolute determinant epsilon.
The two signs cover disjoint halves of the wedge, up to null boundaries.
Thus the prefactor `Lambda/(2epsilon^3)` in LCK6 is correct. Its total
mass is `Lambda epsilon^2/lambda^2`, as independently checked by radial
integration in ell.

For a process originally specified only up to time one, all references
to a later second jump can equivalently use an extension with admissible
constant rate. Such an extension is already supplied in LCK4 and does
not change any occupation being estimated.

## 2. Actual births and the absence of repeated counting

For almost every target time with at least two past jumps there is one
and only one birth index `j>=1` for which the target lies in
`[S_(j+1),S_(j+2))`. Conditioning at `S_j` estimates that interval using
the two-flight calculation. This is a partition of occupation after
`S_2`; summing these expectations does not multiply the target mass.

The compensator formula is applied to the nonnegative deterministic
function of the POSTjump state. Its predictable form is

`F(s,X_(s-),V_(s-)+epsilon)+F(s,X_(s-),V_(s-)-epsilon)`.

The pre/post versions of `X_s,V_s` coincide for Lebesgue-almost every
source time. Bounding the remaining predictable intensity by Lambda
then leaves the OLD one-time phase law, as required in LCK8. The two
velocity shifts enlarge the wedge radius from `epsilon*ell` to
`2epsilon*ell`; the kernel and birth factors give `epsilon^(-5)`.
The occupation before the second jump has mass at most
`2epsilon^2/lambda`, including truncated waiting times. No density is
asserted for that exceptional piece.

## 3. The fixed BMK observation really covers all source times

Use BMK with maximum jump size `R=epsilon`, observation age
`h0=C0 epsilon^2`, and total horizon `T=1+h0`. Then its source-time
interval is exactly `[0,1]`. Both `T` and the extra velocity second
moment are bounded by structural constants. The fourth moment of the
lattice compensator is `a_s epsilon^2`, and its matrix is `a_s/2`, so
the stated BMK hypotheses hold with structural constants.

BMK is initially in characteristic coordinates. Returning the observed
law to physical coordinates at the SOURCE time s, and then projecting
by `x+ell*v`, maps the Gaussian direction `(-r,1)` to `ell+s-r`.
Consequently its projected variance is precisely

`2 a_* int_0^h0 (ell-u)^2 du`.

In particular the sign and lower endpoint in LCK11 are correct. Its
quadratic expression is comparable to `epsilon^2 (ell+h0)^2` for all
nonnegative ell, including ell much smaller than h0. On the doubled
wedge, the Gaussian exponential is bounded below structurally. Its
normalization therefore gives LCK12 with no loss depending on epsilon
or ell. There is no replacement of the true center `X_s+ell V_s` by a
center at the fixed observation age.

## 4. Projected interpolation and source-to-target time

For each fixed ell the shear `(x,v)->(x+ell*v,v)` preserves phase
Lebesgue measure and the velocity second moment. Splitting the velocity
integral at radius R gives

`g <= C R^(1-1/p) A^(1/p)+R^(-2) B`.

Optimizing gives the powers `2/(3p-1)` and `(p-1)/(3p-1)` in LCK5.
After raising to `q=(3p-1)/(p+1)`, their sum is one, so Holder in both
source time and space uses exactly the spacetime phase Lp bound and the
integrated second moment. The bound is uniform over fixed ell.

The dominated target density is then

`int_0^t C epsilon^(-4)(ell+h0) exp(-lambda ell/epsilon^2)
             g_(t-ell)^ell(x) d ell`.

For each fixed ell the translation `s=t-ell` and restriction to target
times below one can only reduce the source spacetime Lq norm. Minkowski
is applicable since q>1. The lag-weight integral is
`C(lambda^(-2)+C0 lambda^(-1))`, uniformly in epsilon. This proves an
Lq majorant of the actual regular occupation, and hence the positive
measure decomposition claimed in LCK2. There is no time-diagonal
restriction of a spacetime norm hidden in this step.

## 5. Scope retained

The proof applies to arbitrary predictable even scalar lattice rates,
including tag-dependent rates. It establishes uniform integrability of
ACTUAL spatial spacetime occupation, up to the explicit initial-clock
remainder. It does not establish absolute continuity of the full phase
law, pointwise heat-kernel bounds, fixed-time spatial estimates, or a
common component between every pair of feedback laws.

The affine two-flight formula fails in the presence of any unaccounted
velocity noise between the counted jumps. In particular it cannot be
inserted into the stable target while leaving an infinite small-mark
residual unchanged. LCK explicitly retains that limitation. The result
does show a real distinction from the deterministic-grid construction
HQC: ordinary-time lower intensity provides a two-variable receiving
kernel that the grid construction lacks.
