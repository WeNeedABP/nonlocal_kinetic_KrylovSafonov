# Independent audit of scalar occupation primitives and the full inner-tail comparison

Date: 2026-11-18 UTC. Reviewer: /root/communication.
Source: SOP31 v1,
\`notes/alternative_scalar_occupation_primitives_full_tail.md\`,
Git blob \`9975e5026ae4fc3a438d0ea0140becbee37f67f2\`.

**Verdict: NO_GAP_FOUND in the stated auxiliary theorems.**
The proof controls scalar spatial measures after ordinary physical-time
integration, uniformly over deterministic intervals, one actual stop and
bounded immutable initial weights. It does not control the unmollified
joint time-position occupation.

## 1. Projected velocity concentration

Projecting the full even mark density onto a unit vector gives a scalar
stable-comparable row: integrate the orthogonal coordinates and scale them
by the scalar mark. Reversing all mark coordinates proves evenness.
Changing between symmetric full-vector and scalar truncations adds zero
drift by the same symmetry; the finite truncation difference is integrable.

BCP30's positive nondegenerate barrier, previously read in full, therefore
gives SOP7 conditionally on the initial sigma field and uniformly in its
state. The bound can be capped by one. Splitting the time integral at a
constant multiple of \(\delta^\sigma\), and choosing
\(0<\kappa<\min(\kappa_0,\sigma)\), gives SOP8. This use needs no initial
density, no receiving density, and no independence of the actual row.

## 2. The stopping clock counts the entire small-jump martingale

The decomposition at \(\eta/8\) is legitimate for every \(0<\sigma<2\).
The small compensated martingale has expected quadratic variation
\(C\Lambda H\eta^{2-\sigma}\); the larger marks have expected count
\(C\Lambda H\eta^{-\sigma}\). Every finite-annulus compensation drift is
zero by increment evenness.

For the clock stopped after finitely many blocks, square-integrable
martingale increments across its successive stopping times are orthogonal.
Their squared expectations sum to at most the total expected bracket.
Every completed small-martingale exit has increment magnitude at least
\(\eta/2\); exits caused by a large mark are counted separately.
This proves the uniform expected block bound. Removing the finite
block cutoff shows that the clock is finite almost surely. Between
starts the actual velocity changes by at most the stated \(\eta\).
No future quiet event is conditioned on, and all inner activity remains.

## 3. Exact coarea approximation on each block

A good block has fixed scalar velocity sign and speed bounded below by
\(\delta\). Intersecting it with a deterministic interval and one stopping
interval leaves an interval. Its scalar position map is therefore
bi-Lipschitz onto its exact image, with the ordinary inverse-time density.

For the step approximation in SOP12, changing back to time gives the
error integrand
\[
 \left|\psi(V_t)
       -\psi(v_k){|e\cdot V_t|\over|u_k|}\right|.
\]
It is bounded by
\(\operatorname{Lip}(\psi)\eta+
 \|\psi\|_\infty\eta/(2\delta)\).
This proves SOP13 even for signed \(\psi\). Each resulting interval step
has spatial BV seminorm at most \(C\|\psi\|_\infty/\delta\).

A bad block is contained in \(\{|e\cdot V_t|\le3\delta\}\), so SOP8
pays all its expected occupation. The block count pays the sum of step
BV norms. An immutable path weight between zero and one does not alter
any estimate. The combined translation bound is exactly SOP14.
First sending \(\delta\) to zero and \(\eta/\delta\) to zero proves
absolute continuity by total-variation approximation by densities.

For the quantitative choice
\[
 \eta=\delta^{\kappa+1},\qquad
 |h|=\delta^{(\kappa+1)(\sigma+1)},
\]
all three errors in SOP14 are \(O(\delta^\kappa)\).
Thus the claimed exponent
\(b=\kappa/[(\kappa+1)(\sigma+1)]\) is correct. Constants are independent
of the entrance law and the chosen deterministic interval. An arbitrary
predictable weight would destroy the interval-image step structure;
the theorem correctly excludes it.

## 4. The common outer marks and the comparison stopping time

Under SOP4 the outer jump measure has its deterministic constant-row
compensator relative to the original filtration. The Poisson
characterization, equivalently its exponential characteristic martingales,
gives the requisite independent-increment outer noise. Adjoining an
independent constant-row inner noise preserves this characterization
relative to the enlarged filtration.

Using the same outer marks and replacing only the full inner martingale
therefore constructs an additive stable velocity with the same entrance.
The difference is square integrable, with bracket bounded by
\(C_H\varepsilon^{2-\sigma}\). Doob's inequality and integration of the
velocity difference give SOP15.

The original stopping time remains a stopping time in the enlarged
filtration. The additive process still has its constant characteristics
there, so Theorem A applies to its occupation cut off at that **same**
time. No identification with its own independently defined physical exit
is used.

For spatial mollification at radius \(\rho\), coupling gives an \(L^1\)
error bounded by
\[
 C\|\psi\|_{\rm BL}(1+\rho^{-1})
                         \varepsilon^{(2-\sigma)/2}.
\]
The shared stopping indicator is essential to this direct estimate.
The two separate translation moduli cost \(C\rho^b\). Optimizing proves
\[
 \theta={(2-\sigma)b\over2(1+b)}.
\]
The argument treats all marks below \(\varepsilon\) in one bracket
estimate and has no hidden number-of-shells factor.

## 5. Sharper bounded-entrance-density rate

The additive scalar velocity marginal is convolution of its initial
marginal with a probability measure, hence retains its initial density
upper bound. On each deterministic cell, the expected low-speed cost is
\(CD\delta\), and the actual additive oscillation cost is
\(Ch\eta^{-\sigma}\).

On the global coupling-good event both position paths are monotone on a
good cell. The coarea approximations have errors
\(Ch\|\psi\|_{\rm BL}\eta/\delta\); their exact image endpoints differ
by at most \(H\zeta\). Comparing the two interval steps consequently costs
\(C\|\psi\|_{\rm BL}\zeta/\delta\) per cell. Truncation by the same \(J\)
and \(\tau\) preserves these facts. The bad global coupling event costs
\(C\varepsilon^{2-\sigma}/\zeta^2\).

This reconstructs all five terms of SOP18. Substitution of SOP19 gives
the same exponent \(\gamma=(2-\sigma)/(4\sigma+7)\) in each one:
\[
 h\eta^{-\sigma}=\varepsilon^\gamma,\quad
 \varepsilon^{2-\sigma}\zeta^{-2}=\varepsilon^\gamma,\quad
 \eta/\delta=\varepsilon^\gamma,\quad
 \zeta/(h\delta)=\varepsilon^\gamma.
\]
Harmless fixed factors impose the strict speed margins. No actual
phase-density hypothesis is used.

## 6. Time convolution and precise scope

The difference of the joint occupations has a spatial-measure-valued
time primitive uniformly bounded by \(C\varepsilon^\theta\).
Integrating a time mollifier by parts gives the term
\(H\|\varphi_\delta'\|_1\) and the true terminal primitive boundary.
This is exactly SOP20, with \(C(1+H/\delta)\varepsilon^\theta\).

The inverse crossing-time substitution used in coarea cannot preserve
an arbitrary bounded joint test in \((t,x)\). Consequently no removal
of the time convolution, joint occupation density, full vector spatial
claim in \(d>1\), arbitrary predictable live-weight claim, or native
Hölder conclusion is included in this verdict.

The full SOP31 source was read and each load-bearing calculation above
was independently reconstructed. The sole imported analytic barrier is
BCP30, blob \`bbb9892c9fa91b8730486da840ca9c2b5a4d92d5\`.

## 7. Version 3 addendum: measurability and corrected provenance

I compared the preserved version 1 against version 3, source blob
`854c4e42b4e2fb1e5de1c2acfbffe1fd572a92c3`, and read the complete OST
source `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277` at this use point.
**The verdict remains NO_GAP_FOUND for version 3's stated claims.**

Version 3 explicitly requires the immutable weight to be measurable in
the initial sigma field. This matches the conditional law calculations
already reconstructed above. Theorems A and B, their rates and the use
of one common actual stopping time are unchanged.

The added good-step density bound is correct: each step has height at
most `C/delta`, and their expected count is at most `C eta^(-sigma)`.
Its residual mass is `C(delta^kappa+eta/delta)`. Testing a fixed spatial
set therefore yields SOP21 with the same optimization as the spatial
translation estimate. Applying this bound to density superlevel sets
gives weak `L^(1/(1-b))`; the finite mass bound pays low levels.
Any bounded nonnegative live weight inherits this space-only estimate
by domination, without inheriting the signed translation estimate.

These density and space-only small-set assertions are **not new**.
OST's direct choice of the refresh scale equal to the speed threshold
gives the stronger exponent `kappa/(kappa+1+sigma)`, exactly as now
recorded in SOP23. The clock itself is also inherited from OST.
The inspected new assertions are the spatial translation modulus for
signed Lipschitz velocity moments and the all-inner-tail quantitative
total-variation comparison of same-stop spatial time primitives.
The provenance correction does not modify their proof or enlarge their
physical-time-retaining scope.

