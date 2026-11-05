# Reconstruction of the finite-scale original-current reduction

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.

CANDIDATE_VERSION: `finite_scale_mixed_current_reduction_20261027a.md`
(FMC), frozen Git blob `4ac0802eb21c33818c6fdd9ceff8503a959f1e82`, read in full on this date.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction with shared
research context. The reviewer authored LCB, independently audited SFC,
NCA and GFP, and read the complete NBM candidate and its independent
reconstruction. The reviewer checked the original physical-current
formulas, the parameter order, and the fixed-horizon convolution equation
directly. This is not a blind review.

VERDICT: **NO_GAP_FOUND within FMC's stated original-law current-functional
scope.** There is no assertion of convergence to a binned process or of
control of its macroscopic colored covariance.

## 1. Truncation is applied to the smooth test, not to the actual law

The copy's relative first and second velocity derivatives, together with
boundedness of the hidden color, give prior-uniform first and second
derivatives of its posterior. The same bounds apply to the frozen-label
test `2F m-m^2`. Centering the increment by evenness therefore pays
|w|<r by its second moment, giving
`C epsilon^(-2/sigma) r^(2-sigma)` for h>=epsilon. Boundedness of the
test pays |w|>R by `C R^(-sigma)`. Both exponents have the required
signs for 0<sigma<2. These are functional estimates on the original
prior and posterior, so no process approximation enters them.

## 2. Stable-weighted bins preserve the needed cancellation

The compact annulus can be partitioned using finitely many small cells
on a Borel half-space section and their negatives. The centered test is
even in w. Its first derivative is bounded by C epsilon^(-1/sigma),
so its oscillation on either half of a bin is O(delta epsilon^(-1/sigma)).
For each hidden state, the actual stable-weighted mean a_j makes the
integral of k-a_j on its bin exactly zero. Subtracting the test value
at the chosen representative gives the stated error with the finite
stable mass of the annulus. The bin coefficients retain the original
ellipticity interval, irrespective of any discontinuity of k.

The choices occur in the correct order: first NBM pays the original
microscopic residual current; then the positive-horizon small and large
marks are paid; then the remaining compact annulus is binned. All chosen
cutoffs are fixed before alpha tends to zero. NBM's channelwise absolute
estimate dominates the absolute value of the summed physical current.
There is no application of NBM to a different binned dynamics.

## 3. The fixed-horizon transport correction has the stated sign

For the reflected standard copy, SFC gives

    partial_h k_h=L_(S_h)k_h,
    partial_h k_h-v_noise.grad_x k_h=A L_0 k_h.

Thus `v_noise.grad_x k_h=L_(S_h)k_h-A L_0 k_h`. Convolution of
`partial_t rho+v.grad_x rho=L_K^*rho` leaves precisely that copy
transport term when the observation velocity replaces the hidden
velocity. The original outgoing flux is exactly
`p_h a_h(t,o,w)`, with `a_h=E[k(t,Z,w)|O=o]`. Consequently

    partial_t p_h+v_o.grad_x p_h
       =C_(a_h-A)[p_h]+L_(S_h)p_h.

Both residual generators are nonnegative for A<=lambda. The current
uses the conditional average at the outgoing observed state; replacing
it by a point-sampled coefficient would be a different formula.

## 4. The colored conditional covariance cannot be discarded

The colored outgoing flux is

    p_h E[F k|O]
       =p_h {m_h a_h+Cov(F,k|O)}.

Evenness, smoothness of the observed coefficient, and the bounds on k
do not make the covariance zero. The original live-color cross term and
source also remain. The candidate records all of these distinctions and
does not promote the uncolored equation into a common observed equation
for the two colored branches. This is exactly the remaining finite-scale
reveal obstruction.

The derivative estimates degrade as h decreases, so fixed-horizon
smoothing alone does not provide a missing uniform macroscopic payment.
No unrestricted target conclusion follows from the audited reduction.
