# Independent audit of NBR32: nonstable observer, native Brier current, and mark entry

Date: 19 November 2026 UTC. Auditor: `/root/native_law`.

Candidate: `../notes/alternative_nonstable_native_brier_and_mark_entry.md`, exact Git blob **`57cb11a6ec530d2500b5f8628c5ff5c62bd30e97`**.

## Verdict

**NO_GAP_FOUND in the stated exact-current specialization and frozen coefficient calibration.** The source absorption uses the genuine live native bracket, and the observer's entire positive age dissipation cancels on the characteristic partial_t-partial_h. The coefficient-only mark-entry obstruction persists for this new observer. Neither result controls the signed native covariance over a positive physical-time strip.

I read the complete NBR32 candidate, the complete NQF32 source at `25eef00f7e38a093d58ed686a7d24bec6afdd986` and its root audit, and rechecked the full NBC32 identity at `7715d914075df2823ed03ce922c273fa4f9610ba`. The earlier MEB32 and SDC32 source hashes in the candidate match the materialized files, respectively `6d96b79360382abc8ca3b89eda3199a88d09fa51` and `9ab2a97e66c085f902114421c4dadaad978c4773`; their matching conclusions had already been inspected in this run. The new observer calibration is independently reconstructed below rather than inferred from those older observers.

## 1. Physical, age, and covariance signs

NQF's positive age measure A_h and its physical commutator obey C_h=A_h-L_(b_h), with b_h(w)=a 1_(|w|<=c h^(1/sigma)). Thus the actual observed phase and first-label equations have the physical residual row k-b_h, plus the common positive generator A_h. The latter contributes minus D_(A_h) to the convex moment V=int Q^2/P and hence plus D_(A_h) to R=E F^2-V. The auxiliary-age equation contributes the same plus D_(A_h) to partial_h R. This verifies both signs in NBR2 and their exact cancellation in NBR5.

At fixed w, b_h(w) is independent of the source state and label. Subtracting it from k changes the two posterior moments by b_h and b_h u, respectively, so their covariance e_w is unchanged. Directly multiplying the Brier gradient difference by the two residual flux differences gives precisely the common-row energy and the signed covariance in NBR3. Evenness permits the symmetrized energy to be written as int N_w(Delta_w u)^2. Every occurrence uses the same physical w.

There is no age derivative of b_h in this identity. The age derivative acts on K_h. If a later argument differentiates a coefficient feature chosen to be k_w-b_h(w), it must add that feature derivative; the candidate correctly avoids claiming otherwise.

## 2. The live-source absorption remains exact

The test G_h=K_h*u stays in [0,1], and translation commutes with this same convolution. Hence Jensen gives the actual physical test energy inequality with residual lower factor

    k/(k-b_h)<=ell/(ell-a).

Applying Young's inequality to 2 D_F Delta_w G_h, while retaining the genuine D_F^2 term and the complete finite-variation source, yields NBR4 with the stated constant 1+[ell/(ell-a)]/eta. The calculation works for a history-dependent stopped label and includes the true exit jump. It introduces no inverse observation-age factor and no coefficient mark summation beyond the already present reserve.

For a characteristic partial_t-theta partial_h, the surviving positive age term is exactly (1-theta)D_(A_h). Its faces change with theta. There is no free positive amplitude term remaining when theta=1. The finite-annulus and legitimate spatial-cutoff interpretation is appropriately retained; this audit does not certify that a nonintegrable signed boundary current vanishes.

## 3. Fixed-row high-frequency calibration for the new observer

For h=tau r_n^sigma and velocity frequency k_n=r_n^(-1), NQF's two exact scalings give

    hat K_h(0,k_n)=exp[-a c^(-sigma) F_1(0,c tau^(1/sigma))]=A(tau).

The exponent is positive at nonzero frequency, so A lies in a compact subinterval of (0,1) when tau ranges in a fixed compact positive interval. Extracting exp(i k_n v) from the convolution leaves an error bounded by the modulus of continuity of the fixed Gaussian prior against the concentrating observer. This tends uniformly to zero on compact phase sets, uniformly in that tau interval. The corresponding denominator tends to the strictly positive Gaussian density.

On the annulus E_n, k_n w has absolute value between 1/2 and 1. The velocity average of the squared difference of the two cosine values tends to 1-cos(k_n w), bounded below uniformly on this range. The finite-interval averaging error is O(k_n^(-1)), uniformly in w. The Gaussian prior and convolved denominator have positive lower bounds on a fixed compact box containing both shifted points. Thus the diagonal physical coefficient energy is bounded below by c r_n^(-sigma), as in NBR10, for every fixed p>=1.

Choose a tau interval whose endpoint ratio is smaller than 2^sigma. The associated age intervals are pairwise disjoint and have length proportional to r_n^sigma. Each contributes a fixed positive amount to the full age integral. This verifies the logarithmic divergence claim without any assumed variable-row density or native-history property.

## 4. The global amplitude-drop limit and entry weight

The amplitude 2a doubles the exponent, so its velocity attenuation is A(tau)^2. The asserted potential-drop limit can be justified globally, not only locally: the posterior coefficients remain uniformly bounded, the convolved Gaussian laws are uniformly tight as h tends to zero, and the local approximation above holds on every compact set. Alternatively, use L1 translation continuity of the Gaussian prior to obtain the corresponding global first-moment approximation. Oscillatory Gaussian integrals then give

    V_a^w-V_(2a)^w -> (q_1^2/2)[A(tau)^2-A(tau)^4]>0

uniformly on the declared compact tau interval. The constant q_0 terms and the first-order cosine averages cancel or tend to zero.

The Hilbert feature q(z,.) has a bounded norm in L2(min(1,|w|^2)nu), because its defining measure is finite. That Hilbert space is infinite-dimensional; no bounded point evaluation or finite-rank representation follows. The candidate's terminology has been corrected to state this explicitly.

For a physical mark entering the derivative-controlled region at h_w comparable to |w|^sigma, the elementary integral of h^(-2/sigma) from h_w to a fixed coarse age has leading order h_w^(1-2/sigma), since sigma<2. Multiplying by |w|^2 gives |w|^sigma. Against the original stable mark measure this is exactly the logarithmic radial weight dr/r. The positive amplitude drop just verified persists at each entering scale, so enlarging a fixed-feature modulus by logarithms does not make these entry faces summable.

## 5. Scope retained

The frozen Gaussian prior is not claimed to be an actual native positive-time history. The coefficient-only energy is not the signed covariance C_cov, and its divergence is not a target counterexample. The nonstable probability factor, logarithmic score estimates, and exact Brier source absorption remain valid auxiliary resources. A complete use still needs the native signed temporal comparison with actual entrance, terminal, fine, transport, and exit faces.

Version note: the first reviewed bytes were `bbab3d94ba68559a80700b6f2dedbc80d369eee9`. During this audit the author replaced the ambiguous phrase “finite Hilbert space” by the precise finite-measure/bounded-norm statement, explicitly retaining infinite dimension. No mathematical formula changed. This verdict binds the final hash stated above.
