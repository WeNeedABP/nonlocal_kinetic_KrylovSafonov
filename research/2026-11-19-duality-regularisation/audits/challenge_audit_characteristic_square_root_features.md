# Independent audit of characteristic square-root feature chronology

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `../notes/duality_characteristic_square_root_features_and_once_paid_current.md`, blob `56f9d01231e3a51fda00c6efa620b396ecaf9e06`.

**Result: NO_GAP_FOUND in the stated actual-history auxiliary ledger and source-window scope.** I read the complete candidate and reconstructed C1-C18. The full ZDH/ODP and EWB/WIC antecedents had been read for this work. My own W3-W10 input was independently audited by the candidate's author and by root; the review below checks the new chronology and homogeneous-carrier use rather than treating those audit statuses as a proof.

## 1. Original source and the Hellinger window

At a fixed classical stage, C1 is an actual semimartingale decomposition under the original law. C2 is the same-law lower drift for the square-root feature; it is available because the original W drift was preserved before the exponential test parameter is chosen. Summing C1 gives C3 using the literal initial and terminal total feature bounds. A required source-box stop is understood as one common true stop for the two features, freezing both at their actual post-exit values. Adding c g_i dt to the positive compensator after that stop preserves C1-C2 and the joint mass bound.

The exact expansion

    E(B(t+s)-B(t))^2=E Delta g-2E[B(t)(B(t+s)-B(t))]

and C2 bound the second term by `2(1-exp(-cs/2))E g(t)<=cs`. C1 bounds the first by E Delta A. This proves C4 without a square of A or an assumption of forward entropy. Fubini for the positive Stieltjes measure dA counts each increment for at most s starting times; this proves C5, including the factor for both features.

## 2. Genuine target martingales and the moving rectangle

For each fixed deterministic tau, C6 is a bounded conditional martingale after revealing the complete clock. Along the characteristic D=partial_u-b partial_r, tau=t(u)+r is fixed. Consequently its current-mark endpoint function is attached to that same target throughout a whole actual bridge. There is no repeated local replacement by the current post-jump feature.

The construction only uses the conditional-clock law to define and telescope its martingale bracket. All comparisons to A and the original source are averaged back over clocks. In particular, the argument does not import the original predictable compensator into a future-conditioned filtration.

The domain conversion C13 has Jacobian one and is exact: an actual current mark at physical time t belongs to the target tau rectangle exactly when tau-t is in [r0,R]. For fixed tau those marks are a subset of the martingale interval from max(0,tau-R) to tau. Conditional L2 projection bounds the bracket of that interval by E|B(tau)-B(s_tau)|^2, since B(s_tau) is measurable in its initial conditional filtration. Any extra reveal of martingale information at a completed endpoint contributes nonnegative bracket and can be included in the upper bound; it is not silently dropped.

Integrating C4 over the terminal targets counts each ORIGINAL dA increment at most R times. The source term is at most 2cR(T+R). This proves C15 and its O(h) factor on [h,2h]. A uniform whole-horizon variance bound would not prove that factor; the candidate correctly uses the window estimate instead.

## 3. Homogeneous two-feature current and its carrier

For f_i=p h_i^2 the exact forward equation is

    partial_s f_i=(1/2)D^2:(C f_i)
                  -div(2p h_i C grad h_i)+p|grad h_i|_C^2.

Expanding with div(Cp)=-Wp/s leaves `-div(p h_i C grad h_i)`, which matches the candidate's definition of J_i and the coefficient one in C8. The Gaussian covariance decreases, giving anti-heat. Differentiating the homogeneous risk gives C9: the J contribution has coefficient -2, the Fisher term is negative, and the weighted birth is positive.

C10 follows by conditional Cauchy-Schwarz in each actual h_i^2 carrier. The arbitrary-observer W4 quotient uses that same carrier for the within-component increment covariance. For the history part, the uniform Student posterior mean bound gives two weighted component means of size at most L, and hence `|K_history|<=2L n beta(1-beta)`. This is C11 with its precise E_2, not an unweighted base-mass risk. Three Young allocations, W8-W10, and the full positive birth prove C12 with structural constants. No small-feature denominator or forward-entropy term has been omitted.

## 4. Physical face and fine-frame transfer

Integrating -D E gives exactly the endpoint strips and `int dt[E(R)-E(r0)]` in C16. This retains the original physical carrier b du=dt and the separate noise Fisher carrier a du.

At physical time t, conditional projection gives

    E|H_i^(t+r)(U(t))-B_i(t)|^2
                     <=E|B_i(t+r)-B_i(t)|^2.

The bound `|x^2-y^2|<=2|x-y|` on [0,1], Cauchy-Schwarz in t, and C5 give C17. The sqrt(r) factor is real and is integrable against dr/r for fixed native parameters. This statement does not assume a conditional-clock source estimate. The homogeneous Brier functional is coordinatewise 1-Lipschitz because its two first derivatives lie in [0,1], so contraction of the same observation channel transfers the stated L1 error to its risk.

The estimate does not itself establish a native spatial-only risk bound for that channel. The candidate explicitly retains that distinction, including the velocity issue and changing Student widths. The endpoint r=0 equals the actual native feature after squaring the coherent square-root martingale; true exits remain separate bounded-mass errors in the prescribed limiting order.

Finally, C18 follows pointwise from `g_0+g_1<=1+delta_sep` and `2(1-exp(-kappa F_I/2))<=kappa F_I`. Its coarse-observation interpretation remains conditional on the additional kernel comparison stated there.

## 5. Remaining obligations

The audit covers the once-paid source correction, the exact target chronology, and the correct homogeneous carrier. It does not pay the across-history term C11, prove a positive communication face, or join observers of different widths. Those are explicitly open in the candidate and are not consequences of this audit.
