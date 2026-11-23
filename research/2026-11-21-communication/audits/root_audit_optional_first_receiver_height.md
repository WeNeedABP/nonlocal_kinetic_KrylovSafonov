# Independent audit — OFH36 optional first-receiver height

21 November 2026. Reviewer: /root, separate from the author /root/height_particles.

CANDIDATE_VERSION: notes/particle_optional_first_receiver_with_original_height.md,
Git blob 645e4859cca9b40aeacf4b238c879fd7c1277f57.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written mathematical reconstruction
by the root agent. The separate direct_proof agent also reported reconstruction
of the fixed-age compensator and optional estimates and supplied the random-age
precision correction. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: All statements OFH1--OFH10 are checked conditional
on the stated realized parent law, its predictable full physical jump compensator,
its actual optional inequality OFH1, and its all-interior-time native lower trace
OFH2. This audit does not independently re-prove HSP35's augmented superposition,
construct a target solution, or assert spatial communication.

VERDICT: NO_GAP_FOUND in this conditional auxiliary theorem.

## Most fragile step reconstructed

Attach independent uniform marks to jumps in the separated finite channel.
The ratio in Section 3 is predictable in the source and receiving mark and is
bounded by one by OFH3. Its retained compensator is exactly
j0 chi(V_pre) rho(u) du dt. Independent marks reveal no future path information,
so the existing supermartingale property survives in the enlarged filtration.
The no-earlier-mark indicator is predictable. Integrating its compensator gives
the displayed birth product, after marginalizing the actual height mark. The
product is not asserted after conditioning on the receiving height.

Put theta_b=min(tau,S+delta). The event E_b belongs to F_theta_b. Nonnegativity
at the no-birth endpoint gives

    E[1_Eb H_tau | F_S] <= E[H_theta_b | F_S]
                         <= H_S+A E[theta_b-S | F_S].

For a deterministic age r use theta_b+r, which is globally bounded, then
multiply the optional inequality from theta_b by 1_Eb. For a bounded stopping
age theta use its globally defined extension after theta_b; the drift term
is A E[1_Eb theta | F_S], at most A L_age p_S. Thus there is no use of an
undefined tau+r on the no-birth event and no factoring of a random age out
of a conditional expectation.

The maximal inequality follows by applying optional sampling at the first
threshold crossing after theta_b to the nonnegative process with the remaining
A-time allowance. One can first use levels slightly below M, then pass up to M;
this includes a supremum approached only at a left limit. The retained event
weight is measurable before the descendant interval. OFH2 then bounds the
native lower-trace height. No moment of an unobserved finite-stage receiving
value, or of a pre-relaxation singular vertical mark, is inferred.

## Birth-mass and small-time checks

The retained rate is at most j0. Deleting the predictable survival indicator
costs at most j0 integral_0^delta j0 r dr, which is bounded by the stated
j0^2 delta^2. With the declared plateau buffer r0, the usual estimate
P(sup_(r<=delta)|V_(S+r)-V_S|>r0 | F_S)<=C delta r0^(-sigma)
follows directly: separate marks larger than a fixed fraction of r0, use the
upper intensity bound for their probability, and apply the quadratic martingale
maximal inequality to the compensated smaller marks. Increment evenness removes
the truncated drift. The calculation works for predictable history-dependent
rows and every 0<sigma<2. It requires the stated interior velocity buffer.

The actual divisor p_S in OFH7 is essential. The theorem does not promote its
O(delta) birth mass to a fixed positive mass as delta decreases, nor erase the
resulting H_S/delta normalized price. The true post-jump/exit height and full
original descendants remain in every optional estimate.

## Issues repaired before this frozen version

1. Extend the descendant stopping times through the no-birth event using theta_b.
2. State A E[1_Eb theta | F_S] for a random descendant age.
3. Distinguish the limiting auxiliary/native lower-trace height from finite-stage
   receiver moment or uniform-integrability claims.

All three precision repairs are present in the candidate identified above.

## Consequence for the exact target

This lemma makes a stopping-time fresh-velocity cohort available on the SAME
realized law and pays its actual height. It does not identify a Borel spatial
normal trace, force positive-age overlap, or establish a universal Hölder
exponent. Those obligations remain open.

