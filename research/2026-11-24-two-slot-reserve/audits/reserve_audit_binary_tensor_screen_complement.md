# Independent audit of the binary tensor-screen complement

Date: 24 November 2026 UTC. Reviewer: `/root/two_slot_reserve`.
Candidate: **BTS38, version 1**,
`../notes/challenge_binary_tensor_screen_complement.md`.
Exact reviewed Git blob: `ca092a81452f55442423ef22fa781121cb8b96a4`.
Verdict: **NO_GAP_FOUND** in the complete finite-prior complementary
slot statement, including its singular-mark and physical-tail bounds.

## Independent reconstruction

The complete candidate was read and every load-bearing calculation
was reconstructed. In particular:

1. The central common Gaussian has the same physical coordinate as
   the rare Gaussian. Their density ratio is purely transverse.
   Its exact (1-p)-moment at every common physical receiver is
   (w/u_c)^(1-p) exp(-(1-p)b^2/2). This yields the global source
   and canonical receiver bracket of width O(k^(-2)). The negative
   exponent in the lower endpoint comparison has the stated sign.
2. With R=T/(1+fZ), the error in replacing (1+fZ)^(1-p) by
   1+(fZ)^(1-p) is nonnegative in the opposite direction and at
   most (fZ)^((1-p)/2) in absolute value. Its transverse Gaussian
   moment is exp(-c/p). Thus the exact two-term expression for B
   has a uniformly exponentially small RELATIVE error; no rare
   negative-power tail is removed from its main terms.
3. The first physical convolution term is exponentially constant
   near each common atom by ordinary half-moment source dominance.
   Its source-amplitude ratios grow by at most exp(C/(pk^2)),
   which is absorbed by exp(-c/p) for every fixed 0<a<1.
4. The second physical term is constant near the central source.
   At an outer source, the geometric-mean lower bound for A_c
   gives the power (phi_0/phi_i)^q with q=(1-p)/2. Its exact
   shifted Gaussian moment is
   exp(-q(1-q)/(2p)-q x_i h/p), with a strict negative margin
   for |h|<=1/16. The amplitude prefactor is only the already
   controlled ratio of optimized source amplitudes. Derivatives
   on the outer Gaussian add fixed polynomial factors.
5. For J, the inequality 1-(1+u)^(-p)<=min(u,1)<=sqrt(u)
   gives the uniform exponentially small transverse remainder.
   The remaining common-mixture term is source-locally constant.
6. Canonical receiver flatness uses RELATIVE B errors in its
   true stationarity equation. The multiplying term is 1-s,
   and the scalar derivative is at least one. The possibly
   exponentially large unnormalized B is never assumed bounded.
   This establishes the required local second derivatives of the
   actual complete raw test.
7. The global common-sheet range of J is O(k^(-2))+exp(-c/p).
   The same source/receiver bracket, together with
   H'(s)=-kp-2k(1-p)(1-s)=O(1), gives the identical range for
   the nonlinear receiving term. The fixed local C^2 bound and
   the global range prove the full common stable estimate.
8. At the rare sender this complementary slot has exactly zero
   native source and zero material price. Its current is only
   the J increment. Both colored and base posterior physical
   centers lie in [-1,1], so the score and score derivative
   bounds give the complete min(h^2/p,|h|,1) estimate. The
   actual rare mass 1/k supplies the stated I_sigma(p)/k factor.
9. Smooth disjoint physical collars preserve every source value
   and therefore the entire old finite-source optimum and
   Gaussian output. Only true far receiving values change.
   The Ck raw-test/price bound and full stable tail give the
   declared Ck R^(-sigma), which is retained rather than deleted.

An independent, weaker but more general common-sheet estimate is
BCS38, `../notes/reserve_binary_central_screen_full_current_bound.md`,
blob `866fb77685e0fe0ae237c62b22a94a3d1afb7bb4`. Its derivation
uses global Gaussian logarithmic range instead of the tensor local
flatness. Agreement of those scopes is a consistency check; the
present verdict rests on the direct reconstruction above.

## Preserved limits

This review does not by itself audit the original rare slot's
four-atom Fisher limit, a complete binary counterexample assembly,
or its implications for a selected actual law. BTS38 is a static
complete complementary-current lemma. The temporal source
constraints and native history are not realized here. No part of
this audit is a proof or refutation of the kinetic Hölder target.
