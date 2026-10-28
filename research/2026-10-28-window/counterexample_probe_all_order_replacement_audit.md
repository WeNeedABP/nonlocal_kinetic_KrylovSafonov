# Fresh audit of the all-order frequency-dilated replacement obstruction

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** against the complete frozen source
`label_rigidity_all_order_replacement_obstruction.md` (ARO1--5),
`e64f66c8ba86dc2d9ed2bb1798ed6630f41fe3d7`.

This audit builds on the separate complete reconstruction of the fixed
LRO construction in `counterexample_probe_actual_replacement_audit.md`.
The dilation mechanism was sent to me by `/root/mixed_current`; I
independently checked it before reading ARO, including its all-order
exact-martingale calibration.

## 1. Frequency relocation and admissibility

The Mellin symbol calculation and Cesaro non-measure proof use only
0<sigma<2. Their integrability conditions are exactly sigma<2 near zero
and sigma>0 at infinity. Thus H_N=m(D)(F_N-1) has unbounded Haar L1
norm for every allowed order. Only the old inverse Fourier summability
had required sigma>1.

If n_N is the nearest integer to exp(j_N P), then its relative rounding
error is O(1/n_N), so |log n_N-j_NP|<=C/n_N for large j_N. Bounded M'
and its exact period imply

    sup_(l>=1)|m(n_N l)-m(l)|<=C/n_N.

Uniformity in l is valid: the same log-phase displacement appears at
every frequency. Multiplication by a positive integer preserves Haar
measure, so f_N(n_N v) has exactly the same L1 norm as f_N.

The inverse coefficients at frequencies n_N l have absolute sum at
most C n_N^(-sigma) sum_(l<=N)l^(-sigma), while their beta-weighted sum
is bounded by C n_N^(beta-sigma) sum_(l<=N)l^(beta-sigma). With the
fixed beta<min(1,sigma), both tend to zero for each finite N as j_N
increases. The first gives a uniform supremum bound; the second gives
a uniform global C^beta bound for the periodic extension. Simultaneously
C N/n_N can be made at most one. Hence all required bounds are
compatible, and the unit-isotropic output stays within one in sup norm
of the original divergent H_N(n_N v).

Selecting the Fejer index first and the much larger integer dilation
second is the correct order. It does not alter the fixed actual kernel
or actual law.

## 2. Actual budgets and all-order path scope

The additive symmetric stable-comparable process exists at every order
in (0,2). Each cadlag real path is bounded on compact time intervals,
so X_t=int_0^t V_s ds exists pathwise even when its expectation or the
full-tail first velocity moment does not. All tests here are smooth
bounded periodic functions, so their jump martingale formulas require
no full-tail first moment. The symmetric-truncation characteristic is
the appropriate zero-drift convention throughout.

Haar velocity modulo 2pi again makes the actual source L1 norm at most
two and gives the exact periodic energy identity. Uniform inverse-test
sup bounds therefore give actual energy O(alpha^2), source variation
O(alpha), range and C^alpha seminorm O(alpha). The pointwise adaptive
scalar lower bound is unchanged. Thus every fixed order admits
arbitrarily divergent weighted replacement along one fixed actual law
while these one-color budgets vanish.

## 3. Truncated symbols and exact martingales

In the bounded-jump variant the symbol-ratio error from the full
log-periodic ratio is O(|n|^(-sigma)). At the dilated frequencies its
total Fourier error is bounded by

    C N/n_N+C n_N^(-sigma) sum_(l<=N) l^(-sigma).

Both can be made small using the same freedom in j_N. No exact
periodicity of the truncated symbol is assumed. Positivity and stable
high-frequency asymptotics give the uniform nonzero-integer symbol
lower bound needed for the inverse estimates. The actual bounded-jump
velocity has all finite moments and a positive finite quadratic source;
full stable lower bounds beyond its retained ball are not claimed.

The absolute Fourier sum was deliberately made bounded before color
scaling. Consequently the backward exact-martingale terminal evolution
has scalar replacement at most C alpha: time integration supplies one
factor 1/psi at each frequency, cancelling the comparison symbol.
This argument is valid at every sigma and after bounded-jump truncation.

The result therefore removes the order restriction from the budget-only
replacement obstruction, not from a target counterexample. It supplies
neither two sharp anchors nor a nontrivial immutable tag, and its source
has no uniform pointwise bound. Its exact martingale modification again
has vanishing comparison error. An increment-dependent reference equal
to the actual k remains exact. Those limitations are stated explicitly
and are mathematically material.
