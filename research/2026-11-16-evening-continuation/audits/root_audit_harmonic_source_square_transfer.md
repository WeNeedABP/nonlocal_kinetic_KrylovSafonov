# Audit: harmonic source-square transfer to immutable risk

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/challenge_harmonic_source_square_transfer_to_immutable_risk.md`,
HBT26 v1, Git blob **a5ea5d5688beadd69fbd916179c24752334d5463**.

Verdict: **NO_GAP_FOUND in HBT5--10 and the deterministic-weight
transfer HBT19--20.** I read the complete proof, reconstructed the
renewal product rule and both risk ledgers, and checked the absolute
current estimates against the full HVR identities. The surviving
immutable source-minus-square has no proved sign. The small derivative
primitive is not a nonnegative error measure. This is written review,
not formal verification.

## Exact renewal and full-risk algebra

The seeded recent family solves the displayed equation with the same
literal ordinary product source. On the extended immutable-tag state,
e=U-I is harmonic and its square has generator Gamma_Q U. Thus the
derivative of F_h=E_nu e^2 consists of the full physical square plus
the exact birth-minus-death difference of e^2, with coefficient 1/h.
Rearranging gives HBT6 with the stated reverse-age sign. It is an
exact cancellation, and no receiving-energy density is bounded or
identified with an age average.

For F=I, the jump increment of the label is zero and the harmonic
drift is zero on the extended state. The same conditional-variance
identity used for U therefore gives HBT8. Its source loss uses the
current recent posterior at the literal product source. Subtracting
the two exact identities gives HBT9, including both mean and copy
differences. This retains the mixed posterior term omitted by a
calculation of the raw e^2 source alone.

The bound |V_h-B_h|<=2E|U-I| follows directly from the conditional
variance identity: their difference is the expectation of U-I times
(U-u)+(I-p), whose absolute value is at most two. It does not require
that the two fields have the same conditional mean.

## Absolute ordinary-current estimates

The true product posterior has the established scale-tau relative
scores. Refit against that SAME posterior gives e_F<=epsilon_F+2delta
and HVR's small physical and full copy energy bounds C e_F/tau.
The least-squares identity pays E(I-v)^2 by B_h+C delta.
For either bit value, |F-v|v(1-v)<=(I-v)^2+|F-I|, and
v^2(1-v)^2<=(I-v)^2. These prove HBT14.

The signed-output generator formula for T_sm^F is valid with F held
at the latent sender, including F=U. TGL's bounds use only 0<=F<=1
and do not differentiate it. Its change between p_F and v costs
C e_F/tau. Solving the identity for the mean term and using
Gamma p_F<=2 Gamma v+2 Gamma(p_F-v) yields the ABSOLUTE bound HBT15,
not just an upper bound. This justifies using it on the difference
of the two full risk ledgers.

For the entire physical large tail, the natural rate is uniformly
bounded. Conditional on the copied output,
E|F-p_F|<=2p_F(1-p_F). The integrated Bernoulli variance differs from
the immutable risk by at most epsilon_F, since a(1-a) is 1-Lipschitz
on [0,1]. This proves HBT16 without an incoming measure substitution.
The full copy-square bound then follows from the product copy estimate
and the refit energy. These are precisely the estimates needed for
HBT10; the fixed C B_h term is retained rather than called vanishing.

## Deterministic amplification and its limitation

The same-law integrated recent fidelity gives HBT18 by the change
c=L-tau on the fixed physical strip. At the coarse endpoint use the
explicit initial fidelity; at the fine endpoint use HBT18. Since W
is deterministic, nonincreasing and absolutely continuous, its total
variation is at most W_max. Integration by parts in tau and Tonelli
in L therefore bound the integral of W partial_tau Delta_h by
C d W_max. No uniform instantaneous value of epsilon_h is used.

Integrating the remaining terms of HBT10 gives exactly the logarithmic
cost for epsilon_h/tau and h/tau_min for the refit term, with the stated
fixed finite-strip constants. Thus HBT20 has no intrinsic d/h loss.
The polynomial-floor schedule can pay these deterministic rates when
its other premises hold.

An integrating factor carrying an arbitrary additional horizon clock
would differentiate to a term involving that clock times Delta_h.
The ordinary time-integrated fidelity does not control this product.
The note correctly leaves it open and does not replace a small signed
primitive by a small positive measure. Likewise HBT21 remains the full
actual immutable reset source and physical output square; the harmonic
transfer alone has not estimated it. These limitations prevent a
spurious application of GAC or a claim of the target theorem.

