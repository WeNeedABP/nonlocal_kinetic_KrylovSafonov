# Independent audit of the conditional hinge Gaussian closure ledger

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.
Identifier: **HGC28-A-product**, version 1.
Verdict: **NO_GAP_FOUND in the conditional implication.** HGC11 remains an unproved mathematical premise; this audit does not establish it or the target.

## Frozen source and load-bearing inputs

Candidate: `notes/receiving_conditional_hinge_gaussian_closure_parameters.md`, HGC28 v1, blob `d556e8392e794dd2b93f87667571e98fc1be79d0`.

The reviewer reconstructed PKC28 v2 (`1a2f08e4b985937f2b112bac7dd6f3323ccc9841`) as its author and separately read the complete RHI28 v1 (`7b8cb6108da54d0dbe763823c233e2c02f381f58`) used here. RHI has independent audit `d8097c88e0ec4f3275ecc2d448f3566360e0f30e`. The present audit checks their exact interface and every parameter/weight in HGC.

## Checks

1. CPB's actual row bounds are lambda_0=lambda/2 and Lambda_0=Lambda+lambda/2. Substituting these into PKC gives exactly the stated C_*, p, gamma and covariance amplitude. The row and initial prior remain common to all Gaussian horizons; changing the deterministic free chart is not a new law.

2. The chosen fine age has velocity width a fixed structural multiple of L^(-K_f). With K_f=4 and delta=alpha log L, the sharp modulus has the required strict gap for small alpha: the logarithm of the Gaussian-noise cutoff contributes only O(log log L), whereas the useful gap has size K_f alpha log L. Enlarging M or B_0 changes only fixed constants and eta's coefficient. It does not alter the interval length. Consequently all RHI small-parameter and stopping inequalities hold once alpha is sufficiently small.

3. The actual output derivative beta is bounded by p epsilon^(p-1) without a Gaussian-floor factor. This remains true for raw, unbounded losses: beta is the scalar coefficient, whereas the full population derivative is beta times the explicitly retained loss. At fixed j the latter is finite; RHI's actual weighted overshoot bounds are what justify its classical limit.

4. HGC8 is the exact same-output product-generator decomposition. The current active decision is held fixed while the physical generator acts, so it is not replaced by the shifted output's decision inside this formula. The nonnegative central-sender arriving term may be kept combined; an absolute commutator estimate is not presumed.

5. RHI's uniform lower drift gives HGC9 with the displayed error. The literal choice R=N+err is nonnegative and spends the native term exactly once. The separate frozen PKC covariance reserve has already been spent in the declared clock. Importing another version of it would require a new identity, as the candidate correctly states.

6. The true receiving term has the required measurewise domination by one horizon-independent original receiving measure, multiplied by p epsilon^(p-1) and the true supremum loss. This is stronger than a collection of bounds on horizon-dependent totals and is precisely what Tonelli needs. Initial middle kills have zero debit; initial opposite-endpoint kills have the positive-alpha-power bound. The separate loss of original coarse core mass is O(alpha/g)=O(1/log L), as retained in the initial face.

7. Since r=T-t, the derivative of r^(-gamma) is +gamma r^(-gamma-1). Thus HGC12 has the correct sign and exact weight. Integrating a fixed source/receiving time against the horizon yields a bounded integral for gamma<1. The resulting paid terms are exactly p L^[b_pad(1-p)] times alpha/log L, alpha, and sqrt(alpha)/log L, all of which tend to zero. The fixed-alpha classical and true-box limits remove h_j and the j-errors before this asymptotic comparison.

8. The expanded decision range does not improve the immutable-bit optimum below min(P0,P1): decisions below zero only increase the high-bit loss, and decisions above delta only increase the low-bit loss. Thus the coarse comparison and positive core bound are valid uniformly for T in its fixed compact interval.

9. RHI11's raw bad-phase loss has rate L^(-M beta/2), including its overshoot weight after division by delta. HGC3 puts this and the independent Gaussian-noise tail below L^(-b_pad). The output padding contributes the same L^(-b_pad p) power. Multiplication by the fine integrating factor yields exponent sigma K_f gamma-b_pad p, which is strictly negative under the stated b_pad choice.

10. HGC11 is exactly the one additional signed-current hypothesis used in the contradiction. It is neither inferred from favorable fixed-loss drift nor replaced by endpoint continuity, a source mass-power estimate, or a branchwise estimate. Given that premise and the original sharp-failure reduction, the positive coarse term contradicts the vanishing fine term with every other displayed debit paid.

## Scope and an elementary parameter observation

The audit does not prove HGC11, the actual differentiable-envelope limit for its signed cross term, or any unrestricted Holder result. The premise includes the genuine full even-row source, the once-retained native reserve, the same prior, and the original stop.

The choice gamma<1 is a convenient strong version of the ledger. For the ALREADY PAID errors alone, any fixed finite gamma would still be harmless at r_f=L^(-sigma K_f): bounding their horizon weights by a fixed power of L preserves their positive powers of alpha. One could then increase b_pad, M and B_0 to beat the fine factor. This observation does not prove the signed-current premise for a larger gamma and does not justify changing the candidate's normalization. It simply records that literal zero middle-gray debit removes the earlier obstruction coming from weighting a total O(1/log L) gray mass.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
