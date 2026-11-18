# SC-CRG30-A1 — Independent audit of common-receiver and reciprocal-height reserves

**18 November 2026.** Source CRG30 version 1,
`a7a235af107b99c5641faa48eea28534c9bb41eb`,
`forecast_common_receiver_graph_and_reciprocal_height_reserves.md`.

**Verdict: NO_GAP_FOUND in the exact finite-flux decomposition, pairwise reserve, and own-height reciprocal minimization.** The full-mark signed limit, spatial overlap, and native/copy comparison are not supplied by these identities.

## 1. Finite incoming disintegration

On a finite original mark annulus, the sending measure
\(\omega_i\nu_i(dz)C_i(z)q_i(z,w)\nu(dw)\)
has finite mass under the stated first-variation integrability.
Its receiving pushforward and ordinary disintegration are legitimate
on standard Borel spaces even if the original phase laws are singular.
Any additional logarithmic integrability required in a formula is
retained as an explicit localization hypothesis.

With \(a=\log(C_i(y)/C_i(z))\), \(b=\log g(z)\),
\(d=a-b\), \(t=\log g(y)\), the actual receiving factor is
\(e^{t+d}-1-t+b\). Conditional expectation at the common receiver
turns the exponential into \(e^{t+\ell_y}\). Adding and subtracting
\(\ell_y\) and \(E_{\pi_y}d\) gives exactly (2).
The two reserves are nonnegative and the remaining signed term is
still the actual \(\int a\,d\mathsf F\).

The cap \(t\le\log g_*\) gives the constrained \(\psi\) minimum in
(3). This is applied to one common receiving height, not to a
different value for each incoming edge.

## 2. Pairwise graph reserve

Jensen for the concave logarithm gives
\[
 \log E e^d\ge
 E_{d,d'}\log[(e^d+e^{d'})/2].
\]
Subtracting \(Ed=E(d+d')/2\) yields the exact lower comparison by
\(E\log\cosh((d-d')/2)\). Its small quadratic and large linear
behavior gives (4) with an absolute constant.

For same-color inputs the receiver factor cancels, leaving precisely
the ratio of the two actual sender quantities \(gC_i\). For different
colors the true receiver dual ratio remains. The row may differ
across tags; it stays inside the actual incoming flux.

Because velocity marks preserve physical position, the graph does
not supply spatial overlap absent from the input marginals. This
scope guard is necessary, especially after the disjoint-stripe
counter-calibrations.

## 3. Separate own weights

The two incoming receiver measures may be dominated by their sum.
The corresponding positive incoming coefficients \(A_i,B_i\) are
well-defined by disintegration. Their mutual absolute continuity
on an individual color follows from the strictly positive finite
edge multiplier \(C_i(y)/(g_i(z)C_i(z))\), with the declared
localizations when necessary.

Imposing \(g_0g_1=\mathfrak k\) leaves exactly
\[
 A_0e^t+A_1\mathfrak k e^{-t}
       -(B_0-B_1)t-B_1\log\mathfrak k.
\]
For \(A_0,A_1>0\), the second derivative is strictly positive.
The stated quadratic equation and its positive root solve the
first derivative equation correctly. Cases of zero incoming
coefficient are not included in that displayed positive-root
claim and follow separately by the one-sided infimum if needed.

For \(B_0\ge B_1\), the logarithmic part is
\[
 -B_1\log\mathfrak k-(B_0-B_1)\log g_0
 \ge B_1(-\log\mathfrak k)
            -(B_0-B_1)\log g_*.
\]
The other ordering is symmetric, proving (10). The sender logarithms
and the \(-B_0-B_1\) term remain part of the complete current; the
source does not misidentify (10) as a bound for the entire current.

## 4. Limits and materially compensated histories

The identities are exact on the common finite flux block.
Nonnegativity of the graph reserves alone does not authorize
discarding the remaining full-mark complement or subtracting
unrelated infinite terms.

If an auxiliary history multiplier \(a_i\) is continuous across
physical marks, its true receiver ratio still equals
\(g_i(y)/g_i(z)\). Factoring \(a_i\) into the positive sending
measure preserves the above common-physical-receiver algebra for
the ORIGINAL phase weights \(g_i\). This useful extension does not
assert that the history-dependent total weight itself is one
single-valued phase function. The material/clock part of its exact
full ledger must be checked separately.
