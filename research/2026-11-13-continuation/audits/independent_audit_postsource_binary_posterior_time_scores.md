# Independent audit of postsource binary-posterior time-score uniform integrability

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Audited source: PRC-T v1, notes/postsource_posterior_time_scores_and_uniform_integrability.md, exact Git blob 8c83514a9b0a49704523815c7dbedebbd58db243.
Verdict: **NO_GAP_FOUND in the stated postsource binary-posterior scope.**

This is an audit of a new time-score integrability lemma. It does not establish a full time-Lp score bound, a source-active estimate, an estimate for a time-dependent harmonic target's posterior, or a sign for the native physical covariance.

## 1. Exact inputs and population

I read the complete exact PRC-T source and used the previously read complete exact PRC-L v2 (1869d07b4d3dfd8eae17a05b2f88b0e8178f6049), JBP v1 (8435117a14ed78899841d99957ccb64c3d01d5e1), PRC v1 (bcc24c5be9d723a0ef1df376fb913221e30739fc), and HRP v1 (88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71).

The law here is the original full forward population, with its immutable binary tag. The observation kernel uses the same fixed positive Gaussian floor epsilon, the same fresh receiver, and the same endpoint ground. No modified occupation, new reset law, or conditional source population is inserted.

After the source strip, the density derivative consists only of the physical generator action on the actual observation kernel. At fixed output O=(f,d), the kinetic transport of the kernel cancels exactly. The multiplier h(f) is independent of physical time at fixed O and cancels from the relative density derivative.

## 2. Finite-mark relative Lp estimate

Write the kernel without h as
K(v)=g(v) rho(v-d) phi_epsilon(f-x-(T-t)v).
The reference conditional law given O is the g-weighted parent measure and its actual receiver/Gaussian noises. For either color, A_i/p is a conditional expectation of the corresponding kernel-relative generator expression, with the color indicator bounded by one.

For |w|<=1, evenness permits pairing before any estimate. Taylor's formula supplies |w|^2 times second velocity derivatives of K along v+s w. The ground ratios and their first two logarithmic derivatives are uniformly bounded on this bounded shift range. The receiver has bounded relative derivatives. The Gaussian ratio is a bounded-shift likelihood multiplied by a fixed polynomial in the shifted Gaussian variable. Every finite moment of this expression is finite and uniform over the arbitrary current parent phase, for fixed epsilon and bounded horizon.

Conditional Jensen followed by Minkowski therefore leaves the integrable mark factor integral |w|^2 nu(dw). This constructs the small-mark part directly and does not differentiate q.

For 1<|w|<=R, the ground ratio is bounded by a constant depending on R. The same finite Gaussian likelihood moments and the finite annular mark mass give the claimed bound. Combining the two ranges proves PCT1. The final p-weighted integral is at most the corresponding unweighted-h integral because 0<h<=1, so the factor on the right is the original parent mass M_t(1).

All constants may depend on epsilon, R and the selected finite exponent. None depends on phase derivatives of the coefficient or on the native approximation stage.

## 3. Full tail, quotient split, and uniform integrability

For |w|>R, integrating the absolute incoming and outgoing kernel actions over O costs at most g(v+w)+g(v), since the receiver and Gaussian kernels each integrate to one and h<=1. Boundedness of g and the original row then gives C R^(-sigma) M_t(1). This retains the entire tail. It does not use Gaussian-shift Lp estimates on unbounded marks.

The quotient derivative is
u_t=(A_1-u(A_0+A_1))/p.
Splitting this algebraically at R is legitimate. The finite-mark term has the PCT1 relative Lp bound. The p-weighted absolute value of the tail term is bounded by the L1 norms of its density numerators, giving PCT3.

For an error 0<=e_obs<=1, Holder yields
integral p e_obs |(u_t)_(<=R)| <= C_(epsilon,R,p) d^(1-1/p),
because e_obs raised to the conjugate exponent is at most e_obs. The tail contributes C R^(-sigma), uniformly over the bounded physical-time/horizon domain. This is precisely PCT4.

The order of limits is essential and is stated correctly: keep epsilon and R fixed while the native error tends to zero, then send R to infinity. The result proves the needed uniform absolute continuity of the time-score integral against vanishing bounded errors. It does not assert a uniform Lp norm for the full score.

PRC-L's L1 absolutely continuous density identity gives pointwise absolutely continuous versions for almost every output by Fubini. The quotient derivative is then valid almost everywhere on the positive-density set. No unproved time derivative of a fitted selector is used.

## 4. Native-error application and source limitation

Conditioning a bounded phase error on the same current observation preserves its mean. Thus the optional application to the current-prior conditional error of U minus its literal receiver average uses precisely the small error measured by HRP, after the established endpoint-ground comparison.

For the stated ballistic test, free transport cancels the changing observation arguments, leaving the fixed-output time derivative of u. The lemma controls this new explicit derivative term in a postsource weak-transport calculation. Existing spatial-generator/bracket estimates and the actual endpoint terms must still be retained; PRC-T does not replace those parts of that calculation.

During source activity the additional quotient numerator is b_1-u(b_0+b_1). Multiplication by the current conditional error is bounded against the birth-output density b_0+b_1, not against p. The change of prior is real. Literal receiver fidelity of a true field is not by itself an identification of the current-prior conditional error under that birth measure. The source-active contribution is therefore correctly left outside this lemma.

## Conclusion

The finite-mark Lp / full-tail L1 decomposition yields a rigorous, cutoff-independent uniform-integrability statement for the time derivative of the unrestricted immutable binary posterior after the source strip. It removes this one postsource time-test obstruction while preserving all physical marks. The active source, endpoint payments, and signed coefficient/label covariance require their own estimates.
