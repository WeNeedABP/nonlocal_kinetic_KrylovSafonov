# Independent audit of spatial labels on the fixed spread prior

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS, including the shared-label band sum, full transport
lower bound, and fixed-label functional-analytic corollary.**

Audited source: `../notes/fixed_spread_prior_has_large_spatial_label_amplitude_budgets.md`,
SGL version 1, exact blob
`c414a368e1c51bd1165e8812ff0e9fffbb79ea84`.

This auditor independently reconstructed the finite-label band mechanism
and supplied the uniform-boundedness corollary during the derivation.
The source records that shared provenance. The complete saved proof
has now been checked as follows.

## 1. One label, all bands, and the exact denominator

The bins of width ell_N=m^(-N) carry one finite collection of iid
fair bits. A realization is fixed once for all ages. On a band with
ceil(N/2)+J_0<=n<=N-J_0, the old parent length is much smaller than
ell_N and the two relevant branch preimages are separated by a
multiple of h_n, much larger than ell_N. Changing to parent-midpoint
labels affects only parents meeting a bin boundary, with mass
O(delta_(n-1)/ell_N). Full convolution contraction pays this at both
amplitudes in the actual numerator while keeping the total denominator.

The two parent midpoints are in distinct bins, including on the
periodic circle, once J_0 is fixed sufficiently large. Their labels
are therefore independent at this particular comparison. No
independence between different ages or overlaps is required when
expectations of the band losses are summed.

For local labels a_0,a_1, the label is a_0+(a_1-a_0) times the branch
posterior. The constant and linear terms have amplitude-independent
complete-period averages, so the local gap is exactly
(a_1-a_0)^2 times the original circle gap, with its common mean
factor. Its expectation is one half of that gap. The old gaps,
endpoint strips, complete stable tails, graph limit, and real-line
wrapping are all paid through the audited GLB/CGL comparisons.
The geometric sum of the extra spatial label-boundary errors is
bounded independently of N. This proves the expected cN-C loss
and hence a deterministic single realization with that loss.

The optional balanced-color selection is also valid: its bad
probability is at most 4m^(-N), and the total loss of any bounded
binary realization on the selected bands is at most CN. Excluding
those realizations costs only CNm^(-N).

## 2. Smoothing the label preserves the finite-prefix conclusion

Periodic convolution changes the prior's label numerator in L1 by
at most the actual spatial label error e_N. The total density is
unchanged, so the bounded perspective pays O(e_N) at each amplitude.
Choosing e_N<=min(eta_N,N^(-2)) after N makes the full selected-band
error harmless. The same smooth label remains in force throughout
the prefix. A compact cutoff outside J changes no input label value.

## 3. Large full transport is unavoidable

For the periodic representative of the same input label, the
predictor H(Y) has squared error bounded by local variation on
[X-Ch,X+Ch] when the Cauchy noise has magnitude at most h. Integrating
uniform X gives Ch times the variation on one period. The entire
complementary Cauchy tail has probability O(h) and bounded error.
This proves Delta_H(h)<=Ch[TV_J(H)+1]. The compact representative
has the same prior label, so one may continue to use this periodic
predictor for its potential as well.

All selected positive bands lie below h_A of order m^(-N/2).
Their cN-C total is bounded above by the whole nonnegative amplitude
integral below h_A, which the variation estimate bounds by
Ch_A[TV+1]. This gives TV>=cN m^(N/2). Finally, for any common
temporal derivative a(x), the two velocities differ by D exactly,
so the sum of the two absolute transport derivatives is at least
D|H'| pointwise. Ground weights bounded above and below on the
fixed velocity support preserve this estimate. Zero velocity
square work does not erase this full-generator lower bound.

## 4. The one fixed measurable-label corollary

The source realizes every T_L on a single Hilbert space by using
one phase sample and two independent unit stable noises, scaled
measurably at each h. Conditional expectation is linear in the
input spatial label. The Markov relation from the fine to the
coarse observation gives

    E|E(c|Y_0)-E(c|Y_1)|^2
       =E[E(c|Y_0)^2]-E[E(c|Y_1)^2],

so ||T_L c||^2 is exactly the integrated amplitude gap. Each
operator from the Banach space L_infinity(mu_X) to this common
Hilbert space is bounded by sqrt(L), while SGL1 makes their
operator norms unbounded along a sequence of prefixes. The
uniform boundedness principle therefore supplies one fixed bounded
real spatial label with unbounded, hence monotonically divergent,
integrated loss. Constants are annihilated by every amplitude gap,
so affine normalization into [0,1] is legitimate. SPL independently
keeps its growth sublinear in the logarithmic cutoff.

No correction is required. All statements concern the same frozen
prior. The finite labels have explicitly large full kinetic work;
no small native source/work family or target counterexample is
asserted.
