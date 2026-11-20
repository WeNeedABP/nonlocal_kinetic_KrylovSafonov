# Independent audit of the global occupation-control program

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: GOC34,
`../notes/mollification_global_occupation_control_and_kinetic_costate.md`,
exact **b6a1c46483001788ec0759b01f75c2ca90599b78**.

VERDICT: **NO_GAP_FOUND** in the declared finite-classical,
finite-upper-bound, finite-annulus global program and backward
value identities. The union/singular-control limit and target
communication remain open as stated.

The full candidate and its DCC/GST/OHC/FHC dependencies were read.
The reviewer authored DCC and FPV, independently reconstructed
the finite-history Markovization and entropy directional derivative,
and checked the new global program without importing optimality
from the previous frozen-current fixed point.

## 1. Convex admissible pairs and existence

With separate cohort rows, the accepted rate measures m_i and live
marginals mu_i satisfy a linear killed forward equation and the
linear domination 0<=m_i<=(U-ell)mu_i dt nu|A. The set of pairs
is convex. A common phase row for both populations would impose
a nonlinear equality and cannot be silently added.

At fixed U and finite annulus, proposal variations have uniformly
bounded total mass. GST's baseline smoothing argument yields
relative compactness of the live marginals in space-time L1,
including true baseline exits and their uniformly tight overshoots.
Strong L1 convergence of mu_i makes the dominating product
densities uniformly integrable; m_i therefore has a weak L1
subsequence. The domination/evenness and linear killed forward
equation pass to this limit. All source coefficients are bounded
at the fixed stage, so the full source constraint is closed.
The quadratic objective is L1-continuous and concave. Thus its
maximum exists and disintegration plus the unique finite-rate
killed mild equation gives the claimed actual separate laws.

The original annular reference is strictly feasible after the
literal outside-annulus source is bounded uniformly on the
fixed classical source box. This is a property of that reference
law, not a resource borrowed from a different optimizer.

## 2. Global multiplier and the actual first variation

The finite-dimensional hypograph separation with the strict
reference gives G7 and complementarity. Substituting the reference
gives exactly tau(d-C_ref)<=J_opt-J_ref<=J_max. In particular the
upper bound is uniform in U, but no positive lower bound on tau
has been proved for this new objective.

Positive fixed-age observation and the positive live survival
probability at each finite stage avoid a joint zero-density vertex.
The actual derivative along a convex pair mixture is the stated
quadratic posterior pairing. FPV's exact remainder also verifies
the required dominated-convergence argument without a density
square or inverse-density premise. Differentiating the GLOBAL
Lagrangian inequality gives G10 for every admissible flow. Because
the unconstrained product control class now separates by cohort,
each optimal component maximizes its own linear dynamic reward.
This is genuinely stronger than a frozen instantaneous generator
choice, for this newly declared objective only.

## 3. The backward equation and every source sign

At the fixed finite stage the complete reward is bounded. The
annular Hamiltonian is Lipschitz in the bounded costate with
constant 2(U-ell)nu(A), because a paired second difference has
supremum norm at most four times that of its input. Backward
contraction relative to the killed constant baseline, followed by
finite-interval concatenation, gives a unique bounded mild value.
The endpoint selector for the sign of the paired increment is
Borel and even. Finite interlacing verifies the dynamic value.

The source term in G12 is -tau chi(L_ell-L_k)F_i. The controlled
increment is delta^2(v_i-tau chi F_i), with the literal height
at all receiving points; the costate itself is zero after killing.
These conventions give exactly the displayed Hamiltonian factor
(U-ell)/2. The source outside A has not disappeared.

For psi_i=v_i-tau chi F_i, stopped integration by parts with
chi'=-1 gives the running expression

    f_i+tau chi(T+L_k)F_i-tau F_i

and the actual exit value -tau chi(tau_D)F_i(tau_D,Z_tau_D).
This checks G13 and G14, including terminal zero at T_* and the
sign of the running height price. Nonnegativity of F_i and its
true receiving exit value then prove the upper bound G15.

## 4. Scope retained after the audit

The OHC occupation and box-exit source budgets are rederived on
this global optimizer; FHC/NCB's additional current or curvature
resources are not. Fine-scale smallness of J_opt can make the
multiplier small, but does not control tau/alpha or tau times a
native opposing height. At fixed U, the program permits actual
global alternatives within that U. Faster finite trees require
a justified larger-control-class comparison or a separate union
argument. Neither costate compactness nor full receiving contact
is implied by the finite Bellman formula alone.
