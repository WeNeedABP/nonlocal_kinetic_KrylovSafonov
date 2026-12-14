# Independent audit of the screened rare original feature

Date: 24 November 2026 UTC. Reviewer: `/root/two_slot_reserve`.
Candidate: **SRO38, version 2**,
`../notes/challenge_screened_rare_feature_current_and_fisher.md`.
Exact reviewed Git blob: `16b56fd237350910eb517c41cb2c9ac252e128de`.
Verdict: **NO_GAP_FOUND** in the declared finite-prior static scope.

## Scope and actual correction

The complete version 1 was independently reconstructed before this
review. Its Section 4 used the incorrect constant prefactor s_0^(m-2)
in the negative-power backprojection. The actual identity from
R=s_0^m rho is B=s_0^(2-m)K(rho^(p-1)). The reviewer reported that
error, and version 2 corrects it while preserving the exact version 1
under `../versions/challenge_screened_rare_feature_current_and_fisher_ba42d4f0.md`,
blob `ba42d4f056427221911eec0d5dcd941cbfe2fd87`.

The reviewed verdict applies to the corrected version 2, not to the
old prefactor. The log-derivative estimates are invariant under this
constant prefactor correction; the canonical receiver equation now
uses the actual backprojection.

## Reconstruction

1. The single active rare source has exact objective
   A_p s^2+k w(delta-s)^2, and k w=1. Its unique minimizer is
   delta/(1+A_p); the other sources have native value zero and
   therefore optimized source zero.
2. With P=wK_0+(1-w)(K_++K_-)/2, subadditivity gives the stated
   upper affinity bound. For the lower bound, the factor
   2^(-p) in the reverse two-term inequality exactly cancels
   the 2^(p-1) source factor after the two equal affinities are
   summed. This gives A_p -> exp(-5/2).
3. The physical rare score is -(pi_+-pi_-)/p and its derivative
   is minus the posterior variance divided by p^2. Two fixed
   disjoint balls about the common atoms carry the limiting
   tilted Gaussian affinity masses D/2 each. Their source
   centers shift by O(p), and all other ordinary posterior
   weights are exponentially small there. This proves the
   exact positive Fisher limit without an atomic approximation.
4. Differentiating rho^p and rho^(p-1) gives the stated global
   receiving derivative bounds. Positivity preserves the
   relative bounds through convolution. For the actual receiver,
   q(f)=f(delta-f)/[f+(m-1)(delta-f)] satisfies q<=delta/(m-1)
   and |q'|<=1, so f'=O(delta) and f''=O(delta/p).
5. Multiplying the rare raw test by its actual mass 1/k makes
   its nonlinear part the polynomial
   p f(delta-f)+(delta-f)^2. Its first two derivatives in f
   are bounded by 2delta and 2. Together with the exact
   canonical derivatives this yields all three bounds
   h^2/p, |h|, and 1 for the paired current. The same bounds
   hold for the common senders' pure J terms.
6. Integrating min(h^2/p,|h|,1) against the full stable mark
   measure gives the three displayed I_sigma regimes. The
   true far receiver and source material term are O(k delta^2)
   before multiplying by rare mass 1/k; their remaining tail
   and the actual native energy are therefore exactly of the
   declared orders. No singular-mark layer or far exit is
   assigned zero by convention.
7. The tensor Gaussian ratio in Section 6 is exact. The
   fractional moment bound uses cosh>=1 and the transverse
   Gaussian moment exp(2theta^2/p), giving the exponent
   -(3theta-4theta^2)/(2p). It is uniform in the common
   physical center and positive for 0<theta<3/4.

## Limitations retained

This audit does not by itself review the separate gray current
lemma, spectator gluing, a complete parameter obstruction, or
temporal native realizability. It confirms the corrected exact
finite-prior optimizer, Fisher limit, complete original-slot
current and full-tail energy calculation. It provides no new
regularity parameter sector and no refutation of the PDE target.
