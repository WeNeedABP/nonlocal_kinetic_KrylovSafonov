# Independent audit: invariant receiver adjoint threshold

Date: 2026-11-09 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated functional obstruction and subcritical invariant-weight criterion.**

Frozen source: `notes/invariant_receiver_adjoint_threshold.md` (IAT), Git blob `432a27249c509a6d2e77e7b49036b6727772e3ca`.

The complete source and the exact IWE invariant-kernel example were read. The argument is an instantaneous functional calculation, not a native source-bounded evolution or an endpoint-overlap result.

## 1. Invariance, adjoint sign and full tails

The angular function is nonzero because the quotient of the two defining even angular functions is nonconstant in dimension at least two. Orthogonal projection gives both the zero angular invariant moment and the strictly positive second moment. Angular integration of each radial cutoff cancels the incoming-minus-outgoing mass exactly. Thus this particular example has cutoff invariance, stronger than merely distributional invariance.

In the adjoint Taylor expansion, the first receiver difference contributes a negative sign and the angular first moment contributes another. Their product gives the positive coefficient in IAT5. The remainder is bounded by the radial integral of r^(1-sigma), uniformly in the lower cutoff. The oscillatory change of variables gives the claimed logarithm at sigma=1 and the power |v_1|^(1-sigma) above one. Integration by parts and pairing consecutive sine half-periods verify strict positivity of the power coefficient. The truncated oscillatory integrals have the stated integrable domination, so the distributional adjoint really is the locally integrable function displayed in IAT7. Outside a fixed receiving compact only the original stable far tail remains.

## 2. The fixed-kernel, fixed-test obstruction

Both bump sequences have one unit of mass, remain away from the unique genuine minimum at zero, and have one fixed receiving-weight mass bound. The baseline has a quadratic minimum and sub-sigma growth, so its full receiving integral is finite. The distant bump contributes uniformly to the contact curvature despite its diverging supremum.

The same nonnegative test has opposite prescribed first derivatives at the two bump locations. Rescaling a bump of radius a_n/10 around normal distance a_n gives exactly the leading positive or negative singular term in IAT10. All other contributions are uniformly bounded. Finite-cutoff duality and the established integrable adjoint limit justify the integral identity separately for each n. This disproves the proposed bounded positive-L1 receiver test for one invariant kernel; it does not provide a common original source cap.

## 3. Surviving estimates and scope

Local L^p integrability holds exactly in the displayed strict range, and interpolation of the bounded nonnegative height with its weighted L1 mass gives IAT11. The argument retains the far-tail term and does not claim this L^p property for arbitrary invariant kernels.

For sigma<1, subtracting psi times the truncated adjoint of m leaves the absolutely convergent first-difference commutator. Distributional invariance eliminates the remaining term only after passing to the limit. This does not assume radial-cutoff invariance for a general m. The first-difference integral is bounded locally and has the correct stable decay away from the support, proving IAT12 and its weighted receiver bound.

The unrestricted problem supplies neither a common invariant weight nor a uniform receiver-adjoint multiplier. IAT does not close the original signed spacetime receiver or spatial communication obligations.
