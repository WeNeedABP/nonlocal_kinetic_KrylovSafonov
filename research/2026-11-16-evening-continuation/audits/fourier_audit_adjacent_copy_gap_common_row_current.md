# Independent audit of AIG26: adjacent copy gap versus actual current

**Date:** 2026-11-17.  **Auditor:** `/root/fourier_contrast`.
**Verdict:** **NO_GAP_FOUND** at the exact actual common-row initial-snapshot
scope stated below. This is a written mathematical reconstruction, not
formal verification.

## Frozen target and scope

Reviewed the complete note
`notes/challenge_adjacent_copy_gap_cannot_pay_common_row_current.md`,
blob `97051c776f2f73044f86725dcb18ff5b3b0f0a2a` (AIG26 v1).

The accepted conclusion is that an adverse observed relative-square
current, or its binary-risk counterpart, cannot generally be bounded by
a fixed constant times an adjacent positive-copy-amplitude information
gap. Both populations use the same actual full stable-comparable row.
The computation also has an exact kinetic observation of only
`X + tau V + W_tau`, modulo a fixed period, at the initial snapshot.
It does not provide a native near-bit family, a fixed positive-age
counterestimate, a stationary full kinetic law, or a counterexample to
the target Hölder theorem. The full latent-minus-observed gap is not
small and is not contradicted.

## 1. Balanced mark profile and fixed ellipticity

I reconstructed AIG1--4. The two normalized annular bumps are smooth and
even, their supports have a fixed radial separation, and the balance
integral vanishes exactly at `kappa = 1 - 1/M`. Their normalization
denominators are bounded above and below on the compact kappa interval.
One common positive normalization therefore makes every profile bounded
by one, with uniform fixed-order derivatives.

The ratio

\[
 \frac{z^2}{1-\cos(\kappa z)}
 =\frac2{\kappa^2}\left(\frac{\kappa z/2}{\sin(\kappa z/2)}\right)^2
\]

is strictly increasing in positive `z` on the displayed supports. Thus
the low bump has the smaller normalized second moment, giving the
uniform negative second moment claimed in AIG3.

Uniform Taylor expansion gives the AIG4 bounds for all sufficiently
large M, which already suffices for the theorem. Its displayed lower
bound also holds for every M >= 4: for `0 < xi <= 1/4` and
`3/4 <= kappa <= 1`, the ratio

\[
 \frac{1-\cos(\xi z)}{1-\cos(\kappa z)}
 =\left(\frac{\sin(\xi z/2)}{\sin(\kappa z/2)}\right)^2
\]

is strictly increasing in positive `z`. This follows because `x cot x`
is strictly decreasing on `(0,pi)`. The two weighted averages therefore
have a strictly ordered difference, so `ell_kappa(xi)>0`. The quotient
`ell_kappa(xi)/xi^2` extends continuously to xi = 0 with positive value
given by the second moment. Compactness makes its lower bound uniform.
The estimate `|ell_M(1)| <= C/M` follows from the exact zero at kappa and
the uniform first derivative.

The row `a0 + delta b_M(Mw) cos((M-1)v)` is consequently full-tail,
increment-even and bounded between the same two positive constants for
all M. The finite-channel positive construction in Section 2 is valid:
the baseline is positive, and the remaining channel is nonnegative with
finite intensity for each fixed M. No infinite-band existence claim is
needed.

## 2. Actual stationary velocity base and two initial populations

For the normalized velocity Haar density, the adjoint perturbation is
exactly

\[
 \delta M^\sigma\ell_M(1-1/M)\cos((M-1)v)=0.
\]

The bounded finite-channel perturbation of a translation-invariant Lévy
semigroup has unique Duhamel evolution on the circle. Thus this direct
calculation establishes actual stationarity of the wrapped velocity
base, not merely a formal flux balance. It does not establish stationary
kinetic position, and the note does not claim that.

For large M, both relative initial densities in AIG7 are positive with
fixed bounds and total mass one. Stable heat diagonalizes their two
frequencies exactly. Haar orthogonality gives AIG9, the adjacent gap is
comparable to `exp(-2 theta0 M^sigma)`, and the full-minus-observed gap
tends to `B^2/2`. These are distinct gaps.

## 3. Generator coefficients, current, and signs

I independently applied the backward generator to `cos v` and
`cos(Mv)`. The multiplier of a test frequency k is
`M^sigma ell_M(k/M)`, and multiplication by the coefficient frequency
`M-1` produces the two sum/difference frequencies in AIG12. Testing the
initial density against these modes gives precisely the two forward
density derivatives printed below AIG12. Newly created modes are
orthogonal to the current observed density and make no contribution to
the instantaneous square derivative.

Differentiating the exact square gives AIG13 with both cross terms and
the stated factor `delta/2`. Its leading cross term is
`epsilon c_M M^(sigma-2) A_M`, with uniformly positive `c_M`; every
negative or high-frequency term is exponentially smaller. The
plus-sign family therefore has positive forward current, while the
minus-sign family has positive reverse current. Their ratio to the
adjacent gap diverges for every fixed `0 < sigma < 2`.

The observed reference stable square in AIG16 is exactly the sum of the
two Fourier energies under the stated generator convention. It is
smaller than the adverse current. Boundedness of the actual row makes
the same conclusion valid for its corresponding observed square.
Thus retaining a fixed negative observed dissipation cannot repair the
claimed adjacent-gap substitution.

## 4. Full-real kinetic realization and the copy clock

The smooth compact real density constructed by convolving one-period
uniform measure with a compact smooth probability has exactly uniform
periodization. Multiplication by the periodic positive relative density
therefore gives a second genuine real probability. The common periodic
row realizes both wrapped evolutions through actual real velocity laws,
with all original physical tails present.

At `X0 = 0`, the copy normalization in AIG17 gives

\[
 \mathbb E e^{ikW_{\tau_0}/\tau_0}
 =\exp\!\left[-\frac{(1+\sigma)\theta}{\tau_0}
 |k|^\sigma\frac{\tau_0}{1+\sigma}\right]
 =e^{-\theta|k|^\sigma}.
\]

It is therefore exactly the required common observation kernel. Along
`t + tau = tau0`, transport cancels while the fixed normalization by
`tau0` keeps a physical jump shift equal to w at the snapshot. Reversing
physical time reverses the isolated physical current. Differentiating
the copy exponent in increasing tau gives the negative square current
in AIG18, with coefficient `(1+sigma)theta/tau0`. It is exponentially
smaller than the adverse minus-sign reverse current. This verifies the
one-sided diagonal interpretation without inserting a velocity
observation coordinate.

## 5. Binary interpretation and exact limits of the result

The proposed color probabilities lie in `(0,1)` and give equal color
masses. The tag is sampled at birth and then immutable, so it can be
retained in the common-row filtration without conditioning on a future
event. Its observed color-1 posterior is one half of the plus-sign
relative density. Hence the exact Brier risk is `1/2 - H/4`, and its
adjacent increase is `Delta_M/4`.

The plus-sign forward relative-square current becomes a positive
reverse Brier physical current after multiplying by `-1/4` and
reversing time. The Brier copy term has the opposite sign to one
quarter of AIG18 and is lower order. These signs agree with the exact
reverse-age risk ledger.

The tag has an order-one fine Bayes risk and is not the native common
Student receiver. No native-fidelity/source consequence follows.
Likewise, the position initial datum here is a point mass. The accepted
claim is the actual initial-snapshot obstruction with the stated
observation and fixed ellipticity, not a smooth product-source or
positive-age strengthening.

## Audit conclusion

All load-bearing constructions, constants, mode transfers, time/copy
signs and limiting comparisons in AIG26 v1 reconstruct at the claimed
scope. No correction is required. The proof is consistent with the
full-gap RGC/ISC sector bounds because the full hidden deficit remains
of fixed positive size. Any use against a smaller native-information
bill must separately establish that the native hypotheses apply.
