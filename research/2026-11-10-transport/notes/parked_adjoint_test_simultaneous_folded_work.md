# Parked adjoint test: simultaneous folded work and its missing premises

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **PAV**, version 2.
Version 1, af59701bc4993a18b0d0c3862225781f327efc95, is preserved at
../versions/parked_adjoint_test_simultaneous_folded_work_v1.md.
Version 2 makes the sign bound and full receiving range explicit.
Status: **NOT A CLOSING BRIDGE; independent review pending.**
This records a conditional classical-test calculation. It does not prove
regularity or a pointwise equation for a newly defined backward value.

## Conditional calculation on one actual law

Let q_W be CPB's original even folded row, so q_W>=lambda/2.
Assume, in addition, that a bounded classical function 0<=U<=1 is
available on the required buffered region, remains in [0,1] at ALL
velocity receivers and true-exit states used by the jump formula, and solves

    (T+L_(q_W))U=0.

A paid pointwise residual r can be included by adding its actual
integral below. Keep H=min(U,1-U). At an incoming state put
D_H=delta_w^2 H and R=p delta_w^2 U-D_H, where p is the fold slope.
Concavity gives R>=0. Away from U=1/2, p=+1 or -1 and

    |delta_w^2 U|<=|D_H|+R.

At U=1/2, D_H is minus the sum of the two absolute receiving
displacements, so the same inequality holds (take p=0).
The usual classical/convex-fold jump formula, with its nonpositive
cusp contribution retained, gives

    (T+L_(q_W))H <=-(1/2) int q_W R dnu.

Let omega(w)=min(|w|^2,1), choose an odd smooth bounded sign
approximation psi with |psi|<=1 and a psi(a)>=|a|-C
(for example psi(a)=a/sqrt(1+a^2)), and set

    b_epsilon(t,z,w)
       =-(lambda/4) psi[D_H/(epsilon omega(w))].

This is even in w and |b_epsilon|<=lambda/4. On any common
realization permitted by RRP/CPB, the new row q_W+b_epsilon
therefore retains the ORIGINAL W native estimates. Simultaneously,

    (T+L_(q_W+b_epsilon))H
       <=-c_lambda int (|D_H|+R)dnu+C epsilon
       <=-c_lambda A_U+C epsilon,

with a structural positive c_lambda. Indeed the base pays R
and b_epsilon D_H pays |D_H| up to
C epsilon int omega dnu. Nonnegative cusp/localization losses
are not discarded in the wrong direction.

Since H>=0 everywhere, stopped Dynkin/convex Ito gives

    E_new int_0^(T cap tau) A_U dt
       <=C[ E H(U(0,Z_0))+epsilon T
                         +E_new int_0^(T cap tau)|r|dt ].

If U is the exact baseline backward value of a terminal spatial
decoder theta in [0,1], and that baseline has

    D_theta=E_baseline |theta(T,X_T)-I|,

conditional Jensen gives
E|U(0,Z_0)-I|<=D_theta and hence E H(U(0,Z_0))<=D_theta.
The initial tagged product law is unchanged. Thus, CONDITIONALLY
on the classical/pointwise premise, one actual perturbed law pays

    W native work O(alpha),
    U absolute centered curvature O(D_theta+epsilon T+paid residual).

No reference occupation law was used to transfer U's work.

## The two missing premises

1. The Markov value U_q(t,z)=E_(q_W;t,z) theta(T,X_T) is naturally a
   bounded martingale value. The repository has not supplied the
   bounded classical U and pointwise residual control required above
   for that newly defined value. Smoothing U or its coefficients can
   create a nondivergence commutator. An error paid only under the
   baseline occupation does not become paid under the perturbed law.
   A finite-cutoff or localized approximation must supply its own
   pointwise/actual residual and true-exit passage.

2. Linear UNWEIGHTED spatial fidelity O(alpha) was established on the
   natural or flat-core Doob law, not automatically on the original
   even q_W law. The original receiving identity weights the incoming
   velocity by g_0(v). With only its stable moments, removing that
   weight gives the established sublinear moment-truncation rate.
   Thus D_theta in this probe must remain its actual original-law
   error, potentially sublinear. A terminal PHASE field f gives an
   original O(alpha) error but is not a spatial terminal decoder.
   A suitable deterministic terminal time must also be justified from
   the available integrated fidelity; it is not supplied at every time.

Even if both premises were filled, the calculation supplies simultaneous
work, not positive overlap or communication for the adjoint value.
No estimate of the remaining copied heterogeneous current follows.

## Exact evidence and parked continuation

- CPB: 9c264371414cff9e6206dfe9c9abb6c36147c00d, exact raw-fold method.
- RRP v2: af4902ae2fb3a7182a5275638cf8fa503bb8298c; matching audit
  2bc2ff726f8528f99720c5a74737627548100c76. The perturbation remains
  inside ONE original radius; no iterative enlargement is asserted.
- PFA v2: 36da1038718b26d65ff5dad1977973196bf6fbf5, original-law
  weighted receiving estimate and explicit sublinear spatial rate.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4; FCG v2:
  c2c49d6b02fec27d1d2b795482503c77d2a5cb29, for the distinct
  changed-law endpoint cancellation.
- Archived original-classical martingale realization ROR/ROM:
  e1d7c45d9de47a7899638bd64c6e40d005e209c3.
- ORBM/OCM: 068d2fd8522ac6671baa878b2fabea2983697aa6.
  These realization arguments retain already-given classical tests
  and their original coefficients; they do not establish regularity
  of the newly defined adjoint value used in this probe.

Next action, if this route is reopened: supply a legitimate classical
adjoint approximation with its pointwise residual paid on the new row,
and retain the actual original-law D_theta. Only then test whether the
simultaneous W/U information yields an overlap inequality. No such
bridge has been obtained in this run.

Preserved through the functioning GitHub connector during the executor
outage. No local numerical execution is claimed.
