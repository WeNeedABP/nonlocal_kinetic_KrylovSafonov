# Independent audit: curved route projection bounds and the conditional floor

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSION:
communication_route_projection_frostman_and_floor_obstruction.md,
58a077c87c1b2d53186c44363825cdcbbd9f70fc.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Read the entire candidate and reconstructed the curved initial offset,
exceptional intersection set, uniform quadratic sublevel estimate,
conditional PTC contradiction and finite-window rate calculation.
The MRT entrance was independently checked in the named prior receipt.
No formal verification is claimed.

VERDICT: NO_GAP_FOUND in the stated non-stable calibration scope.

## 1. The initial curved offset preserves the actual route

The variable \(A\) is independent of every routing/source object and is
known initially. Therefore
\(X=A+tA^2+Y,\ V=A^2+U\) satisfies the exact kinetic identity and
preserves the martingale property, the distinguished source compensator,
and every actual descendant future. It does not assert independence
after conditioning on a terminal phase.

For two rational carrier lines, unequal total velocities imply the
intersection-time formula in MFR3. On each compact subset with
denominator bounded below by \(1/m\), that formula is Lipschitz in
\((A,A')\). The \(4^n\) squares of diameter \(O(16^{-n})\) covering
\(C\times C\) have images of total interval length \(O((1/4)^n)\).
The exceptional time image is consequently null. A countable union
over denominator cutoffs and rational pairs is Borel and null.
Equal total slopes create no ambiguity in the velocity.

On an individual carrier, \(A\mapsto A+tA^2\) is strictly increasing
for \(t\ge0\); its inverse is continuous on the carrier. Enumerating the
countable carriers thus gives the claimed joint Borel graph off the
fixed exceptional time set.

## 2. The terminal projection estimate is genuinely uniform

For \(a^2+b^2=1\), the polynomial coefficients
\((a,at+b)\) stay away from \((0,0)\), uniformly for \(0\le t\le T\).
They also remain in a compact set. If the quadratic coefficient is
bounded below, completing the square bounds each component of a
level strip of height \(r\) by \(C_T\sqrt r\). If it is small, the
linear coefficient is bounded below, and the derivative remains
bounded away from zero on the fixed small interval containing \(C\);
the component length is then \(O_T(r)\).

There are at most two components. Applying the \(1/4\)-Frostman
interval bound to each gives \(C_T r^{1/8}\), uniformly in the
projection, time, target center and independently fixed route.
Mixing the routes preserves that estimate. The spatial projection
alone has the stronger \(r^{1/4}\) bound because its derivative in
\(A\) is at least one.

Thus this calibration really does retain every normalized
UNCONDITIONAL terminal linear-projection test. It does not retain
the full conditional PTC premise.

## 3. The POSThistory comparison detects the missing floor

At a genuine source, the POSTvelocity and the rational routing schedule
are known from the source history. On no further source before the
midpoint age \(u_n\asymp2^{-n}\), MRT's deterministic error bound puts
the velocity within \(D_n=C\varepsilon2^{-n^2-n}\) of that POSTvelocity.
The conditional probability of this event is \(e^{-\lambda u_n}\).

Conditional PTC for a genuine stable row instead bounds the same
known-center tube by
\[
 C(D_n/u_n^{1/\sigma})^\beta
       \le C_\varepsilon2^{-\beta n^2+O(n)}.
\]
A source-history-measurable positive age is legitimate here. One can
disintegrate the actual shifted law over that history, or rescale
\((V_{S+u_n a}-V_S)/u_n^{1/\sigma}\) on \(0\le a\le1\);
the age is already known at the initial sigma-field and the rescaled
row has the same structural bounds. Thus no future no-source
conditioning is applied to the admissible law.

The coupling lower bound MFR10 is the elementary inclusion
\[
 \{|V_{\rm cal}-v|\le D,\ |V_{\rm adm}-V_{\rm cal}|\le D\}
 \subset\{|V_{\rm adm}-v|\le2D\},
\]
applied to the two specified conditional marginals. It is a
super-small-scale obstruction, not a macroscopic separation claim.

## 4. Exact and approximate quantization are correctly separated

A \(dt\,dw\)-absolutely continuous compensator charges neither a
predictable countable set of increments nor a predictable time atom.
The exact rational routing is therefore unavailable in that class.

For a receiving mark interval of radius \(r\le d/4\), situated a fixed
fraction of \(d\) away from zero, integrating the upper density gives
\(C\Lambda r d^{-1-\sigma}\). Integrating over the available time
\(\tau\) gives MFR11 and its necessary order-one-success condition
\(r\gtrsim d^{1+\sigma}/\tau\).

For MRT's superlacunary \(d_n=e_n/\Delta_n\), the ratio
\(d_n^\sigma/\Delta_n\) tends to zero. The candidate is correct not to
claim that this one-step upper bound alone rules out accurate finite
rounding windows. The complete residual lower activity, detected by
conditional PTC, is the actual obstruction to retaining its whole
ultra-small near-ballistic tube.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The curved initial offset improves every unconditional projection
without concealing the source history from the conditional comparison.
Once that history is retained, the super-small route tube contradicts
the true stable-floor theorem directly.

SUPPORTING_VERSIONS:
- MRT, communication_martingale_rational_route_countermodel.md,
  f5b03a34520a5aad7f8f5f201627dc3c0d89bca4.
- MRT audit, pairing_audit_martingale_rational_route.md,
  79ca6e58ddebb8326adf9cd4416e9308f5f667a9.
- PTC, source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, read completely.

ISSUES:
No material gap found. The calibration is not an admissible full-row
law and does not settle arbitrary Borel graph occupation. It does
show that adding only unconditional linear-projection concentration
to the two-cone/martingale package cannot supply the missing argument.
