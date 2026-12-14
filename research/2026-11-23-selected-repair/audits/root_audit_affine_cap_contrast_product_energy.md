# Independent audit of the affine cap contrast and product interface

Date: 23 November 2026. Reviewer: `/root`.
Subject: **ACP37**, `../notes/repair_affine_cap_contrast_and_product_energy.md`, exact blob **b05326efae305434232da62cc60ed8a8ceca355e**.

**Verdict: NO_GAP_FOUND at the stated actual-field and conditional-product scope.** The observer/copy completion remains an additional obligation. The regularity and moment assumptions in A14/A18 are hypotheses, not established properties of every bounded potential.

## Inputs and field identity

The complete subject was read against PGC35 (`d51f6af0382a6a33828fdc439d07c9addbe04fd8`) and PGR37 (`5b6f177a6aacbc25d9f28339603cce2fc4207b2b`). The fixed actual-law and covariance-independence conventions are those of RTO35 (`b892602da21bb595d11a16dc13a3cc885e57455c`).

The formula `xi=(H+f_1-f_0)/(2H)` lies in [0,1]. If color zero is active, then f_1=H and xi=1-D/(2H); if color one is active, xi=D/(2H). At the common plateau both heights equal H and xi=1/2, so either permitted label gives the same absolute discrepancy D/(2H). Thus A3 is exact everywhere, not only on a low-height subset.

Linearity gives all three identities A4. The PGC bound for the sum of the absolute actual cap sources, and its separate material and paired-curvature ledgers, therefore give A5 with one factor 1/(2H). This argument uses the actual q in the source and in the law. It does not substitute the original reference row for q.

## Full squared increments

On [0,H] the derivative magnitude of `exp(-B f/H)` is at least `(B/H)exp(-B)`. The mean value theorem therefore gives the displayed inverse-Lipschitz bound for each full first increment. Squaring the cap difference uses `(a-b)^2<=2a^2+2b^2`, giving exactly the factor in A6. PGC's full exponential squared-increment energy is O(BM/H), which yields A7 after absorbing the fixed B constants. This avoids the false assertion that a squared first difference is pointwise bounded by a paired second difference.

For a comparison coefficient r, only the nonnegative receiving energy is dominated by `(Q/a)q`. That is legitimate since the actual q has the full floor a. No signed source, material term or alternate occupation law is transferred in this step.

## Literal posterior coefficient

The pair representation of a covariance is
`Cov(r,h)=E[(r-r')(h-h')]/2`. Applying it to h=chi-xi and using
`|r-r'|<=Q` gives a bound by `Q E|chi-xi|`. The denominator in A8 is
bounded below by ell and the other feature factor is structural. Thus A8
holds at the unchanged actual posterior. PGR's small-shift Gaussian moment
estimate and bounded old decision control its complete paired stable integral,
including the large receiving tail. This proves A9 without refitting theta or
the feature denominator.

The discrepancy D/(2H), its prior mean, and the actual physical law are
independent of the realized future covariance. CFC's directional inverse
moment can therefore be applied directly. The common future cap shift
multiplies the current by its scalar s, without changing xi or theta. A10--A11
retain the exact logarithmic entropy modulus; the O(log H/H) simplification
requires the stated bounded unscaled budget.

## Physical products and potential energy

For the full even jump generator, the product rule contains
`int Delta xi Delta P q nu`, with no factor 1/2 in its one-sided energy form.
This is A12. Cauchy--Schwarz on the actual source-time-mark measure and A7
give the square-root term in A13; A5 and the uniform bound on P give its
source term. These remain true on a fixed honest stop by the same integrated
ledgers.

For a nonnegative bounded future potential with `dP=dM-a dt`, the square
identity gives
`E[M]_theta=E P_theta^2-E P_0^2+2E int_0^theta P a dt`.
It is at most a structural multiple of K^2 when `P<=K` and the conditional
future clock is bounded by K. This verifies the stated potential example.
An arbitrary bounded semimartingale need not have this energy bound, and the
subject correctly does not assert otherwise.

## Conditional weighted-kernel estimate

The literal product increment in A15 is exact. Integrating its first term
uses `int K_y(z+L_t w)dy=1` and the uniform corrector increment bound.
The second uses the total-variation translation estimate for a Gaussian.
Thus A16 follows for every physical mark.

In A17, after using A16, the first source-time-mark Cauchy factor is the
actual energy of xi and is independent of the realized observer. The second
factor is bounded by the upper row bound b, mass one, and the full finite
radial integral of `min(kappa^2|w|^2,1)`. The covariance moment in A18 then
integrates to `log(T/epsilon)`. No first-order small-mark term is left
unpaired. The source product A20 uses the exact integral of K and the uniform
corrector bound; it is not an inference about an arbitrary posterior-weighted
action.

These conclusions establish a useful actual phase-field input with an
R-independent small action and energy. To use it in the research endgame one
still needs a complete corrected-observable identity, including its Euler,
normalization, covariance-copy and boundary terms. The existence of small
physical product errors does not identify the whole hard decision current
with those errors.
