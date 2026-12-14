# Review of the weighted carrier and its exact cross-term payment

Date: 24 November 2026 UTC. Reviewer: `/root`.
Review type: independent-author reconstruction in the continuing shared
context; the reviewer proposed part of the carrier formulation. This is
not blind review or formal verification.

Exact candidates:

- WCM38, `notes/transfer_weighted_carrier_moreau_exact_current_and_law.md`,
  blob `907571e07a7901c9c772233e6f7481659d82c686`.
- WCF38, `notes/transfer_weighted_carrier_cross_constant_floor_absorption.md`,
  blob `6f939d17c228490c3e347746d5bc92c228eb9db5`.

## 1. Variational interface and original law

The carrier is the pair of measures nu_i=v_i^2 mu, represented by
one-hot variational tags. It is not substituted for the physical law.
Off-target source slots vanish by monotone truncation. The canonical
active source equation has right-hand side one at every insertion
phase, including a phase outside the support of the original tag.

Differentiation with respect to an inserted tag gives
Phi_i=c[(1-p)(J_0+J_1)+p C_i+k(1-t_i)^2]. The common base derivative
contains BOTH output powers. Pointwise Young and the scalar quadratic
minimum give Phi_i>=1; t_i<=1 and J_i<=1 give Phi_i<=c(2+k).
Thus the exact gap has raw test sum v_i^2(Phi_i-1) and nonnegative
material gradient 2v_i(Phi_i-1). Its degree-one identity and one
literal covariance derivative are consistent with the original
variational formula.

Directly expanding Delta(v_i^2 h_i)-2v_i h_i Delta v_i gives both
versions of W9. The receiving weight cannot be replaced by the sending
weight without the stated cross. For distinct old/new active colors,
the cross expansion reduces exactly to r^2 h_i+r'^2 h_j'>=0.

The fine upper bound W18 retains the power p on the literal carrier
Brier overlap. Its claimed numerical fine age remains conditional on
the exact native support/height hypothesis. The coarse two-atom formula
is an actual scalar minimization at entrance, not an evolved-cohort
replacement.

The fixed-stage actual-law adaptation uses auxiliary weights v_i^2+zeta
on every trial prior. This cures the otherwise missing trial-prior
positive-mass premise. The ORIGINAL two source constraints imply W22
for every feasible physical law; those constraints and the stable
background are unchanged during the zeta limit. The raw value-gap
argument passes optimality on the resulting positive band, rather than
claiming convergence of pointwise selectors. The inherited QSL/SLO/RFL
compactness, uniqueness and occupation interfaces are accepted in their
explicit fixed-stage, finite-controlled-annulus, positive-age scope.
This review does not re-prove all those inherited existence theorems.

## 2. Constant-floor identity

Translate the Gaussian output in Phi_i(z+h). The joint receiving loss
is L_i(t_i(z+h),f(y+h)) against the OLD K(y-z)nu_i(dz). The source
linear term cancels by its source Euler equation and the output linear
term by the output Euler equation. These cancellations require a
constant source row; WCF does not use them under a variable q.

The stated absolute integrability bounds are sufficient for both Euler
terms. In particular the potentially negative-power output derivative
integrates to 2(1-p)P f_i before it is paired with bounded Delta f_i.
The monomial t^m f_i^(2-m) is jointly convex: its Hessian determinant
has positive factor m(m-2), since (m-1)^2-m(m-2)=1. The two quadratic
terms therefore leave precisely (1-p)|Delta f|^2+k|Delta t_i|^2.
This proves F4-F5 with the stated normalization c.

The bound |Delta sum f_i^2|^2<=8|Delta f|^2 and Gaussian Jensen give
D_J<=8D_f with the ACTUAL carrier nu. No full-mu estimate is substituted.

## 3. Full-row allocation

The H-response cross uses |H'|<=2k. Cauchy spends theta of the exact
full-q source Moreau square and at most (4c k/theta) times native
energy. The common-J cross costs c(1-p)k native energy and
c(1-p)a(Delta J)^2/k. After q<=b_floor, the latter is a carrier
Dirichlet form, controlled by the allocated constant floor through
D_J<=8D_f.

For k>=16 b_floor/a_0 the floor retains half its output-decision
reserve. Expanding only the q_1=q-a_0 portion by F13 yields F14.
The q_1 relaxed term stays signed; the q_1 power Bregman remainder,
(1-theta) of the FULL-q Moreau square, half the allocated output
reserve and the native receiving square are each counted exactly once.
The allocated a_0 power remainder is not claimed again as unused.

All calculations can first be performed on symmetric annuli. The
fixed-stage smooth canonical values handle the small marks, bounded
increments handle the actual far marks, and the nonnegative constant
floor identity controls its retained forms. No Gaussian exponential
likelihood bound is integrated against an untruncated stable tail.

The only added history cost is C_theta k(G0+2D), using the original
native energy ledger on this objective's actual source-feasible law.
There is no gray feature, extra copy, or terminal-age error in F14.

## Verdict and unresolved step

**NO_GAP_FOUND** in WCM38's declared interface scope and WCF38's exact
full-row cross-term payment, subject to the inherited actual-law inputs
specified above. No enhanced reserve, constrained-selector comparison,
or bound for the signed q_1 source-carrier covariance has been proved.
In particular the bounded material price does not bound the raw source
constraint's dual multiplier. These results are auxiliary and leave the
authoritative Hölder target open.
