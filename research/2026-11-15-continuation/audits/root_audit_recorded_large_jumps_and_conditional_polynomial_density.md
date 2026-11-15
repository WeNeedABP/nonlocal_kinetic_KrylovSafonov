# Audit of the recorded large-jump polynomial reduction

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** LHP version 3,
`../notes/lag_observing_large_jumps_restores_polynomial_density_but_loses_the_uniform_current.md`,
Git blob `47f27f763fd1cfae249dba6c43cf58dc963b0416`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review. `/root/lag_flux` wrote LHP; `/root` read the full construction,
reconstructed its corrected dynamics, moment argument, approximation,
source face, and finite-degree history current. The reviewer requested
the explicit auxiliary-noise domination used to justify removal of
history/Gram localizations. `/root/independent_route` separately identified
the need for the literal compact-position gate at the first birth; v3
includes it. Earlier bytes are preserved in `../versions/`.

**VERDICT:** NO_GAP_FOUND in the stated auxiliary construction and
conditional reduction. This is not a target proof or formal verification.

## Scope checked

1. The complete natural Q^g continuation is unchanged. The only new
   selection is the displayed causal first-birth gate and exponential
   receiving-velocity thinning. Product receiving velocity survives
   the gate because it depends only on birth time and position. NCM's
   compact two-color premise retains positive masses.
2. The actual count of |w|>1 jumps has bounded predictable intensity,
   hence is finite on every fixed strip. Subtracting the complete
   actual sums gives `dX^o=V^o dt` and the bounded-drift compensated
   small-jump equation for V^o. The original coefficients still see
   the original X,V, not a newly selected process.
3. The exponential test with time-dependent coefficient
   `eta+(t-s)xi` cancels transport. The remaining exponential generator
   is uniformly bounded using the original bounded canonical drift,
   the uniformly comparable small row and its finite second moment.
   The compact birth-position gate and the exponential birth velocity
   supply the required initial exponential moment. All large marks
   remain in the observed record and do not enter corrected-coordinate
   jumps.
4. Conditional on each nonzero history fiber, positive Gaussian and
   Y densities give a positive joint observation density and a positive
   finite Gram matrix. The conditional exponential moment follows by
   disintegration. The analytic-Fourier argument proves polynomial
   density in that fiber's L2 space. Conditional Bayes-risk convergence
   passes to the finite unconditional measure by domination by mass/4.
5. The original fine ballistic observation is recovered by adding the
   known record shift `sum (T-R_k)w_k`; the original birth time is not
   exposed. At literal birth the history is empty for both colors.
   The displayed product source kernel has a common positive compact
   lower bound for a buffered positive source age. Thus no history
   side channel removes the genuine source floor at birth.
6. The reverse large-record contribution is bounded above by the
   outgoing loss `E r_lg residual^2`, at most C E_N. Incoming longer
   histories have nonnegative minimized losses. Treating them as if
   they retained the old history's predictor would be incorrect; the
   candidate explicitly avoids that step.
7. At each fixed N and epsilon, derivatives and compact translations
   act boundedly on the finite-dimensional auxiliary polynomial space.
   After the actual substitution `(Z,Y)->(Z+tau w/epsilon,Y-w)`, Taylor's
   compensated second-order remainder and Cauchy--Schwarz give LHP13a.
   This yields global absolute small-current integrability, without
   any bound on conditional Gram inverses. It is exactly the needed
   domination for the localized finite-degree envelope calculation.

## Most fragile step reconstructed

The source and moment statements require a compact X at ORIGINAL birth,
not a bound on the old X_t. The complete original source may have
prebirth spatial tails. V3 now literally replaces its source by

    1_{S in [a,b], X_S in K_x} gamma r_e(v)
                                  m_i(dS,dX)dv.

This is a predictable source restriction with positive native mass.
The whole future remains. The corrected position therefore equals
this compact birth X plus the integral of a process with exponential
initial velocity, bounded drift, and bounded small jumps. Its exponential
moment proof is valid even though the uncorrected old X_t has the
polynomial tails proved in OST. Recording the marks changes what is
observed, not the paths or their tails.

For fixed degree, let `R(Z,Y)` be the actual residual polynomial after
freezing phase and history. Its L2 auxiliary norm is positive definite
on one finite-dimensional polynomial space. All needed derivatives and
translations have a bound depending on N,epsilon,H but not on its
coefficients or phase center. Consequently

    E_aux |L_sm R^2| <= C_(N,epsilon,H) E_aux R^2.

Integrating this bound over histories is legitimate even if their
regression coefficients have no uniform bound. This removes a possible
integrability gap in a bare appeal to Gram localization.

## Pointwise obstruction and limits of the conclusion

For `p_n(v)=(1-v^2)^n` at v=0, the first derivative vanishes and the
small row on `n^(-1/2)<=|w|<=2n^(-1/2)` contributes at least
`c n^(sigma/2)` to `-L_sm p_n^2(0)`, while `p_n^2(0)=1`.
The stated inequality follows directly for n>=4. Thus the complete
SPC/JBP pointwise bound cannot simply be reused after revealing the
large marks and removing their receiving form.

This example does not estimate the actual integrated minimizing
current. No degree-independent or useful noise-independent small-row
bound is proved in LHP v3. Its source-to-fine contradiction remains
conditional on such an estimate with the correct clock and limiting
order. The target remains unresolved.

## Exact supporting sources checked

- NLA v2: `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- NCM: `31486bd63d25acf9b11c776f089dc4fd977e7c5e`.
- JBP: `8435117a14ed78899841d99957ccb64c3d01d5e1d`.
- LFB v2: `c70dd6a3dca90da8b3718f11048982872a779bbe`.

This review checks the written use of these inputs; it does not turn
their native hypotheses into unrestricted statements for arbitrary
weak kinetic laws.
