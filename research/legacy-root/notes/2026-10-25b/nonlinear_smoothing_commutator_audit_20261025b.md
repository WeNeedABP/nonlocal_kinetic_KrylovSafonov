# Nonlinear spatial smoothing commutator: separate mathematical review

Date: 2026-10-25. Reviewer: `/root/direct_regularization`.

CANDIDATE_VERSION: `nonlinear_smoothing_commutator_obstruction_20261025b.md`, Git blob `fbf0b8e993bb90a21b902e758ca5714f9fb5965a`.

COMPUTATIONAL_INPUTS: `check_cubic_commutator_20261025b.py`, blob `39cdfa51d8a81362231f0c065ce33904d42a3540`; exact output `cubic_commutator_exact_output_20261025b.json`, blob `782dacc79486319444ebd34ae684c740ff24b1c8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A separate live LLM worker with inherited project/target context read the complete candidate and script, independently reconstructed every displayed mathematical calculation, and actually reran the script at approximately 2026-10-25T18:49Z. This is a written mathematical review and exact arithmetic re-execution, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: NCO1–NCO3, their universal-in-frequency obstruction to the stated instantaneous absorption, and the exact script/output. Not checked or claimed: any actual-law physical-time cancellation, nonlinear-smoothing existence theory, AT_theta, or the full Holder problem. The explanatory sentence about how the mass weight could interact with pressure is motivation, not an additional general theorem proved by this note.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Reconstruction

Write a=m^{-1}. Since the derivative of a in a direction g is -m^{-2} int g, the displayed Frechet derivative of H is correct. Also int T(f)=-j_x. Expanding only the two outer derivatives gives

    DH[T]-DT[H]
      =partial_x[v a_x f_x+m^{-2}j_x f_x]
      =partial_x[m^{-2}(j_x-vm_x)f_x].

The velocity mass of this divergence is zero because int f_x=m_x and int vf_x=j_x. There is no coefficient derivative omitted from the commutator.

For the two-label family f=(1-p,p), the mass is exactly one, the flux is p, and

    C=(-partial_x(p_x^2),partial_x(p_x^2)).

For Psi=f1^2/(f0+f1), its two gradient entries are -p^2 and 2p-p^2. Their difference is 2p. Hence normalized periodic integration yields

    int DPsi[C]=int 2p partial_x(p_x^2)=-2 int p_x^3.

The same family has Hessian energy 2p_x^2. Independently expanding the trigonometric products gives the mean-square 1/2+2a^2 and mean-cube 3a/2. At epsilon=1/8 and a=-1/4,

    C_k=3 k^3/2048,  I_k=5 k^2/256,
    P_k=495/2048,    C_k/I_k=3k/40.

These formulas match the rerun exact rational output. In particular the conclusion for every fixed finite A,B follows by comparing polynomial degrees k^3 and k^2, not by extrapolating finitely many checked frequencies. The sign reverses under a -> -a while I_k and P_k stay fixed.

For the smooth velocity realization, the two disjoint probability bumps have means 0 and 1. Thus m=1, j=p and the chosen feature moment is p exactly. At m_x=0 the commutator coefficient is p_x independently of velocity. Taking its mass and feature moments reproduces the two-coordinate calculation. Conditional velocity variance is

    p(1-p)+(1-p)Var(g0)+p Var(g1),

so its spatial mean differs from P_k by a k-independent bounded term. The smooth realization therefore retains the claimed frequency obstruction.

## Issues and limits

No material issue was found. The phrase “positive phase density” in the opening setup is best read as nonnegative f with strictly positive total mass m: the compactly supported bump realization necessarily vanishes at some velocities. Every calculation depends only on m>0, so the candidate should make that wording explicit when convenient. It does not affect the stated smooth, uniformly positive-mass countercheck.

The example is an instantaneous algebraic test of smoothing vector fields. It is not asserted to satisfy the original kinetic equation through a time interval. Accordingly the review does not infer failure of an integrated signed transport estimate, and the candidate correctly retains those obligations.

