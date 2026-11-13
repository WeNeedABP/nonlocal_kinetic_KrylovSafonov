# Independent audit of the fixed-test transport / temporal-variation scope comparison

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Audited source: HOS v1, notes/fixed_test_transport_and_time_variation_occupation_scope.md, exact Git blob 30540a481d01ca06249b6ce395ea15f85ecc9082.
Verdict: **NO_GAP_FOUND in the stated scope.** This is an interface comparison and an explicitly non-native norm diagnostic. It is not an occupation theorem, a counterexample to the target, or a claim that an additional native estimate is impossible.

## Exact inputs inspected

I fetched and read the complete exact HOS source and both complete cited inputs:

- HWT v1, notes/fixed_test_weak_transport_of_harmonic_receiver_average.md, e0c75d92c3274517b99dfc30d701f093e1a222b4.
- OST, research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md, c5797a8b33d7d6c8c57eddc1f406e256dc3e7277.

The present audit reconstructs the comparison and the elementary diagnostic. It does not replace the existing independent HWT audit or independently reaudit every historical input behind OST's velocity concentration theorem.

## 1. The occupation interface is quoted with the correct measure and norm

HOS1 is precisely OST3 for a scalar projected position after subtracting a fixed linear time slope. The velocity partition retains all actual large jumps and bounds the number of monotone blocks by the small-martingale bracket and the actual large-jump count. HOS correctly states that physical time is erased in this estimate and that in higher dimension it concerns only one spatial projection.

For HOS2, if s(y) is the specified BV representative's temporal supremum, then
s(y) is at most phi(0,y) plus its temporal variation, so its spatial integral is at most A_phi. Applying the inherited small-set estimate to {s>a} and integrating a from zero to M gives exactly the factor M^(1-theta) A_phi^theta/(1-theta). Thus the needed variation is absolute, integrated against Lebesgue measure in the spatial variable. Neither a signed distributional pairing nor variation integrated against the actual phase population is the norm appearing in that argument.

The original even-law assumptions of OST and the natural-law formulation of HWT remain distinct. HOS does not claim that either law can be substituted into the other without the required law-transfer argument.

## 2. The new weak-current estimate has its stated restricted use

HWT3 retains the difference potential at both endpoints, the true first-source term, the full jump cross term, and the U-squared generator term. HWT7 retains the exponential ground-state path weight and its cancelling reaction. Its test constants depend on the selected test and its drift and bracket bounds.

HWT10 pays an endpoint only through the prescribed horizon integration. HWT11 is a signed transport pairing. HWT section 5 fixes an endpoint-selected dictionary member along each entire characteristic and expressly does not permit arbitrary time-active switching.

Consequently all four missing passages listed in HOS section 2 are material. In particular, taking a supremum over temporal sign tests would require new control of their derivatives or switching terms. Passing from the actual phase population to a Lebesgue spatial variation norm would require a new domination or trace theorem. Separating the transport derivative into its time and spatial parts is also not contained in the fixed-test statement.

This comparison does not exclude a future proof using the actual harmonic, reset, or source structure. It only records that the two already-proved interfaces do not compose directly.

## 3. The oscillation diagnostic is correct and deliberately non-native

Take nonnegative nonzero smooth compactly supported chi and psi as in HOS, with a_n=1/n and N_n=n^3. The function
f_n(t,x)=a_n chi(t) psi(x)(1+sin(N_n t))
is nonnegative, bounded by C a_n, and vanishes at both temporal endpoints.

For any fixed smooth compact phase test b, integration by parts in t and x has no boundary contribution and gives the displayed signed transport bound C_b a_n. The compact support of b controls the factor v in the spatial term. Since f_n is independent of v, every physical velocity increment of f_n is zero, so its velocity jump energy is exactly zero for every admissible row.

Its temporal derivative has the main term a_n N_n chi psi cos(N_n t), while the cutoff derivative has L1 norm at most C a_n. The reverse triangle inequality therefore gives the first lower bound in HOS4. On a fixed subinterval where chi is bounded below, the integral of |cos(N_n t)| has a positive lower bound independent of all sufficiently large n. Hence the integrated temporal variation grows at least as c n^2-C/n and diverges.

These properties establish the failure of the asserted generic norm implication. The example is not a native harmonic receiver average and is not claimed to satisfy the target equation or the complete native source/fidelity/work conditions.

## Audit conclusion

The source accurately separates a useful signed fixed-test transport payment from the absolute, Lebesgue-spatial time-variation cost required by OST15. Its continuation point is exact: retain HWT in its signed ledger, and prove an additional actual time-aligned trace or a replacement occupation interface before drawing a physical-time communication conclusion.
