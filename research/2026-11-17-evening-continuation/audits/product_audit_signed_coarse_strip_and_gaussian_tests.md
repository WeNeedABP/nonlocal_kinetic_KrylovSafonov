# Independent audit: signed coarse-band and Gaussian-integral strip obstructions

Date: 2026-11-18 UTC. Auditor: /root/product_current.

Candidates:

- SCB28 v1, \`notes/receiving_signed_coarse_band_log_density_obstruction.md\`, blob **81a187c270567df328330b03f636ca73277b942a**.
- SCG28 v2, \`notes/receiving_signed_coarse_gaussian_integral_obstruction.md\`, blob **5fc9fc0ba2eddb1550ccf6668df5cd22a10d5d62**.

Verdict: **NO_GAP_FOUND for both candidates within their common local all-gradient ansatz.**

The exact first audit is archived in `versions/product_audit_signed_coarse_strip_and_gaussian_tests_v1.md`, blob **a0896fae4976e87798a06fd46f00ea09494dec51**. SCG v2 explicitly requires the fixed coarse density to be bounded with log supremum below Z; this correctly places the complete coarse integral in the declared strip and does not change the proof below.

The result concerns a zero-axis potential whose pointwise matrix is required to pay every gradient pair. SCG's common-row population is used only to test a universal coarse-value hypothesis. Neither candidate proves a sign for the full stable current on that population or a target counterexample.

## 1. SCB: the coarse lower bound propagates

I reconstructed the exact Shannon matrix
\[
 a=\phi_s+\phi_{ss},\quad b=\phi_{uu}+c(u),\quad
 d=\phi_{su}+\Delta/2.
\]
Angular positivity gives \(\phi_{uu}\ge-c=-F''\). Hence \(\phi-F\) is convex with zero endpoints, proving the global upper bound \(\phi\le F\le B\), regardless of the sign of \(\phi\).

Radial positivity implies that \(e^s\phi_s\) is increasing. The integrated backward inequality
\[
 \phi(1,u)-\phi(0,u)\le(e-1)\phi_s(1,u)
\]
gives a lower bound on \(\phi_s(1,u)\) from only the coarse lower bound and the global upper bound. Integrating the ensuing
\(\phi_s(s,u)\ge e^{1-s}\phi_s(1,u)\)
propagates a uniform lower bound to the entire high-density strip. The sign remains correct even when \(\phi_s(1,u)\) is negative.

The one-unit forward/backward inequalities then bound \(\phi_s\) on the interior strip. Angular semiconvexity and bounded values bound \(\phi_u\) on a fixed interior posterior interval. Thus the integrated radial diagonal is \(O(1+B_0)\), the integrated angular diagonal is \(O((1+B_0)L)\), and the mixed entry has a fixed-sign term proportional to \(L\), up to \(O(1+B_0)\) boundary values. The matrix Cauchy--Schwarz inequality yields
\[
 cL-C(1+B_0)\le C(1+B_0)\sqrt L,
\]
and therefore \(Z\le C(1+B_0)^2\).

## 2. The exact CSP extension

The displayed \(j_{00},j_{01},j_{11}\) agree with the exact bilinear Hessian reconstruction in PSO. On \(0\le s\le Z\), \(\delta Z\le M_0\),
\[
 |j_{00}|\le C_{M_0}\delta,\qquad j_{11}\ge-C_{M_0}/[u(1-u)].
\]
On a fixed interior posterior interval the bracket in \(-2j_{01}\) converges uniformly to the nonzero coefficient contrast \(\Delta\). The factor \(e^{\delta s}\ge1\) preserves a structural lower bound on its magnitude and its sign. When \(\delta\) is not sufficiently small, \(\delta Z\le M_0\) already bounds \(Z\); this handles that otherwise missing case.

Adding \(C_{M_0}\delta s\) to \(\phi\) restores the radial monotonicity. Its total change across the strip is bounded by \(C_{M_0}M_0\), and the additional integrated diagonal error is \(O(\delta L)=O(M_0)\). All rectangle bounds therefore persist. The stronger conclusion needs bounded \(\delta Z\), not merely the narrower regime \(\delta Z\to0\).

## 3. SCG: one posterior and one density value suffice

For \(f=\phi-F\), convexity and zero axes give, at a fixed \(\pi\in(0,1)\),
\[
 f(u)\ge f(\pi)/\min(\pi,1-\pi).
\]
I checked both chords separately: for \(u\le\pi\), use the chord from \(u\) to \(1\); for \(u\ge\pi\), use the chord from \(0\) to \(u\). The negative sign of \(f(\pi)\) is retained.

The universal upper bound on \(\phi\) turns the coarse integral lower bound into an \(L^1(\rho)\) bound on its negative part. A fixed positive-mass log-density annulus therefore supplies one \(s_*\) with a controlled value at posterior \(\pi\). Angular convexity extends that lower bound to all posteriors. The preceding value \(\phi(s_*-1,u)\) needs only its global upper bound to give
\[
 \phi_s(s_*,u)\ge-C(1+C_0).
\]
Radial propagation and the same rectangle calculation prove the stated bound on \(Z\). The fixed annulus may lie at negative log density; the CSP factor on its unit predecessor is bounded above and below by structural constants.

## 4. Exact common-row coarse approximation and its limits

For every positive separation, two distinct spatial source slices admit one smooth scalar row taking the two prescribed values \(A_i\). The original colors then have observed moments \(N_i=A_iP_i\) exactly. The rank is one and the row bounds do not depend on the separation.

As the sources coalesce, \(P^\epsilon\to\rho\) and \(u^\epsilon\to\pi\) pointwise. For each fixed candidate, continuity and Fatou's lemma for
\[
 P^\epsilon[\phi(\log P^\epsilon,u^\epsilon)]_-
\]
give the claimed limiting negative-part bound. This needs neither signed dominated convergence nor derivative uniform integrability. No common row with two values at the coincident limiting point is asserted.

The construction is a legitimate universal compact-source coarse test. It need not meet the particular native fixed-separated-anchor conditions, and the candidate explicitly preserves that distinction. Likewise, an intrinsically integrated current that never requires the local all-gradient matrix, or a potential with explicit observation/time dependence and all resulting derivatives retained, is outside both conclusions.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
