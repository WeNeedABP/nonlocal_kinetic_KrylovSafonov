# Independent audit of CHM28

Date: 2026-11-17 UTC. Reviewer: `/root/receiving_exit`.
Candidate: `notes/material_capped_fold_and_hinge_compensator_second_moments.md`,
version 1, Git blob `8c5a339cd04d3cebe85fabf9aed0010d67f08d86`.
Verdict: **NO_GAP_FOUND in the stated native moment and fixed-decision response scope.**
No current closure or formal verification is asserted.

## 1. Original law, stopping, and barrier moments

The proof uses the same CPB common folded law and the actual box stop.
The raw trigger value is retained in W, the hinges and the deterministic
barrier. DFB28 v2's time correction has nonpositive generator before
the stop; its terminal value remains nonnegative on the fixed strip.
The cutoff contribution to its maximal second moment is
O(M_j^2 R_j^-beta)=o_j(1) for the fixed-alpha limiting order. This
establishes CHM1, including the deterministic O_H(alpha) time term.

For CHM2, the signed own error has initial expectation O(alpha), a
martingale part and drift with expected total variation O(alpha).
At any bounded localization, its negative part is bounded by the
actual maximal raw overshoot. The identity |Y|=Y+2Y^- gives the
claimed absolute near-bit estimate. Optional stopping is justified
by the inherited moment localization; no deterministic-time
conditional fidelity is substituted at a random receiver.

## 2. Capped-fold compensator

Z=min(H,g)+Bbar is positive, has ceiling g+Bbar, and its mean at every
bounded stopping time is O(alpha). Its decomposition has a decreasing
increasing-process A plus the explicit error E_j. The concave-cap
crossing remainder is favorable and retained. In particular, A
dominates precisely the endpoint-supported curvature and fold
remainder in CHM5; there is no claim about middle raw curvature.

I reconstructed integration by parts for A Z with
dZ=dM-dA+dE. After expectation the nonnegative terminal A_H Z_H can
be dropped, giving

    (1/2) E A_H^2 <= E int Z dA + E int A dE.

Use Z<=g+Bbar, EA_H=O(alpha), and Cauchy--Schwarz on
A_H Bbar_* and A_H E_H. Absorbing a fixed fraction of EA_H^2 leaves
O(alpha g+alpha^2). Predictable compensator jumps, if retained in an
intermediate formulation, contribute their squared increments with
the favorable sign. The actual fixed-stage jump compensators can
also be treated in their continuous dt version. Localization does
not require a prior L2 bound.

For the process itself, Z<=g+B and positivity imply
Z^2<=2g Z+B^2: complete the square after bounding BZ by
(Z^2+B^2)/2. Thus CHM10 follows with the same scale.

## 3. Fixed-hinge compensator and centered endpoint moment

For each FIXED decision, the hinge is nonnegative and has
decomposition l=l0+M+C-E with C increasing. Since l(I) is immutable
and |l(W)-l(I)|<=|W-I|, the difference of expected endpoints is
O(alpha); hence EC_H=O(alpha), not merely O(delta).

Integration by parts for C l now gives the opposite orientation:
the positive integral int l dC can be dropped from the right identity,
leaving

    (1/2) E C_H^2 <= E[C_H l_H]+E[C_H E_H].

The raw ceiling l_H<=d_*+O_* and EO_*^2=O(alpha^2) yield
E C_H^2=O(alpha d_*+alpha^2). The centered square uses the
Lipschitz property and the [0,d_*] range of the clipped hinge:
its squared difference is at most d_* |clip(W)-I|; the raw correction
costs O_*^2. This verifies CHM15--16 uniformly in the fixed decision.

These arguments do not assert an Ito decomposition for a moving
optimizer. The source correctly retains that restriction.

## 4. Poisson-resolvent response and transfer to decisions

The exact POR identity is linear in the actual stopped observable.
The endpoint pairing can subtract the immutable l(I), whose
conditional compensated-score expectation is zero. Its remaining
centered L2 norm is O(sqrt(alpha d_*+alpha^2)).
For a fixed structural future buffer, the L2 maximum of the
compensated selected-mark count is O(sqrt(c)); there are only a fixed
number of time blocks. CHM15 supplies the corresponding L2 bound
for the ACTUAL future finite variation term. Both terms therefore
give CHM17, with no Bennett logarithm.

The odd-sign score is predictable at the source and odd in the
selected even mark, so the same-process add-one identity yields
CHM18. The true stopping trigger remains included. UHB28's pointwise
sup-norm identity then bounds an intermediate hinge's odd difference
by the sum of the two fixed extreme odd differences before any
output-dependent decision is selected. No grid cardinality or
conditional-law replacement is hidden in this transfer.

## 5. Exact limitation

The result improves a native moment and a time-integrated first
difference. It does not remove an output factor
p epsilon^(p-1), nor does it control an arbitrary nonintegrable
remaining-age weight. At p=1 its absolute horizon-averaged use is
small if the actual clock exponent is below 1/2; the currently
available p=1 Gaussian clock need not satisfy that condition.
The note correctly leaves the signed current/clock interface open.

Sources read: candidate above; POR28 v2
`3cf41c2f31e6ffb9922e5cbbe6b4eb8c113cf2b2`; UHB28 v1
`052809bb28b70a95f4f37f0e74ced2d013d557e7`; BLC28 v1
`719feb83e363a7c1cfd8ea3d7a8793c931f2bb98`; DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`.
The underlying CPB/AHB source conventions were checked in the
earlier receiving audits and retained without alteration.
