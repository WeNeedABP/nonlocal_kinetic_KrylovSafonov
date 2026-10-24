# A power gap under a finite phase level-set complexity bound

Version PCG1, 2026-10-24. **Complete self-checked corollary candidate; independent review pending.** This strengthens the fixed-oscillation phase-variation result to a square-root defect estimate for periodic shapes with a bounded number of phase excursions. Arbitrarily sharp pulses and non-polynomial shapes are allowed. There is no spatial complexity hypothesis.

Dependencies: the actual contact energy and real kernel realization FHG2 in finite_harmonic_gap.md, frozen c87e9c45d3ef9e5573bce4729663128de0555998; and the controlled slow traversals, empirical phase Fourier estimate, and discrepancy bound PVG3–PVG5 in phase_variation_gap.md, frozen a3aca0c6f27527f6ffbf214f97790c5e0dbaf263. Both complete files have separate NO_GAP_FOUND reviews. No change to either dependency is made here.

## PCG1 — Statement

Use the one-dimensional OU transport B and the full increment-even ellipticity class of FHG/PVG. Let U(q,z)=W(omega q,z) be real, |U|<=1 globally, with W 2pi-periodic, omega>=omega_min>0, and the local classical regularity of PVG1. Suppose
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e
\]
globally, almost everywhere. Define on the fixed receiving interval I and J=[-1,1]
\[
 g(\theta,x)=\tfrac12\int_J W(\theta,x,v')dv'.
\]
Fix an integer N>=1. Assume that for every x in I and every real c the open subset of the phase circle
\[
 A_{x,c}=\{\theta:g(\theta,x)>c\}
\]
is either empty, the whole circle, or a union of at most N disjoint open arcs. Then for each compact K in phase space,
\[
 \left(\operatorname{osc}_{q\in\mathbb R,\ z\in K}U\right)^2
 \le C_{K,N,\omega_{\min}}e.                            \tag{PCG1.1}
\]
The bound is uniform over all omega>=omega_min. There is no separate bound on normalized phase derivatives, temporal Fourier degree, spatial derivatives, or spatial level crossings. The hypothesis does imply bounded phase variation of g by the one-dimensional level-set formula, but it places no uniform phase-variation bound on U at individual receiving velocities.

A trigonometric polynomial of degree at most N satisfies the phase arc-count hypothesis for its receiving average, so this contains the high-frequency-uniform part of FHG. A periodic square-like pulse with smooth but arbitrarily sharp rising and falling edges also satisfies the hypothesis with a fixed N. No inference from an arc-count bound on U at each separate v to a bound on its v average is assumed; the hypothesis is explicitly on g.

## PCG2 — The empirical measures agree on every allowed superlevel set

Set d=1/(32N). Apply the explicit choices in PVG3–PVG5 with this discrepancy target. They give integers M,n, inverse-speed accuracy eta, slow scale S, and an actual controlled crossing schedule, depending only on N,omega_min and structural parameters, with the following property. For each successful contact path, the empirical phase measure mu_x formed from its n crossings satisfies
\[
 |\{x\in I:D(\mu_x)>d\}|\le |I|/8.
\]
The event has a probability p_0>0 uniform in the individual profile, frequency, and microscopic cutoff. Construct the upper and lower contact processes independently. On their joint successful event there is a path-dependent set G of measure at least |I|/2 where both discrepancies are at most d.

If A is a union of at most N disjoint open arcs, star discrepancy bounds
\[
 |\mu(A)-H(A)|\le 2N D(\mu),                             \tag{PCG2.1}
\]
with H normalized Haar measure. For one arc, subtract the two cumulative distribution values and take the corresponding one-sided limits. This covers open endpoints even when an empirical atom lies on the boundary. Add over the disjoint arcs. The empty and full-circle cases have zero discrepancy. Consequently, on G, for every allowed A,
\[
 |\mu_{+,x}(A)-\mu_{-,x}(A)|\le4Nd\le1/8.             \tag{PCG2.2}
\]
The comparison is uniform over the chosen arcs; A may depend on x and on the profile. No measurable-set independence from the paths is needed because (PCG2.1) is a deterministic statement about each empirical measure.

## PCG3 — Applying the comparison at the contact midpoint

The upper and lower contacts have values c_+,c_- satisfying
\[
 \Delta:=c_+-c_-\ge\nu-C_K e,
 \qquad \nu=\operatorname{osc}_{q,z\in K}U.
\]
Separate the trivial case e>=c_K nu; then boundedness already gives nu^2<=C_K e. Otherwise Delta>=nu/2. Put c=(c_++c_-)/2 and A_x={theta:g(theta,x)>c}. Define the squared empirical errors
\[
 E_\pm(x)=\int|g(\theta,x)-c_\pm|^2\,d\mu_{\pm,x}(\theta).
\]
Whenever an upper sample lies outside A_x, its error is at least Delta/2. Whenever a lower sample lies inside A_x, its error is at least Delta/2. Therefore
\[
 \mu_{+,x}(A_x)\ge1-4E_+(x)/\Delta^2,
 \qquad
 \mu_{-,x}(A_x)\le4E_-(x)/\Delta^2.                       \tag{PCG3.1}
\]
Combining with (PCG2.2), for every x in G,
\[
 E_+(x)+E_-(x)\ge c\Delta^2.                             \tag{PCG3.2}
\]
Integrate over G, restrict to the joint successful event, and take expectation. The lower side is at least c Delta^2|I|p_0^2. On the upper side enlarge G to I and drop the other process's event indicator. FHG2's unconditional energy and martingale budgets, the full-kernel lower bound to J, and coarea on each crossing give
\[
 E\left[\mathbf1_{E_+}\int_I E_+(x)dx\right]
 +E\left[\mathbf1_{E_-}\int_I E_-(x)dx\right]\le C e.
\]
Thus Delta^2<=Ce and (PCG1.1) follows. All control parameters were chosen from N,omega_min and structural parameters, independently of nu; this is the reason the conclusion is a power estimate rather than only a fixed-threshold gap. For e=0 apply the positive-error statement with arbitrary small errors.

## Limitation

This excludes fixed or subpower compact oscillation for the displayed finite phase level-set complexity class, including a bounded number of arbitrarily sharp phase pulses. It does not cover phase profiles whose receiving average develops an unbounded number of superlevel components. Together with OPG, it shows that the proposed rapid-front counterexamples must evade both the finite spatial and finite temporal sign-complexity conditions. Neither condition is supplied by the original target hypotheses.
