# Independent audit: the conditional classical adjoint folded-work probe

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.
Audited source: notes/parked_adjoint_test_simultaneous_folded_work.md, version 2, exact blob 52b011282d61255913dd81785f63349c1400fd46.
Verdict: **NO_GAP_FOUND in the explicitly conditional, parked scope.**

Version 1 af59701bc4993a18b0d0c3862225781f327efc95 remains preserved. The auditor requested version 2's explicit bound |psi|<=1 and its range U in [0,1] at all receiving and true-exit states. These make the already intended admissibility and terminal-sign assumptions standalone. Both exact source versions were read.

## 1. Algebra of the concave fold

Write H(U)=min(U,1-U). At a noncusp sender, the supporting slope p is +1 or -1. Concavity gives
R=p delta_w^2 U-delta_w^2 H>=0.
Since p has modulus one,
|delta_w^2 U|=|delta_w^2 H+R|<=|delta_w^2 H|+R.

At U=1/2 choose p=0. If a and b are the two receiving U-displacements from 1/2, then delta_w^2 H=-(|a|+|b|), R=|a|+|b|, and |delta_w^2 U|=|a+b|<=R. Thus the same claimed estimate holds, including the cusp.

For the even baseline row and the source's centered-increment convention,
L_q H=p L_q U-(1/2) int q R dnu.
The classical concave-fold change-of-variable formula has an additional nonpositive cusp term. With (T+L_q)U=0 this yields the displayed upper generator inequality. A residual r contributes at most |r| because |p|<=1.

## 2. Admissible perturbation and exact coercivity

The prescribed b_epsilon is increment-even because delta_w^2 H and omega are even in w. Its magnitude is at most lambda/4 by the explicit |psi|<=1 condition. Hence it stays inside the one RRP admissible ball around q_W; no change of reference center or iterative enlargement occurs.

The base row q_W>=lambda/2 contributes at most
-(lambda/4) int R dnu.
The added term is
(1/2) int b_epsilon delta_w^2 H dnu
<=-(lambda/8) int |delta_w^2 H| dnu
  +C lambda epsilon int omega dnu.
The last integral is finite for every fixed stable order in (0,2), at both zero and infinity. Combining these inequalities pays c_lambda int (|delta_w^2 H|+R), hence c_lambda A_U, with for example c_lambda=lambda/8 up to the source's fixed normalization. No receiving tail is deleted.

For an already-given bounded classical U, H is continuous. At every nonzero mark the smooth sign regularization makes b_epsilon continuous in phase whenever the existing CPB/RRP baseline realization requires that property. The note nevertheless correctly conditions its claim on an actual realization in that scope. It neither constructs a new rough history-dependent realization nor infers regularity of U from the control.

## 3. Stopped estimate on the new law

The receiving and true-exit range U in [0,1] makes the terminal folded height nonnegative. Stopped Dynkin, with the concave cusp loss retained in its favorable direction, therefore gives
E_new int A_U
<=C[E H(U_initial)+epsilon T+E_new int |r|].
The actual perturbed-law integral of the residual is essential. An integral under the baseline occupation would not suffice. Localization and finite-mark formulas pass through the nonnegative coercive integrals in the same conditional classical-test framework as CPB.

The simultaneous W estimate uses the RRP uniformity on this actual perturbed row. It is not a likelihood transfer from another occupation law. Its original overshoot and true-exit accounting remain those of the native W argument.

## 4. Initialization uses the original baseline law

If the given U is also the exact baseline Markov value of theta(T,X_T), the common Markov evolution is conditionally independent of the initial tag given the initial state. Conditional Jensen therefore yields
E|U(0,Z_0)-I|
<=E_baseline|theta(T,X_T)-I|=D_theta.
Since min(U,1-U)<=|U-I| for either bit, the initial folded height is bounded by D_theta.

This uses the unchanged initial tagged law, so no old/new occupation comparison is needed at time zero. It does not identify D_theta with O(alpha). The source correctly keeps the original unweighted spatial error distinct from the linear spatial fidelity on the natural or flat-core Doob law. Removing the original incoming ground-state factor by a moment cutoff gives the separately established sublinear rate unless additional evidence is supplied. Integrated fidelity also does not authorize an arbitrary deterministic terminal time.

## 5. Missing premises and limitations

The conditional calculation requires an already legitimate classical U, or a classical approximation whose pointwise residual is paid on the perturbed law and whose true-exit passage is valid. Merely defining a bounded Markov martingale value supplies none of that extra regularity. Mollifying a value or its coefficient may introduce a nondivergence commutator; PAV retains that obligation explicitly.

Even the established simultaneous W/U work would not give positive overlap, a common communication estimate, or payment of the copied heterogeneous current. PAV states these limitations and parks the route. This audit supplies no omitted premise and makes no target-resolution claim.

The relevant CPB, RRP, and ground-state mechanisms were previously read and independently reconstructed in this run; the complete exact PAV v2 source was fetched and checked for this audit. The explicit constants above reconstruct its main coercivity without relying on author confidence.

Saved through the functioning GitHub connector. No local numerical execution is claimed.
