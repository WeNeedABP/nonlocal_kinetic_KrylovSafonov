# Independent audit: all fixed outgoing-phase interaction orders

Date: 16 November 2026 UTC. Reviewer: /root.

Frozen target: `../notes/fourier_all_fixed_order_clock_packets_and_factorial_gap.md`,
ACF26 v1, Git blob **09f827b0385eb485262575435cbbd0ca34382c6c**.

Verdict: **NO_GAP_FOUND in the all-fixed-order bounds ACF1--2.** The
coefficient class, finite-family actual-law construction, and Taylor
coefficient convention remain those of TCS26. This review builds on my
complete independent TCS26 review, blob b20bd30323aa4c0e80187dc639e3fc90e46996f1,
and checks the new order-dependent argument. It is not formal verification.

## Packet uniformity and retained correlations

The scalar majorants in ACF3 are simultaneous over the laws of the bounded
extra age. For |S|>=4N the a-segment supplies small-ball scale |S|L; the
variation from a common center is bounded by
C_h[(m+1)|S|+(q+m+1)NL]. For |S|<4N the a/t dichotomy supplies a structural
positive scale and variation C_h N(q+m+2). A far center gives a common
fixed-factor annulus. Otherwise the geometric lower band tail, raised to
alpha, has sum O(alpha^-1), while the intervening number of scales is
logarithmic in N and m+q. The upper tail of g^(1/alpha), after the alpha
power, remains summable with exponent 2-sigma. These statements prove the
claimed uniform majorants, rather than only a bound for each one chosen
clock law.

After every adaptive incoming clock is placed in its actual dyadic band,
the dominating gap laws can be normalized independently on [0,2h]. The
original band indicators remain functions of the common a,t and preceding
gaps. This is a product *dominating measure*, not an assertion of
independence of actual waiting times. Holder with K-1 factors gives ACF7.
The simultaneous nature of ACF3 is sufficient even though each normalized
gap law depends on its chosen dyadic scale.

The backwards label/band summation is correct. After summing the final
label and its radial shell, the last remaining label appears only through
its common beta budget. The last remaining band probability depends on
the preceding prefix, so that label can be summed first and the band
second. Iteration removes every label in the claimed order. This would
fail if the probabilities were not uniform in the earlier clock laws.
The actual first-age weights have an exponential tail; their L^(K-1)
norm of q is O(K). Minkowski therefore gives ACF8 with C independent of K.

## Order dependence of localization

A free interval of length at least h/(K+1) exists in the actual simplex.
Affine norm equivalence on that interval controls its slope and intercept
with coefficient c_h(K+1)^(-1-sigma); moving the intercept back to age zero
or to the final endpoint costs only a constant depending on h. This
justifies the stated kappa_K. One half of the damping supplies this
localization and the other half supplies the exact waiting-clock budgets.

The translated lattice sum costs at most C(1+kappa_K^(-d/sigma)), and
the weighted time-cell sum costs C(1+kappa_K^(-1/sigma))/N when its slope
is at least N/2. In the complementary case the spatial frequency is at
least N/2; N^(d+1) exp(-c kappa_K N^sigma) is bounded by the same
polynomial order. The first-interval case is included. Summing K+1
possible long intervals yields the displayed exponent
A=1+(d+1)(1+sigma)/sigma. The remaining exact row-mass constants grow
at most exponentially in K. Thus ACF1 follows with the stated scope.

Finally the dyadic Sobolev sum is bounded by
C_s^K (K-1)! for every fixed s<1/2. Taking its square root gives ACF2.
The zero coefficient is zero at positive Taylor orders by conservation
of mass. No additional dimensional frequency count is missing: it was
already included in the translated lattice localization.

## What the estimate does not establish

The positive enlargement from the ordered simplex to clock rectangles
forgoes any potential ordered-volume factor. ACF1 is a bound at every
fixed order, not a uniform amplitude resolvent. Its square-root-factorial
Sobolev majorant is insufficient for summing any fixed nonzero amplitude.
This is an upper bound on coefficient norms; it does not prove that their
actual norms grow at that rate. ACF26 keeps both distinctions explicit.
No unrestricted-row regularity, arbitrary-contrast amplitude sum, or
resolution of Target v1 follows from this result alone.

