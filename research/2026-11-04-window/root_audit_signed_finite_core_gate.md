# Independent reconstruction of the signed finite-core gate

Date: 2026-11-04. Auditor: /root.
CANDIDATE_VERSION: challenge_signed_finite_core_gate.md, Git blob 0568f2f81e6b8d15ab0584bb1230f3107651746c.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate parent-agent reconstruction; complete SCG source and its FCS/TCO/LFR interfaces read. The signed-gate idea was supplied by the child author, then reviewed here.
SCOPE_CHECKED_AND_NOT_CHECKED: SCG1--7, all finite-n source/stopping integrability, deterministic alive communication, signed perturbation cancellation, and stated TCO variant. A vanishing signed response for sharp failure profiles remains UNPROVED.
VERDICT: NO_GAP_FOUND in the stated stopped classical scope.

## The finite-n identity is enough

For each fixed classical W_n, the stopped source cylinder enlarged by the fixed core radius is compact. Its velocity Hessian is bounded, so the absolute core response is bounded by C_n r^(2-sigma). The coarse integral is bounded by C||W_n||infinity r^(-sigma). These constants need not be uniform in n. They justify the stopped classical martingale with the true POST-exit value retained. Bounded field plus integrable stopped drift permits removal of martingale localization. If a source identity is stated almost everywhere, the literal additive-baseline plus finite-proposal law has positive-time phase density; its dt occupation pays the null exceptional source set, as verified in the prior LFR audit.

For Y=I+(1-2I)W_n the exact drift is e_I g_n+e_I R_n-A_n^I. The sign selector gives A_n^I>=lambda/4 integral_(|w|>r)|delta_w^2 W_n|nu. Taking expectations at the specified true stop and using clip(Y)<=Y+dist(W_n,[0,1]) proves

    endpoint loss + E coarse action <= initial error + overshoot
                                      + T||g_n||infinity + signed J.

This calculation never takes a positive part of the core clock and does not require a uniform total-variation bound. Thus the signed sufficient condition is strictly weaker than the earlier positive-core payment.

## The deterministic common component remains alive

At the start of the last interval of length h=c/(1+M_r), compact current mass is at least 3/4 for each tag; removing its prior exit probability first leaves alive compact mass at least 1/2. On no potential proposals in this last interval, both tagwise processes are the same additive baseline. The selected two stable marks have separated ages a1 in [3h/4,h] and a2 in [0,h/4]. The map to (X_T,V_T) has determinant (a1-a2)^d, bounded above and below by fixed multiples of h^d.

On D_x near A e1 and h^-1 D_v near -4A e1/h, the inverse first mark is positive of size comparable to A/h and the second is negative of comparable size. The good remainder and compact prefix perturb these bounds only by fixed margins. One common wide even annulus contains both. Two mark densities, two time windows, Jacobian and target volume give h^(2+2sigma), independent of dimension in the final power. The entire successful path is bounded by C/h in velocity and C in position, so a sufficiently large cylinder chosen AFTER fixed r contains it. No exit error is subtracted from an already rare component.

The same deterministic endpoint W_n(T,.) is evaluated for both tags; balanced binary losses sum to one on their common submeasure. Combining with the signed ledger proves SCG12. The TCO variant uses a DIFFERENT signed integral ending at its true random stopping time, retains joint time/state, and has its separately written exit subtraction. Those observables are not identified with each other.

## Most useful cancellation: tiny same-row perturbations

On any one actual law with a=l on the fixed core, the exact identity for q is

    (T+L_a)q = (T+L_k)q + R_r[q] + (L_a-L_k)_(|w|>r)q.

The last term is bounded by C epsilon r^-sigma when ||q||infinity<=epsilon. Optional sampling and |e_I|=1 give

    |E integral e_I R_r[q]| <= 2epsilon+T eta_q+C T epsilon r^-sigma.

This applies on the law rebuilt from the perturbed field as well, because it requires only its actual core row and bounded coarse row. No old-law occupation is transferred. It explains exactly why EHC's diverging POSITIVE work does not force a large SIGNED perturbation response.

A missing inference must remain missing: this compares q and the base field on the SAME law and SAME original k. It does not control how the base field's occupation changes when its sign selector changes, and it does not compare realizing kernels from separate approximation sequences.

## Sign-change stability and remaining interface

The positive/negative-part representation of A_k^I[F] has nonnegative bounded coefficients. Both scalar positive and negative parts are 1-Lipschitz, so the coarse action changes by at most C epsilon r^-sigma under a uniform epsilon perturbation. If the selected sign changes, the base paired difference is at most 4epsilon; this proves the same bound when the perturbed selector tests the base field. These are pointwise statements only.

The exact remaining obligation is to make the SPECIFIED signed J vanish along one fixed-r sharp family, after the approximation limit (or along a justified diagonal). Choosing a buffered realization is legitimate and useful, but no theorem in SCG pays J on such a family. The target remains unresolved.
