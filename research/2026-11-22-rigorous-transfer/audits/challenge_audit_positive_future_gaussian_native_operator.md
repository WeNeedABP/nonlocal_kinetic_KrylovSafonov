# Independent audit of PFG35 positive future Gaussian operator

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

CANDIDATE_VERSION: `notes/contact_positive_future_gaussian_native_operator.md`,
exact Git blob **70f5a003244a5d8be71aa93970a6dee3be947d35**.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete reconstruction of the frozen
source after the reviewer's full NVO35 and KVO35 audits. The positive
matrix and conditional-Gaussian calculation were authored by the
contact agent; this reviewer did not co-derive them before receiving
the source. The final sigma<1 fidelity refinement uses SBV35, which this
reviewer authored and previously communicated. This mixed provenance is
retained explicitly.

SCOPE_CHECKED_AND_NOT_CHECKED: true-source localization and test-extension
tail error, Gaussian domination, receiving versus starting derivatives,
positive local matrix, conditional-Gaussian Hessian payment, fidelity,
energy, and limit order. No adjoint equation for a, posterior identity,
or communication theorem is checked or asserted.

VERDICT: **NO_GAP_FOUND** in the written auxiliary scope.

ISSUES: no repair requested.

## 1. Legal test extension and actual-source payment

The extension agrees with the original G at every live source and for
all declared finite receiving velocities at its live bases. Thus its
material derivative at live sources is unchanged. A paired increment
of H-G there can be nonzero only if a true receiver leaves the agreement
ball. Since H,G are bounded, the full tail integral is at most
`C(R_tail-R_live)^(-sigma)`. The same argument after the elementary
squared triangle inequality gives the E_H bound. This modifies a test,
not the jump law or terminal receiver.

A compact smooth extension has a finite global bound for |YH|,J_H,E_H
on the stated interior calendar strip. KVO's true physical continuation
error can therefore be used there only through B_stage times its mass.
The virtual completion tail begins at T and contributes nothing to the
output strip. The age average over [h,2h] is dominated by a structural
multiple of the probability resolvent; this accounts for the sole 1/h
in P7. No further inverse mesh enters its source budget.

## 2. Gaussian geometry and exact transport orientation

The covariance P5 equals the law of

    eta ~ N(0,epsilon r^2 I),
    xi=s eta+zeta,
    zeta ~ N(0,epsilon s^2 r^2 I), independently.

Its scaled eigenvalues are uniformly positive for s/h in [1,2]. Taking
epsilon small makes its largest covariance no greater than that of a
Gaussian subkernel dominated by the reference P_s; Gaussian density
comparison gives P6 with structural constants.

At fixed s, `D_s=D_v-s D_x` differentiates only the receiving velocity
in the argument of H. The sender material derivative differs from
receiver YH by `-eta.grad_x H`. Gaussian integration by parts yields

    E[eta.grad_x H]
       =epsilon s r^2 Delta_x q_s
                     +epsilon r^2 div_x D_s q_s
       =epsilon r^2 div_x D_v q_s.

This confirms the PLUS sign in P9. No derivative of s or h is taken
when applying Y to q_s.

Expanding P10 gives

    K=Y+epsilon s r^2 Delta_x
          -epsilon r^2 div_x D_v+(epsilon r^2/s)Delta_v.

The cross coefficient is twice the off-diagonal matrix block, so P11
has block `-(epsilon r^2/2)I`, exactly as stated. After scaling, its
matrix is [[1,-1/2],[-1/2,1]], with eigenvalues 1/2 and 3/2. It is
strictly positive in ordinary phase derivatives.

## 3. Most fragile step: the conditional receiver Hessian

Conditioning eta on xi gives mean xi/(2s) and covariance
`(epsilon r^2/2)I`. Split that conditional covariance into two equal
halves. Apply the NVO sender Hessian estimate to the INNER velocity
Gaussian, whose scale is a fixed multiple of r, and retain the OUTER
conditional average of J_H. Taking the trace costs only a fixed factor d.

The surviving joint Gaussian has

    Var xi=2 epsilon s^2 r^2 I,
    Cov(xi,eta)=epsilon s r^2 I,
    Var eta=epsilon r^2/2 I+epsilon r^2/4 I
           =(3/4)epsilon r^2 I.

Thus it is exactly C'_s in P15. Its scaled determinant is 1/2 and its
largest eigenvalue is no greater than that of C_s, so the same small
choice of epsilon allows reference-kernel domination. This proves the
pointwise P14 with original full J_H, not a local receiving cutoff.
Multiplication by epsilon r^2/s leaves the factor
`C r^sigma/s=C h/s`, which is bounded. Hence the actual-source age
average pays P16 at D_* with no alpha/h term.

## 4. Fidelity, gradient energy, and subcritical L1 refinement

Jensen and Q_s<=C P_s transfer KVO's full reference feature variance to
P17. Gaussian derivative scores in the starting variables have weights
s^(1+1/sigma) in x and s^(1/sigma) in v. The starting velocity changes
both coordinates of the kinetic mean; the covariance P5 includes this
coupling, and the resulting intrinsic Fisher norm is bounded. Subtract
G(z) only as a numerical constant under the zero-mass differentiated
kernel. Integrating the resulting pointwise square estimate and dividing
by s comparable with h gives P18. The positive matrix comparison P12
then gives P19.

For sigma<1, the original full physical variation action is paid by
SBV35. The stopped pathwise variation inequality and the same live
Campbell factor used in KVO give an L1 reference endpoint discrepancy
of order h times that action plus the one physical-exit probability.
Q_s domination preserves this bound. Thus P20 follows without any
additional heat-kernel derivative claim.

## 5. Order and exact remaining gate

Choose alpha, its legal growing live box and own-height guard, then the
larger finite receiving agreement radius so the explicit tail debit is
o(alpha). Choose the classical approximation after these boxes, and h
after its finite B_stage so h B_stage=o(alpha). The radius-independent
original height source allows this order. The actual laws retain every
full-tail receiving value throughout.

The result supplies a positive local operator acting on q_s, an
O(alpha) source integral under a0, and its O(alpha) local gradient
energy there. The actual auxiliary carrier remains a nonlocal-law
occupation and has NOT been shown to satisfy the adjoint equation of
that operator. This audit does not replace that missing equation or
identify q_s with an observed posterior. The stated full-target gate
therefore remains open.
