# Audit of the intrinsic-floor central midpoint reserve

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.

Exact source: `../notes/challenge_intrinsic_floor_central_midpoint_reserve.md`,
Git blob **6006fae993d62d52c5827b9d9ab43ceb4083d831** (CFM37).

Verdict: **NO_GAP_FOUND in the exact central-branch algebra and
source-independent-row, full-stable nonnegativity scope**.

I read the complete CFM and CME sources and CME's matching audit, and
reconstructed the identities below. I authored RFL37 and its intrinsic
floor predecessor. This is disclosed antecedent participation; the
finite central decomposition is independently checked here.

For `R_i=rho_i+e`, the exact base Euler is

    R_i^p-e^p-p rho_i R_i^(p-1)
      =(1-p)R_i^p-e^p+e p R_i^(p-1).

Summing proves F1, including the constant subtraction. The e-part is
the same original source prior and has the original passive kernel
current. It is not a new population or a new control.

For each color, direct collection of its three terms gives

    e delta^2 phi+2u^k(M_k-phi)
      =2(u^k+e)(M_k-phi)+e(phi^++phi^--2M_k).

This verifies F2 with the factor two and the original sender value.
The last term is nonnegative because the negative-order power mean is
bounded by the arithmetic mean. If u=0, the identity reduces to the
passive e term; the actual receiving colored births are nonnegative
and can be retained or dropped separately. No fictitious inactive
linear height source is introduced.

The effective observed slot is exactly `K[(u_i^k+e)mu]=P R_i`.
Concavity of the power mean under the same Gaussian therefore yields
the CME midpoint functional, with the fixed source-independent row
still outside that transfer. Substitution gives F3, and its two signs
come respectively from b<=p and the concave-power tangent inequality.
The potentially negative constant in T_b has zero kernel current and
does not alter that calculation.

The all-mark passage is also justified in the stated floored scope.
Since 0<=rho_i<=1 and e>0, each T_i is bounded above and bounded
strictly away from zero at fixed p,e. Its Gaussian backprojection and
first two physical derivatives have global bounds. The power mean is
smooth on that fixed positive range. The paired combined expression
therefore has an O(|w|^2) bound near zero and a constant bound at
infinity, integrable for every 0<sigma<2. Integrating against the
finite source measure and a bounded source-independent row preserves
these bounds. This verifies the full-stable extension without any
subtraction of separately infinite gains.

The restrictions at the end of the source are essential and correctly
retained. The unconstrained complete scalar may choose a different
mean branch; a source-dependent row creates distinct observed arrays;
and the positive midpoint/floor reserve has not been quantitatively
compared with the changed-decision covariance copy. This audit proves
none of those missing comparisons. No edit is requested.
