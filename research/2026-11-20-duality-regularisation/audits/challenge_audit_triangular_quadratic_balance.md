# Independent audit of the triangular quadratic balance

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/root_triangular_quadratic_balance_and_inner_absorption.md`,
exact Git blob **c3d2ed820c3360dcb24e187763db23c14d3377d8**.
The complete candidate, TAF32, TDP34, DPW34, TCM34 and the source
positive-flux construction were read. Exact TDP and DPW versions are
independently audited in the companion files of this directory.

Verdict: **NO_GAP_FOUND in the declared original-forward-equation,
finite-age and explicit-cutoff scope**. The unclosed signed tail and
physical faces remain necessary obligations.

## Physical allocation and flowed equation

The original row is decomposed first as lambda_0 plus k-lambda_0,
with lambda_0=lambda/2. The inherited triangular observer subtracts
only b=lambda_0/2 of the original common vertical generator. Thus
lambda_0-b is a genuine remaining positive common action. The SFG
small flux and its positive tail belong solely to k-lambda_0; there
is no second use of the reserved baseline.

TAF's commutator and age generator give exactly
(T-partial_h)a_i=(lambda_0-b)S_0 a_i+Jcal_h a_i/h
+ div_v^2 B_i/2+tau_i+s_i. The changing R(h) occurs only in the
algebraic decomposition of the actual physical generator at that h.
Since a_i=K_h*mu_i does not contain R, there is indeed no missing
R derivative in this particular identity. A potential involving B_i
or rho_i would be different and is correctly excluded from this claim.

## Quadratic identity and all signs

The exact common jump tangent equals integral a(y)|pi(y+e)-pi(y)|^2
against the symmetric Lévy measure. For the matrix term, direct
differentiation gives

    (1/2) sum_i B_i:D_v^2 T_i
      =B:(grad_v pi tensor grad_v pi)
        -(B_1-pi B):D_v^2 pi.

Since B_1-pi B=R_pot+(theta-pi)B, this is exactly TQB7. The factor
one half in the physical matrix generator and the factor two in
the classifier Hessians cancel. No equality of physical and potential
posteriors is used, and a positive physical tail is not silently
declared positive after observation.

For the rectangle, integration of partial_t M contributes
Terminal-Initial-integral psi' w M. Integration of -partial_h M
contributes -Coarse+Fine-delta Bulk. Moving the nonnegative common
and matrix actions to the left gives precisely TQB8, including every
source, tail, time-cutoff and endpoint sign. A true spatial cutoff
or removal current still has to appear in the declared source or as
its own explicit term.

## Absorption and exact limit of the result

DPW applies at each fixed physical time because the two passive
populations are fixed during the auxiliary comparison. Allocate the
two uses of its common-action Young inequality jointly inside
(lambda_0-b)/2, and use one quarter of delta Bulk in its other Young
step. This yields TQB9 with the two different powers
varrho^(4-2sigma)/delta and varrho^(4-sigma). The structural choices
in TQB10 make the remaining coefficient at most one quarter, after
decreasing c. The stated one-half coefficients in TQB11 are then
valid (the coarse coefficient can actually be left slightly larger).
Both own-amplitude action and the positive finite matrix gradient
remain unspent.

The regularity/cutoff scope is necessary: this audit checks the finite
classical balance and its stated explicit extension conditions, not
an unspecified limit of signed physical currents. In particular the
actual tail at rate C varrho^-sigma/h and the physical initial/terminal
faces are still on the right. The native inverse-height exponent does
not replace the older small binary-risk degree. TQB is a genuine
reduction to these concrete remaining terms, not a target proof or
an adjoint phase-density theorem.
