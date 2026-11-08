# Independent audit: affine-tilt finite-height spatial coverage

Date: 2026-11-08. Auditor: /root. Verdict: **NO_GAP_FOUND in the stated proper-class theorem.**

Frozen source: `notes/paired_source_affine_tilt_finite_height_coverage.md` (AFC), Git blob `448f81212a4e3f201162317d8f4ff76edb663301`.

The complete source was read, and each quantitative step was reconstructed. The conclusion concerns original profile values under uniform off-contact full-curvature and velocity-potential time bounds. It supplies neither bound for unrestricted native profiles.

## 1. Affine normalization and essential-source coefficients

The even mollifier identity uses the full second difference at the source velocity, so receiving points outside `[-r,r]` remain legitimate. The two coefficient bounds are `eta_r<=C r^sigma |w|^{-1-sigma}` and `|eta_r''|<=C r^(sigma-2)|w|^{-1-sigma}` on their support. Their zeroth and first moments yield AFC6--7, including the factor one half. Taylor's theorem then bounds the normalized initial velocity potential on the whole receiver interval.

The affine subtraction is time independent. The displayed changes in `A` and `a` preserve the literal original `h`, its source, `A_t`, `a_x`, and `A_x-a_t`. For `sigma>1` the affine large tail is integrable and its original increment-even generator vanishes. The given `Phi_t` bound therefore propagates the normalized velocity bound without an unrecorded time-dependent gauge term.

Fubini, followed by continuity of the quadratic polynomial, gives the three coefficient bounds from an essentially bounded source. In particular, the first difference at `+/-r` gives `|A_x-a_t|<=F/r`; the second difference gives `|a_x|<=2F/r^2`. The proof does not evaluate the measurable source on an exceptional receiver section. Smoothness extends the polynomial coefficients to the full interior.

## 2. Time average and positivity

Integrating the exact relation `A_x=a_t+e` in time gives AFC14 with no bound on `a_t` separately. The function `H=a(T,.)-a(0,.)` is `2K`-Lipschitz. Consequently the remainder around `x_0` is bounded by `K|x-x_0|^2/T+E|x-x_0|`, as stated.

Nonnegativity at velocity zero gives `A>=-M`. Applying this lower bound at both spatial endpoints controls the unknown slope `H(x_0)/T` in both directions. Substituting that bound, and then using `|A_t|<=F`, gives exactly `A_*` in AFC18. No spatial derivative of the kernel or unproved pointwise control of `A_x` is used.

The two inequalities from nonnegativity at velocities `+/-r` bound both signs of `a`. Substitution gives `h<=2(A_*+M)` on the asserted box. The retained factors `ell^2/T` and `F/r` have the correct scale. No time-zero uniformity as `T` vanishes is claimed.

## 3. Seed, overlap and limitation

The initial receiving mean follows from the actual minimum's nonnegative weighted seed by bounding `|u-v_0|^{1+sigma}` on the fixed receiver interval. Its radius is chosen before the native limit. The affine term cancels in the symmetric mean, which supplies the initial normalized `A` bound.

For two profiles with uniform displayed data and overlapping propagated spatial intervals, their ORIGINAL finite values at the same point contradict the exact complementary sum as `alpha` tends to zero. This is stronger than merely proving endpoint overlap for this class and does not need a smooth or convex proximal graph.

The decisive extra premises remain uniform absolute full curvature at every stated off-contact receiver and the separated shape of the velocity potential. The theorem is a checked proper-class finite-locus result. It does not resolve the unrestricted target.
