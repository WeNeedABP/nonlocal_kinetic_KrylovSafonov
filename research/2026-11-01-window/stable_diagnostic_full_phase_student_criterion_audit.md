# Independent audit of the full-phase Student current criterion

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_full_phase_student_current_criterion.md`,
Git blob `c04018852956525ae2e3234ac7f805368ff7bce0`.
Verdict: **NO_GAP_FOUND in FSC1--5 as a conditional criterion**.
Its signed current premise remains unproved.

## A. The payments use scores, not independent coordinate temperatures

For the 2d-dimensional Student density with
A=diag(S^2 I,R^2 I), the normalized score and relative Hessian are
bounded by dimension constants. Restricting their arguments to
physical v directions gives constants depending on R alone. A
velocity translation has normalized length |w|/R, so polynomial
moderation is also independent of S. TSO's state and finite A tests
therefore retain their constants. PRV contracts under any common
positive observation and makes no independence assumption between
the coordinates of its observation noise.

PSR's mixture calculation likewise uses only the common bounded
normalized score. It applies with D=A and yields the stated current
and heat perturbation costs. For S_j=a_j^(3/2) and
ell_j in [a_j,2a_j] these are O(K_ell/ell_j), hence O(1/h).
The additional Gaussian bases can be removed at fixed S_j as in PSR.
The finite-clock deletion/survival identity is FWC's actual one;
this change of kernel creates no new label convention. Choosing
S_j before the good lag avoids the exceptional-slice issue.

## B. The current split has the correct sign

RCA's integrated resolvent score matrix is symmetric, so its
Student-noise transport current is
P_A=-partial_(JA+AJ^T) F, with any additional Gaussian fixed.
The Gaussian noise current is
P_G=Sigma_vx:I_xx+Sigma_vv:I_vx. Consequently
P_phys=P_A+P_G=P_A-Q_G, exactly as in FSC2. The sign of Sigma_vx
is negative for future ages. GHC and the bounded-prior remainder
payment compare Q_G with L_tilt-L_v, as claimed; this comparison
does not manufacture an extra favorable entropy dissipation.

## C. Weak lower semicontinuity is sufficient

The velocity marginal of the full-phase Student is the same degree-
three p_R. Its weak limit as S decreases is delta_0 in x times p_R
in v, regardless of the surviving information in the scaled x noise.
Coarsening the clock BEFORE taking a lower limit decreases perspective
entropy. The coarsened physical base pairs converge weakly on time
and phase space to the required rational-velocity pair. The clock
Gaussian tends to zero in probability, and bounded fixed-h population
weights justify the same weak convergence without an unjustified
fiberwise entropy convergence assertion.

The actual old terminal perturbation, recent attenuation and future
remainder have vanishing total variation at fixed h. Thus the
coarsened Doob pair has the same weak limit. Measure-level lower
semicontinuity of the convex perspective proves FSC4. This is the
correct direction for the contradiction, even if the limiting labeled
experiment retains more information than its weakly visible pair.

The initial BV right trace is exactly the FCC trace argument and
tends to zero. The final trace is nonnegative. Integrating FSC1,
then applying the assumed signed upper bound and FSC4, yields the
h-uniform original rational entropy bound. No current limit or
equality of diagonal entropies is needed.

## D. The natural-cutoff separation supplied by SGC

Independently audited SGC (`99c20e1abeb76e862df0aef85bb82006cb25defb`)
gives a further optional interface. Restrict the same master clock
to Q_j=Q0 a_j^(2/sigma), choose the same fixed S_j=a_j^(3/2), and
then choose ell_j comparable to a_j from the good-lag sets. All FSC
bounded-score error estimates remain valid, since the first-q moment
has only decreased. SGC gives

    integral E P_G,j ds <= C_T,R ell_j^(2/sigma-1) ->0.

Therefore a signed upper bound on the Student part P_A alone WOULD
suffice for this natural-cutoff variant. This does not assert such
a bound. In particular the exact shear endpoint cost still scales
as inverse shear-interval length, and a macroscopic interval with
comparable covariance requires a genuine spatial observation scale.
The fixed-h fine criterion is not obtained from that coarse scale.

## E. The fixed-master-clock Student-only criterion

Extended receipt: FSC `e2f1b6e1ec7e9d3aa903be0b375acf6f4faf0323`.
Its new FSC7 is correct. The L_v in the approximate GHC identity is
exactly RFS6's ordinary common vertical heat loss with the actual
Doob prior held fixed. It is nonnegative and bounded by C_R q N
through the uniform velocity Fisher bound. The other common loss
L_tilt is nonnegative. Therefore

    integral E P_G <= integral L_v+integral |e|
                         <=C_R,T c1 N_*+C_T/h.

This uses only the finite first-q moment of the fixed master clock
and the already proved PSR response estimate. Thus at the O(1/h)
precision of the criterion, an upper bound for the signed Student
shear current alone suffices even without the natural cutoff. The
natural-cutoff SGC estimate is a stronger vanishing payment, not a
necessary hypothesis for this reduction. Neither version establishes
the remaining Student current upper bound.
